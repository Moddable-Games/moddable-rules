#!/usr/bin/env python3
"""Transcribe the GUMSHOE SRD (Creative Commons version 3) into the gumshoe hub.

Source: GUMSHOESRDCC-3.docx from Pelgrane Press's SRD page, CC BY 3.0. Its sha256
is recorded in sources.json and checked before anything is written.

The licence grants the GUMSHOE name but withholds nine other Pelgrane trademarks:
"You may not include them in your derivative works." Those names appear about a
hundred times in the rules text, mostly as "[From ...]" credits or "in ... this
works so". WORDING (wording.py) replaces each such sentence with one that says the
same thing without the name, and the run fails if any withheld name survives or
if any listed sentence no longer occurs in the source.

    python3 -I build/gumshoe/transcribe.py <GUMSHOESRDCC-3.docx>
"""

import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wording import WORDING, DROP, WITHHELD  # noqa: E402
from pages import PAGES  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
HUB = ROOT / "games" / "gumshoe"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

HEADING_STYLES = {"Title": 1, "Heading1": 1, "Heading2": 2, "Heading3": 3, "Heading4": 4, "Heading5": 5}
CARD_STYLES = {"CardHeader", "CardSubtitle", "CardText", "CardFlavor", "CardFooter", "CardBody"}


# ---- Reading the docx ----

def numbering_formats(z):
    """numId -> {level: 'bullet' | 'decimal' | ...} from word/numbering.xml."""
    root = ET.fromstring(z.read("word/numbering.xml"))
    abstract = {}
    for a in root.findall(W + "abstractNum"):
        levels = {}
        for lvl in a.findall(W + "lvl"):
            fmt = lvl.find(W + "numFmt")
            levels[lvl.get(W + "ilvl")] = fmt.get(W + "val") if fmt is not None else "bullet"
        abstract[a.get(W + "abstractNumId")] = levels
    out = {}
    for num in root.findall(W + "num"):
        ref = num.find(W + "abstractNumId")
        out[num.get(W + "numId")] = abstract.get(ref.get(W + "val"), {}) if ref is not None else {}
    return out


def footnote_texts(z):
    root = ET.fromstring(z.read("word/footnotes.xml"))
    return {f.get(W + "id"): "".join(t.text or "" for t in f.iter(W + "t")).strip() for f in root}


def run_segments(run, notes):
    """One w:r as (text, bold, italic); a footnote reference becomes a \x00id\x00 marker."""
    parts = []
    for node in run:
        if node.tag == W + "t":
            # emphasis comes from run formatting, so an asterisk in the text is literal
            parts.append((node.text or "").replace("*", "\\*"))
        elif node.tag in (W + "tab", W + "br"):
            parts.append(" ")
        elif node.tag == W + "footnoteReference":
            notes.append(node.get(W + "id"))
            parts.append(f"\x00{node.get(W + 'id')}\x00")
    rpr = run.find(W + "rPr")

    def on(tag):
        el = rpr.find(W + tag) if rpr is not None else None
        return el is not None and el.get(W + "val") not in ("0", "false")

    return "".join(parts), on("b"), on("i")


def markup(segments):
    """Merge neighbouring segments of the same style, then add ** and * around them."""
    merged = []
    for text, bold, italic in segments:
        if not text:
            continue
        if not text.strip():
            bold = italic = False
        if merged and merged[-1][1:] == (bold, italic):
            merged[-1] = (merged[-1][0] + text, bold, italic)
        else:
            merged.append((text, bold, italic))
    out = []
    for text, bold, italic in merged:
        if not (bold or italic) or not text.strip():
            out.append(text)
            continue
        lead, core, trail = re.match(r"^(\s*)(.*?)(\s*)$", text, re.S).groups()
        mark = "***" if bold and italic else "**" if bold else "*"
        out.append(f"{lead}{mark}{core}{mark}{trail}")
    return re.sub(r"[ \u00a0]+", " ", "".join(out)).strip()


