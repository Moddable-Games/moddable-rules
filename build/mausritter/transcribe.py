#!/usr/bin/env python3
"""Transcribe the Mausritter System Reference Document into the mausritter hub.

Source: the SRD's single markdown file, https://mausritter.com/srd/mausritter-srd-2.3.1.md
("Mausritter SRD Version 2.3.1, SRD Last Updated 2026/02/21"). build/mausritter/sources.json
records its sha256, and a run fails if the file given is not that file.

    python3 -I build/mausritter/transcribe.py <path to mausritter-srd-2.3.1.md>

Licence: "The text of the Mausritter System Reference Document (SRD) is licensed under
Creative Commons Attribution 4.0 International (CC BY 4.0)." The SRD asks for its own
attribution wording (ATTRIBUTION below) and that nothing imply an official or endorsed
product. The Mausritter book and its illustrations are not covered and none is used.

Changes, all layout: one page per top-level section, headings moved down a level under
the page title, the eleven creature stat blocks (written `:::statblock` in the source)
wrapped in the site's <div class="box">, and the rollable tables, backgrounds, spells,
creatures and price lists copied into data files. One cross-reference to a page of the
printed book points at the web page instead (PAGE_REFERENCES). The words are the SRD's own.
"""

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HUB = ROOT / "games" / "mausritter"
SOURCES = ROOT / "build" / "mausritter" / "sources.json"
SOURCE_NAME = "mausritter-srd-2.3.1.md"

LICENCE = "CC BY 4.0"
ATTRIBUTION = ("This work is based on Mausritter (https://mausritter.com), a product of Losing Games "
               "and Isaac Williams, and is licensed for use under the Creative Commons Attribution 4.0 "
               "International (CC BY 4.0) licence.")

# Top-level sections of the SRD, in its order: (heading, folder, slug, page title).
# The opening licence notice and "Terms of use" are carried on the hub page instead.
PAGES = [
    ("Brave mice in a dangerous world", "rules", "brave-mice", "Brave Mice in a Dangerous World"),
    ("Make a mouse", "rules", "make-a-mouse", "Make a Mouse"),
    ("Inventory", "rules", "inventory", "Inventory"),
    ("How to play", "rules", "how-to-play", "How to Play"),
    ("Magic", "rules", "magic", "Magic"),
    ("Recruiting help", "rules", "recruiting-help", "Recruiting Help"),
    ("Gear and prices", "rules", "gear-and-prices", "Gear and Prices"),
    ("Running Mausritter", "gm", "running-mausritter", "Running Mausritter"),
    ("Creatures", "gm", "creatures", "Creatures"),
    ("Hexcrawl toolbox", "gm", "hexcrawl-toolbox", "Hexcrawl Toolbox"),
    ("Adventure site toolbox", "gm", "adventure-site-toolbox", "Adventure Site Toolbox"),
    ("Useful tables", "gm", "useful-tables", "Useful Tables"),
]
SKIPPED = {"Mausritter", "Terms of use"}

# "(see p. 9)" means a page of the printed book; here it is a link to the same rules.
PAGE_REFERENCES = {
    "make-a-mouse": [("A **weapon** of your choice (see p. 9)", "A **weapon** of your choice (see [Weapons](../inventory/#weapons))")],
}

DIE = re.compile(r"^(d\d+\+?|\d*d\d+|d66)$", re.I)


def slugify(text):
    """The build's heading id rule (js/build.mjs slugify), so data links meet real anchors."""
    text = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.ASCII)  # JavaScript's \w is ASCII only
    text = re.sub(r"\s+", "-", text)
    return re.sub(r"-+", "-", text).strip("-")


def split_sections(text):
    """Top-level (#) sections: heading -> body lines, in order."""
    sections, current = {}, None
    for line in text.split("\n"):
        match = re.match(r"^# (.+)$", line)
        if match:
            current = match.group(1).strip()
            if current in sections:
                raise ValueError(f"heading appears twice: {current}")
            sections[current] = []
        elif current is not None:
            sections[current].append(line)
    return sections


def statblocks(lines):
    """`:::statblock` ... `:::` becomes the site's framed box; markdown inside still renders."""
    out, inside = [], False
    for line in lines:
        if line.strip() == ":::statblock":
            out += ['<div class="box">', ""]
            inside = True
        elif line.strip() == ":::" and inside:
            out += ["", "</div>"]
            inside = False
        else:
            out.append(line)
    if inside:
        raise ValueError("unclosed statblock")
    return out


def shift_headings(lines):
    """The page title is ##, so the SRD's ## becomes ### and so on down."""
    return [re.sub(r"^(#{2,5}) ", lambda m: "#" + m.group(1) + " ", line) for line in lines]


def cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]


def plain(text):
    """Cell text for data files: the SRD's bold markers dropped, nothing else changed."""
    return re.sub(r"\*\*(.+?)\*\*", r"\1", text).strip()


