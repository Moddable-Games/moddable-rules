#!/usr/bin/env python3
"""Transcribe the System Reference Document 5.2.1 into the srd-52 hub.

Source: Wizards of the Coast's PDF, SRD_CC_v5.2.1.pdf, whose legal page states
that it is provided "under the terms of the Creative Commons Attribution 4.0
International License". The licence grants no trademark rights, so the game's
name stays out of the hub: the three sentences that use it are reworded
(WORDING, which also mends two fractions the text layer garbles) and
product-identity.json keeps it out. Its sha256 is recorded in
sources.json and checked before anything is written. Needs poppler's pdftohtml.

    python3 -I build/srd52/transcribe.py <SRD_CC_v5.2.1.pdf> [output dir]
"""

import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from layout import read_book  # noqa: E402
from markdown import blocks, render  # noqa: E402
from pages import PAGES, ALPHABETICAL, FLOATS, FLOATS_BEFORE, SIDEBARS  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
HUB = ROOT / "games" / "srd-52"
FIRST_PAGE = 5      # pages 1-4: legal information, contents and the index of stat blocks

# The game's name, where the text uses it: each rewording must match once.
WORDING = [
    ("The three main pillars of D&D play are", "The three main pillars of play are"),
    ("(each time you sit down to play D&D)", "(each time you sit down to play)"),
    ("composed of seasoned D&D players", "composed of seasoned players"),
    # a built-up fraction, printed "1½", that the PDF's text layer gives as "11/2"
    ("holds up to 11/2 pints", "holds up to 1½ pints"),
    ("the height of the jump plus 11/2 times", "the height of the jump plus 1½ times"),
]
HEADING_KINDS = ("h1", "h2", "h3", "h4", "h5", "h6", "title")


def book_words(book):
    words = set()
    for lines in book.values():
        for ln in lines:
            text = ln.plain
            if getattr(ln, "table", None) is not None:
                text += " " + " ".join(" ".join(row) for row in [ln.table.header or []] + ln.table.rows)
            words.update(w.lower() for w in re.findall(r"[A-Za-z]+", text))
            # hyphenated words inside a line, where the hyphen is the word's own
            words.update(w.lower() for w in re.findall(r"[A-Za-z]+-[A-Za-z]+(?=.)", ln.plain.rstrip()))
    return words


def level(b):
    return b.level if b.kind == "title" else int(b.kind[1])


def key(b):
    return b.text.upper().strip()


def move_floats(bs):
    """Move each table in FLOATS to the end of its entry, and each in
    FLOATS_BEFORE to just before the heading named."""
    missing = []
    for caption, target in list(FLOATS.items()) + list(FLOATS_BEFORE.items()):
        table = next((b for b in bs if b.kind == "table" and key(b) == caption), None)
        if table is None:
            missing.append(f"floating table not found: {caption}")
            continue
        bs.remove(table)
        at = next((i for i, b in enumerate(bs) if b.kind in HEADING_KINDS and key(b) == target), None)
        if at is None:
            missing.append(f"entry for floating table not found: {target}")
            continue
        if caption in FLOATS:
            here = level(bs[at])
            end = next((j for j in range(at + 1, len(bs))
                        if bs[j].kind in HEADING_KINDS and bs[j].kind != "h1" and level(bs[j]) <= here), len(bs))
            bs.insert(end, table)
        else:
            bs.insert(at, table)
    return missing


def move_sidebars(bs):
    """Move each sidebar in SIDEBARS, its heading and the paragraphs that go
    with it, to just before the heading named."""
    missing = []
    for caption, (target, paragraphs) in SIDEBARS.items():
        at = next((i for i, b in enumerate(bs) if b.kind in HEADING_KINDS and key(b) == caption), None)
        if at is None:
            missing.append(f"sidebar not found: {caption}")
            continue
        box = bs[at:at + 1 + paragraphs]
        del bs[at:at + 1 + paragraphs]
        to = next((i for i, b in enumerate(bs) if b.kind in HEADING_KINDS and key(b) == target), None)
        if to is None:
            missing.append(f"heading for sidebar not found: {target}")
            continue
        bs[to:to] = box
    return missing


