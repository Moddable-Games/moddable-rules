"""Data files for the srd-35 hub, read back out of its transcribed pages.

Reading from the pages, not the RTF, means a data file can never say
something its page does not, and every record links to the heading it
came from.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build" / "psrd"))
from ingest import heading_anchors  # noqa: E402  (ids exactly as js/build.mjs makes them)


def snake(label):
    return re.sub(r"[^a-z0-9]+", "_", label.lower()).strip("_")


def plain(text):
    """Markdown emphasis out; the data holds words, not page syntax."""
    text = re.sub(r"</?sup>", "", text)
    text = re.sub(r"\*\*|(?<!\w)\*|\*(?!\w)", "", text)
    return re.sub(r"\s+", " ", text).strip()


def entries(markdown, level):
    """(heading, body, anchor) for every heading of the given level, body running to the next heading of any level."""
    anchors = heading_anchors(markdown)
    used = {}
    parts = re.split(r"(?m)^(#{1,6}) (.+)$", markdown)
    out = []
    for i in range(1, len(parts), 3):
        hashes, heading, body = parts[i], parts[i + 1].strip(), parts[i + 2]
        index = used.get(heading, 0)
        used[heading] = index + 1
        if len(hashes) == level:
            out.append((heading, body, anchors[heading][index]))
    return out


def labelled_fields(body):
    """Leading paragraphs of the form **Label:** value, as {label: value}; stops at the first other paragraph."""
    fields, rest = {}, []
    paragraphs = [p.strip() for p in body.split("\n\n") if p.strip()]
    for n, para in enumerate(paragraphs):
        match = re.match(r"^\*\*([^*]+?):\s*\*\*\s*(.*)$", para, re.S)
        if match and not rest:
            fields[snake(match.group(1))] = plain(match.group(2))
        else:
            rest.append(para)
    return fields, rest


def spells(pages):
    """Every spell entry: school line, the labelled header fields and the first line of its description."""
    rows = []
    for slug in [s for s in pages if s.startswith("spells-")]:
        for name, body, anchor in entries(pages[slug], 3):
            paragraphs = [p.strip() for p in body.split("\n\n") if p.strip()]
            if not paragraphs or paragraphs[0].startswith("**"):
                continue
            school = plain(paragraphs[0])
            fields, rest = labelled_fields("\n\n".join(paragraphs[1:]))
            if "level" not in fields:
                continue
            rows.append({"name": name, "school": school, **fields,
                         "description": plain(rest[0]) if rest else "", "page": slug, "anchor": anchor})
    return rows


def psionic_powers(pages):
    rows = []
    for slug in [s for s in pages if s.startswith("psionic-powers-") and s != "psionic-powers-overview"]:
        for name, body, anchor in entries(pages[slug], 3):
            paragraphs = [p.strip() for p in body.split("\n\n") if p.strip()]
            if not paragraphs or paragraphs[0].startswith("**"):
                continue
            fields, rest = labelled_fields("\n\n".join(paragraphs[1:]))
            if "level" not in fields or "power_points" not in fields:
                continue
            rows.append({"name": name, "discipline": plain(paragraphs[0]), **fields,
                         "description": plain(rest[0]) if rest else "", "page": slug, "anchor": anchor})
    return rows


FEAT_PAGES = ["feats", "psionic-feats", "epic-feats", "divine-abilities-and-feats", "monster-feats"]


FEAT_KEYS = {"benefits": "benefit", "prerequisite": "prerequisites"}


def feat_fields(body):
    """A feat: an optional summary line, then labelled paragraphs; unlabelled paragraphs continue the field above."""
    fields, summary, current = {}, [], None
    for para in [p.strip() for p in body.split("\n\n") if p.strip()]:
        match = (re.match(r"^\*\*([^*]+?):\s*\*\*\s*(.*)$", para, re.S)
                 or re.match(r"^(Benefits?|Normal|Special|Prerequisites?):\s*(.*)$", para, re.S))
        if match:
            current = FEAT_KEYS.get(snake(match.group(1)), snake(match.group(1)))
            fields[current] = plain(match.group(2))
        elif current:
            fields[current] += "\n\n" + plain(para)
        else:
            summary.append(plain(para))
    return (" ".join(summary), fields)


def feats(pages):
    """Headings of the form Name [Type][Type], with their labelled fields."""
    rows = []
    for slug in FEAT_PAGES:
        for heading, body, anchor in entries(pages[slug], 3):
            match = re.match(r"^(.+?)\s*((?:\[[^\]]+\]\s*)+)$", heading)
            if not match:
                continue
            summary, fields = feat_fields(body)
            if "benefit" not in fields:
                continue
            types = re.findall(r"\[([^\]]+)\]", match.group(2))
            if match.group(1) == "Feat Name":
                continue  # the Feats chapter's key to reading an entry, not a feat
            rows.append({"name": match.group(1), "types": types, "summary": summary, **fields,
                         "page": slug, "anchor": anchor})
    return rows


def table_rows(table):
    return [[plain(c) for c in line.strip().strip("|").split("|")] for line in table.strip().split("\n")
            if not re.match(r"^\|[-| ]+\|$", line.strip())]


MONSTER_PAGES_PREFIX = ("monsters-", "psionic-monsters", "epic-monsters-")


def monsters(pages):
    """Every stat block: one record per column, with the block's labelled rows."""
    rows = []
    for slug in [s for s in pages if s.startswith(MONSTER_PAGES_PREFIX)]:
        md = pages[slug]
        anchors = heading_anchors(md)
        used = {}
        heading, anchor = None, None
        for part in re.split(r"(?m)((?:^\|.*\|\n?)+)", md):
            if not part.startswith("|"):
                for line in re.findall(r"(?m)^#{2,6} (.+)$", part):
                    line = line.strip()
                    index = used.get(line, 0)
                    used[line] = index + 1
                    heading, anchor = line, anchors[line][index]
                continue
            if "**Hit Dice:**" not in part:
                continue
            table = table_rows(part)
            width = len(table[0]) - 1
            names = [heading] * width if width == 1 else table[0][1:]
            start = 0 if width == 1 else 1
            types = table[start][1:]
            stats = {}
            for row in table[start + 1:]:
                label = snake(row[0])
                if label:
                    stats[label] = row[1:]
            for col in range(width):
                record = {"name": names[col], "type": types[col] if col < len(types) else ""}
                for label, values in stats.items():
                    record[label] = values[col] if col < len(values) else ""
                record.update(page=slug, anchor=anchor)
                rows.append(record)
    return rows


