"""Read the Black Flag Reference Document's PDF through pdftohtml's XML output:
every text fragment with its position and font, gathered into lines in reading
order. (The same method as build/masks/layout.py, with this PDF's fonts.)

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

# Font id -> role, for the BFRD 1.2 PDF (sha256 in sources.json).
ROLES = {
    "5": "h1",                 # Modesto 60: chapter titles
    "15": "h2", "19": "h2",    # Modesto 36 section titles; Modesto 33 class names
    "13": "h3", "20": "h3",    # Modesto Light 24; Segoe Semibold 18 (subclass, background)
    "8": "h4", "24": "h4", "35": "h4",
    "9": "h5", "38": "h5", "57": "h5",
    "23": "h6", "36": "h6",
    "52": "title",             # white on a band: spell, monster and vehicle names, and CR
    "49": "section",           # ACTIONS, REACTIONS in a stat block
    "11": "thead", "34": "thead", "22": "thead", "18": "thead",
    "10": "ttitle", "17": "ttitle",
    "0": "folio", "1": "folio", "6": "toc", "7": "toc",
    "2": "folio",              # the title on the cover
    "64": "folio",             # the drop letter opening each letter of the spells
    "69": "title", "72": "title",
    "33": "ttitle",
}
TABLE_CELL = {"12", "14", "31", "28", "26", "32", "27", "63"}
CATEGORY = {"44"}          # "Simple Ranged Weapons": a row naming the rows below it
CELL_INLINE = {"49", "28"}  # an italic name, "Hit:" set inside table text
NUMERIC = re.compile(r"^[\d,/–+−—.]+$")

# Inline styling by font id.
BOLD = {"3", "48", "54", "63", "9", "36", "50"}
ITALIC = {"16", "53", "26", "27", "68", "55", "51"}
BOLD_ITALIC = {"59", "70", "25", "44", "45", "47", "67"}
TITLE = set()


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
        if fonts == {"63"} and self.plain.upper() == self.plain:
            return "h4"            # "3RD CIRCLE" in the spell lists
        if fonts <= TABLE_CELL:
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
        out[int(number) - OFFSET] = (int(width), frags)
    return out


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
            straddles = current is not None and current.right < width / 2 < f.left
            table = f.font in ROLES and ROLES[f.font] == "thead" or f.font in TABLE_CELL
            if current and (gap <= (4 if table else 12) or (gap <= 40 and not straddles and not table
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


def _header_groups(heads, width, titles):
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
            if f.left - right > 40 and right < width / 2 < f.left and titled:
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
    groups = _header_groups(heads, width, titles)
    for hfr in groups:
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
            found = sorted((f for f in frags if (f.font in fonts or f.font in CATEGORY or f.font == "49")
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
        if not cells:
            # a few tables (the theurge's, the witch's) set their cells in body type
            cells, last = gather(TABLE_CELL | {"29"})
        originals = cells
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
        base = max(header_lines, key=lambda tops: sum(1 for f in hfr if tops[0] - 1 <= f.top <= tops[-1] + 1))
        first_top = base[0]
        first_line = [f for f in hfr if base[0] - 1 <= f.top <= base[-1] + 1]
        col_lefts = [c[0] for c in _clusters({f.left for f in first_line}, 8)]
        n_rows = len(_clusters({f.top for f in cells}, 3))
        for cluster in _clusters([f.left for f in cells], 6):
            inside = any(abs(cluster[0] - x) <= 10 for f in first_line for x in _word_starts(f)[1:])
            if inside and len(cluster) >= max(2, n_rows / 2) and all(abs(cluster[0] - c) > 12 for c in col_lefts):
                col_lefts.append(cluster[0])
        col_lefts.sort()

        def column(left):
            return max([k for k, c in enumerate(col_lefts) if c <= left + 8] or [0])

        def cell_column(f):
            # a figure set right or centred under its header ("10,000 gp" under
            # COST) can start left of it: its centre decides
            k = column(f.left)
            if k + 1 < len(col_lefts) and col_lefts[k + 1] - 15 <= f.left and f.left + f.width / 2 >= col_lefts[k + 1]:
                return k + 1
            return k

        header = [""] * len(col_lefts)
        for f in sorted(hfr, key=lambda f: (f.top, f.left)):
            spanned = [k for k, c in enumerate(col_lefts) if f.left - 8 <= c < f.left + f.width]
            words = f.text.split()
            if not (base[0] - 1 <= f.top <= base[-1] + 1):
                # stacked over the base line: the column under it, or the first of several
                covered = [k for k, c in enumerate(col_lefts) if f.left - 8 <= c < f.left + f.width]
                k = covered[0] if len(covered) > 1 else column(f.left + f.width / 2 - 8)
                header[k] = (header[k] + " " + f.text.strip()).strip()
            elif len(spanned) > 1 and len(words) == len(spanned):
                for k, word in zip(spanned, words):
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

        anchors, categories = [], set()
        for f in cells:
            if column(f.left) == 0 and not (anchors and abs(f.top - anchors[-1]) <= 3):
                anchors.append(f.top)
            if f.font in CATEGORY:
                categories.add(anchors[-1] if anchors else f.top)
        if not anchors:
            anchors = [c[0] for c in _clusters({f.top for f in cells}, 3)]
        # a run that reaches into the next column ("Bardic Inspiration (d12) 5")
        # carries that column's figure: part it at the column edge
        parted = []
        for f in cells:
            k = cell_column(f)
            words = f.text.split()
            if k + 1 < len(col_lefts) and f.left + f.width > col_lefts[k + 1] + 2 and len(words) > 1 \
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


SCHOOL = re.compile(r"^\(\w+\)$")


def spell_list_region(all_frags):
    """(first page, top) and (last page, top) of the spell lists: from the
    "Spell Lists" heading to the "Spell Descriptions" heading."""
    marks = {}
    for page, (width, frags) in all_frags.items():
        for f in frags:
            if f.font == "15" and f.text.strip() in ("Spell Lists", "Spell Descriptions"):
                marks[f.text.strip()] = (page, f.top)
    return marks["Spell Lists"], marks["Spell Descriptions"]


def spell_list_lines(page, frags):
    """The spell lists are set in three narrow columns: each entry an italic
    name with its school beside it. Read them column by column."""
    tables, frags = extract_tables(page, frags, 10 ** 4)
    names = [f for f in frags if f.font == "16"]
    col_lefts = [c[0] for c in _clusters([f.left for f in names], 6) if len(c) > 2]

    def column(f):
        return max([k for k, c in enumerate(col_lefts) if c <= f.left + 4] or [0])

    lines, used = [], set()
    for f in names:
        school = [g for g in frags if g.font == "4" and SCHOOL.match(g.text.strip())
                  and abs(g.top - f.top) <= 2 and g.left > f.left and column(g) == column(f)]
        parts = [f] + school[:1]
        used.update(id(g) for g in parts)
        line = Line(page, f.top, col_lefts[column(f)], max(g.left + g.width for g in parts), parts, kind="entry")
        lines.append((column(f), f.top, line))
    for f in frags:
        if id(f) in used or not f.text.strip() or ROLES.get(f.font) == "folio":
            continue
        if f.font == "4" and SCHOOL.match(f.text.strip()):
            # a long name pushed its school onto the next line
            above = [(top, line) for col, top, line in lines
                     if col == column(f) and line.kind == "entry" and top < f.top and len(line.frags) == 1]
            if above:
                max(above, key=lambda t: t[0])[1].frags.append(f)
                continue
        lines.append((column(f), f.top, Line(page, f.top, f.left, f.left + f.width, [f])))
    for t in tables:
        lines.append((column(t.frags[0]), t.top, t))
    return [l for _, _, l in sorted(lines, key=lambda t: (t[0], t[1]))]


def page_lines(page, width, frags, region):
    """One page's lines in reading order."""
    (p0, t0), (p1, t1) = region
    listed = []
    if p0 <= page <= p1:
        inside = [f for f in frags if (page > p0 or f.top >= t0) and (page < p1 or f.top < t1)]
        listed = spell_list_lines(page, inside)
        frags = [f for f in frags if f not in inside or ROLES.get(f.font) == "folio"]
    tables, rest = extract_tables(page, frags, width)
    body = reading_order(group_lines(page, rest, width) + tables, width)
    if not listed:
        return body
    # the lists close the page they begin on and open the page they end on
    return body + listed if page == p0 else listed + body


def read_book(pdf_path, out_stem):
    """{printed page: [Line in reading order]}"""
    all_frags = fragments(read_xml(pdf_path, out_stem))
    region = spell_list_region(all_frags)
    return {page: page_lines(page, width, frags, region) for page, (width, frags) in all_frags.items()}
