"""Data files for the d100-fantasy hub, read back out of its transcribed pages.

    python3 build/oqsrd/data.py

Every record links to the page and heading it came from, and holds only what
the page says.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build" / "psrd"))
from ingest import heading_anchors  # noqa: E402  (ids exactly as js/build.mjs makes them)

HUB = ROOT / "games" / "d100-fantasy"
LICENCE = "CC BY 4.0"
ATTRIBUTION = ("This work is based on the OpenQuest System Resource Document (found at https://openquestrpg.com/srd), "
               "a D101 Games product developed, authored by Newt Newport with Paul Mitchener. OpenQuest System Resource "
               "Document © 2021 by Newt Newport with Paul Mitchener is licensed under Attribution 4.0 International. "
               "To view a copy of this license, visit http://creativecommons.org/licenses/by/4.0/")


def page(section, slug):
    return (HUB / "content" / section / f"{slug}.md").read_text(encoding="utf-8").split("---", 2)[2]


def plain(text):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"</?sup>|<br>", " ", text).replace("\\*", "*").replace("&lt;", "<")
    text = re.sub(r"\*+", "", text)
    return re.sub(r"\s+", " ", text).strip()


def entries(markdown, level=3):
    """(heading, body, anchor) for each heading of the level; body runs to the next heading of that level or above."""
    anchors = heading_anchors(markdown)
    used, out = {}, []
    pattern = rf"(?m)^#{{2,{level}}} (.+)$"
    parts = re.split(pattern, markdown)
    heads = re.findall(rf"(?m)^(#{{2,{level}}}) .+$", markdown)
    for i, hashes in enumerate(heads):
        heading, body = parts[1 + 2 * i].replace("\\*", "*").strip(), parts[2 + 2 * i]
        index = used.get(heading, 0)
        used[heading] = index + 1
        if len(hashes) == level:
            out.append((heading, body, anchors[heading][index]))
    return out


def tables(markdown):
    out = []
    for block in re.findall(r"(?m)((?:^\|.*\|\n?)+)", markdown):
        rows = [[plain(c) for c in line.strip().strip("|").split("|")]
                for line in block.strip().split("\n") if not re.match(r"^\|[-| ]+\|$", line.strip())]
        out.append(rows)
    return out


def paragraphs(body):
    return [p.strip() for p in body.split("\n\n") if p.strip() and not p.strip().startswith("|")]


BASE = r"(?:STR|CON|DEX|SIZ|INT|POW|CHA)(?:[+](?:STR|CON|DEX|SIZ|INT|POW|CHA|\d+))?"


def skills():
    """One record per skill. A heading names its base in brackets, e.g. "Athletics (DEX+STR)",
    and a few name two skills: "Culture (Own) (INT+10) /Culture (Other) (INT)"."""
    md = page("skills", "skill-descriptions")
    rows = []
    for heading, body, anchor in entries(md):
        text = paragraphs(body)
        description = plain(text[0]) if text else ""
        parts = [part.strip() for part in plain(heading).split("/")]
        for part in parts:
            match = re.match(rf"^(.*?) \(({BASE})\)(.*)$", part)
            name, base = ((match.group(1) + match.group(3)).strip(), match.group(2)) if match else (part, "")
            rows.append({"name": name, "base": base, "description": description,
                         "page": "skill-descriptions", "anchor": anchor})
    return rows


def spells(prefix, kind):
    rows = []
    for path in sorted((HUB / "content" / "magic").glob(f"{prefix}-*.md")):
        slug = path.stem
        for heading, body, anchor in entries(page("magic", slug), 3):
            text = paragraphs(body)
            traits = ""
            if text and len(plain(text[0])) < 100 and not plain(text[0]).endswith("."):
                traits = plain(text.pop(0))
            rows.append({"name": plain(heading), "kind": kind, "traits": traits,
                         "description": plain(text[0]) if text else "", "page": slug, "anchor": anchor})
    return rows


def priced(slug, first):
    md = page("equipment", slug)
    anchor_page = slug
    rows, category = [], None
    for table in tables(md):
        header = [re.sub(r"[^a-z0-9]+", "_", c.lower()).strip("_") for c in table[0]]
        if not header or header[0] != first:
            continue
        header[0] = "name"
        for cells in table[1:]:
            if cells[0] and not any(cells[1:]):
                category = cells[0]
                continue
            record = {k: v for k, v in zip(header, cells) if k}
            if category:
                record["category"] = category
            rows.append({**record, "page": anchor_page})
    return rows


def creature_fields(body):
    record = {}
    for table in tables(body):
        if table and table[0][:1] == ["STR"] and len(table) >= 2:
            record["characteristics"] = {name: {"dice": table[1][i], "average": table[2][i] if len(table) > 2 else ""}
                                         for i, name in enumerate(table[0]) if name}
        elif table and table[0][:1] == ["Hit Points"] and len(table) >= 2:
            for i, label in enumerate(table[0]):
                key = re.sub(r"[^a-z0-9]+", "_", re.sub(r"\s+\d+$", "", label).lower()).strip("_")
                if key:
                    record[key] = table[1][i] if i < len(table[1]) else ""
    labelled = re.findall(r"(?m)^\*\*\*([^*]+)\*\*\*\s*\n\n((?:(?!\*\*\*)[^\n]+\n?\n?)+)", body)
    for label, text in labelled:
        key = label.strip().lower().replace(" ", "_")
        if key in ("skills", "combat", "magic", "special_rules"):
            record[key] = " ".join(plain(p) for p in text.split("\n\n") if p.strip() and not p.startswith("|"))
    return record


def creatures():
    rows = []
    for path in sorted((HUB / "content" / "creatures").glob("creatures-*.md")):
        slug = path.stem
        md = page("creatures", slug)
        for level in (3, 4, 5):
            for heading, body, anchor in entries(md, level):
                body = re.split(rf"(?m)^#{{{level + 1},6}} ", body)[0]  # a group's members have their own blocks
                fields = creature_fields(body)
                if "characteristics" in fields:
                    rows.append({"name": plain(heading), **fields, "page": slug, "anchor": anchor})
    return rows


def animals():
    md = page("creatures", "animal-list")
    anchor = "animal-list"
    rows = []
    for table in tables(md):
        if table[0][:1] != ["Animal"]:
            continue
        header = [re.sub(r"[^a-z0-9]+", "_", c.lower()).strip("_") for c in table[0]]
        header[0] = "name"
        for cells in table[1:]:
            rows.append({**{k: v for k, v in zip(header, cells)}, "page": "animal-list", "anchor": anchor})
    return rows


DATA = {
    "skills.json": ("skills", skills),
    "spells.json": ("spells", lambda: spells("personal-magic-spells", "Personal Magic")
                    + spells("divine-magic-spells", "Divine Magic") + spells("sorcery-spells", "Sorcery")),
    "close-combat-weapons.json": ("weapons", lambda: priced("close-combat-weapons", "weapon")),
    "ranged-weapons.json": ("weapons", lambda: priced("ranged-weapons", "weapon")),
    "armour.json": ("armour", lambda: priced("armour", "armour")),
    "creatures.json": ("creatures", creatures),
    "animals.json": ("animals", animals),
}


def main():
    out = HUB / "data"
    out.mkdir(exist_ok=True)
    for name, (key, reader) in DATA.items():
        rows = reader()
        if not rows:
            raise ValueError(f"{name}: no rows read")
        doc = {"licence": LICENCE, "attribution": ATTRIBUTION, key: rows}
        (out / name).write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  data {name:28} {len(rows)} records")


if __name__ == "__main__":
    main()
