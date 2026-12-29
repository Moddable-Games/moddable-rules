"""Read the System Reference Document 5.2.1's PDF through pdftohtml's XML output:
every text fragment with its position and font, gathered into lines in reading
order. (The same method as build/bfrd/layout.py, with this PDF's fonts.)

pdftohtml -xml gives each run of text its own <text> element with top, left and
a font id. The document is set in a small set of fonts, so a line's font says
what it is: a heading, body text, a table cell, a stat block. ROLES maps each
font id to that role.
"""

import html
import re

OFFSET = 0   # printed page = PDF page
import re
import subprocess
from dataclasses import dataclass, field

# The SRD marks bold and italic with <b>/<i> inside a run, not with a font of
# their own, so a fragment's key is a canonical font name below plus "b", "i"
# or "bi" for its style ("3b": bold body text). CANONICAL folds the PDF's font
# ids (SRD 5.2.1, sha256 in sources.json) into those names.
CANONICAL = {}
for ids, name in (
        # body text: Cambria and Optima at reading size, formula boxes, captions, footnotes
        ((3, 4, 5, 13, 19, 20, 21, 22, 23, 24, 25, 31, 41, 42, 43, 45, 46, 47, 48, 50, 52, 60, 61,
          62, 63, 64, 66, 69, 70, 71, 72, 78, 80), "3"),
        ((32, 33, 59, 68, 75, 81), "32"),                 # stat lines: AC, HP, Speed ... CR
        ((11, 16, 26, 27, 44, 49, 54, 55, 56), "11"),    # table cells
        ((34,), "ghead"),                                 # MOD SAVE over the ability grid
        ((35, 36), "glabel"),                             # S·tr, D·ex: ability names in small caps
        ((37, 38, 39, 57, 58, 67, 74, 79), "gval"),       # the grid's figures
        ((2,), "h1"), ((12,), "h2"), ((17,), "h3"), ((18, 51, 65), "h4"),
        ((9, 10, 28, 29), "sc"),                          # small-caps headings, set as two runs
        ((30,), "title"), ((40,), "section"),
        ((14,), "ttitle"), ((15, 53), "thead"),
        ((0, 1), "folio"), ((6, 7), "toc"), ((73,), "blank")):
    for i in ids:
        CANONICAL[str(i)] = name


def base(key):
    """A fragment key without its style suffix: "3bi" -> "3"."""
    if key in KNOWN:
        return key
    for suffix in ("bi", "b", "i"):
        if key.endswith(suffix) and key[:-len(suffix)] in KNOWN:
            return key[:-len(suffix)]
    return key


class _ByBase(dict):
    """A role table looked up by a key's base, ignoring its style."""
    def get(self, key, default=None):
        return super().get(key if dict.__contains__(self, key) else base(key), default)

    def __contains__(self, key):
        return dict.__contains__(self, key) or dict.__contains__(self, base(key))


ROLES = _ByBase({
    "h1": "h1", "h2": "h2", "h3": "h3", "h4": "h4", "sc": "h4",
    "title": "title", "section": "section", "ttitle": "ttitle", "thead": "thead",
    "folio": "folio", "toc": "toc", "blank": "folio",
    "ghead": "folio", "glabel": "folio", "gval": "folio",   # read whole by ability_grids
})
KNOWN = set(dict.keys(ROLES)) | {"3", "32", "11"}


class _Style(set):
    def __init__(self, suffix):
        super().__init__()
        self.suffix = suffix

    def __contains__(self, key):
        return re.search(r"(?<!b)i$" if self.suffix == "i" else self.suffix + "$", key) is not None


BOLD, ITALIC, BOLD_ITALIC = _Style("b"), _Style("i"), _Style("bi")
TITLE = set()


class _Cells(set):
    def __contains__(self, key):
        return base(key) == "11"


TABLE_CELL = _Cells()
CATEGORY = set()
CELL_INLINE = set()
STAT = "32"
NUMERIC = re.compile(r"^[\d,/–+−—.]+$")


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
    table: object = None   # a Table, for the one line standing in for a whole table
    end: int = None        # the top of a table's last row
    kind: str = None       # "entry": one spell in a spell list

    def __post_init__(self):
        if self.end is None:
            self.end = self.top

    @property
    def role(self):
        weights = {}
        for f in self.frags:
            if f.text.strip():
                r = ROLES.get(f.font, "inline")
                weights[r] = weights.get(r, 0) + len(f.text.strip())
        if self.table is not None:
            return "table"
        if self.kind:
            return self.kind
        if not weights:
            return "empty"
        fonts = {f.font for f in self.frags if f.text.strip()}
        if all(f in TABLE_CELL for f in fonts):
            return "cell"
        # inline fonts sit inside body lines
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


STYLE_RE = re.compile(r"(</?[bi]>)")


SMALL_CAPS_TAIL = {"10", "29", "36"}   # the lower-case part of a small-caps word, set 5px low
SMALL_CAPS_HEAD = {"9", "28"}          # its capital, which pdftohtml sometimes gives in lower case


