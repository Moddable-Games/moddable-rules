"""Data files for the gumshoe hub, read back from the pages transcribe.py wrote.

Every record carries the page and heading anchor it was read from, so a search
result lands on its own text: abilities and foes on their own headings, cards on
the heading of the section that holds them.
"""

import json
import re
from pathlib import Path

ABILITY = re.compile(r"^(#{3,6}) (.+?) \((\w+)\)$")


def slugify(text):
    """The build's heading id rule (js/build.mjs slugify); JavaScript's \\w is ASCII only."""
    text = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.ASCII)
    return re.sub(r"-+", "-", re.sub(r"\s+", "-", text)).strip("-")


def plain(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"<sup>\d+</sup>", "", text).replace("\\*", "\x01")
    return text.replace("**", "").replace("*", "").replace("\x01", "*").strip()


def sections(path):
    """(level, heading, anchor, body lines) for every heading, anchors deduplicated as the build does."""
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
    return [plain(l) for l in body if l and not l.startswith(("- ", "1. ", "|", "<", "#", ">"))]


def items(body):
    return [plain(l[2:] if l.startswith("- ") else l[3:]) for l in body if l.startswith(("- ", "1. "))]


def abilities(path, page):
    out = []
    for level, heading, anchor, body in sections(path):
        m = ABILITY.match("#" * level + " " + heading)
        if not m:
            continue
        record = {"name": m.group(2), "category": m.group(3), "description": " ".join(paragraphs(body)),
                  "page": page, "anchor": anchor}
        uses = items(body)
        if uses:
            record["uses"] = uses
        out.append(record)
    return out


FOE_FIELDS = {"Numbers": "numbers", "Difficulty": "difficulty", "Difficulty Adjustments": "adjustments",
              "Toll": "toll", "Tags": "tags", "Injuries, Minor and Major": "injuries"}


def foes(path, page):
    out, parent = [], None
    for level, heading, anchor, body in sections(path):
        if level == 3:
            parent = heading
        if level < 3 or heading == "Name of Foe":
            continue
        lines = [plain(l[2:]) if l.startswith("- ") else plain(l) for l in body if l.strip()]
        record = {"name": heading if level == 3 else f"{parent}: {heading}", "description": ""}
        for line in lines:
            m = re.match(r"^([A-Za-z ,]+): (.*)$", line)
            if m and m.group(1) == "Tags":
                # A list, as every hub writes tags; the SRD's "None" is no tags
                record["tags"] = [t.strip() for t in m.group(2).split(",") if t.strip() and t.strip() != "None"]
            elif m and m.group(1) in FOE_FIELDS:
                record[FOE_FIELDS[m.group(1)]] = m.group(2)
            else:
                record["description"] = (record["description"] + " " + line).strip()
        if "difficulty" not in record:
            continue  # a group heading whose foes follow as sub-headings
        out.append(dict(record, page=page, anchor=anchor))
    return out


def table_cards(path, page):
    """The Injury and Shock card tables: one record per row, kind from the section."""
    out = []
    for level, heading, anchor, body in sections(path):
        rows = [[plain(c) for c in re.split(r"(?<!\\)\|", l.strip().strip("|"))] for l in body if l.startswith("| ")]
        if not rows:
            continue
        kind = "Shock" if "Shock Cards" == heading else "Injury"
        keys = ["name", "text", "mate", "degree", "continuity", "combo"]
        for row in rows[1:]:
            record = dict(zip(keys, (c.replace("\\|", "|") for c in row)))
            record.update(kind=kind, page=page, anchor=anchor)
            out.append(record)
    return out


def box_cards(path, page):
    """Sample Problem and Edge cards: each box is a card under its section heading."""
    out, section, anchor = [], None, None
    text = path.read_text().split("---\n", 2)[2]
    heads = {h: a for _, h, a, _ in sections(path)}
    for part in re.split(r'(<div class="box">.*?</div>)', text, flags=re.S):
        if not part.startswith('<div class="box">'):
            for h in re.findall(r"^#{2,6} (.+)$", part, re.M):
                section, anchor = h, heads[h]
            continue
        lines = [l for l in part.splitlines()[1:-1] if l.strip()]
        if not lines or not lines[0].startswith("**"):
            continue
        card = {"name": plain(lines[0]), "section": section}
        rest = lines[1:]
        # an italic line is a tag ("Continuity") when short and unpunctuated, else flavour text
        while rest and re.fullmatch(r"\*[^*]+\*", rest[0]):
            line = plain(rest[0])
            key = "tag" if len(line.split()) <= 3 and not re.search(r"[.!?,]", line) else "flavor"
            card[key] = (card[key] + " " + line) if key in card else line
            rest = rest[1:]
        # "Problem #" and "Edge #" are the printed cards' number boxes
        rest = [re.sub(r"\s*(Problem|Edge) #\]?$", "", plain(l)) for l in rest]
        rest = [l for l in rest if l]
        card["text"] = " ".join(rest)
        out.append(dict(card, page=page, anchor=anchor))
    return out


def build(hub):
    content, data = hub / "content", hub / "data"
    data.mkdir(exist_ok=True)
    files = {
        "investigative-abilities.json": ("abilities", abilities(content / "rules/investigative-abilities.md", "rules/investigative-abilities")),
        "general-abilities.json": ("abilities", abilities(content / "rules/general-abilities.md", "rules/general-abilities")),
        "quickshock-foes.json": ("foes", foes(content / "quickshock/foes.md", "quickshock/foes")),
        "quickshock-cards.json": ("cards", table_cards(content / "quickshock/injury-and-shock-cards.md", "quickshock/injury-and-shock-cards")),
        "one-2-one-abilities.json": ("abilities", abilities(content / "one-2-one/general-abilities.md", "one-2-one/general-abilities")),
        "one-2-one-cards.json": ("cards", box_cards(content / "one-2-one/sample-cards.md", "one-2-one/sample-cards")),
    }
    for name, (key, records) in files.items():
        if not records:
            raise SystemExit(f"{name}: no records read")
        (data / name).write_text(json.dumps({key: records}, ensure_ascii=False, indent=2) + "\n")
    return {name: len(records) for name, (key, records) in files.items()}
