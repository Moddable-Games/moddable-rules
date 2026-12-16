#!/usr/bin/env python3
"""Transcribe the Basic Fantasy Role-Playing Game (4th Edition) books into the basic-fantasy hub.

Sources: the official OpenDocument files from basicfantasy.org/downloads
(which refuses automated downloads, so they are supplied by hand). Each book
in BOOKS is found by file name in the folder given; build/bfrpg/sources.json
records every file's sha256.

    python3 build/bfrpg/transcribe.py <folder of the .odt files and the core rulebook .pdf>

The core rulebook's PDF (same release) only says which printed page each
heading is on, so that the book's "see page 43" can link to the right place.

Licence (each book's own legal page): all text, maps, diagrams, charts and
forms are CC BY-SA 4.0; most artwork is not licensed, so no image is used.

Pages: one per section, in book order. Layout changes only: tab stops become
spaces or bold labels, headings set in capitals read in title case.
"""

import hashlib
import html
import json
import re
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build" / "psrd"))
sys.path.insert(0, str(ROOT / "build" / "srd"))
sys.path.insert(0, str(ROOT / "build" / "bfrpg"))
from html_to_md import html_to_md  # noqa: E402
from markup import tidy_markdown, unbold_table_headers  # noqa: E402
from odt_to_html import odt_html  # noqa: E402
from data import write_data  # noqa: E402
from page_refs import link_page_refs  # noqa: E402
sys.path.insert(0, str(ROOT / "build" / "psrd"))
from ingest import heading_anchors  # noqa: E402

HUB = ROOT / "games" / "basic-fantasy"

SMALL_WORDS = {"a", "an", "and", "as", "at", "by", "for", "from", "in", "of", "on", "or", "the", "to", "with"}


def title_case(text):
    """'PART 1:  INTRODUCTION' -> 'Part 1: Introduction'; mixed-case text is left alone."""
    text = re.sub(r"\s+", " ", text).strip()
    if re.search(r"[a-z]", text):
        return text
    words = text.split(" ")
    out = []
    for i, word in enumerate(words):
        starts = i == 0 or words[i - 1].endswith(":")
        out.append(word.lower() if not starts and word.lower() in SMALL_WORDS else word[:1] + word[1:].lower())
    return " ".join(out)


def slugify(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower().replace("’", "").replace("'", "")).strip("-")


def tabs(fragment):
    """Tab stops: 'Label:<tab>value' becomes a bold label on its own line; any other tab is a space."""
    def paragraph(match):
        open_tag, inner, close_tag = match.groups()
        if "\t" not in inner:
            return match.group(0)
        parts = re.split(r"\t+(?=[A-Z][A-Za-z ]{1,24}:\t)", inner)
        lines = []
        for part in parts:
            labelled = re.match(r"^([A-Z][A-Za-z ]{1,24}):\t+(.*)$", part, re.S)
            if labelled:
                lines.append(f"<b>{labelled.group(1)}:</b> {labelled.group(2).replace(chr(9), ' ')}")
            else:
                lines.append(part.replace("\t", " "))
        return "".join(f"{open_tag}{line}{close_tag}" for line in lines)
    return re.sub(r"(<p>)(.*?)(</p>)", paragraph, fragment, flags=re.S)


def split_heading_tabs(fragment):
    """A heading with tab-stopped fields ('Animate Dead<tab>Range:<tab>30'') keeps its name; the fields follow as a paragraph."""
    def heading(match):
        level, inner = match.group(1), match.group(2)
        if "\t" not in inner:
            return match.group(0)
        name, rest = inner.split("\t", 1)
        return f"<h{level}>{name}</h{level}><p>{rest}</p>"
    return re.sub(r"<h([1-6])>(.*?)</h\1>", heading, fragment, flags=re.S)


def place_floating_tables(body):
    """Tables anchored to a page (stored before Part 1, printed later) move to after the first paragraph that names them.

    The Clerics vs. Undead table is one: it prints on the Encounter page about
    Turning the Undead, but the file keeps it at the very start.
    """
    start = body.index("<h1>PART 1")
    front, rest = body[:start], body[start:]
    for title, table in re.findall(r"<h3>([^<]*Table)</h3>(<table>.*?</table>)", front, flags=re.S):
        name = title[: -len(" Table")]
        mention = re.search(r"<p>[^<]*?" + re.escape(name) + r" table.*?</p>", rest, flags=re.S | re.I)
        if not mention:
            raise ValueError(f"nowhere to place the floating table {title!r}")
        rest = rest[: mention.end()] + f"<h4>{title}</h4>{table}" + rest[mention.end():]
        front = front.replace(f"<h3>{title}</h3>{table}", "", 1)
    return front + rest


def pages_of(body, book):
    """[(title, html)] split at the book's page heading levels; front matter before its start is left to the hub."""
    body = body[body.index(book["start"]):]
    levels = book["page_levels"]
    pattern = "|".join(str(level) for level in levels)
    pieces = re.split(rf"(<h(?:{pattern})>.*?</h(?:{pattern})>)", body, flags=re.S)
    pages, current = [], None
    for piece in pieces:
        match = re.fullmatch(r"<h(\d)>(.*?)</h\1>", piece, re.S)
        if match and int(match.group(1)) in levels:
            title = title_case(html.unescape(re.sub(r"<[^>]+>", "", match.group(2))))
            if not title:
                continue
            if title in book.get("skip", ()) or (book.get("parts") and match.group(1) == "1" and not title.startswith("Part")):
                current = None  # the table of contents, or an index of printed pages
                continue
            current = [title, ""]
            pages.append(current)
        elif current is not None:
            current[1] += piece
    return [(t, h) for t, h in pages if re.sub(r"<[^>]+>|\s", "", h)]  # a Part whose sections follow at once has no page


