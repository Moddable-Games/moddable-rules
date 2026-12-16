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
from render import DIE, find, plain_text, render, roll_range, scrub, tidy_misc  # noqa: E402
from html_to_md import decode, html_to_md, parse_tables  # noqa: E402
import db_export  # noqa: E402
import jobs  # noqa: E402
from entities import MAPPERS, load_records  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
GAME = os.path.join(ROOT, "games", "pathfinder-1e")


def slugify(name):
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


ENTITY = "@entity"      # one record file, rendered as the page itself
ENTITIES = "@entities"  # every record in a folder, each under its own heading
ALL = ["*"]             # as a section path: the whole chapter


def load_entity(source_root, book, relpath):
    """One record file, e.g. ("advanced_players_guide", "@entity", "class/base/witch")."""
    with open(os.path.join(source_root, book, f"{relpath}.json")) as f:
        return scrub(json.load(f))


def load_chapter(source_root, book, chapter):
    with open(os.path.join(source_root, book, "rules", f"{chapter}.json")) as f:
        return scrub(json.load(f))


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
        text = match.group(1).replace("\\*", "*").strip()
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


def in_range(name, first, last):
    """Whether a name falls between two prefixes: "c-dem" holds "cyclops" and "demon, balor"."""
    return first <= name[:len(first)] and name[:len(last)] <= last


UNTYPED = (None, "section", "list", "table")


def has_records(section):
    return any(c.get("type") not in UNTYPED or has_records(c) for c in section.get("sections") or [])


def restrict(section, first, last):
    """A copy of a section holding only the records named from first to last.

    Splits a long item list over several pages: the range starting at "a" also
    keeps the section's prose and tables; later ranges keep only their records
    and the headings above them.
    """
    keep_prose = first == "a"
    children = []
    for child in section.get("sections") or []:
        if child.get("type") not in UNTYPED:
            if in_range((child.get("name") or "").strip().lower(), first, last):
                children.append(child)
        elif has_records(child):
            trimmed = restrict(child, first, last)
            if trimmed.get("sections") or (keep_prose and trimmed.get("body")):
                children.append(trimmed)
        elif keep_prose:
            children.append(child)
    copy = dict(section, sections=children)
    if not keep_prose:
        copy.pop("body", None)
    return copy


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
            if chapter == ENTITIES:
                # Every record in a book's entity folder, A to Z; "spell:a-c"
                # takes only the names starting with those letters.
                folder, _, letters = path.partition(":")
                first, _, last = letters.partition("-")
                for record in load_records(source_root, book, folder):
                    name = record["name"].strip()
                    if letters and not in_range(name.lower(), first, last or first):
                        continue
                    if name not in render_module.EXCLUDED:
                        parts += ["", render(record, 3)]
                continue
            if chapter == ENTITY:
                # A whole record (a class, say) whose name is the page title.
                record = load_entity(source_root, book, path)
                parts += ["", render(record, 2, skip_names=(record["name"],))]
                continue
            if path == ALL:
                # Every top-level section of the chapter, without the chapter's own heading.
                for child in load_chapter(source_root, book, chapter).get("sections") or []:
                    parts += ["", render(child, 3)]
                continue
            letters = path[-1][1:] if path[-1].startswith("@") else None
            section = find(load_chapter(source_root, book, chapter), path[:-1] if letters else path)
            if letters:
                first, _, last = letters.partition("-")
                section = restrict(section, first, last or first)
            parts += ["", render(section, 3)]
    text = "\n".join(parts).rstrip() + "\n"
    PAGE_ANCHORS[page["slug"]] = heading_anchors(text)
    target = os.path.join(GAME, "content", "rules", f"{page['slug']}.md")
    with open(target, "w") as f:
        f.write(text)
    return target, len(text)


def records(section, record_type, category=None):
    """Yield (category, record) for every typed record under a section."""
    parent = (section.get("name") or "").strip()
    for child in section.get("sections") or []:
        if render_module.excluded(parent, (child.get("name") or "").strip()):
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


def pages_for(pages, book, chapter, path):
    """Slugs of the pages that render this section, so tools can link to it.

    A section split by letter range (path + ["@a-f"]) is on several pages.
    """
    found = []
    for page in pages:
        for b, c, p in page["sections"]:
            split = isinstance(p, list) and p[:-1] == path and str(p[-1]).startswith("@")
            if (b, c) == (book, chapter) and (p == path or split):
                found.append(page["slug"])
                break
    return found


def page_for(pages, book, chapter, path):
    found = pages_for(pages, book, chapter, path)
    return found[0] if found else None


