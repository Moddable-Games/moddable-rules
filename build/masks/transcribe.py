#!/usr/bin/env python3
"""Transcribe Masks: A New Generation into the masks hub.

Source: the core book PDF (Playbook Edition), whose credits page states: "The
entire text of Masks is released under a Creative Commons Attribution 4.0
International license." The same page keeps "Halcyon City, the Exemplars, and
other setting or fictional elements unique to Masks" for Magpie Games. So:

- Chapter 1 (the city's history, generations, teams and villains) is left out.
- Example text, the blue type that follows named characters through play, is
  left out (markdown.py).
- Rules sentences that name the city are reworded in wording.py, and the run
  fails if a listed sentence no longer occurs or a reserved name survives.

The PDF's sha256 is recorded in sources.json and checked before anything is
written. Needs poppler's pdftohtml.

    python3 -I build/masks/transcribe.py <MASKS - Playbook Edition CoreBook.pdf>
"""

import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from layout import read_book  # noqa: E402
from markdown import blocks, render, title_case  # noqa: E402
from pages import PAGES, SHEET_PAGES, page_for  # noqa: E402
from wording import WORDING, DROP_SECTIONS, DROP_PARAGRAPHS, KEEP_EXAMPLES, RESERVED  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
HUB = ROOT / "games" / "masks"


def book_words(book):
    words = set()
    for lines in book.values():
        for ln in lines:
            words.update(w.lower() for w in re.findall(r"[A-Za-z]+", ln.plain))
    return words


def drop_sections(bs):
    """Leave out each section whose heading is in DROP_SECTIONS, up to the next
    heading at the same level or above."""
    out, skipping = [], None
    for b in bs:
        if b.kind in ("h2", "h3", "h4"):
            level = int(b.kind[1])
            if skipping is not None and level <= skipping:
                skipping = None
            if b.text.upper().strip() in DROP_SECTIONS:
                skipping = level
        if skipping is None:
            out.append(b)
    return out


def page_references(text, here):
    """"(page 191)" becomes a link to the hub page holding printed page 191, or
    disappears if that page is not transcribed."""
    folder_here = here.split("/")[0]

    def link(m):
        target = page_for(int(m.group(2)))
        if target is None:
            return ""
        folder, slug, title = target
        if f"{folder}/{slug}" == here:
            return ""
        href = f"../{slug}/" if folder == folder_here else f"../../{folder}/{slug}/"
        return f" (see [{title}]({href}))"

    text = re.sub(r" ?\((see )?pages? (\d+)(?:[-–]\d+)?\)", link, text)

    def named(m):
        # "THE GM page 161", "BEHIND THE MASKS on page 193": the chapter named in capitals
        target = page_for(int(m.group(2)))
        if target is None:
            return m.group(0)
        folder, slug, title = target
        href = f"../{slug}/" if folder == folder_here else f"../../{folder}/{slug}/"
        return f"[{title}]({href})"

    text = re.sub(r"\b([A-Z][A-Z’' ]{3,}[A-Z]) (?:on )?page (\d+)", named, text)
    return re.sub(r"\b(see) page (\d+)", lambda m: m.group(1) + " " + named(m), text)


def reword(text, used):
    for old, new in WORDING:
        if old in text:
            used.add(old)
            text = text.replace(old, new)
    # "the city" opening a sentence, a list item or a heading
    return re.sub(r"(^|[.!?…]\s+|\n- |\n#+ )the city", lambda m: m.group(1) + "The city", text)


