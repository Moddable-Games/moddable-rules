"""
Convert PSRD-Data HTML fragments to the markdown the build renders.

PSRD bodies use a small tag set: p, i, b, sup, ul/ol/li, blockquote, br, span,
and tables with caption, thead, tbody, tfoot and colspan. Everything is
converted by rule, never retyped, so the text stays exactly as published.
"""

import html
import re
from html.parser import HTMLParser

INLINE = {"i": "*", "em": "*", "b": "**", "strong": "**"}


def clean(text):
    """Collapse whitespace the way a browser would."""
    return re.sub(r"\s+", " ", text)


def tidy_inline(text):
    """Move spaces outside emphasis markers: '*bag of holding *opens' -> '*bag of holding* opens'.

    Markdown only renders emphasis whose markers touch the text, and PSRD often
    closes a tag after a trailing space.
    """
    def fix(match):
        mark, inner = match.group(1), match.group(2)
        # Emphasis around nothing, or around punctuation alone (a bold dash),
        # carries no meaning and markdown cannot render it beside a word.
        if not re.search(r"\w", inner):
            return inner
        lead = " " if inner[0].isspace() else ""
        trail = " " if inner[-1].isspace() else ""
        return f"{lead}{mark}{inner.strip()}{mark}{trail}"

    text = re.sub(r"(?<!\\)(\*\*)(.+?)(?<!\\)\*\*", fix, text)
    text = re.sub(r"(?<![*\\])(\*)([^*]+?)(?<!\\)\*(?!\*)", fix, text)
    return re.sub(r" {2,}", " ", text).strip()


def new_table(caption="", section="body"):
    return {"caption": caption, "head": [], "body": [], "foot": [], "section": section, "row": None}


def name_parts(parts):
    """Captions for the tables one source <table> was split into.

    Each part is named after the first header column that differs between
    them ("1st-Level Potions and Oils: Uncommon Potion or Oil"), else after
    its first cell, else numbered.
    """
    if len(parts) < 2:
        return parts
    headers = [split_table(p)[0] for p in parts]
    width = min(len(h) for h in headers)
    column = next((i for i in range(width) if len({h[i] for h in headers}) == len(parts)), None)
    if column is None:
        # Identical headers: name each part by its first cell instead.
        firsts = [(split_table(p)[1] or [[""]])[0][0] for p in parts]
        if all(firsts) and len(set(firsts)) == len(parts):
            headers = [[f] for f in firsts]
            column = 0
    for index, (part, header) in enumerate(zip(parts, headers)):
        label = header[column] if column is not None else f"part {index + 1}"
        part["caption"] = f"{part['caption']}: {label}" if part["caption"] else label
    return parts


def span(value):
    """A colspan/rowspan as an int; the source sometimes writes colspan='9"'."""
    digits = re.match(r"\d+", (value or "").strip())
    return int(digits.group()) if digits else 1


def layout(rows, repeat_spans):
    """Place cells on a grid, honouring colspan and rowspan.

    Returns full-width rows of text. A cell spanning several rows repeats its
    text in each when `repeat_spans` (body rows: no value goes missing), and
    appears only in its first row otherwise (header rows, which are merged
    column by column and would otherwise read "Level Level").
    """
    grid, carried = [], {}   # carried: column -> (text, rows still to fill)
    for row in rows:
        line, column, cells = {}, 0, list(row)
        while cells or any(c >= column for c in carried):
            if column in carried:
                text, remaining = carried.pop(column)
                line[column] = text if repeat_spans else ""
                if remaining > 1:
                    carried[column] = (text, remaining - 1)
                column += 1
                continue
            if not cells:
                column += 1
                continue
            text, colspan, _, rowspan = cells.pop(0)
            for offset in range(colspan):
                line[column + offset] = text if offset == 0 else ""
                if rowspan > 1:
                    carried[column + offset] = (text if offset == 0 else "", rowspan - 1)
            column += colspan
        grid.append(line)
    width = max((max(line) + 1 for line in grid if line), default=0)
    return [[line.get(i, "") for i in range(width)] for line in grid]


def pad(rows, width):
    return [(row + [""] * width)[:width] for row in rows]


def split_table(table):
    """(header, body rows) for a parsed table, both laid out at one width."""
    head = layout(table["head"], repeat_spans=False)
    body = layout(table["body"], repeat_spans=True)
    width = max([len(r) for r in head + body] or [0])
    head, body = pad(head, width), pad(body, width)
    if head:
        header = [" ".join(h[i] for h in head if h[i]).strip() for i in range(width)]
    else:
        header, body = body[0], body[1:]
    return header, body


def render_table(table):
    if not (table["head"] or table["body"]):
        return None
    header, body = split_table(table)
    width = len(header)
    if width == 1 and not body:
        # A one-cell table is the source's sidebar box: a note, not a table.
        note = [f"> **{table['caption']}**", ">"] if table["caption"] else []
        return "\n".join(note + [f"> {header[0]}"])

    lines = []
    if table["caption"]:
        lines += [f"*{table['caption']}*", ""]
    lines.append("| " + " | ".join(header) + " |")
    lines.append("|" + "---|" * width)
    for row in body:
        lines.append("| " + " | ".join(row) + " |")
    for row in table["foot"]:
        note = " ".join(cell[0] for cell in row if cell[0])
        if note:
            lines += ["", note]
    return "\n".join(lines)


