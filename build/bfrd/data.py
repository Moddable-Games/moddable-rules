"""Data files for the bfrd hub, read back from the pages transcribe.py wrote.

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


SPELL_LINE = re.compile(r"^(?:(\d)\w\w-Circle (.+?)|(.+?) Cantrip)( Ritual)? \((.+)\)$")


def spells(hub):
    out = []
    for path in sorted((hub / "content" / "spells").glob("*.md")):
        if path.stem in ("spellcasting", "spell-lists"):
            continue
        for level, name, anchor, body in sections(path):
            if level != 3:
                continue
            paras = paragraphs(body)
            m = SPELL_LINE.match(plain(paras[0])) if paras else None
            if not m:
                continue
            circle, sources, cantrip_sources, ritual, school = m.groups()
            out.append({
                "name": name,
                "circle": int(circle) if circle else 0,
                "sources": re.split(r",\s*|\s+and\s+", sources or cantrip_sources),
                "school": school,
                "ritual": bool(ritual),
                "casting_time": labelled(paras, "Casting Time"),
                "range": labelled(paras, "Range"),
                "components": labelled(paras, "Components"),
                "duration": labelled(paras, "Duration"),
                "summary": first_text(paras[1:]),
                "page": f"spells/{path.stem}",
                "anchor": anchor,
            })
    return out


def monsters(hub):
    out = []
    for path in sorted((hub / "content" / "monsters").glob("*.md")):
        if path.stem == "stat-blocks":
            continue
        for level, name, anchor, body in sections(path):
            paras = paragraphs(body)
            cr = next((plain(p) for p in paras[:1] if re.match(r"^\*\*CR ", p)), None)
            if level != 3 or cr is None:
                continue
            out.append({
                "name": name,
                "cr": cr.removeprefix("CR ").strip(),
                "type": plain(paras[1]) if len(paras) > 1 and paras[1].startswith("*") else None,
                "armor_class": labelled(paras, "Armor Class"),
                "hit_points": labelled(paras, "Hit Points"),
                "speed": labelled(paras, "Speed"),
                "category": "Animals" if path.stem.startswith("animals") else "Monsters",
                "page": f"monsters/{path.stem}",
                "anchor": anchor,
            })
    return out


def magic_items(hub):
    out = []
    for path in sorted((hub / "content" / "magic-items").glob("*.md")):
        if path.stem == "using-magic-items":
            continue
        for level, name, anchor, body in sections(path):
            paras = paragraphs(body)
            if level != 3 or not paras or not paras[0].startswith("*"):
                continue
            kind, _, price = plain(paras[0]).partition(" · ")
            category, _, rarity = kind.rpartition(", ")
            second = plain(paras[1]) if len(paras) > 1 and paras[1].startswith("*") else ""
            m = re.match(r"^(Common|Uncommon|Rare|Very Rare|Legendary|Artifact|Rarity Varies)\b\s*(.*)$", second)
            if not category and m:
                # the rarity printed on the line below a long item type
                category, rarity, second = kind, m.group(1), m.group(2)
            attune = second if second.startswith("(Requires Attunement") else None
            out.append({
                "name": name,
                "category": category or kind,
                "rarity": rarity if category else None,
                "price": price or None,
                "attunement": attune.strip("()") if attune else None,
                "summary": first_text(paras[1:]),
                "page": f"magic-items/{path.stem}",
                "anchor": anchor,
            })
    return out


def conditions(hub):
    out = []
    path = hub / "content" / "rules" / "conditions.md"
    for level, name, anchor, body in sections(path):
        if level != 3:
            continue
        paras = paragraphs(body)
        out.append({
            "name": name,
            "text": " ".join(plain(p.removeprefix("- ")) for p in paras if not p.startswith(("|", "**"))),
            "page": "rules/conditions",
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