def write_data(spec, source_root, pages):
    rows = []
    for book, chapter, path, category_or_subtype in spec["sections"]:
        chapter_root = load_chapter(source_root, book, chapter)
        section = chapter_root if path == ALL else find(chapter_root, path)
        page = page_for(pages, book, chapter, path)
        types = spec["record_type"] if isinstance(spec["record_type"], (list, tuple)) else (spec["record_type"],)
        with page_excludes(page_named(pages, page)):
            found = list(records(section, types))
        for _, record in found:
            category = category_or_subtype or record.get("subtype") or record.get("type")
            # Each record links to its own heading; repeated names take ids in order.
            name = record["name"].strip()
            home = next((slug for slug in pages_for(pages, book, chapter, path)
                         if PAGE_ANCHORS.get(slug, {}).get(name)), page)
            ids = PAGE_ANCHORS.get(home, {}).get(name, [])
            rows.append(record_row(record, spec["fields"], category, home, ids.pop(0) if ids else None))
    target = os.path.join(GAME, "data", spec["file"])
    return merge_by_source(target, rows), len(rows)


def record_row(record, fields, category, page=None, anchor=None):
    """A typed record (item, trap...) as a data row: its fields, misc lines and prose."""
    name = decode(record["name"])   # substitutions reach names too
    row = {"index": slugify(name), "name": name, "category": category,
           "page": page, "anchor": anchor}
    for field in fields:
        value = record.get(field)
        if isinstance(value, str):
            value = plain_text(html_to_md(value)) if "<" in value else decode(value)
        row[field] = value
    for group, entries in tidy_misc(record.get("misc")).items():
        if isinstance(entries, dict):
            for key, value in entries.items():
                # Ungrouped misc lines come under the key "null" in PSRD-Data.
                # A group named after the record itself ("Goo Tube") is ungrouped too.
                ungrouped = group == "null" or group.strip() == record["name"].strip()
                field = slugify(key) if ungrouped else f"{slugify(group)}_{slugify(key)}"
                row[field] = decode(str(value))
    row["description"] = record_description(record)
    row["source"] = record.get("source")
    return row


def item_mapper(spec):
    """Items from an entity folder, split magic (has an aura) from mundane."""
    def mapper(record):
        where = spec.get("where")
        if where == "magic" and not record.get("aura"):
            return None
        if where == "mundane" and record.get("aura"):
            return None
        return record_row(record, spec["fields"], spec.get("category") or record.get("subtype") or "item")
    return mapper


def anchors_on_disk(slug):
    path = os.path.join(GAME, "content", "rules", f"{slug}.md")
    if slug in PAGE_ANCHORS:
        return PAGE_ANCHORS[slug]
    if os.path.exists(path):
        return heading_anchors(open(path).read())
    return {}


def write_entities(spec, source_root):
    """Records from books' entity folders, mapped onto a shared data file.

    Each record links to its heading on the first of `link_pages` that has
    one; a name with no heading of its own ("Mephit, Air") falls back to its
    family's ("Mephit"), and `link_aliases` names any other. A mapper may set
    the page itself (a racial trait, its race's page). `replaces_sources`
    drops records an earlier process wrote under another source label.
    """
    # "record": any typed record (item, affliction) as a data row; "where" may
    # keep only magic items (with an aura) or mundane ones.
    mapper = item_mapper(spec) if spec["mapper"] in ("item", "record") else MAPPERS[spec["mapper"]]
    rows = []
    for book, folder in spec["entities"]:
        for record in load_records(source_root, book, folder):
            if (record.get("name") or "").strip() in render_module.EXCLUDED:
                continue
            row = mapper(record)
            if row is not None:
                rows.append(row)
    target = os.path.join(GAME, "data", spec["file"])
    if spec.get("keep_previous") and os.path.exists(target):
        rows = keep_previous(target, rows)
    link(rows, spec)
    legacy = set(spec.get("replaces_sources", []))
    if legacy and os.path.exists(target):
        with open(target) as f:
            kept = [r for r in json.load(f) if r.get("source") not in legacy]
        with open(target, "w") as f:
            json.dump(kept, f)
    return merge_by_source(target, rows), len(rows)


def link(rows, spec):
    pages = [(slug, {k: list(v) for k, v in anchors_on_disk(slug).items()})
             for slug in spec.get("link_pages", [])]
    aliases = spec.get("link_aliases", {})
    for row in rows:
        name = row["name"].strip()
        if row.get("page") and row["page"] not in spec.get("link_pages", []):
            # The mapper chose the page (a racial trait, its race's page).
            ids = anchors_on_disk(row["page"]).get(name, [])
            row["anchor"] = ids[0] if ids else None
            continue
        candidates = [name, aliases.get(name), name.rsplit(", ", 1)[0] if ", " in name else None]
        for candidate in filter(None, candidates):
            found = next(((slug, anchors) for slug, anchors in pages if anchors.get(candidate)), None)
            if found:
                slug, anchors = found
                ids = anchors[candidate]
                # Repeated names take ids in order; a fallback shares its family's.
                row["page"], row["anchor"] = slug, (ids.pop(0) if candidate == name and len(ids) > 1 else ids[0])
                break
        else:
            if "page" in row or pages:
                row["page"], row["anchor"] = None, None


