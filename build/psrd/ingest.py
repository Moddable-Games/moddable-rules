#!/usr/bin/env python3
"""
Transcribe Pathfinder 1e content from PSRD-Data into games/pathfinder-1e.

Every page and data file is produced from the source by rule: nothing is
retyped. The only hand-written text is each page's one-paragraph introduction,
which describes what the page holds and states no rules.

Usage:
  python3 build/psrd/ingest.py <path/to/PSRD-Data> <job> [<job> ...]

Jobs are defined in jobs.py. Source: devonjones/PSRD-Data at
76ea4784604145ba3dea40eb56f83bb904759467 (pinned; the repository is archived).
"""

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))

import html_to_md as html_to_md_module  # noqa: E402
import render as render_module  # noqa: E402
from render import DIE, find, plain_text, render, roll_range  # noqa: E402
from html_to_md import decode, html_to_md, parse_tables  # noqa: E402
import jobs  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
GAME = os.path.join(ROOT, "games", "pathfinder-1e")


def slugify(name):
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def load_chapter(source_root, book, chapter):
    with open(os.path.join(source_root, book, "rules", f"{chapter}.json")) as f:
        return json.load(f)


def heading_anchors(markdown):
    """Heading ids exactly as js/build.mjs assigns them, in page order.

    Mirrors slugify() there: lowercase, drop anything but ASCII word characters,
    spaces and hyphens, hyphenate spaces, and suffix repeats -2, -3...
    Returns {heading text: [ids in order]}.
    """
    seen, anchors = {}, {}
    for line in markdown.splitlines():
        match = re.match(r"^#{1,6} (.+)$", line)
        if not match:
            continue
        text = re.sub(r"\*", "", match.group(1)).strip()
        slug = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.ASCII)
        slug = re.sub(r"-+", "-", re.sub(r"\s+", "-", slug)).strip("-") or "heading"
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        anchors.setdefault(text, []).append(slug if count == 0 else f"{slug}-{count + 1}")
    return anchors


PAGE_ANCHORS = {}


class page_excludes:
    """Leave a page's own excluded sections out while rendering it or reading its tables.

    Used to split one long source section over several pages.
    """
    def __init__(self, page):
        self.extra = set((page or {}).get("exclude", []))

    def __enter__(self):
        self.saved = set(render_module.EXCLUDED)
        render_module.EXCLUDED |= self.extra

    def __exit__(self, *_):
        render_module.EXCLUDED = self.saved


def page_named(pages, slug):
    return next((p for p in pages if p["slug"] == slug), None)


def write_page(page, source_root):
    parts = [
        "---",
        f'title: "{page["title"]}"',
        f"slug: {page['slug']}",
        "parent: pathfinder-1e",
        "published: true",
        "---",
        "",
        f"## {page['title']}",
        "",
        page["intro"],
    ]
    with page_excludes(page):
        for book, chapter, path in page["sections"]:
            section = find(load_chapter(source_root, book, chapter), path)
            parts += ["", render(section, 3)]
    text = "\n".join(parts).rstrip() + "\n"
    PAGE_ANCHORS[page["slug"]] = heading_anchors(text)
    target = os.path.join(GAME, "content", "rules", f"{page['slug']}.md")
    with open(target, "w") as f:
        f.write(text)
    return target, len(text)


def records(section, record_type, category=None):
    """Yield (category, record) for every typed record under a section."""
    for child in section.get("sections") or []:
        if (child.get("name") or "").strip() in render_module.EXCLUDED:
            continue
        if child.get("type") in record_type:
            yield category, child
        else:
            yield from records(child, record_type, category)


def record_description(record):
    """The record's prose and tables, without its heading or stat line."""
    # Rendered as an unnamed record: no heading, no stat line, and its
    # "Description" child heading is dropped the same way it is on the pages.
    copy = {k: v for k, v in record.items() if k in ("body", "sections")}
    copy["type"] = record["type"]
    return render(copy, 5).strip()


def page_for(pages, book, chapter, path):
    """The slug of the page that renders this section, so tools can link to it."""
    for page in pages:
        if (book, chapter, path) in page["sections"]:
            return page["slug"]
    return None


def write_data(spec, source_root, pages):
    rows = []
    for book, chapter, path, category_or_subtype in spec["sections"]:
        section = find(load_chapter(source_root, book, chapter), path)
        page = page_for(pages, book, chapter, path)
        types = spec["record_type"] if isinstance(spec["record_type"], (list, tuple)) else (spec["record_type"],)
        with page_excludes(page_named(pages, page)):
            found = list(records(section, types))
        for _, record in found:
            category = category_or_subtype or record.get("subtype") or record.get("type")
            # Each record links to its own heading; repeated names take ids in order.
            ids = PAGE_ANCHORS.get(page, {}).get(record["name"].strip(), [])
            row = {"index": slugify(record["name"]), "name": record["name"], "category": category,
                   "page": page, "anchor": ids.pop(0) if ids else None}
            for field in spec["fields"]:
                value = record.get(field)
                if isinstance(value, str):
                    value = plain_text(html_to_md(value)) if "<" in value else decode(value)
                row[field] = value
            for group, entries in (record.get("misc") or {}).items():
                if isinstance(entries, dict):
                    for key, value in entries.items():
                        row[f"{slugify(group)}_{slugify(key)}"] = decode(str(value))
            row["description"] = record_description(record)
            row["source"] = record.get("source")
            rows.append(row)
    target = os.path.join(GAME, "data", spec["file"])
    with open(target, "w") as f:
        json.dump(rows, f, indent=2, ensure_ascii=False)
        f.write("\n")
    return target, len(rows)