def conditions(pages):
    """The Conditions glossary: **Name:** definition paragraphs under the Conditions heading."""
    md = pages["abilities-and-conditions"]
    section = md.split("\n## Conditions\n", 1)[1]
    section = re.split(r"(?m)^## ", section, maxsplit=1)[0]
    anchor = heading_anchors(md)["Conditions"][0]
    rows = []
    for name, text in re.findall(r"(?m)^\*\*([^*]+?):\*\*\s*(.+)$", section):
        rows.append({"name": name, "description": plain(text), "page": "abilities-and-conditions", "anchor": anchor})
    return rows


DATA = {
    "spells.json": ("spells", spells),
    "feats.json": ("feats", feats),
    "monsters.json": ("monsters", monsters),
    "psionic-powers.json": ("powers", psionic_powers),
    "conditions.json": ("conditions", conditions),
}

ATTRIBUTION = ("System Reference Document Copyright 2000-2003, Wizards of the Coast, Inc.; Authors Jonathan Tweet, "
               "Monte Cook, Skip Williams, Rich Baker, Andy Collins, David Noonan, Rich Redman, Bruce R. Cordell, "
               "John D. Rateliff, Thomas Reid, James Wyatt, based on original material by E. Gary Gygax and Dave Arneson.")


def write_data(hub, pages):
    out = hub / "data"
    out.mkdir(exist_ok=True)
    for name, (key, reader) in DATA.items():
        rows = reader(pages)
        doc = {"licence": "OGL 1.0a", "attribution": ATTRIBUTION, key: rows}
        (out / name).write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  data {name:22} {len(rows)} records")