class Converter(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks = []          # finished markdown blocks
        self.buffer = []          # inline text of the block being built
        self.list_stack = []      # "ul" / "ol" with counters
        self.quote = False
        self.table = None         # dict while inside a table
        self.cell = None          # list of inline pieces while inside a cell
        self.in_sup = False
        self.tables = []          # parsed tables, kept for data extraction

    # --- inline text -------------------------------------------------------
    def emit(self, text):
        target = self.cell if self.cell is not None else self.buffer
        target.append(text)

    def flush(self, prefix=""):
        text = tidy_inline(clean("".join(self.buffer)))
        self.buffer = []
        if text:
            if self.quote:
                text = "> " + text
            self.blocks.append(prefix + text)

    # --- tags ---------------------------------------------------------------
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in INLINE:
            self.emit(INLINE[tag])
        elif tag == "sup":
            self.in_sup = True
            self.emit("<sup>")
        elif tag == "br":
            if self.cell is not None:
                self.emit(" ")
            else:
                self.flush()
        elif tag in ("p", "div", "blockquote"):
            if self.cell is None:
                self.flush()
            if tag == "blockquote":
                self.quote = True
        elif tag in ("ul", "ol"):
            self.flush()
            self.list_stack.append([tag, 0])
        elif tag == "li":
            self.flush()
        elif tag == "table":
            self.flush()
            self.table = new_table()
            self.table_parts = []
        elif tag == "caption" and self.table is not None:
            self.cell = []
        elif tag == "thead" and self.table is not None and self.table["body"]:
            # A second header after body rows starts a table of its own: the
            # source stacks "common" and "uncommon" roll tables in one <table>.
            if self.table["row"]:
                self.end_row()
            self.table_parts.append(self.table)
            self.table = new_table(caption=self.table["caption"], section="head")
        elif tag in ("thead", "tbody", "tfoot") and self.table is not None:
            self.table["section"] = {"thead": "head", "tbody": "body", "tfoot": "foot"}[tag]
        elif tag == "tr" and self.table is not None:
            self.table["row"] = []
        elif tag in ("td", "th") and self.table is not None:
            self.cell = []
            self.cell_span = span(attrs.get("colspan"))
            self.cell_rows = span(attrs.get("rowspan"))
            self.cell_is_header = tag == "th"

    def handle_endtag(self, tag):
        if tag in INLINE:
            target = self.cell if self.cell is not None else self.buffer
            # An empty <b></b> in the source would leave a stray "****".
            if target and target[-1] == INLINE[tag]:
                target.pop()
            else:
                self.emit(INLINE[tag])
        elif tag == "sup":
            self.in_sup = False
            self.emit("</sup>")
        elif tag in ("p", "div"):
            if self.cell is None:
                self.flush()
        elif tag == "blockquote":
            self.flush()
            self.quote = False
        elif tag == "li":
            kind = self.list_stack[-1] if self.list_stack else ["ul", 0]
            kind[1] += 1
            indent = "  " * (len(self.list_stack) - 1)
            marker = f"{kind[1]}." if kind[0] == "ol" else "-"
            self.flush(prefix=f"{indent}{marker} ")
        elif tag in ("ul", "ol"):
            self.flush()
            if self.list_stack:
                self.list_stack.pop()
            self.blocks.append("")   # blank line ends the list
        elif tag in ("thead", "tbody", "tfoot") and self.table is not None:
            # Rows after </thead> are body rows even when no <tbody> opens.
            self.table["section"] = "body"
        elif tag == "caption" and self.table is not None:
            self.table["caption"] = tidy_inline(clean("".join(self.cell)))
            self.cell = None
        elif tag in ("td", "th") and self.table is not None and self.cell is not None:
            text = tidy_inline(clean("".join(self.cell))).replace("|", "\\|")
            if self.table["row"] is None:
                self.table["row"] = []   # a cell outside any <tr> opens one, as browsers do
            self.table["row"].append((text, self.cell_span, self.cell_is_header, self.cell_rows))
            self.cell = None
        elif tag == "tr" and self.table is not None and self.table["row"] is not None:
            self.end_row()
        elif tag == "table" and self.table is not None:
            if self.table["row"]:
                self.end_row()   # a row the source never closed
            parts = name_parts(self.table_parts + [self.table])
            self.tables += parts
            rendered = [render_table(part) for part in parts]
            self.blocks.append("\n\n".join(r for r in rendered if r) if len(parts) > 1 else rendered[0])
            self.table = None

    def end_row(self):
        row = self.table["row"]
        section = self.table["section"]
        # A body row made only of <th> cells is really a header row.
        if section == "body" and not self.table["head"] and not self.table["body"] and all(c[2] for c in row):
            section = "head"
        self.table[section].append(row)
        self.table["row"] = None

    def handle_data(self, data):
        # Entities are already decoded; a literal "<" must not read as a tag, and
        # a literal "*" (the source uses them as footnote marks) not as emphasis.
        if self.table is not None and self.cell is None:
            self.stray_table_text(data)
            return
        self.emit(data.replace("<", "&lt;").replace("*", "\\*"))

    def stray_table_text(self, data):
        """Text inside a table but in no cell, where the source dropped a tag.

        Before the first row it is the table's title (a missing <caption>);
        inside a row it is a cell (a missing <th> or <td>); anywhere else it
        is a stray character and is dropped.
        """
        text = clean(data.replace("<", "&lt;").replace("*", "\\*")).strip()
        if not text:
            return
        table = self.table
        if table["row"] is not None:
            table["row"].append((tidy_inline(text), 1, table["section"] == "head", 1))
        elif not (table["head"] or table["body"] or table["caption"]):
            table["caption"] = tidy_inline(text)

    def result(self):
        self.flush()
        text = "\n\n".join(b for b in self.blocks if b is not None)
        text = re.sub(r"\n{3,}", "\n\n", text)
        # List items are separate blocks; join consecutive ones into one list.
        text = re.sub(r"(?m)^((?:\s*)(?:-|\d+\.) .*)\n\n(?=\s*(?:-|\d+\.) )", r"\1\n", text)
        return text.strip()


# Whole-word replacements set per job: a publisher's place name in a worked
# example becomes a neutral one (OGL Section 7), the rule itself unchanged.
SUBSTITUTIONS = {}


def substitute(text):
    for name, neutral in SUBSTITUTIONS.items():
        # Look-arounds rather than \b, so a phrase may end in punctuation.
        text = re.sub(rf"(?<!\w){re.escape(name)}(?!\w)", neutral, text)
    return text


def decode(text):
    """Decode entities, including PSRD's '&mdash' written without its semicolon."""
    return substitute(html.unescape(re.sub(r"&(mdash|ndash|times|frac12|frac14|frac34)(?![;a-z])", r"&\1;", text)))


# Corrections to PSRD-Data's markup (never its words), applied before parsing.
MARKUP_FIXES = {
    # Advanced Class Guide, arcanist and warpriest progressions: "Spells per Day"
    # declares more columns (10, 12) than the level columns beneath it (9, 7).
    '<th colspan="10" style="text-align: center;">Spells per Day</th></tr><tr><th>1st</th>':
        '<th colspan="9" style="text-align: center;">Spells per Day</th></tr><tr><th>1st</th>',
    '<th colspan="12" style="text-align: center;">Spells per Day</th></tr><tr><th>0</th><th>1st</th><th>2nd</th><th>3rd</th><th>4th</th><th>5th</th><th>6th</th></tr>':
        '<th colspan="7" style="text-align: center;">Spells per Day</th></tr><tr><th>0</th><th>1st</th><th>2nd</th><th>3rd</th><th>4th</th><th>5th</th><th>6th</th></tr>',
    # Ultimate Campaign, NPC Trust: a two-column table whose first header
    # spans two columns and whose second sits outside any <th>.
    '<th colspan="2">NPC Trust (Score)</th>Diplomacy DC*': "<th>NPC Trust (Score)</th><th>Diplomacy DC*</th>",
    # Ultimate Equipment, 5th-Level Arcane Scrolls: the table closes after its
    # 37-38 row and its remaining rows run on, unclosed, into the next table.
    '</tr></table></td><td></td><td><tr class="even"><td>39&ndash;40': '</tr><tr class="even"><td>39&ndash;40',
    '<td>1,375 gp</td></tr><table id="6th-level-arcane-scrolls-table">':
        '<td>1,375 gp</td></tr></table><table id="6th-level-arcane-scrolls-table">',
}


def prepare(fragment):
    fragment = fragment or ""
    for wrong, right in MARKUP_FIXES.items():
        fragment = fragment.replace(wrong, right)
    # Inline tags the source escaped twice (Monster Codex: "&lt;i&gt;Bestiary&lt;/i&gt;").
    fragment = re.sub(r"&lt;(/?(?:i|b|em|strong))&gt;", r"<\1>", fragment)
    # A placeholder label PSRD-Data's conversion left in stat blocks
    # ("<b>descriptor </b>hp 51"); the book's own text follows it.
    fragment = re.sub(r"<b>\s*descriptor\s*</b>\s*", "", fragment)
    return re.sub(r"&(mdash|ndash|times|frac12|frac14|frac34)(?![;a-z])", r"&\1;", fragment)


def html_to_md(fragment):
    converter = Converter()
    converter.feed(prepare(fragment))
    converter.close()
    return substitute(converter.result())


def parse_tables(fragment):
    """Every table in a fragment as {caption, header, rows}, cells as markdown."""
    converter = Converter()
    converter.feed(prepare(fragment))
    converter.close()
    parsed = []
    for table in converter.tables:
        if not (table["head"] or table["body"]):
            continue
        header, body = split_table(table)
        notes = [" ".join(cell[0] for cell in row if cell[0]) for row in table["foot"]]
        parsed.append({"caption": table["caption"], "header": header,
                       "rows": body, "notes": [n for n in notes if n]})
    return parsed