def _styled_runs(raw, font):
    """Split one <text> element at its <b>/<i> tags: [(key, text)].
    A bold run of body text has the key "3b", an italic one "3i", both "3bi"."""
    runs, bold, italic = [], 0, 0
    name = CANONICAL.get(font, font)
    for part in STYLE_RE.split(raw):
        if part in ("<b>", "</b>", "<i>", "</i>"):
            step = -1 if part.startswith("</") else 1
            if part[-2] == "b":
                bold = max(0, bold + step)
            else:
                italic = max(0, italic + step)
            continue
        text = html.unescape(re.sub(r"<[^>]+>", "", part))
        if text:
            key = name + ("b" if bold else "") + ("i" if italic else "")
            if runs and runs[-1][0] == key:
                runs[-1] = (key, runs[-1][1] + text)
            else:
                runs.append((key, text))
    return runs


def fragments(xml):
    """{printed page: (page width, [Frag])}

    A <text> element mixing styles becomes one Frag per styled run. Their
    widths share out the element's width by character count and meet edge to
    edge, so nothing reads a gap between them."""
    out = {}
    for number, width, body in PAGE_RE.findall(xml):
        frags, seen = [], set()
        for top, left, w, font, raw in TEXT_RE.findall(body):
            key = (top, left, raw)
            if key in seen:      # a few pages print the same text twice, one copy over the other
                continue
            seen.add(key)
            runs = _styled_runs(raw, font)
            total = sum(len(t) for _, t in runs) or 1
            x, used = int(left), 0
            for i, (k, t) in enumerate(runs):
                used += len(t)
                end = int(left) + (int(w) if i == len(runs) - 1 else round(int(w) * used / total))
                y = int(top)
                if font in SMALL_CAPS_TAIL:
                    t, y = t.lower(), y - 5
                elif font in SMALL_CAPS_HEAD:
                    t = t.upper()
                frags.append(Frag(y, x, max(0, end - x), k, t))
                x = end
        out[int(number) - OFFSET] = (int(width), _labels(frags, int(width)))
    return out


SPELL_LABELS = {"Casting Time:", "Range:", "Components:", "Component:", "Duration:"}


def _labels(frags, width):
    """Text in the table-header face that is not a table header.

    "Casting Time:" with "Action" beside it is a spell's stat line: body text
    with a bold label. "Primary Ability" with "Strength" beside it labels a
    row of a table printed without a header: a bold cell."""
    heads = [f for f in frags if base(f.font) == "thead" and f.text.strip()]
    # bold words in the header face within a line of a cell ("on a **2,** an **Elephant**" in
    # the Wand of Wonder): header lines never hold lower-case text
    for f in heads:
        line = [g for g in frags if abs(g.top - f.top) <= 3 and (g.left >= width / 2) == (f.left >= width / 2)]
        if any(base(g.font) in ("11", "thead") and g.text.strip()[:1].islower() for g in line):
            f.font = "11" + f.font[len("thead"):]
    heads = [f for f in heads if base(f.font) == "thead"]
    for f in heads:
        if re.fullmatch(r"[\d–—,;\s]+", f.text):
            same_row = [g for g in heads if abs(g.top - f.top) <= 3 and (g.left >= width / 2) == (f.left >= width / 2)]
            if len(same_row) >= 3 and any(not re.fullmatch(r"[\d–—,;\s]+", g.text) for g in same_row):
                continue            # "Level 1 2 3 ...": a header row numbering its columns
            f.font = "11b"          # "on a 1, Arborea": a bold figure inside a cell
    for f in frags:
        if base(f.font) != "thead" or not f.text.strip():
            continue
        side = f.left >= width / 2
        row = [g for g in frags if g is not f and g.text.strip() and abs(g.top - f.top) <= 3]
        if not any(g.left < width / 2 < g.left + g.width for g in row + [f]):
            row = [g for g in row if (g.left >= width / 2) == side]     # one column's table
        heads = [g for g in row if base(g.font) == "thead"]
        if heads and not any(g.text.strip().endswith(":") for g in heads + [f]):
            # two or more header runs in a row: a header, some of it set in the cell face
            for g in row:
                if base(g.font) == "11":
                    g.font = "thead" + g.font[2:]
            continue
        beside = [g for g in row if base(g.font) == "11"]
        after = [g for g in row if g.left > f.left and g.left - (f.left + f.width) < 40 and base(g.font) in ("11", "3")]
        if f.text.strip().endswith(":") and after:
            # "Casting Time: Action", "Weight: 8 lb.": a label in a line of body text
            f.font = "3b"
            for g in after:
                if base(g.font) == "11":
                    g.font = "3" + g.font[2:]
        elif beside:
            f.font = "11b"
    # a spell's header lines set in the cell face (Instant Summons): body text all the same
    for f in frags:
        if f.font == "11b" and f.text.strip() in SPELL_LABELS:
            f.font = "3b"
            for g in frags:
                if base(g.font) == "11" and abs(g.top - f.top) <= 3 and 0 <= g.left - (f.left + f.width) < 12:
                    g.font = "3" + g.font[2:]
    # a label's second line ("Saving Throw" / "Proficiencies") has nothing beside it
    for f in sorted(frags, key=lambda f: f.top):
        if base(f.font) == "thead" and any(g.font == "11b" and abs(g.left - f.left) <= 3 and 0 < f.top - g.top <= 22
                                           for g in frags):
            f.font = "11b"
    return frags