def paragraph_text(p, notes):
    segments = []
    for node in p.iter():
        if node.tag == W + "r":
            segments.append(run_segments(node, notes))
    return markup(segments)


def table_rows(tbl, notes):
    rows = []
    for tr in tbl.findall(W + "tr"):
        row = []
        for tc in tr.findall(W + "tc"):
            texts = [paragraph_text(p, notes) for p in tc.findall(W + "p")]
            row.append(" ".join(t for t in texts if t).replace("|", "\\|"))
        rows.append(row)
    return rows


def read_blocks(z):
    """The document body as a list of blocks, each tagged with its element index."""
    formats = numbering_formats(z)
    body = ET.fromstring(z.read("word/document.xml")).find(W + "body")
    blocks = []
    for i, el in enumerate(body):
        notes = []
        if el.tag == W + "tbl":
            blocks.append({"i": i, "kind": "table", "rows": table_rows(el, notes), "notes": notes})
            continue
        if el.tag != W + "p":
            continue
        ps = el.find(f"{W}pPr/{W}pStyle")
        style = ps.get(W + "val") if ps is not None else "Normal"
        text = paragraph_text(el, notes)
        block = {"i": i, "style": style, "text": text, "notes": notes}
        num = el.find(f"{W}pPr/{W}numPr")
        if style in HEADING_STYLES:
            block.update(kind="heading", level=HEADING_STYLES[style])
        elif style in CARD_STYLES:
            block["kind"] = "card"
        elif style == "SidebarHead":
            block.update(kind="heading", level=4)
        elif num is not None or style in ("Bullet1", "ListParagraph"):
            fmt = "bullet"
            if num is not None:
                num_id = num.find(W + "numId")
                level = num.find(W + "ilvl")
                fmt = formats.get(num_id.get(W + "val") if num_id is not None else "", {}).get(
                    level.get(W + "val") if level is not None else "0", "bullet")
            block.update(kind="item", ordered=fmt not in ("bullet", "none"))
            if style == "Example":
                block["example"] = True
        elif style == "Example":
            block["kind"] = "example"
        else:
            block["kind"] = "para"
        blocks.append(block)
    return blocks


def dump(blocks, out):
    """Every block on one line with its index, for reading the source while planning pages."""
    with open(out, "w") as f:
        for b in blocks:
            if b["kind"] == "table":
                f.write(f"{b['i']} TABLE {len(b['rows'])}x{len(b['rows'][0]) if b['rows'] else 0}: "
                        + " / ".join(" | ".join(r) for r in b["rows"][:3]) + "\n")
            else:
                tag = b["kind"] + (str(b.get("level", "")) if b["kind"] == "heading" else "")
                tag += "#" if b.get("ordered") else ""
                f.write(f"{b['i']} {tag} [{b['style']}] {b['text']}\n")


# ---- From blocks to pages ----

MARKER = re.compile(r"^\[+\s*(begin|start|end)?\s*(sidebar|box|challenge box|problem card|edge card|character card format)\s*\]*$", re.I)
ICONS = {"A": "Academic", "I": "Interpersonal", "T": "Technical", "MENTAL": "Mental", "MANUAL": "Manual", "PHYSICAL": "Physical"}


def icons(text):
    """[[A ICON]] and kin mark an ability's category in the book's layout; write the category."""
    def one(m):
        word, key = m.group(1), m.group(2).upper()
        name = ICONS[key.upper()]
        if word and word.lower() == name.lower():
            return word
        return f"{word} ({name})" if word else f"({name})"
    # A heading that already names its category, "Preparedness (Manual)", keeps the written word
    text = re.sub(r"(\([A-Z][a-z]+\)) ?\[\[(?:A|I|T|MENTAL|MANUAL|PHYSICAL)[ -]ICON\]\]", r"\1", text, flags=re.I)
    return re.sub(r"(\b\w+)? ?\[\[(A|I|T|MENTAL|MANUAL|PHYSICAL)[ -]ICON\]\]", one, text, flags=re.I)


