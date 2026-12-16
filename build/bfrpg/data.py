"""Data files for the basic-fantasy hub, read back out of its transcribed pages.

Every record links to the heading it came from (page + anchor), and nothing is
written that the page does not say.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build" / "psrd"))
from ingest import heading_anchors  # noqa: E402  (ids exactly as js/build.mjs makes them)

LICENCE = "CC BY-SA 4.0"
ATTRIBUTION = ("Basic Fantasy Role-Playing Game, 4th Edition, Release 142. Copyright © 2006-2025 Chris Gonnerman. "
               "Text distributed under the Creative Commons Attribution-ShareAlike 4.0 International License.")


def snake(label):
    return re.sub(r"[^a-z0-9]+", "_", label.lower()).strip("_")


def plain(text):
    text = text.replace("\\*", "*")
    text = re.sub(r"</?sup>|<br>", " ", text)
    text = re.sub(r"\*\*", "", text)
    return re.sub(r"\s+", " ", text).strip()


def entries(markdown, level=3):
    """(heading, body, anchor) for each heading of the level; body runs to the next heading of any level."""
    anchors = heading_anchors(markdown)
    used = {}
    parts = re.split(r"(?m)^(#{1,6}) (.+)$", markdown)
    out = []
    for i in range(1, len(parts), 3):
        hashes, heading, body = parts[i], parts[i + 1].replace("\\*", "*").strip(), parts[i + 2]
        index = used.get(heading, 0)
        used[heading] = index + 1
        if len(hashes) == level:
            out.append((heading, body, anchors[heading][index]))
    return out


def tables(markdown):
    """Every pipe table in the text as a list of rows of plain cells (separator row dropped)."""
    out = []
    for block in re.findall(r"(?m)((?:^\|.*\|\n?)+)", markdown):
        rows = [[plain(c) for c in line.strip().strip("|").split("|")]
                for line in block.strip().split("\n") if not re.match(r"^\|[-| ]+\|$", line.strip())]
        out.append(rows)
    return out


def spells(pages):
    rows = []
    for slug in sorted(s for s in pages if s.startswith("spells-")):
        for heading, body, anchor in entries(pages[slug]):
            paragraphs = [p.strip() for p in body.split("\n\n") if p.strip()]
            fields, classes, description = {}, "", []
            for para in paragraphs:
                labelled = re.match(r"^\*\*([A-Za-z ]+):\*\* (.*)$", para)
                if labelled and not description:
                    fields[snake(labelled.group(1))] = plain(labelled.group(2))
                elif not classes and not description and re.match(r"^(Cleric|Magic-User) \d", para):
                    classes = plain(para)
                else:
                    description.append(plain(para))
            if "range" not in fields:
                continue
            name = plain(heading)
            levels = {c: int(l) for c, l in re.findall(r"(Cleric|Magic-User) (\d+)", classes)}
            rows.append({"name": name.rstrip("*").strip(), "reversible": name.endswith("*"), "levels": levels,
                         **fields, "description": description[0] if description else "", "page": slug, "anchor": anchor})
    return rows


def monsters(pages):
    """One record per column of every stat block (tables with an 'Armor Class:' row), under entry or group headings."""
    rows = []
    for slug in sorted(s for s in pages if s.startswith("monsters-")):
        for heading, body, anchor in entries(pages[slug], 3) + entries(pages[slug], 4):
            for table in tables(body):
                for row in table:
                    row[0] = row[0].replace("Armour", "Armor")  # some Field Guide entries spell it the British way
                labels = [r[0] for r in table]
                if "Armor Class:" not in labels:
                    continue
                header = table[0] if not table[0][0] else None
                names = [n or plain(heading) for n in header[1:]] if header else [plain(heading)]
                stats = [r for r in table if r[0].endswith(":")]
                for col, name in enumerate(names, start=1):
                    record = {"name": name, "entry": plain(heading)}
                    for row in stats:
                        value = row[col] if col < len(row) else ""
                        if not value and len(row) > 1:
                            value = row[1]  # a value the book spans across every column ("– 1 bite –")
                        record[snake(row[0])] = value.strip("– ").strip() if value.startswith("–") else value
                    record.update(page=slug, anchor=anchor)
                    rows.append(record)
    return rows


def priced_table(pages, slug, heading, first_column):
    """Rows of the table under a heading; a bold row with no other values is a category for the rows below it."""
    md = pages[slug]
    section = md.split(f"\n### {heading}\n", 1)[1]
    section = re.split(r"(?m)^#{2,3} ", section, maxsplit=1)[0]
    raw_rows = [line for line in section.split("\n") if line.startswith("|") and not re.match(r"^\|[-| ]+\|$", line)]
    header = [snake(c) for c in [plain(c) for c in raw_rows[0].strip().strip("|").split("|")]]
    header[0] = first_column
    anchor = heading_anchors(md)[heading][0]
    rows, category = [], None
    for line in raw_rows[1:]:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells[0].startswith("**") and not any(cells[1:]):
            category = plain(cells[0])
            continue
        record = {key: plain(value) for key, value in zip(header, cells) if key}
        if category:
            record["category"] = category
        rows.append({**record, "page": slug, "anchor": anchor})
    return rows


ATTRIBUTIONS = {
    "rules": ATTRIBUTION,
    "field-guide": ("Basic Fantasy Field Guide Omnibus, 1st Edition, Release 4. Copyright © 2010-2025 Chris Gonnerman, "
                    "R. Kevin Smoot, James Lemon, Matt Sluis, and Contributors. Text distributed under the Creative Commons "
                    "Attribution-ShareAlike 4.0 International License."),
}

# file: (book folder, array key, reader of that book's pages)
DATA = {
    "spells.json": ("rules", "spells", spells),
    "monsters.json": ("rules", "monsters", monsters),
    "weapons.json": ("rules", "weapons", lambda p: priced_table(p, "cost-of-weapons-and-equipment", "Weapons", "name")),
    "armor.json": ("rules", "armor", lambda p: priced_table(p, "cost-of-weapons-and-equipment", "Armor and Shields", "name")),
    "equipment.json": ("rules", "equipment", lambda p: priced_table(p, "cost-of-weapons-and-equipment", "Equipment", "name")),
    "field-guide-monsters.json": ("field-guide", "monsters", monsters),
}


def write_data(hub, books):
    out = hub / "data"
    out.mkdir(exist_ok=True)
    for name, (book, key, reader) in DATA.items():
        rows = reader(books[book])
        if not rows:
            raise ValueError(f"{name}: no rows read")
        doc = {"licence": LICENCE, "attribution": ATTRIBUTIONS[book], key: rows}
        (out / name).write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  data {name:28} {len(rows)} records")