def group_lines(page, frags, width=648):
    """Fragments within 3px of the same height form a row; a row splits wherever
    two fragments are far apart (two columns sharing a baseline).

    Each column side is gathered on its own, since the two columns' baselines
    drift apart by a pixel or two; a fragment in the right half joins a row
    from the left only when that row already runs across the centre."""
    rows = []
    for f in sorted(frags, key=lambda f: (f.top, f.left)):
        right_side = f.left >= width / 2
        home = None
        for row in reversed(rows[-6:]):
            if f.top - row[0].top > 3:
                continue
            row_right = max(g.left + g.width for g in row)
            same_side = all((g.left >= width / 2) == right_side for g in row)
            if same_side or (right_side and row_right > width / 2 and f.left - row_right <= 40):
                home = row
                break
        if home is None:
            rows.append([f])
        else:
            home.append(f)
    lines = []
    for row in rows:
        row.sort(key=lambda f: f.left)
        current = None
        for f in row:
            gap = f.left - current.right if current else None
            # a checkbox after a gap starts the next column; plain text may sit
            # across a tab stop
            table = ROLES.get(f.font) == "thead" or f.font in TABLE_CELL
            # runs of one line meet within a few pixels; 15px or more apart they
            # are the columns of a list ("Attack  Dodge  Influence  Search")
            if current and gap <= (4 if table else 12):
                current.frags.append(f)
                current.right = max(current.right, f.left + f.width)
            else:
                # the document indents a paragraph's first line with spaces in the text
                indent = 6 * (len(f.text) - len(f.text.lstrip(" ")))
                current = Line(page, min(x.top for x in row), f.left + indent, f.left + f.width, [f])
                lines.append(current)
    return lines


def word_grids(page, lines, width):
    """Short lines standing side by side over several rows (the glossary's list
    of actions, its abbreviations): one Line of kind "grid" whose items read
    down each column in turn. A line in lower case continues the item above it
    ("Material" / "component")."""
    def short(l):
        return l.role in ("body", "inline") and len(l.plain) <= 32 and l.right - l.left < 190

    out, taken = [], set()
    for side in (False, True):
        mine = sorted((l for l in lines if (l.left >= width / 2) == side and l.table is None), key=lambda l: l.top)
        rows = [[l for l in mine if tops[0] <= l.top <= tops[-1]] for tops in _clusters({l.top for l in mine}, 5)]
        i = 0
        while i < len(rows):
            run, j, last = [], i, None
            while j < len(rows):
                row = rows[j]
                full = len(row) >= 2 and all(short(l) for l in row)
                known = [l.left for r in run if len(r) >= 2 for l in r]
                # once begun, a row may hold one item, set in one of the grid's columns
                more = run and all(short(l) and (l.plain[:1].islower() or any(abs(l.left - x) <= 8 for x in known))
                                   for l in row)
                if not (full or more) or (last is not None and row[0].top - last > 26):
                    break
                run.append(row)
                last = row[0].top
                j += 1
            if sum(1 for r in run if len(r) >= 2) < 2:
                i += 1
                continue
            lefts = [c[0] for c in _clusters([l.left for r in run if len(r) >= 2 for l in r], 8)]
            column = lambda l: max([k for k, c in enumerate(lefts) if c <= l.left + 8] or [0])
            items = {k: [] for k in range(len(lefts))}
            for r in run:
                for l in sorted(r, key=lambda l: l.left):
                    taken.add(id(l))
                    if l.plain[:1].islower():
                        # carries on the nearest item in the row above, at or left of it
                        above = [it for col in items.values() for it in col
                                 if 0 < l.top - it.top <= 26 and it.left <= l.left + 8]
                        if above:
                            max(above, key=lambda it: (it.left, it.top)).frags.extend(l.frags)
                            continue
                    items[column(l)].append(Line(page, l.top, l.left, l.right, list(l.frags)))
            # a column of bold labels ("AC", "CG") pairs, row by row, with the column after it
            bold = lambda it: all(f.font in BOLD for f in it.frags if f.text.strip())
            for k in range(len(lefts) - 1):
                if items[k] and sum(bold(it) for it in items[k]) * 2 >= len(items[k]):
                    for label in [it for it in items[k] if bold(it)]:
                        term = next((t for t in items[k + 1] if abs(t.top - label.top) <= 5), None)
                        if term is not None:
                            label.frags.extend(term.frags)
                            label.right = term.right
                            items[k + 1].remove(term)
                    # a term with no label beside it is the second line of the one above ("Point(s)")
                    for term in list(items[k + 1]):
                        above = [it for it in items[k] if 0 < term.top - it.top <= 26]
                        if above:
                            max(above, key=lambda it: it.top).frags.extend(term.frags)
                            items[k + 1].remove(term)
            grid = Line(page, run[0][0].top, min(lefts), max(l.right for r in run for l in r),
                        [f for r in run for l in r for f in l.frags], kind="grid")
            grid.items = [it for k in range(len(lefts)) for it in items[k]]
            grid.end = run[-1][0].top
            out.append(grid)
            i = j
    return [l for l in lines if id(l) not in taken] + out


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
        bottom = max((l.end for l in right if l.role != "folio"), default=-1)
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