def keep_previous(target, rows):
    """Regenerate rows an earlier process wrote, without losing what it added.

    The source's values win. Fields only the earlier row has (tables,
    variants...) are kept, and earlier rows with no source record (entries
    composed from a family's variants) stay as they were.
    """
    with open(target) as f:
        previous = [r for r in json.load(f) if r.get("source") in {row.get("source") for row in rows}]
    by_name = {r["name"]: r for r in previous}
    names = {row["name"] for row in rows}
    for row in rows:
        for key, value in by_name.get(row["name"], {}).items():
            if row.get(key) in (None, "", [], {}) and value not in (None, "", [], {}):
                row[key] = value
    return rows + [r for r in previous if r["name"] not in names]


def merge_by_source(target, rows):
    """Write rows into a data file shared by several books.

    Records from the books these rows come from are replaced; records from
    every other book are kept, in their original order. Re-running one book's
    job therefore never disturbs another's.
    """
    sources = {row.get("source") for row in rows}
    existing = []
    if os.path.exists(target):
        with open(target) as f:
            existing = json.load(f)
    # The new rows go where that book's rows were, so the order of a shared
    # file does not depend on which job ran last.
    first = next((i for i, r in enumerate(existing) if r.get("source") in sources), len(existing))
    before = [r for r in existing[:first] if r.get("source") not in sources]
    after = [r for r in existing[first:] if r.get("source") not in sources]
    with open(target, "w") as f:
        json.dump(before + rows + after, f, indent=2, ensure_ascii=False)
        f.write("\n")
    return target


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
        if render_module.excluded(name, (child.get("name") or "").strip()):
            continue
        yield from roll_tables(child, trail)


def range_note(roll_type, entries):
    """Say where the printed ranges leave a roll uncovered or overlap.

    Tables are transcribed as printed; a tool rolling on one should know
    when a number has no result, or two.
    """
    match = re.match(r"^d(\d+|%)$", roll_type)
    if not match:
        return None
    sides = 100 if match.group(1) == "%" else int(match.group(1))
    hits = [0] * (sides + 1)
    for entry in entries:
        for value in range(max(1, entry["min"]), min(sides, entry["max"]) + 1):
            hits[value] += 1

    def runs(test):
        found, start = [], None
        for value in range(1, sides + 2):
            if value <= sides and test(hits[value]):
                start = value if start is None else start
            elif start is not None:
                found.append(f"{start}" if start == value - 1 else f"{start}–{value - 1}")
                start = None
        return found

    if max(e["max"] for e in entries) < sides * 0.5:
        return None   # a table that rolls lower than its die (a d% table with a smaller range)
    parts = []
    if runs(lambda h: h == 0):
        parts.append("no result covers " + ", ".join(runs(lambda h: h == 0)))
    if runs(lambda h: h > 1):
        parts.append("ranges overlap at " + ", ".join(runs(lambda h: h > 1)))
    return f"As printed in the source, {' and '.join(parts)}." if parts else None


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
            note = range_note(roll_type, entries)
            if note:
                notes = list(notes or []) + [note]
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
        # Books PSRD-Data ships only as SQLite: write their folder tree first
        for book, db_file in job.get("from_db", {}).items():
            if not os.path.isdir(os.path.join(source_root, book)):
                db_export.export(os.path.join(source_root, db_file), os.path.join(source_root, book))
                print(f"  exported {db_file} to {book}/")
        render_module.EXCLUDED = set(job.get("exclude", []))
        render_module.DROP_NAMED_CHARACTERS = job.get("drop_named_characters", False)
        # A job's own replacements first (they may contain a common phrase).
        html_to_md_module.SUBSTITUTIONS = {**job.get("substitute", {}), **jobs.COMMON_SUBSTITUTIONS}
        for page in job.get("pages", []):
            target, size = write_page(page, source_root)
            print(f"  page {os.path.relpath(target, ROOT)}  {size:,} chars")
        for spec in job.get("data", []):
            target, count = write_data(spec, source_root, job.get("pages", []))
            print(f"  data {os.path.relpath(target, ROOT)}  {count} records")
        for spec in job.get("entities", []):
            target, count = write_entities(spec, source_root)
            print(f"  data {os.path.relpath(target, ROOT)}  {count} records")
        for spec in job.get("oracles", []):
            target, count = write_oracles(spec, source_root, job.get("pages", []))
            print(f"  oracles {os.path.relpath(target, ROOT)}  {count} tables")


if __name__ == "__main__":
    main()
