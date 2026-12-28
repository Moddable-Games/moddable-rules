"""Data files for the srd-52 hub, read back from the pages transcribe.py wrote.

Every record carries the page and heading anchor it was read from, so a search
result lands on its own text. Nothing here is typed in: each field is a line of
the transcribed page, split where the document prints a label.
"""

import json
import re
from pathlib import Path


def slugify(text):
    """The build's heading id rule (js/build.mjs slugify); JavaScript's \\w is ASCII only."""
    text = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.ASCII)
    return re.sub(r"-+", "-", re.sub(r"\s+", "-", text)).strip("-")


def plain(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return text.replace("**", "").replace("*", "").strip()


def sections(path):
    """[level, heading, anchor, body lines] for every heading, anchors deduplicated as the build does."""
    lines = path.read_text().split("---\n", 2)[2].splitlines()
    seen, out = {}, []
    for line in lines:
        m = re.match(r"^(#{2,6}) (.+)$", line)
        if m:
            base = slugify(m.group(2))
            seen[base] = seen.get(base, 0) + 1
            anchor = base if seen[base] == 1 else f"{base}-{seen[base]}"
            out.append([len(m.group(1)), m.group(2), anchor, []])
        elif out:
            out[-1][3].append(line)
    return out


def paragraphs(body):
    return [p.strip() for p in "\n".join(body).split("\n\n") if p.strip()]


def labelled(paras, label):
    """The text after a "**Label:**" or "**Label**" lead."""
    for p in paras:
        m = re.match(r"^\*\*" + re.escape(label) + r":?\*\*:?\s*(.*)$", p, re.S)
        if m:
            return plain(m.group(1))
    return None


def first_text(paras):
    """The first paragraph that is not a subtitle, a labelled line or a table."""
    for p in paras:
        if p.startswith(("*", "|", "#", "- ")) and not p.startswith("***"):
            continue
        if re.match(r"^\*\*[^*]+\*\*", p):
            continue
        return plain(p)
    return ""


SPELL_LINE = re.compile(r"^(?:Level (\d) (\w+)|(\w+) Cantrip) \((.+)\)$")


def spells(hub):
    out = []
    for path in sorted((hub / "content" / "spells").glob("*.md")):
        if path.stem == "spellcasting":
            continue
        for level, name, anchor, body in sections(path):
            if level != 3:
                continue
            paras = paragraphs(body)
            m = SPELL_LINE.match(plain(paras[0])) if paras else None
            if not m:
                continue
            spell_level, school, cantrip_school, classes = m.groups()
            casting_time = labelled(paras, "Casting Time")
            out.append({
                "name": name,
                "level": int(spell_level) if spell_level else 0,
                "school": school or cantrip_school,
                "classes": [c.strip() for c in classes.split(",")],
                "ritual": bool(casting_time and casting_time.endswith("or Ritual")),
                "casting_time": casting_time,
                "range": labelled(paras, "Range"),
                "components": labelled(paras, "Components") or labelled(paras, "Component"),
                "duration": labelled(paras, "Duration"),
                "summary": first_text(paras[1:]),
                "page": f"spells/{path.stem}",
                "anchor": anchor,
            })
    return out


def abilities(paras):
    """The six scores from a stat block's ability table: {"str": [score, mod, save], ...}."""
    for p in paras:
        if p.startswith("| | Score | Mod | Save |"):
            rows = [r.strip("|").split("|") for r in p.splitlines()[2:]]
            return {r[0].strip().lower(): [int(r[1]), r[2].strip(), r[3].strip()] for r in rows}
    return None


def monsters(hub):
    out = []
    for path in sorted((hub / "content" / "monsters").glob("*.md")):
        if path.stem == "stat-blocks":
            continue
        for level, name, anchor, body in sections(path):
            paras = paragraphs(body)
            cr = labelled(paras, "CR")
            if level != 3 or cr is None:
                continue
            m = re.match(r"^(\S+) \((.+)\)$", cr)
            out.append({
                "name": name,
                "cr": m.group(1) if m else cr,
                "xp": m.group(2) if m else None,
                "type": plain(paras[0]) if paras and paras[0].startswith("*") else None,
                "armor_class": labelled(paras, "AC"),
                "initiative": labelled(paras, "Initiative"),
                "hit_points": labelled(paras, "HP"),
                "speed": labelled(paras, "Speed"),
                "abilities": abilities(paras),
                "skills": labelled(paras, "Skills"),
                "resistances": labelled(paras, "Resistances"),
                "vulnerabilities": labelled(paras, "Vulnerabilities"),
                "immunities": labelled(paras, "Immunities"),
                "gear": labelled(paras, "Gear"),
                "senses": labelled(paras, "Senses"),
                "languages": labelled(paras, "Languages"),
                "category": "Animals" if path.stem.startswith("animals") else "Monsters",
                "page": f"monsters/{path.stem}",
                "anchor": anchor,
            })
    return out


def top_level_split(text):
    """Split at commas outside brackets: "Weapon (Glaive, Greatsword), Very Rare"."""
    parts, depth, start = [], 0, 0
    for i, ch in enumerate(text):
        depth += {"(": 1, ")": -1}.get(ch, 0)
        if ch == "," and depth == 0:
            parts.append(text[start:i].strip())
            start = i + 1
    return parts + [text[start:].strip()]


def magic_items(hub):
    out = []
    for path in sorted((hub / "content" / "magic-items").glob("*.md")):
        if path.stem == "using-magic-items":
            continue
        for level, name, anchor, body in sections(path):
            paras = paragraphs(body)
            if level != 3 or not paras or not paras[0].startswith("*") or paras[0].startswith("**"):
                continue
            line = plain(paras[0])
            # "Armor (Plate Armor), Legendary (Requires Attunement)": the attunement closes the line
            m = re.search(r"\s*\((Requires Attunement[^)]*)\)$", line)
            attunement = m.group(1) if m else None
            line = line[:m.start()] if m else line
            category, *rarity = top_level_split(line)
            out.append({
                "name": name,
                "category": category,
                "rarity": ", ".join(rarity) or None,
                "attunement": attunement,
                "summary": first_text(paras[1:]),
                "page": f"magic-items/{path.stem}",
                "anchor": anchor,
            })
    return out


def conditions(hub):
    """The glossary's entries marked "[Condition]"."""
    out = []
    for path in sorted((hub / "content" / "rules").glob("glossary-*.md")):
        for level, name, anchor, body in sections(path):
            m = re.match(r"^(.+) \[Condition\]$", name)
            if level != 3 or not m:
                continue
            paras = paragraphs(body)
            out.append({
                "name": m.group(1),
                "text": " ".join(plain(p.removeprefix("- ")) for p in paras if not p.startswith("|")),
                "page": f"rules/{path.stem}",
                "anchor": anchor,
            })
    return out


def build(hub):
    hub = Path(hub)
    data = hub / "data"
    data.mkdir(exist_ok=True)
    counts = {}
    for name, records in (("spells", spells(hub)), ("monsters", monsters(hub)),
                          ("magic-items", magic_items(hub)), ("conditions", conditions(hub))):
        key = name.replace("-", "_")
        (data / f"{name}.json").write_text(json.dumps({key: records}, indent=2, ensure_ascii=False) + "\n")
        counts[name] = len(records)
    return counts
