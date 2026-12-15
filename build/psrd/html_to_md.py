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


def expand(row, width):
    """Lay a row of (text, colspan, is_header) cells out over `width` columns."""
    cells = []
    for text, span, _ in row:
        cells.append(text)
        cells.extend([""] * (span - 1))
    return (cells + [""] * width)[:width]


def render_table(table):
    rows = table["head"] + table["body"]
    if not rows:
        return None
    width = max(sum(span for _, span, _ in row) for row in rows)

    if table["head"]:
        # Several header rows (a group heading over sub-columns) merge per column.
        header_rows = [expand(r, width) for r in table["head"]]
        header = [" ".join(h[i] for h in header_rows if h[i]).strip() for i in range(width)]
        body = table["body"]
    else:
        header = expand(table["body"][0], width)
        body = table["body"][1:]

    lines = []
    if table["caption"]:
        lines += [f"*{table['caption']}*", ""]
    lines.append("| " + " | ".join(header) + " |")
    lines.append("|" + "---|" * width)
    for row in body:
        lines.append("| " + " | ".join(expand(row, width)) + " |")
    for row in table["foot"]:
        note = " ".join(text for text, _, _ in row if text)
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
            self.table = {"caption": "", "head": [], "body": [], "foot": [], "section": "body", "row": None}
        elif tag == "caption" and self.table is not None:
            self.cell = []
        elif tag in ("thead", "tbody", "tfoot") and self.table is not None:
            self.table["section"] = {"thead": "head", "tbody": "body", "tfoot": "foot"}[tag]
        elif tag == "tr" and self.table is not None:
            self.table["row"] = []
        elif tag in ("td", "th") and self.table is not None:
            self.cell = []
            self.cell_span = int(attrs.get("colspan") or 1)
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
            self.table["row"].append((text, self.cell_span, self.cell_is_header))
            self.cell = None
        elif tag == "tr" and self.table is not None and self.table["row"] is not None:
            row = self.table["row"]
            section = self.table["section"]
            # A body row made only of <th> cells is really a header row.
            if section == "body" and not self.table["head"] and not self.table["body"] and all(c[2] for c in row):
                section = "head"
            self.table[section].append(row)
            self.table["row"] = None
        elif tag == "table" and self.table is not None:
            self.tables.append(self.table)
            self.blocks.append(render_table(self.table))
            self.table = None

    def handle_data(self, data):
        # Entities are already decoded; a literal "<" must not read as a tag, and
        # a literal "*" (the source uses them as footnote marks) not as emphasis.
        self.emit(data.replace("<", "&lt;").replace("*", "\\*"))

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
        text = re.sub(rf"\b{re.escape(name)}\b", neutral, text)
    return text


def decode(text):
    """Decode entities, including PSRD's '&mdash' written without its semicolon."""
    return substitute(html.unescape(re.sub(r"&(mdash|ndash|times|frac12|frac14|frac34)(?![;a-z])", r"&\1;", text)))


def html_to_md(fragment):
    converter = Converter()
    converter.feed(re.sub(r"&(mdash|ndash|times|frac12|frac14|frac34)(?![;a-z])", r"&\1;", fragment or ""))
    converter.close()
    return substitute(converter.result())


def parse_tables(fragment):
    """Every table in a fragment as {caption, header, rows}, cells as markdown."""
    converter = Converter()
    converter.feed(re.sub(r"&(mdash|ndash|times|frac12|frac14|frac34)(?![;a-z])", r"&\1;", fragment or ""))
    converter.close()
    parsed = []
    for table in converter.tables:
        rows = table["head"] + table["body"]
        if not rows:
            continue
        width = max(sum(span for _, span, _ in row) for row in rows)
        if table["head"]:
            header = [" ".join(h[i] for h in (expand(r, width) for r in table["head"]) if h[i]).strip()
                      for i in range(width)]
            body = table["body"]
        else:
            header, body = expand(table["body"][0], width), table["body"][1:]
        notes = [" ".join(text for text, _, _ in row if text) for row in table["foot"]]
        parsed.append({"caption": table["caption"], "header": header,
                       "rows": [expand(r, width) for r in body], "notes": [n for n in notes if n]})
    return parsed