def find_tables(lines, page_slug, page_title):
    """Every pipe table in a section, with the headings above it (nearest last) and the
    id the build gives the nearest one: repeated headings on a page get -2, -3 ..."""
    tables, heads, ids = [], {}, {}
    seen = {slugify(page_title): 1}
    i = 0
    while i < len(lines):
        line = lines[i]
        match = re.match(r"^(#{2,6}) (.+)$", line)
        if match:
            level = len(match.group(1))
            heads = {k: v for k, v in heads.items() if k < level}
            ids = {k: v for k, v in ids.items() if k < level}
            heads[level] = match.group(2).strip()
            slug = slugify(heads[level]) or "heading"
            seen[slug] = seen.get(slug, 0) + 1
            ids[level] = slug if seen[slug] == 1 else f"{slug}-{seen[slug]}"
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|\s*-", lines[i + 1]):
            header = cells(line)
            rows, j = [], i + 2
            while j < len(lines) and lines[j].startswith("|"):
                rows.append(cells(lines[j]))
                j += 1
            path = [heads[k] for k in sorted(heads)]
            tables.append({"path": path, "header": header, "rows": rows, "page": page_slug,
                           "anchor": ids[max(ids)] if ids else ""})
            i = j
            continue
        i += 1
    return tables


def column_key(name):
    return slugify(name.rstrip(".").replace("...", "")).replace("-", "_") or "result"


def roll_table(table, name=None):
    """A rollable table as data: its die, and each row with its roll and named columns.

    Roll cells left blank under a two-dice table (the Landmark details d6/d8) carry the
    roll above them down, as the printed table reads.
    """
    header = table["header"]
    dice = [k for k, h in enumerate(header) if DIE.match(h.replace(" ", ""))]
    if not dice or dice[0] != 0:
        raise ValueError(f"not a roll table: {table['path']}")
    columns = [column_key(h) for k, h in enumerate(header) if k not in dice]
    entries, carried = [], {}
    for row in table["rows"]:
        entry = {}
        for k in dice:
            value = row[k] if k < len(row) else ""
            if value:
                carried[k] = value
            key = "roll" if k == dice[0] else f"roll_{header[k].lower()}"
            entry[key] = carried.get(k, "")
        values = [plain(row[k]) for k in range(len(header)) if k not in dice and k < len(row)]
        if len(columns) == 1:
            entry["result"] = values[0]
        else:
            entry.update(dict(zip(columns, values)))
        entries.append(entry)
    title = name or table["path"][-1]
    return {
        "id": slugify(title),
        "name": title,
        "roll": "+".join(header[k] for k in dice),
        "page": table["page"],
        "anchor": table["anchor"],
        "columns": columns,
        "entries": entries,
    }


def named_tables(tables):
    """Roll tables with names unique within their file. Several share a heading (four
    under Settlement details, a Weather table per season): the parent heading is added,
    then the table's own column name."""
    names = [t["path"][-1] for t in tables]
    shared = {n for n in names if names.count(n) > 1}
    for k, t in enumerate(tables):
        if t["path"][-1] in shared and len(t["path"]) > 1:
            names[k] = f"{t['path'][-2]}: {t['path'][-1]}"
    clashing = {n for n in names if names.count(n) > 1}
    for k, t in enumerate(tables):
        if names[k] in clashing:
            names[k] = f"{t['path'][-1]}: {t['header'][1]}"
    if len(set(names)) != len(names):
        raise ValueError(f"table names not unique: {names}")
    return [roll_table(t, n) for t, n in zip(tables, names)]


def backgrounds(table):
    """The 36 backgrounds, keyed by the HP and pips rolled to find them."""
    out = []
    for hp, pips, name, item_a, item_b in table["rows"]:
        out.append({"name": name, "hp": hp, "pips": pips, "item_a": item_a, "item_b": item_b,
                    "page": "make-a-mouse", "anchor": "backgrounds"})
    return out


def spells(table):
    out = []
    for roll, name, effect, recharge in table["rows"]:
        out.append({"name": name, "roll": roll, "effect": effect, "recharge": recharge,
                    "page": "magic", "anchor": "list-of-spells"})
    return out


def gear(tables):
    """Every price list under Gear and prices, and the hirelings and constructions of
    Recruiting help, as items with the list they come from."""
    out = []
    for table in tables:
        category = table["path"][-1]
        header = [h.lower() for h in table["header"]]
        for row in table["rows"]:
            item = {"name": plain(row[0]), "category": category}
            for key, value in zip(header[1:], row[1:]):
                item[column_key(key)] = plain(value)
            item["page"] = table["page"]
            item["anchor"] = slugify(category)
            out.append(item)
    return out