@dataclass
class Table:
    header: list   # column headings
    rows: list     # each a list of cell texts, one per column


def _clusters(values, tolerance):
    out = []
    for v in sorted(values):
        if out and v - out[-1][-1] <= tolerance:
            out[-1].append(v)
        else:
            out.append([v])
    return out


def _rows_aligned(cells, top, width):
    """Do the cell rows in the 120px below `top` share baselines across the page centre?"""
    near = [f for f in cells if top < f.top < top + 120]
    left = {f.top for f in near if f.left < width / 2}
    right = {f.top for f in near if f.left >= width / 2}
    if not left or not right:
        return True
    return sum(any(abs(r - l) <= 3 for l in left) for r in right) * 2 >= len(right)


def _header_groups(heads, width, titles, cells=()):
    """Header cells, grouped into one list per table: by row, then split where
    two tables stand side by side (a wide gap across the page centre, and a
    table title over the right-hand one)."""
    groups = []
    for tops in _clusters({f.top for f in heads}, 22):
        row = sorted((f for f in heads if tops[0] - 1 <= f.top <= tops[-1] + 1), key=lambda f: f.left)
        current = [row[0]]
        for f in row[1:]:
            right = max(g.left + g.width for g in current)
            titled = any(abs(t.left - f.left) < 15 and 0 < f.top - t.top < 40 for t in titles)
            # (or headers on different baselines over rows that are too: a table carried on from
            # the page before beside a new one, where one wide table's rows share a baseline)
            offset = abs(f.top - current[-1].top) > 6 and not _rows_aligned(cells, f.top, width)
            # (or the same header printed over each half: a table set two-up)
            offset = offset or (len(current) == 1 and f.text.strip() == current[0].text.strip())
            if f.left - right > 40 and right < width / 2 < f.left and (titled or offset):
                groups.append(current)
                current = []
            current.append(f)
        groups.append(current)
    return groups