def roster(source):
    """The Roster sets the ten playbooks in two columns whose rows line up, and
    pdftohtml runs each row across both. pdftotext -layout keeps the columns
    apart by character position, so the page is read from that instead."""
    text = subprocess.run(["pdftotext", "-layout", "-f", "91", "-l", "91", str(source), "-"],
                          check=True, capture_output=True, text=True).stdout
    lines = text.splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("THE BEACON"))
    split = lines[start].index("THE LEGACY")
    intro = " ".join(l.strip() for l in lines[2:start] if l.strip())
    columns = [[l[:split].strip() for l in lines[start:]], [l[split:].strip() for l in lines[start:]]]
    entries = []
    for col in columns:
        entry = None
        for l in col:
            if re.fullmatch(r"THE [A-ZÉ ]+", l):
                entry = {"name": title_case(l), "text": []}
                entries.append(entry)
            elif entry and l and not l.isdigit():
                entry["text"].append(l)
    md = ["## The Roster", intro.replace("THE HEROES", "[The Heroes](../../rules/the-heroes/)")]
    for e in entries:
        body = " ".join(e["text"])
        blurb, labels = re.match(r"(.*?)\s*(Important Labels?: .*)$", body).groups()
        key, value = labels.split(": ", 1)
        slug = "the-" + e["name"].split(" ", 1)[1].lower().replace("é", "e")
        md += [f"### {e['name']}", blurb, f"**{key}:** {value}. [The playbook]({'../' + slug + '/'})"]
    return "\n\n".join(md) + "\n"


def drop_paragraphs(bs, dropped):
    out = []
    for b in bs:
        hit = next((p for p in DROP_PARAGRAPHS if b.text.startswith(p)), None)
        if hit:
            dropped.add(hit)
            continue
        out.append(b)
    return out


def prune_empty_headings(bs):
    """A heading whose section held only example text has nothing left under it."""
    out = []
    for i, b in enumerate(bs):
        if b.kind in ("h2", "h3", "h4"):
            nxt = next((n for n in bs[i + 1:]), None)
            if nxt is None or (nxt.kind in ("h2", "h3", "h4") and int(nxt.kind[1]) <= int(b.kind[1])):
                continue
        out.append(b)
    return out


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    source = Path(sys.argv[1])
    out_root = Path(sys.argv[2]) if len(sys.argv) == 3 else HUB / "content"
    expected = json.loads((Path(__file__).parent / "sources.json").read_text())["masks-core.pdf"]
    actual = hashlib.sha256(source.read_bytes()).hexdigest()
    if actual != expected:
        raise SystemExit(f"{source.name}: sha256 {actual} is not the recorded {expected}")
    with tempfile.TemporaryDirectory() as tmp:
        book = read_book(source, Path(tmp) / "masks")
    words = book_words(book)
    used, failures, dropped = set(), [], set()
    for first, last, folder, slug, title in PAGES:
        printed = list(range(first, last + 1))
        if folder == "playbooks" and len(printed) > SHEET_PAGES:
            sheet, notes = printed[:SHEET_PAGES], printed[SHEET_PAGES:]
            notes_md = render(prune_empty_headings(drop_sections(blocks([l for p in notes for l in book.get(p, [])], words))))
            sheet_md = render(blocks([l for p in sheet for l in book.get(p, [])], words), level_shift=0)
            body = notes_md + "\n## The Playbook\n\n" + sheet_md
        elif slug == "the-roster":
            body = roster(source)
        else:
            lines = [l for p in printed for l in book.get(p, [])]
            body = render(prune_empty_headings(drop_paragraphs(drop_sections(
                blocks(lines, words, keep_examples=slug in KEEP_EXAMPLES)), dropped)))
        if not body.lstrip().startswith("## "):
            body = f"## {title}\n\n" + body
        body = page_references(reword(body, used), f"{folder}/{slug}")
        for term in RESERVED:
            for m in re.finditer(r"\b" + re.escape(term) + r"\b", body):
                failures.append(f"{folder}/{slug}: reserved term {term!r}: …{body[max(0, m.start() - 80):m.end() + 80]}…")
        front = f'---\ntitle: "{title}"\nslug: "{slug}"\nparent: masks\npublished: true\n---\n\n'
        out = out_root / folder / f"{slug}.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(front + body)
    failures += [f"paragraph to drop not found: {p!r}" for p in DROP_PARAGRAPHS if p not in dropped]
    failures += [f"wording no longer matches the source: {old!r}" for old, _ in WORDING if old not in used]
    if failures:
        raise SystemExit("\n".join(failures))
    if out_root != HUB / "content":
        print(f"wrote {len(PAGES)} pages to {out_root}")
        return
    from data import build
    counts = build(HUB)
    print(f"wrote {len(PAGES)} pages; data: " + ", ".join(f"{k} {v}" for k, v in counts.items()))


if __name__ == "__main__":
    main()