def creatures(lines):
    """Each creature under List of creatures: its stat block lines, what it wants, and
    its d6 table of kinds, as the SRD prints them."""
    out, current, mode = [], None, None
    for line in lines:
        heading = re.match(r"^(#{3,4}) (.+)$", line)
        if heading and heading.group(1) == "###":
            current = {"name": heading.group(2).strip(), "statblock": [], "wants": "", "table": None,
                       "page": "creatures", "anchor": slugify(heading.group(2).strip())}
            out.append(current)
            mode = None
            continue
        if current is None:
            continue
        if heading:
            current["table"] = {"name": heading.group(2).strip(), "roll": "d6", "entries": []}
            mode = "table"
            continue
        if line.strip() == ":::statblock":
            mode = "statblock"
            continue
        if line.strip() == ":::":
            mode = None
            continue
        text = line.strip()
        if not text:
            continue
        if mode == "statblock":
            current["statblock"].append(plain(text))
        elif mode == "table" and re.match(r"^\d+\. ", text):
            current["table"]["entries"].append(plain(re.sub(r"^\d+\. ", "", text)))
        elif text.startswith("**Wants**"):
            current["wants"] = plain(text)
    for creature in out:
        block = creature["statblock"]
        stats = next((b for b in block if re.match(r"^\d+hp", b)), "")
        creature["scale"] = "Warband scale" if "Warband scale" in block else ""
        creature["stats"] = stats
        creature["attacks"] = next((b[len("Attacks: "):] for b in block if b.startswith("Attacks: ")), "")
        creature["critical_damage"] = next((b[len("Critical damage: "):] for b in block if b.startswith("Critical damage: ")), "")
        creature["special"] = [b for b in block if b not in (stats, "Warband scale") and not b.startswith(("Attacks: ", "Critical damage: "))]
        if not stats or not creature["attacks"] or not creature["wants"] or not creature["table"]:
            raise ValueError(f"creature incomplete: {creature['name']}")
    return out


def data_file(name, key, records, source_page):
    return {
        "name": f"Mausritter: {name}",
        "game": "mausritter",
        "licence": LICENCE,
        "attribution": ATTRIBUTION,
        "source": f"Mausritter SRD 2.3.1, {source_page}",
        key: records,
    }


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    source = Path(sys.argv[1])
    raw = source.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    recorded = json.loads(SOURCES.read_text()).get(SOURCE_NAME) if SOURCES.exists() else None
    if recorded and recorded != digest:
        raise SystemExit(f"{source} is not the recorded {SOURCE_NAME} (sha256 {digest})")
    sections = split_sections(raw.decode("utf-8"))
    expected = {heading for heading, *_ in PAGES} | SKIPPED
    if set(sections) != expected:
        raise SystemExit(f"sections differ from PAGES: {sorted(set(sections) ^ expected)}")

    tables_by_page = {}
    for heading, folder, slug, title in PAGES:
        lines = sections[heading]
        tables_by_page[slug] = find_tables(lines, slug, title)
        body = "\n".join(shift_headings(statblocks(lines))).strip()
        for old, new in PAGE_REFERENCES.get(slug, []):
            if body.count(old) != 1:
                raise ValueError(f"{slug}: expected text not found once: {old!r}")
            body = body.replace(old, new)
        if re.search(r"\bp\. \d", body):
            raise ValueError(f"{slug}: a printed page reference is left in the text")
        doc = (f'---\ntitle: "{title}"\nslug: "{slug}"\nparent: mausritter\npublished: true\n---\n\n'
               f"## {title}\n\n{body}\n")
        out = HUB / "content" / folder / f"{slug}.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(doc, encoding="utf-8")
        print(f"  {folder}/{slug:28} {len(doc.split()):6} words")

    def rolls(slug, skip=()):
        return named_tables([t for t in tables_by_page[slug]
                             if t["path"][-1] not in skip and DIE.match(t["header"][0].replace(" ", ""))])

    make = tables_by_page["make-a-mouse"]
    background_table = next(t for t in make if t["path"][-1] == "Backgrounds")
    spell_table = next(t for t in tables_by_page["magic"] if t["path"][-1] == "List of spells")
    price_lists = tables_by_page["gear-and-prices"] + tables_by_page["recruiting-help"]

    data = HUB / "data"
    write_json(data / "backgrounds.json", data_file("Backgrounds", "backgrounds", backgrounds(background_table), "Make a mouse"))
    write_json(data / "spells.json", data_file("Spells", "spells", spells(spell_table), "Magic"))
    write_json(data / "creatures.json", data_file("Creatures", "creatures", creatures(sections["Creatures"]), "Creatures"))
    write_json(data / "gear.json", data_file("Gear and Prices", "items", gear(price_lists), "Gear and prices, Recruiting help"))
    for file, slug, label, skip in [
        ("character-tables.json", "make-a-mouse", "Mouse Details", ("Backgrounds",)),
        ("running-tables.json", "running-mausritter", "Weather and Reactions", ()),
        ("hexcrawl-tables.json", "hexcrawl-toolbox", "Hexcrawl Tables", ()),
        ("adventure-site-tables.json", "adventure-site-toolbox", "Adventure Site Tables", ()),
        ("useful-tables.json", "useful-tables", "Useful Tables", ()),
    ]:
        tables = rolls(slug, skip)
        write_json(data / file, data_file(label, "tables", tables, dict((s, h) for h, _, s, _ in PAGES)[slug]))
        print(f"  data/{file:28} {len(tables):3} tables, {sum(len(t['entries']) for t in tables)} rows")

    write_json(SOURCES, {SOURCE_NAME: digest})


if __name__ == "__main__":
    main()