def reword(blocks):
    """Apply DROP and WORDING; fail on any listed text the source no longer holds."""
    out, missing = [], []
    for b in blocks:
        if b["i"] in DROP:
            continue
        for old, new in WORDING.get(b["i"], []):
            if b["kind"] == "table" or old not in b["text"]:
                missing.append((b["i"], old))
                continue
            b["text"] = b["text"].replace(old, new)
        out.append(b)
    if missing:
        raise SystemExit("wording no longer matches the source:\n" + "\n".join(f"  {i}: {t}" for i, t in missing))
    return out


def table_markdown(rows):
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    header = [re.sub(r"^\*\*(.*)\*\*$", r"\1", cell) for cell in rows[0]]  # a header row is bold already
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * width]
    lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return lines


def card_line(b):
    text = b["text"]
    if b["style"] == "CardHeader":
        return f"**{text}**" if not text.startswith("*") else text
    if b["style"] in ("CardSubtitle", "CardFlavor"):
        return f"*{text}*" if "*" not in text else text
    return text


def render_page(blocks, title, notes_text):
    """One page's blocks as markdown under a ## title; footnotes gathered at the end."""
    headings = [b for b in blocks if b["kind"] == "heading" and b["text"]]
    top = min((b["level"] for b in headings), default=2)
    opening = next((b for b in blocks if b.get("text") or b["kind"] == "table"), None)
    first = opening if opening is not None and opening["kind"] == "heading" else None
    deeper = 3 if any(b["level"] == top and b is not first for b in headings) else 2
    lines, in_box, last, notes, previous = [f"## {title}", ""], False, None, [], 2
    box_kind = None  # "marker": opened by a [[Begin ...]] line; "card": opened by a card's header
    box_has_card = False

    def close_box():
        nonlocal in_box
        if not in_box:
            return
        in_box = False
        while lines and lines[-1] == "":
            lines.pop()
        if lines and lines[-1] == '<div class="box">':
            lines.pop()  # nothing went in it: a begin marker straight before an end
            lines.append("")
            return
        lines.extend(["", "</div>", ""])

    def open_box(kind):
        nonlocal in_box, box_kind, box_has_card
        close_box()
        lines.extend(['<div class="box">', ""])
        in_box, box_kind, box_has_card = True, kind, False

    def card_continues(at):
        """Inside a card box, does a later block still belong to this card? Some cards set
        their text in ordinary paragraphs between a card header and a card footer."""
        for later in blocks[at + 1:]:
            if later["kind"] == "table" or later["kind"] == "heading":
                return False
            text = later.get("text", "")
            if not text or later["kind"] != "card" and not MARKER.match(text):
                continue
            return later["kind"] == "card" and later["style"] != "CardHeader"
        return False

    for at, b in enumerate(blocks):
        if b is first:
            continue
        notes.extend(n for n in b["notes"] if n not in notes)
        if b["kind"] == "table":
            if in_box and box_kind == "card":
                close_box()
            lines.extend(table_markdown([[icons(c) for c in r] for r in b["rows"]]) + [""])
            last = "table"
            continue
        text = icons(b["text"])
        if not text:
            continue
        marker = MARKER.match(text)
        if marker:
            close_box() if (marker.group(1) or "").lower() == "end" else open_box("marker")
            last = None
            continue
        if in_box and box_kind == "card" and b["kind"] != "card" and not card_continues(at):
            close_box()  # a card ends where its card paragraphs end
        if b["kind"] == "heading":
            if b["level"] <= 3:
                close_box()
            # never more than one level below the heading before, so the outline has no holes
            level = min(6, b["level"] - top + deeper, previous + 1)
            previous = level
            lines.extend([f"{'#' * level} {text}", ""])
        elif b["kind"] == "card":
            # a card header starts a box, unless a [[Begin ...]] box is open and holds no card yet
            if b["style"] == "CardHeader" and not (in_box and box_kind == "marker" and not box_has_card):
                open_box("card")
            if b["style"] == "CardHeader":
                box_has_card = True
            lines.extend([card_line(dict(b, text=text)), ""])
        elif b["kind"] == "item":
            if last == "item" and lines and lines[-1] == "":
                lines.pop()
            lines.extend([("1. " if b.get("ordered") else "- ") + text, ""])
        elif b["kind"] == "example":
            lines.extend(["> " + text, ""])
        else:
            lines.extend([text, ""])
        last = b["kind"]
    close_box()
    body = "\n".join(lines)
    for n, note in enumerate(notes, 1):
        body = body.replace(f"\x00{note}\x00", f"<sup>{n}</sup>")
    if notes:
        body = body.rstrip() + "\n\n#### Notes\n\n" + "\n\n".join(f"<sup>{n}</sup> {notes_text[note]}" for n, note in enumerate(notes, 1)) + "\n"
    return re.sub(r"\n{3,}", "\n\n", body).rstrip() + "\n"