def extract_tables(page, frags, width):
    """Each run of header cells (white on a dark band) and the rows of cell text
    below it becomes one Table. Returns (tables as stand-in Lines, frags left over).

    Columns start at the header cells' left edges, and where most rows have a
    cell starting further along (a header such as "LEVEL XP" set as one run over
    two columns). A row starts at each cell in the first column; any other cell
    belongs to the last row starting no more than 10px below it, so a label set
    beside the middle of a two-line cell lands on the right row."""
    used, out = set(), []
    heads = [f for f in frags if ROLES.get(f.font) == "thead" and f.text.strip()]
    titles = [f for f in frags if ROLES.get(f.font) == "ttitle"]
    groups = _header_groups(heads, width, titles, [f for f in frags if f.font in TABLE_CELL and f.text.strip()])
    for hfr in groups:
        # "1d100 Outer Plane" set as one run over two columns: part it at the die
        die_split = any(DIE_HEAD.match(f.text.strip()) for f in hfr)
        hfr = [g for f in hfr for g in (_part(f, DIE_HEAD) if DIE_HEAD.match(f.text.strip()) else [f])]
        x0 = min(f.left for f in hfr)
        x1 = max(f.left + f.width for f in hfr)
        bottom = max(f.top for f in hfr)
        limit = width / 2 if x1 < width / 2 else width
        if any(f.font in TABLE_CELL and x0 - 12 <= f.left < width / 2 and f.left + f.width > width / 2 + 10
               and 0 < f.top - bottom < 400 for f in frags):
            limit = width          # the cells run on across the centre of the page
        below = [min(f.top for f in g) for g in groups
                 if min(f.top for f in g) > bottom
                 and min(f.left for f in g) < limit and max(f.left + f.width for f in g) > x0]
        next_head = min(below, default=10 ** 6)
        def gather(fonts):
            found = sorted((f for f in frags if (f.font in fonts or f.font in CATEGORY)
                            and f.text.strip() and id(f) not in used
                            and bottom < f.top < next_head and x0 - 12 <= f.left < limit),
                           key=lambda f: (f.top, f.left))
            # the table ends at the first gap of more than 30px
            kept, last = [], bottom
            for f in found:
                if f.top - last > 30:
                    break
                kept.append(f)
                last = max(last, f.top)
            return kept, last

        cells, last = gather(TABLE_CELL)
        originals = cells
        if die_split:
            # and each row's roll from its text ("01–05 Abyss")
            cells = [g for f in cells for g in (_part(f, ROLL_CELL) if ROLL_CELL.match(f.text.strip()) else [f])]
        # "Weight Cost" over cells such as "1 lb. 1 GP": two columns set as one run each
        for h in [h for h in hfr if h.text.split() == ["Weight", "Cost"]]:
            under = [f for f in cells if h.left - 30 <= f.left <= h.left + h.width]
            if under and sum(bool(WEIGHT_COST.match(f.text.strip())) for f in under) * 2 >= len(under):
                hfr = [g for f in hfr for g in (_part(f, TWO_WORDS) if f is h else [f])]
                cells = [g for f in cells for g in (_part(f, WEIGHT_COST) if f in under and WEIGHT_COST.match(f.text.strip())
                                                    else [f])]
        # figures from several columns set in one run ("— —") part by position
        split = []
        for f in cells:
            words = f.text.split()
            if len(words) > 1 and all(NUMERIC.match(w) for w in words):
                for x, w in zip(_word_starts(f), words):
                    split.append(Frag(f.top, int(x), max(1, int(f.width / len(words))), f.font, w))
            else:
                split.append(f)
        cells = split
        if not cells:
            continue
        # columns start at the header line with the most cells; words stacked
        # above or below it ("CANTRIPS" over "KNOWN", "CR" under "ENCOUNTER")
        # belong to the column they sit over or under
        header_lines = _clusters({f.top for f in hfr}, 3)
        base_line = max(header_lines, key=lambda tops: sum(1 for f in hfr if tops[0] - 1 <= f.top <= tops[-1] + 1))
        first_top = base_line[0]
        first_line = [f for f in hfr if base_line[0] - 1 <= f.top <= base_line[-1] + 1]
        col_lefts = [c[0] for c in _clusters({f.left for f in first_line}, 8)]
        n_rows = len(_clusters({f.top for f in cells}, 3))
        clusters = [c for c in _clusters([f.left for f in cells], 6) if len(c) >= max(2, n_rows / 2)]

        def first_word_filled(cluster, h):
            # rows with a cell under the run's first word too
            # (two rows at least; wrapped lines start in the column without one)
            tops = {f.top for f in cells if cluster[0] <= f.left <= cluster[-1]}
            filled = {t for t in tops if any(abs(f.top - t) <= 3 and h.left - 12 <= f.left < cluster[0] - 4 for f in cells)}
            return len(filled) >= 2

        for cluster in clusters:
            # a header run over two columns ("LEVEL XP", "Amount Storage"): a column of
            # cells starts under its second word
            inside = any(abs(cluster[0] - x) <= 10 and first_word_filled(cluster, f)
                         for f in first_line for x in _word_starts(f)[1:])
            if inside and all(abs(cluster[0] - c) > 12 for c in col_lefts):
                col_lefts.append(cluster[0])
        for h in first_line:
            # as many columns of cells under a header run as it has words ("Dex. Con. Int."): one each
            words = h.text.split()
            under = [c[0] for c in clusters if h.left - 12 <= c[0] <= h.left + h.width]
            if len(words) >= 2 and len(under) == len(words):
                for x in under[1:]:
                    if all(abs(x - c) > 12 for c in col_lefts):
                        col_lefts.append(x)
        col_lefts.sort()

        def column(left):
            return max([k for k, c in enumerate(col_lefts) if c <= left + 8] or [0])

        col_rights = {}
        for f in first_line:
            if len(f.text.split()) == 1 or all(abs(c - f.left) > 12 for c in col_lefts if c > f.left):
                k = column(f.left)
                col_rights[k] = max(col_rights.get(k, 0), f.left + f.width)

        def cell_column(f):
            # a figure set right or centred under its header ("10,000 gp" under
            # COST) can start left of it: its centre decides
            k = column(f.left)
            if k + 1 < len(col_lefts) and col_lefts[k + 1] - 15 <= f.left and f.left + f.width / 2 >= col_lefts[k + 1]:
                return k + 1
            # set right, under the next header ("40,000 GP" under Cost): past its own header's end
            if k + 1 < len(col_lefts) and f.left > col_rights.get(k, 10 ** 6) + 4 and f.left + f.width > col_lefts[k + 1]:
                return k + 1
            return k

        header = [""] * len(col_lefts)
        for f in sorted(hfr, key=lambda f: (f.top, f.left)):
            spanned = [k for k, c in enumerate(col_lefts) if f.left - 8 <= c < f.left + f.width]
            words = f.text.split()
            if not (base_line[0] - 1 <= f.top <= base_line[-1] + 1):
                # stacked over the base line: the column under it, or the first of several
                covered = [k for k, c in enumerate(col_lefts) if f.left - 8 <= c < f.left + f.width]
                k = covered[0] if len(covered) > 1 else column(f.left + f.width / 2 - 8)
                header[k] = (header[k] + " " + f.text.strip()).strip()
            elif len(spanned) > 1 and len(words) == len(spanned):
                for k, word in zip(spanned, words):
                    header[k] = (header[k] + " " + word).strip()
            elif len(spanned) > 1:
                # more words than columns ("Paladin Level" | "Spells"): each word by where it starts
                for x, word in zip(_word_starts(f), words):
                    k = column(x)
                    header[k] = (header[k] + " " + word).strip()
            else:
                k = column(f.left)
                header[k] = (header[k] + " " + f.text.strip()).strip()

        # a title spanning some columns ("ARCANE SPELL SLOT" over 1st to 9th) goes
        # in front of the first column it spans; it may share a run with the
        # table's own title, set far to its right
        for t in titles:
            parts = re.split(r" {6,}", t.text.strip())
            if len(parts) == 2 and 0 < min(f.top for f in hfr) - t.top < 30 and abs(t.left - x0) < 20:
                k = next((k for k, h in enumerate(header) if h == "1ST"), None)
                if k is not None:
                    header[k] = (parts[1].strip() + " " + header[k]).strip()
                    t.text = parts[0]
                continue
            if 0 < min(f.top for f in hfr) - t.top < 30 and t.left > x0 + 50 and t.left < x1:
                spanned = [k for k, h in enumerate(header) if h == "1ST" and col_lefts[k] >= t.left - 150] \
                    or [k for k, c in enumerate(col_lefts) if t.left - 70 <= c <= t.left + t.width]
                if spanned:
                    header[spanned[0]] = (t.text.strip() + " " + header[spanned[0]]).strip()
                    used.add(id(t))

        # without the rules drawn either side of a spanning title ("——Spell Slots per Spell Level——")
        header = [re.sub(r"(?:^|(?<= ))—+(?=\w)|(?<=\w)—+(?= |$)", "", h) for h in header]

        anchors, categories = [], set()
        for f in cells:
            if column(f.left) == 0 and not (anchors and abs(f.top - anchors[-1]) <= 3):
                anchors.append(f.top)
            if f.font in CATEGORY:
                categories.add(anchors[-1] if anchors else f.top)
        if not anchors:
            anchors = [c[0] for c in _clusters({f.top for f in cells}, 3)]
        # a run that reaches into the next column ("Bardic Inspiration (d12) 5")
        # carries that column's figure: part it at the column edge. The edge is
        # estimated from the run's text, a capital-heavy start ("Warlock Occult
        # lore") puts it up to 12px short. An italic run alone on its line is
        # a caption across the table ("Shield (Utilize Action to Don or Doff)")
        parted = []
        for f in cells:
            k = cell_column(f)
            words = f.text.split()
            caption = f.font in ITALIC and not any(g is not f and abs(g.top - f.top) <= 3 for g in cells)
            if k + 1 < len(col_lefts) and f.left + f.width > col_lefts[k + 1] + 2 and len(words) > 1 and not caption \
                    and f.font not in CATEGORY and not all(NUMERIC.match(w) or w in ("gp", "sp", "cp", "lb.") for w in words):
                starts = _word_starts(f)
                cut = next((i for i, x in enumerate(starts) if x >= col_lefts[k + 1] - 12), None)
                if cut:
                    parted.append(Frag(f.top, f.left, int(starts[cut] - f.left), f.font, " ".join(words[:cut])))
                    parted.append(Frag(f.top, int(starts[cut]), int(f.left + f.width - starts[cut]), f.font, " ".join(words[cut:])))
                    continue
            parted.append(f)
        cells = parted
        rows = {a: [[] for _ in col_lefts] for a in anchors}
        # read each cell's runs line by line: a bold run sits a pixel or two higher than its line
        line_of = {}
        for tops in _clusters({f.top for f in cells}, 3):
            for t in tops:
                line_of[t] = tops[0]
        cells = sorted(cells, key=lambda f: (line_of[f.top], f.left))
        for f in cells:
            anchor = max([a for a in anchors if a <= f.top + 10] or [anchors[0]])
            rows[anchor][cell_column(f)].append(_cell_text(f))
        used.update(id(f) for f in originals)
        table_rows = []
        for a in anchors:
            row = [_join_cell(parts) for parts in rows[a]]
            if a in categories:
                table_rows.append(["**" + row[0] + "**"] + [""] * (len(row) - 1))
            elif table_rows and all(not c for c in row[1:]) and a - prev < 20:
                # the second line of a label that wrapped
                table_rows[-1][0] = (table_rows[-1][0] + " " + row[0]).strip()
            else:
                table_rows.append(row)
            prev = a
        for f in hfr:
            used.add(id(f))
        stand_in = Line(page, min(f.top for f in hfr), x0, max(x1, max(f.left + f.width for f in cells)),
                        [Frag(bottom, x0, x1 - x0, "__table__", "")])
        stand_in.table = Table(header, split_first_column(table_rows))
        stand_in.end = last
        out.append(stand_in)
    rest = [f for f in frags if id(f) not in used]
    more, rest = headerless_tables(page, rest, width)
    return out + more, rest