# Long alphabetical sections become pages of about this many words, split between letters.
SPLIT_WORDS = 4000


def split_alphabetically(prefix, fragment):
    """[(title, html)] for one long section: entries (h3) grouped by first letter, letters joined into pages."""
    pieces = re.split(r"(?=<h3>)", fragment)
    lead, entries = pieces[0], pieces[1:]
    by_letter = {}
    for entry in entries:
        name = html.unescape(re.sub(r"<[^>]+>", "", entry.split("</h3>", 1)[0])).strip()
        by_letter.setdefault(name[:1].upper(), []).append(entry)
    pages, letters, chunk = [], [], lead
    for letter in sorted(by_letter):
        letters.append(letter)
        chunk += "".join(by_letter[letter])
        if len(re.sub(r"<[^>]+>", " ", chunk).split()) >= SPLIT_WORDS:
            pages.append((letters, chunk))
            letters, chunk = [], ""
    if letters:
        pages.append((letters, chunk))
    return [(f"{prefix} {ls[0]}" if len(ls) == 1 else f"{prefix} {ls[0]}–{ls[-1]}", h) for ls, h in pages]


def to_markdown(fragment, deepest_page_level):
    fragment = tabs(split_heading_tabs(fragment))
    # Headings under the page title (##) start at ###
    def heading(match):
        level = min(int(match.group(1)) - deepest_page_level + 2, 6)
        return f"<p>{'#' * level} {title_case(html.unescape(re.sub('<[^>]+>', '', match.group(2))))}</p>"
    fragment = re.sub(r"<h([1-6])>(.*?)</h\1>", heading, fragment, flags=re.S)
    return unbold_table_headers(tidy_markdown(html_to_md(fragment)))


BOOKS = [
    {"file": "Basic-Fantasy-RPG-Rules-r142.odt", "pdf": "Basic-Fantasy-RPG-Rules-r142.pdf", "folder": "rules",
     "start": "<h1>PART 1", "page_levels": (1, 2), "parts": True, "floating_tables": True,
     "split": {"Monster Descriptions": "Monsters", "All Spells, in Alphabetical Order": "Spells"}},
    {"file": "Field-Guide-Omnibus-r4.odt", "folder": "field-guide",
     "start": "<h2>INTRODUCTION", "page_levels": (2,), "skip": ("Monster Index",),
     "split": {"Monsters": "Monsters"}},
    {"file": "EE1-Equipment-Emporium-r33.odt", "folder": "equipment-emporium",
     "start": "<h1>INTRODUCTION", "page_levels": (1,),
     # subheadings here are paragraphs in a heading style, not outline headings
     "paragraph_headings": {"SubHeading": 2, "SubHeading-NoToC": 2}},
]


def book_pages(book, folder):
    odt = folder / book["file"]
    with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(odt) as archive:
        archive.extract("content.xml", tmp)
        archive.extract("styles.xml", tmp)
        body = odt_html(Path(tmp) / "content.xml", Path(tmp) / "styles.xml", book.get("paragraph_headings"))
    if book.get("floating_tables"):
        body = place_floating_tables(body)
    sections = []
    for title, fragment in pages_of(body, book):
        split = book.get("split", {})
        sections.extend(split_alphabetically(split[title], fragment) if title in split else [(title, fragment)])
    pages, order = {}, []
    for title, fragment in sections:
        slug = slugify(title)
        if slug in pages:
            raise ValueError(f"{book['file']}: two pages would share the slug {slug}")
        md = to_markdown(fragment, max(book["page_levels"]))
        pages[slug] = f'---\ntitle: "{title}"\nslug: "{slug}"\nparent: basic-fantasy\npublished: true\n---\n\n## {title}\n\n{md.strip()}\n'
        order.append((slug, title))
    if book.get("pdf"):
        pages, linked, missed = link_page_refs(pages, order, folder / book["pdf"], heading_anchors)
        print(f"  page references linked: {linked}")
        if missed:
            raise ValueError("page references with no target: " + "; ".join(missed))
    return pages, order


# Pages of the hub that no book produces, kept when a book's folder is rewritten
HAND_WRITTEN = {"character-sheet.md"}


def main():
    folder = Path(sys.argv[1])
    sources, all_pages = {"files": {}, "books": {}}, {}
    for book in BOOKS:
        pages, order = book_pages(book, folder)
        out = HUB / "content" / book["folder"]
        if out.exists():
            for old in out.glob("*.md"):
                if old.name not in HAND_WRITTEN:
                    old.unlink()
        out.mkdir(parents=True, exist_ok=True)
        print(f"{book['file']} -> content/{book['folder']}/")
        for slug, doc in pages.items():
            (out / f"{slug}.md").write_text(doc, encoding="utf-8")
            print(f"  {slug:45} {len(doc.split()):6} words")
        for name in (book["file"], book.get("pdf")):
            if name:
                sources["files"][name] = hashlib.sha256((folder / name).read_bytes()).hexdigest()
        sources["books"][book["folder"]] = order
        all_pages[book["folder"]] = pages
    (ROOT / "build" / "bfrpg" / "sources.json").write_text(json.dumps(sources, indent=2) + "\n", encoding="utf-8")
    write_data(HUB, all_pages)


if __name__ == "__main__":
    main()