# ---- The run ----

def check_tiling(blocks):
    first = min(b["i"] for b in blocks)
    edges = [(start, end) for start, end, *_ in PAGES]
    if edges[0][0] != first:
        raise SystemExit(f"first page starts at {edges[0][0]}, document body (after DROP) at {first}")
    for (a, b), (c, d) in zip(edges, edges[1:]):
        if b != c:
            raise SystemExit(f"page ranges {a}-{b} and {c}-{d} leave a gap or overlap")


def page_references(text, slug):
    """Swap the printed book's page numbers for links (PAGE_REFS in pages.py)."""
    from pages import PAGE_REFS
    for old, new in PAGE_REFS.get(slug, []):
        if old not in text:
            raise SystemExit(f"{slug}: page reference no longer found: {old}")
        text = text.replace(old, new)
    return text


def problems(text):
    found = []
    for pattern in WITHHELD:
        found += [f"withheld name: {m.group(0)}" for m in re.finditer(rf"\b{pattern}", text, re.I)]
    found += [f"page reference: {m.group(0)}" for m in re.finditer(r".{0,50}\b(?:pp?\.|page) ?(?:\d+|XX)\b", text)]
    found += [f"layout marker: {m.group(0)}" for m in re.finditer(r"\[\[[^\]]*ICON\]\]|^\[+\s*(?:begin|start|end)\b.*$", text, re.I | re.M)]
    if text.count('<div class="box">') != text.count("</div>"):
        found.append("unbalanced box")
    return found


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    source = Path(sys.argv[1])
    expected = json.loads((Path(__file__).parent / "sources.json").read_text())[source.name]
    actual = hashlib.sha256(source.read_bytes()).hexdigest()
    if actual != expected:
        raise SystemExit(f"{source.name}: sha256 {actual} is not the recorded {expected}")
    z = zipfile.ZipFile(source)
    notes_text = footnote_texts(z)
    blocks = reword(read_blocks(z))
    check_tiling(blocks)
    failures = []
    for start, end, folder, slug, title in PAGES:
        page_blocks = [b for b in blocks if start <= b["i"] < end]
        text = page_references(render_page(page_blocks, title, notes_text), f"{folder}/{slug}")
        failures += [f"{folder}/{slug}: {p}" for p in problems(text)]
        front = f'---\ntitle: "{title}"\nslug: "{slug}"\nparent: gumshoe\npublished: true\n---\n\n'
        out = HUB / "content" / folder / f"{slug}.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(front + text)
    if failures:
        raise SystemExit("\n".join(failures))
    from data import build
    counts = build(HUB)
    print(f"wrote {len(PAGES)} pages; data: " + ", ".join(f"{k} {v}" for k, v in counts.items()))


if __name__ == "__main__":
    main()