def split_first_column(rows):
    """Where the first column holds die rolls and pdftohtml set one roll in a run
    with the text beside it ("91–99 A pyramid ..."), part them again."""
    firsts = [r[0] for r in rows if r and r[0]]
    numeric = [c for c in firsts if NUMERIC.match(c.split()[0])]
    if len(rows[0]) < 2 or len(numeric) < max(2, len(firsts) * 0.6):
        return rows
    for r in rows:
        m = re.match(r"^([\d–+−-]+)\s+(\S.*)$", r[0])
        if m and NUMERIC.match(m.group(1)):
            r[0], r[1] = m.group(1), (m.group(2) + " " + r[1]).strip()
    return rows


DIE_HEAD = re.compile(r"^(\d*d\d+)\s+(\S.*)$")
ROLL_CELL = re.compile(r"^([\d–]+)\s+([A-Z“].*)$")
WEIGHT_COST = re.compile(r"^(\S+ (?:lb|oz)\.)\s+(\S+ [CSEGP]P)$")
TWO_WORDS = re.compile(r"^(\S+)\s+(\S+)$")


def _part(f, pattern):
    """Split a run in two where `pattern`'s two groups meet, estimating the
    second part's left edge from its place in the text."""
    m = pattern.match(f.text.strip())
    lead = len(f.text) - len(f.text.lstrip())
    n = max(len(f.text.rstrip()), 1)
    x = int(f.left + f.width * (lead + m.start(2)) / n)
    return [Frag(f.top, f.left, x - f.left - 2, f.font, m.group(1)), Frag(f.top, x, f.left + f.width - x, f.font, m.group(2))]


