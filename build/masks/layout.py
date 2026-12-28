"""Read Masks' PDF through pdftohtml's XML output: every text fragment with its
position and font, gathered into lines in reading order.

pdftohtml -xml gives each run of text its own <text> element with top, left and
a font id; fontspec elements give each id a size, family and colour. The book is
laid out from a small set of fonts, so a line's font says what it is: a heading,
body text, an example, a playbook sheet. ROLES maps each font id to that role.
"""

import html
import re
import subprocess
from dataclasses import dataclass, field

# Font id -> role. Ids are those pdftohtml assigns to this PDF (sha256 in
# sources.json); transcribe.py refuses any other file.
ROLES = {
    "20": "h2",        # Interstate Black 23, white on a band: section heads
    "27": "h3",        # Interstate Black 18: sub-section heads
    "39": "h3",        # Trade Gothic 18, white on a band: move names
    "16": "h4",        # Interstate Black 17, blue: smaller heads
    "28": "h4",        # Cubano 18: sidebar titles
    "44": "h3",        # Cubano 23: playbook sheet section heads
    "17": "body", "37": "body", "54": "body", "45": "body", "29": "body",
    "13": "body", "14": "body", "47": "body", "41": "body", "21": "body",
    "33": "example", "53": "example", "40": "example", "34": "example", "57": "example",
    "38": "example",   # GFYFurio: handwritten sample answers on the Legacy sheet
    "12": "folio", "26": "folio", "19": "folio",
    "46": "box", "50": "box", "51": "box",
    "48": "track", "49": "track-start",
    "42": "body", "43": "body", "52": "body",
}

# Inline styling by font id (applied to fragments inside a line).
BOLD = {"35", "36", "30", "32", "42", "43", "52"}
ITALIC = {"25", "31", "15"}
TITLE = {"24", "22", "23", "34"}   # MASKS in small capitals: the book's title


@dataclass
class Frag:
    top: int
    left: int
    width: int
    font: str
    text: str


@dataclass
class Line:
    page: int          # printed page number (PDF page - 2)
    top: int
    left: int
    right: int
    frags: list = field(default_factory=list)

    @property
    def role(self):
        weights = {}
        for f in self.frags:
            if f.text.strip():
                r = ROLES.get(f.font, "inline")
                weights[r] = weights.get(r, 0) + len(f.text.strip())
        if not weights:
            return "empty"
        # inline fonts (bold move names, MASKS) sit inside body or example lines
        base = {r: w for r, w in weights.items() if r != "inline"}
        return max(base, key=base.get) if base else "body"

    @property
    def plain(self):
        return "".join(f.text for f in self.frags).strip()


TEXT_RE = re.compile(
    r'<text top="(\d+)" left="(\d+)" width="(\d+)" height="\d+" font="(\d+)">(.*?)</text>', re.S)
PAGE_RE = re.compile(r'<page number="(\d+)"[^>]*width="(\d+)"[^>]*>(.*?)</page>', re.S)


def read_xml(pdf_path, out_stem):
    subprocess.run(["pdftohtml", "-xml", "-i", "-q", "-nodrm", str(pdf_path), str(out_stem)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return open(f"{out_stem}.xml", encoding="utf-8").read()


def fragments(xml):
    """{printed page: (page width, [Frag])}"""
    out = {}
    for number, width, body in PAGE_RE.findall(xml):
        frags, seen = [], set()
        for top, left, w, font, raw in TEXT_RE.findall(body):
            text = html.unescape(re.sub(r"<[^>]+>", "", raw))
            key = (top, left, text)
            if key in seen:      # a few pages print the same text twice, one copy over the other
                continue
            seen.add(key)
            frags.append(Frag(int(top), int(left), int(w), font, text))
        out[int(number) - 2] = (int(width), frags)
    return out


def group_lines(page, frags, width=648):
    """Fragments within 3px of the same height form a row; a row splits wherever
    two fragments are more than 25px apart (two columns sharing a baseline)."""
    rows = []
    for f in sorted(frags, key=lambda f: f.top):
        if rows and f.top - rows[-1][0].top <= 3:
            rows[-1].append(f)
        else:
            rows.append([f])
    lines = []
    for row in rows:
        row.sort(key=lambda f: f.left)
        current = None
        for f in row:
            gap = f.left - current.right if current else None
            # a checkbox after a gap starts the next column; plain text may sit
            # across a tab stop
            straddles = current is not None and current.right < width / 2 < f.left
            if current and (gap <= 12 or (gap <= 40 and not straddles
                                          and not f.text.lstrip().startswith("❑"))):
                current.frags.append(f)
                current.right = max(current.right, f.left + f.width)
            else:
                current = Line(page, min(x.top for x in row), f.left, f.left + f.width, [f])
                lines.append(current)
    return lines


def reading_order(lines, width):
    """Lines crossing the centre of the page break the flow into bands; within
    a band, the left column is read before the right one."""
    centre = width / 2
    lines = sorted(lines, key=lambda l: (l.top, l.left))
    out, band = [], []

    def flush():
        left = sorted((l for l in band if l.left < centre - 10), key=lambda l: (l.top, l.left))
        right = sorted((l for l in band if l.left >= centre - 10), key=lambda l: (l.top, l.left))
        # a left-column heading below the end of the right column starts what
        # follows both columns
        bottom = max((l.top for l in right if l.role != "folio"), default=-1)
        cut = next((i for i, l in enumerate(left)
                    if l.role in ("h2", "h3", "h4") and l.top > bottom and right), len(left))
        out.extend(left[:cut])
        out.extend(right)
        out.extend(left[cut:])
        band.clear()

    def crosses(l):
        return l.left < centre - 10 and l.right > centre + 10

    for i, ln in enumerate(lines):
        nxt = next((l for l in lines[i + 1:] if l.top > ln.top + 3), None)
        if crosses(ln):
            flush()
            out.append(ln)
        elif ln.role in ("h2", "h3", "h4") and nxt is not None and crosses(nxt):
            # a heading over full-width text closes the columns above it
            flush()
            out.append(ln)
        else:
            band.append(ln)
    flush()
    return out


def read_book(pdf_path, out_stem):
    """{printed page: [Line in reading order]}"""
    pages = {}
    for page, (width, frags) in fragments(read_xml(pdf_path, out_stem)).items():
        pages[page] = reading_order(group_lines(page, frags, width), width)
    return pages