def shift(bs, by):
    """Raise headings by `by` levels (an alphabetical page's entries become ###)."""
    for b in bs:
        if b.kind in ("h2", "h3", "h4", "h5", "h6"):
            b.kind = f"h{max(2, int(b.kind[1]) - by)}"
        elif b.kind in ("title", "section"):
            b.level = max(2, b.level - by)


def letter_pages(bs, kind, ranges):
    """Cut a flat alphabetical run into the letter ranges given."""
    def first(b):
        return re.sub(r"[^a-z]", "", b.text.lower())[:1]

    out = {r: [] for r in ranges}
    current = ranges[0]
    for b in bs:
        if b.kind == kind:
            current = next(r for r in ranges if r[0] <= first(b) <= r[-1])
        out[current].append(b)
    return out


def drop_repeated_names(bs):
    """A monster's heading is followed by its stat block's title, the same name
    twice: keep the title. A group heading ("Black Dragons") stays."""
    return [b for i, b in enumerate(bs)
            if not (b.kind == "h2" and i + 1 < len(bs) and bs[i + 1].kind == "title" and key(bs[i + 1]) == key(b))]


def split(bs):
    """[(folder, slug, title, blocks)] for every hub page."""
    found = []
    for (kind, text), folder, slug, title in PAGES:
        at = next((i for i, b in enumerate(bs) if b.kind == kind and key(b) == text), None)
        if at is None:
            raise SystemExit(f"page start not found: {kind} {text}")
        found.append(at)
    found.append(len(bs))
    pages = []
    for n, ((kind, text), folder, slug, title) in enumerate(PAGES):
        part = bs[found[n]:found[n + 1]]
        if slug is not None:
            pages.append((folder, slug, title, part))
            continue
        intro = [b for b in part[:1] if b.kind in ("h1", "h2", "h3")]
        body = part[len(intro):]
        entry_kind, prefix, ranges = ALPHABETICAL[title]
        by_letter = letter_pages(body, entry_kind, ranges)
        for r in ranges:
            label = r.upper().replace("-", "–")
            part_blocks = by_letter[r]
            if entry_kind == "h4":
                shift(part_blocks, 1)
            if title == "Monsters":
                part_blocks = drop_repeated_names(part_blocks)
            pages.append((folder, prefix + r, f"{title} {label}", part_blocks))
    return pages


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    source = Path(sys.argv[1])
    out_root = Path(sys.argv[2]) if len(sys.argv) == 3 else HUB / "content"
    expected = json.loads((Path(__file__).parent / "sources.json").read_text())["srd-5.2.1.pdf"]
    actual = hashlib.sha256(source.read_bytes()).hexdigest()
    if actual != expected:
        raise SystemExit(f"{source.name}: sha256 {actual} is not the recorded {expected}")
    with tempfile.TemporaryDirectory() as tmp:
        book = read_book(source, Path(tmp) / "srd")
    words = book_words(book)
    lines = [ln for page in sorted(book) if page >= FIRST_PAGE for ln in book[page]]
    bs = blocks(lines, words)
    failures = move_floats(bs) + move_sidebars(bs)
    pages = split(bs)
    rendered = {(folder, slug): render(part) for folder, slug, title, part in pages}
    for old, new in WORDING:
        hits = [k for k, text in rendered.items() if old in text]
        if len(hits) != 1 or rendered[hits[0]].count(old) != 1:
            failures.append(f"rewording matched {sum(t.count(old) for t in rendered.values())} times, not once: {old}")
            continue
        rendered[hits[0]] = rendered[hits[0]].replace(old, new)
    for folder, slug, title, part in pages:
        body = rendered[(folder, slug)]
        if not body.lstrip().startswith("## "):
            body = f"## {title}\n\n" + body
        front = f'---\ntitle: "{title}"\nslug: "{slug}"\nparent: srd-52\npublished: true\n---\n\n'
        out = out_root / folder / f"{slug}.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(front + body)
    if failures:
        raise SystemExit("\n".join(failures))
    if out_root != HUB / "content":
        print(f"wrote {len(pages)} pages to {out_root}")
        return
    from data import build
    counts = build(HUB)
    print(f"wrote {len(pages)} pages; data: " + ", ".join(f"{k} {v}" for k, v in counts.items()))


if __name__ == "__main__":
    main()