def _word_starts(f):
    """Estimated left edge of each word in a run, by its place in the text."""
    text, n, out = f.text.rstrip(), max(len(f.text.rstrip()), 1), []
    for m in re.finditer(r"\S+", text):
        out.append(f.left + f.width * m.start() / n)
    return out


def _join_cell(parts):
    """Cell text from its runs: a space between runs, none before punctuation."""
    out = ""
    for p in parts:
        if not p:
            continue
        out = out + p if not out or re.match(r"^[.,;:)]", p) else out + " " + p
    return out


def _cell_text(f):
    text = f.text.strip()
    if f.font in ITALIC and text:
        return f"*{text}*"
    return text


def _tokens(f):
    """A cell fragment, or the numbers in it each with an estimated left edge:
    pdftohtml sometimes sets a row of figures from several columns as one run."""
    words = f.text.split()
    if len(words) > 1 and all(NUMERIC.match(w) for w in words):
        out, pos, n = [], 0, max(len(f.text), 1)
        for w in words:
            i = f.text.index(w, pos)
            out.append((f.left + f.width * i / n, f.top, w))
            pos = i + len(w)
        return out
    return [(f.left, f.top, _cell_text(f))]


def headerless_tables(page, frags, width):
    """Cell text with no header above it on this page: the rest of a table
    begun in the previous column or page, or a table printed without a header
    row. Two or more columns in most rows make it a table (header None);
    a single column is left as text (a sidebar set in the table font)."""
    out, used = [], set()
    cells = [f for f in frags if (f.font in TABLE_CELL or f.font in CATEGORY or f.font in CELL_INLINE)
             and f.text.strip()]
    sides = (lambda f: f.left < width / 2, lambda f: f.left >= width / 2)
    if any(f.left < width / 2 - 10 and f.left + f.width > width / 2 + 10 for f in cells):
        sides = (lambda f: True,)      # a table across both columns
    for side in sides:
        run, last = [], None
        for f in sorted((f for f in cells if side(f)), key=lambda f: (f.top, f.left)) + [None]:
            if f is not None and (last is None or f.top - last <= 30):
                run.append(f)
                last = f.top
                continue
            if run:
                table = _as_table(page, run)
                if table is not None:
                    out.append(table)
                    used.update(id(g) for g in run)
            run, last = ([f], f.top) if f is not None else ([], None)
    return out, [f for f in frags if id(f) not in used]


