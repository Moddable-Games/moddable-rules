#!/usr/bin/env python3
"""Transcribe the Black Flag Reference Document 1.2 into the bfrd hub.

Source: Kobold Press's PDF, Black-Flag-Roleplaying-v1-2.pdf, whose front page
states: "The BFRD 1.2 is licensed under the Creative Commons Attribution 4.0
International License". It has no Reserved Material or Product Identity
clause, so the whole text is transcribed. Its sha256 is recorded in
sources.json and checked before anything is written. Needs poppler's pdftohtml.

    python3 -I build/bfrd/transcribe.py <Black-Flag-Roleplaying-v1-2.pdf> [output dir]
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
from pages import PAGES, ALPHABETICAL, MONSTER_PAGES, FLOATS, FLOATS_BEFORE  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
HUB = ROOT / "games" / "bfrd"
HEADING_KINDS = ("h1", "h2", "h3", "h4", "h5", "h6", "title")


def book_words(book):
    words = set()
    for lines in book.values():
        for ln in lines:
            words.update(w.lower() for w in re.findall(r"[A-Za-z]+", ln.plain))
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


def named_pages(bs):
    """Cut the monsters at the entries named in MONSTER_PAGES."""
    out, current = {}, MONSTER_PAGES[0][0]
    starts = {name: slug for slug, _, name in MONSTER_PAGES}
    for b in bs:
        if b.kind in ("h3", "title") and key(b) in starts:
            current = starts[key(b)]
        out.setdefault(current, []).append(b)
    return out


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
        if title == "Monsters":
            by_name = named_pages(body)
            for mslug, mtitle, _ in MONSTER_PAGES:
                pages.append((folder, mslug, mtitle, by_name[mslug]))
            continue
        entry_kind, ranges = ALPHABETICAL[title]
        by_letter = letter_pages(body, entry_kind, ranges)
        prefix = "" if title in ("Spells", "Magic Items") else title.lower() + "-"
        for r in ranges:
            label = r.upper().replace("-", "–")
            part_blocks = by_letter[r]
            if entry_kind == "h4":
                shift(part_blocks, 1)
            pages.append((folder, prefix + r, f"{title} {label}", part_blocks))
    return pages


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    source = Path(sys.argv[1])
    out_root = Path(sys.argv[2]) if len(sys.argv) == 3 else HUB / "content"
    expected = json.loads((Path(__file__).parent / "sources.json").read_text())["bfrd-1.2.pdf"]
    actual = hashlib.sha256(source.read_bytes()).hexdigest()
    if actual != expected:
        raise SystemExit(f"{source.name}: sha256 {actual} is not the recorded {expected}")
    with tempfile.TemporaryDirectory() as tmp:
        book = read_book(source, Path(tmp) / "bfrd")
    words = book_words(book)
    lines = [ln for page in sorted(book) if page >= 3 for ln in book[page]]
    bs = blocks(lines, words)
    failures = move_floats(bs)
    pages = split(bs)
    for folder, slug, title, part in pages:
        body = render(part)
        if not body.lstrip().startswith("## "):
            body = f"## {title}\n\n" + body
        front = f'---\ntitle: "{title}"\nslug: "{slug}"\nparent: bfrd\npublished: true\n---\n\n'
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