GRADES = ("Minor", "Medium", "Major")
GENERIC = {"description", "d%", "%"}


def table_title(table, trail):
    """A table's own caption, else the nearest section name that says what it is."""
    if table["caption"]:
        return re.sub(r"^Table:\s*", "", table["caption"])
    for name in reversed(trail):
        if name.lower() not in GENERIC and not DIE.match(name):
            return re.sub(r"^Table:\s*", "", name)
    return "Table"


def roll_tables(section, trail=()):
    """Yield (title, trail, roll type, header, rows) for every roll table under a section.

    A table rolls if its first column is a die (d%, d20...). A table whose
    leading columns are Minor / Medium / Major holds one roll range per grade,
    and yields one table per grade.
    """
    name = (section.get("name") or "").strip()
    if name in render_module.EXCLUDED:
        return
    trail = trail + ((name,) if name else ())
    for table in parse_tables(section.get("body")):
        header = [plain_text(h).strip() for h in table["header"]]
        if not header:
            continue
        title = table_title(table, trail)
        if DIE.match(header[0]):
            yield title, trail, "d%" if header[0] == "%" else header[0], header, table["rows"], table["notes"]
            continue
        grades = [h for h in header if h in GRADES]
        if grades and header[:len(grades)] == grades:
            rest = header[len(grades):]
            for index, grade in enumerate(grades):
                rows = [[row[index]] + row[len(grades):] for row in table["rows"]]
                yield f"{title} ({grade})", trail, "d%", ["d%"] + rest, rows, table["notes"]
    for child in section.get("sections") or []:
        yield from roll_tables(child, trail)


def write_oracles(spec, source_root, pages):
    tables = []
    for book, chapter, path in spec["sections"]:
        section = find(load_chapter(source_root, book, chapter), path)
        page = page_for(pages, book, chapter, path)
        with page_excludes(page_named(pages, page)):
            found = list(roll_tables(section))
        for title, trail, roll_type, header, rows, notes in found:
            entries = []
            for row in rows:
                span = roll_range(row[0])
                if not span or not any(row[1:]):
                    continue
                entry = {"min": span[0], "max": span[1], "result": row[1]}
                # Further columns (price, CP, ego modifier...) keep their own names.
                for column, value in zip(header[2:], row[2:]):
                    if value and value not in ("—", "-"):
                        entry[slugify(re.sub(r"<sup>.*?</sup>", "", column))] = value
                entries.append(entry)
            if not entries:
                continue
            tables.append({
                "id": slugify(title).replace("_", "-"),
                "name": title,
                "section": " > ".join(re.sub(r"^Table:\s*", "", t) for t in trail),
                "roll_type": roll_type,
                "page": page,
                "entries": entries,
                **({"notes": notes} if notes else {}),
            })
    # Ids must be unique for tools to address a table.
    seen = {}
    for table in tables:
        count = seen.get(table["id"], 0)
        seen[table["id"]] = count + 1
        if count:
            table["id"] = f"{table['id']}-{count + 1}"
    document = {key: spec[key] for key in ("name", "usage_note")}
    document.update({"game": "pathfinder-1e", "licence": "OGL 1.0a",
                     "attribution": spec["attribution"], "tables": tables})
    os.makedirs(os.path.join(GAME, "oracles"), exist_ok=True)
    target = os.path.join(GAME, "oracles", spec["file"])
    with open(target, "w") as f:
        json.dump(document, f, indent=2, ensure_ascii=False)
        f.write("\n")
    return target, len(tables)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    source_root = sys.argv[1]
    for job_name in sys.argv[2:]:
        job = jobs.JOBS[job_name]
        render_module.EXCLUDED = set(job.get("exclude", []))
        html_to_md_module.SUBSTITUTIONS = dict(job.get("substitute", {}))
        for page in job.get("pages", []):
            target, size = write_page(page, source_root)
            print(f"  page {os.path.relpath(target, ROOT)}  {size:,} chars")
        for spec in job.get("data", []):
            target, count = write_data(spec, source_root, job.get("pages", []))
            print(f"  data {os.path.relpath(target, ROOT)}  {count} records")
        for spec in job.get("oracles", []):
            target, count = write_oracles(spec, source_root, job.get("pages", []))
            print(f"  oracles {os.path.relpath(target, ROOT)}  {count} tables")


if __name__ == "__main__":
    main()