def _as_table(page, run):
    tokens = [t for f in run for t in _tokens(f)]
    rows_tops = [c[0] for c in _clusters({t[1] for t in tokens}, 3)]
    if len(rows_tops) < 2:
        return None
    by_row = [sorted((t for t in tokens if abs(t[1] - top) <= 3), key=lambda t: t[0]) for top in rows_tops]
    if all(NUMERIC.match(t[2]) for t in tokens):
        # figures only: the commonest count of figures in a row is the column count
        counts = [len(r) for r in by_row]
        n = max(set(counts), key=counts.count)
        full = [r for r in by_row if len(r) == n]
        if n >= 2 and len(full) >= 2:
            centres = [sum(r[k][0] for r in full) / len(full) for k in range(n)]
            rows = []
            for r in by_row:
                row = [""] * n
                for left, _, text in r:
                    k = min(range(n), key=lambda k: abs(centres[k] - left)) if len(r) != n else r.index((left, _, text))
                    row[k] = (row[k] + " " + text).strip()
                rows.append(row)
            return _stand_in(page, run, rows)
    col_lefts = [c[0] for c in _clusters([t[0] for t in tokens], 10)
                 if len(c) >= max(2, len(rows_tops) / 3)]
    if len(col_lefts) < 2:
        return None

    def column(left):
        return max([k for k, c in enumerate(col_lefts) if c <= left + 8] or [0])

    rows = []
    for top in rows_tops:
        row = [""] * len(col_lefts)
        for left, t_top, text in sorted((t for t in tokens if abs(t[1] - top) <= 3), key=lambda t: t[0]):
            k = column(left)
            row[k] = _join_cell([row[k], text])
        if rows and not row[0] and top - prev_top < 20:
            rows[-1] = [(a + " " + b).strip() for a, b in zip(rows[-1], row)]
        elif rows and row[0] and not any(row[1:]) and rows[-1][0] and any(rows[-1][1:]) and top - prev_top < 20:
            # the second line of a label that wrapped ("Saving Throw" / "Proficiencies")
            rows[-1][0] = rows[-1][0] + " " + row[0]
        else:
            rows.append(row)
        prev_top = top
    return _stand_in(page, run, rows)


def _stand_in(page, run, rows):
    x0 = min(f.left for f in run)
    x1 = max(f.left + f.width for f in run)
    stand_in = Line(page, run[0].top, x0, x1, [Frag(run[0].top, x0, x1 - x0, "__table__", "")])
    stand_in.table = Table(None, split_first_column(rows))
    stand_in.end = max(f.top for f in run)
    return stand_in


def ability_grids(page, frags, width):
    """A stat block's six abilities, set as two rows of three in small caps
    ("S" + "tr") with score, modifier and save beside each: one Table each,
    returned as stand-in Lines, with the fragments left over."""
    names = {"Str", "Dex", "Con", "Int", "Wis", "Cha"}
    bigs = [f for f in frags if base(f.font) == "glabel" and len(f.text.strip()) == 1 and f.text.strip().isalpha()]
    # (one name is set whole in the figures' face: the Adult White Dragon's "Con")
    bigs += [f for f in frags if base(f.font) == "gval" and f.text.strip() in names]
    tails = [f for f in frags if base(f.font) == "glabel" and len(f.text.strip()) > 1]
    values = [f for f in frags if base(f.font) == "gval" and f.text.strip() and f.text.strip() not in names]
    rows = []
    for side in (False, True):
        mine = [b for b in bigs if (b.left >= width / 2) == side]
        for tops in _clusters({b.top for b in mine}, 3):
            row = sorted((b for b in mine if tops[0] <= b.top <= tops[-1]), key=lambda b: b.left)
            entries = []
            for i, b in enumerate(row):
                edge = row[i + 1].left if i + 1 < len(row) else b.left + 125
                tail = next((t for t in tails if abs(t.top - b.top) <= 3 and b.left < t.left <= b.left + b.width + 6), None)
                name = b.text.strip() if b.text.strip() in names else b.text.strip().upper() + (tail.text.strip() if tail else "")
                figures = sorted((x, w) for v in values if abs(v.top - b.top) <= 3 and b.left < v.left < edge
                                 for x, w in zip(_word_starts(v), v.text.split()))
                entries.append([name] + [w for _, w in figures])
            rows.append((side, row[0].top, row[0].left, entries))
    out = []
    for side, top, left, entries in rows:
        if not entries or entries[0][0] != "Str":
            continue
        second = next((r for r in rows if r[0] == side and 0 < r[1] - top <= 40 and r[3] and r[3][0][0] == "Int"), None)
        if second is None:
            continue
        table_rows = entries + second[3]
        stand_in = Line(page, top, left, left + 340, [Frag(top, left, 340, "__table__", "")])
        stand_in.table = Table(["", "Score", "Mod", "Save"], [(r + ["", "", ""])[:4] for r in table_rows])
        stand_in.end = second[1]
        out.append(stand_in)
    grid = {"glabel", "gval", "ghead"}
    return out, [f for f in frags if base(f.font) not in grid]


def page_lines(page, width, frags):
    """One page's lines in reading order."""
    grids, frags = ability_grids(page, frags, width)
    tables, rest = extract_tables(page, frags, width)
    return reading_order(word_grids(page, group_lines(page, rest, width), width) + tables + grids, width)


def read_book(pdf_path, out_stem):
    """{printed page: [Line in reading order]}"""
    all_frags = fragments(read_xml(pdf_path, out_stem))
    return {page: page_lines(page, width, frags) for page, (width, frags) in all_frags.items()}
