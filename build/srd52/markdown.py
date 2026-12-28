"""Turn the System Reference Document 5.2.1's lines (layout.py) into markdown blocks.

Headings come from the font a line is set in. A paragraph's first line is
indented (body text) or its later lines are (stat blocks, bulleted items), so
indentation and vertical gaps say where one paragraph ends. Tables arrive whole
from layout.extract_tables.
"""

import re

from layout import BOLD, ITALIC, BOLD_ITALIC, STAT, base

SMALL = {"a", "an", "and", "as", "at", "but", "by", "for", "from", "in", "into", "of",
         "on", "or", "the", "to", "vs", "with", "your"}
KEEP = {"GM": "GM", "GMS": "GMs", "PC": "PC", "PCS": "PCs", "NPC": "NPC", "NPCS": "NPCs",
        "AC": "AC", "HP": "HP", "PB": "PB", "CR": "CR", "XP": "XP", "DC": "DC",
        "STR": "STR", "DEX": "DEX", "CON": "CON", "INT": "INT", "WIS": "WIS", "CHA": "CHA",
        "I": "I", "II": "II", "III": "III", "IV": "IV", "V": "V", "VS": "vs", "VS.": "vs."}
HEADINGS = ("h2", "h3", "h4", "h5", "h6")
SIGNED = re.compile(r"^[+−-]?\d+$")
ABILITY_ROW = re.compile(r"^STR\s+DEX\s+CON\s+INT\s+WIS\s+CHA$")
# the type line under a siege weapon, curse, disease, hazard or trap names the entry above it
OBJECT = re.compile(r"^((Tiny|Small|Medium|Large|Huge|Gargantuan) Object|Curse|Disease|Hazard|Trap( \(.+\))?)$")
LEAD_LABEL = re.compile(r"^[A-Z][\w’' ]{0,30}:$")
FORMULA = re.compile(r"\s=\s")
RUN_IN = re.compile(r"^[A-Z0-9“(].{0,60}[.!?]$")     # a bold run-in heading: "No Obsolete Terms."


def title_case(text):
    mixed = [w for w in text.split() if w != w.upper() and w.strip("“”\"'‘’(…:,.?!") not in KEEP.values()]
    if mixed:
        return text
    words = text.split()
    out = []
    for i, w in enumerate(words):
        bare = w.strip("“”\"'‘’()…:,.?!")
        if bare.upper() in KEEP and bare:
            out.append(w.replace(bare, KEEP[bare.upper()]))
        elif i and bare.lower() in SMALL:
            out.append(w.lower())
        else:
            lower = w.lower()
            out.append(re.sub(r"[a-zà-ÿ0-9]", lambda m: m.group(0).upper(), lower, count=1)
                       if not lower[:1].isdigit() else lower)
    text = " ".join(out)
    # "1st-level", "(Recharge 4–6)" keep their case; hyphenated words take a capital after the hyphen
    return re.sub(r"(?<=[A-Za-z])-([a-z])", lambda m: "-" + m.group(1).upper(), text)


def styled(line):
    """A line's text with bold and italic marked up."""
    parts, gaps, prev_right = [], [], None
    for f in line.frags:
        t = f.text
        gap = f.left - prev_right if prev_right is not None else 0
        prev_right = f.left + f.width
        if not t.strip():
            parts.append(t)
            gaps.append(gap)
            continue
        lead, core, trail = re.match(r"^(\s*)(.*?)(\s*)$", t, re.S).groups()
        # a price set flush right in the same run as an item's rarity
        core = re.sub(r" {6,}", " · ", core)
        core = core.lstrip("•").strip() if core.startswith("•") else core
        if not core:
            continue
        if re.fullmatch(r"[.,:;!?)]+", core) and parts and re.search(r"\*+\s*$", parts[-1]):
            # a stop set in another style than the label before it: inside the label's markup
            m = re.search(r"(\*+)(\s*)$", parts[-1])
            parts[-1] = parts[-1][:m.start()] + core + m.group(1) + m.group(2) + trail
            continue
        if f.font in BOLD_ITALIC:
            core = f"***{core}***"
        elif f.font in BOLD:
            core = f"**{core}**"
        elif f.font in ITALIC:
            core = f"*{core}*"
        parts.append(lead + core + trail)
        gaps.append(gap)
    text = ""
    for part, gap in zip(parts, gaps):
        # two runs apart on the page with no space in either: a space between them
        if text and gap > 1.5 and not text.endswith((" ", "\u00a0")) and not part.startswith(" ") \
                and not re.match(r"\*{0,3}[.,;:)’]", part):
            text += " "
        # runs in different fonts sometimes meet without the space between them
        # a run in a new font after a full stop or colon with no space between
        if re.search(r"[.?!:]\**$", text) and re.match(r"\*{0,3}[A-Z(]", part):
            text += " "
        text += part
    return text


def _word_list():
    try:
        return {w.strip().lower() for w in open("/usr/share/dict/words", encoding="utf-8")}
    except OSError:
        return set()


DICTIONARY = _word_list()
SUFFIXES = ("s", "es", "ed", "d", "ing", "ly", "er", "ers", "est", "ment", "ments", "ness", "al", "ity",
            "ize", "ized", "izes")
PREFIXES = ("inter", "un", "non", "re")


def is_word(word, words):
    """A word the document uses elsewhere, or in the system word list (with a
    common ending taken off: "seasoned", "regards")."""
    known = lambda w: w in words or w in DICTIONARY
    if known(word):
        return True
    for suffix in SUFFIXES:
        stem = word[:-len(suffix)]
        if word.endswith(suffix) and len(stem) > 2 and (known(stem) or known(stem + "e")):
            return True
    if word.endswith("ied") and known(word[:-3] + "y"):
        return True
    return any(word.startswith(p) and len(word) - len(p) > 4 and is_word(word[len(p):], words) for p in PREFIXES)


def join(a, b, words):
    """Join two lines of one paragraph. A line ending in a hyphen keeps it when
    the document writes the word with a hyphen inside a line ("re-enter"), and
    otherwise loses it when the joined word is a word ("sea-" "soned")."""
    a = a.rstrip()
    b = b.lstrip()
    m = re.search(r"([A-Za-z]+)-(\**)$", a)
    n = re.match(r"(\**)([A-Za-z]+)", b)
    if m and n and m.group(2) == n.group(1):
        # a word broken across lines, inside the same bold or italic run when there is one
        hyphened = (m.group(1) + "-" + n.group(2)).lower()
        joined = (m.group(1) + n.group(2)).lower()
        if hyphened not in words and is_word(joined, words):
            return a[:m.start() + len(m.group(1))] + b[len(n.group(1)):]
        if m.group(2):
            return a[:m.start() + len(m.group(1)) + 1] + b[len(n.group(1)):]
    if a.endswith(("-", "—", "/")):
        return a + b
    return a + " " + b


class Block:
    def __init__(self, kind, text="", left=0, top=0, page=0):
        self.kind, self.text, self.left, self.top, self.page = kind, text, left, top, page
        self.last_left, self.last_top, self.lines = left, top, 1
        self.rows = []
        self.hanging = self.closed = self.stat = False
        self.italic = self.italic_open = False
        self.last_width = 999


def starts_new(ln):
    """A line that always begins a block of its own: a stat-block entry, a
    named feature, a "Range:" style label, a wholly italic subtitle."""
    fonts = [f.font for f in ln.frags if f.text.strip()]
    first = next((f for f in ln.frags if f.text.strip()), None)
    if first is None:
        return False
    if first.font in BOLD_ITALIC or is_stat(first):
        return True
    if first.font in BOLD and (LEAD_LABEL.match(first.text.strip()) or RUN_IN.match(first.text.strip())):
        return True
    return all(f in ITALIC for f in fonts) or whole_bold(ln)


def is_stat(f):
    """The bold label opening a stat-block line: "AC", "HP", "Speed", "Senses"."""
    return base(f.font) == STAT and f.font in BOLD


def whole_bold(ln):
    """A short line set wholly in bold: a name standing on its own ("Pact of the Blade")."""
    fonts = [f.font for f in ln.frags if f.text.strip()]
    text = ln.plain
    return bool(fonts) and all(f in BOLD for f in fonts) and len(text) <= 45 and not text.endswith(":")


def is_aside(ln):
    """A sidebar's line: its text set in the table-cell face, its heading in small caps."""
    fonts = {base(f.font) for f in ln.frags if f.text.strip()}
    return bool(fonts) and ln.table is None and (fonts <= {"11"} or fonts <= {"sc"})


def defer_asides(lines):
    """A sidebar standing between a paragraph and its continuation (at the foot
    of a column, the paragraph running on at the top of the next) moves to
    after the sentence it interrupts."""
    out, held, open_para = [], [], False
    for ln in lines:
        if ln.role in ("folio", "empty", "toc"):
            out.append(ln)
            continue
        if is_aside(ln) and (open_para or held):
            prev = out[-1] if out and not held else None
            if prev is not None and prev.page == ln.page and 0 < ln.top - prev.top <= 26 \
                    and prev.left < ln.left <= prev.left + 24:
                # the rest of the line above, wrapped under its hanging indent in the cell face
                out.append(ln)
                open_para = not re.search(r"[.!?:”)]\**$", ln.plain.strip())
                continue
            held.append(ln)
            continue
        if held and ln.role in ("body", "inline"):
            out.append(ln)
            if re.search(r"[.!?:”)]\**$", ln.plain.strip()):
                out.extend(held)
                held = []
                open_para = False
            continue
        if held:
            out.extend(held)
            held = []
        out.append(ln)
        open_para = ln.role in ("body", "inline") and not re.search(r"[.!?:”)]\**$", ln.plain.strip())
    return out + held


def same_run(text, body):
    """Does a bold or bold-italic run at the end of `text`, unfinished, carry on
    in the same style at the start of `body`?"""
    m = re.search(r"[^.:!?*](\*{2,3})$", text)
    return bool(m) and body.startswith(m.group(1)) and not body.startswith(m.group(1) + "*")


def runs_on(cur, ln, body):
    """A line carrying on a bold run from the line above: a bold-italic label
    always ("... Short or Long" / "Rest)."); a bold one ("giant" / "spider")
    when it goes on in lower case ("Senses" after "Immune charmed" is a new line)."""
    if not same_run(cur.text, body):
        return False
    first = next((f for f in ln.frags if f.text.strip()), None)
    return body.startswith("***") or bool(re.match(r"\*\*[a-z]", body)) or (first is not None and not is_stat(first))


def clean_cells(rows, words):
    """Mend what wrapping did inside table cells."""
    def mend(m):
        joined, hyphened = (m.group(1) + m.group(3)).lower(), (m.group(1) + "-" + m.group(3)).lower()
        if hyphened not in words and (joined in words or is_word(joined, words)
                                      or not (is_word(m.group(1).lower(), words) or is_word(m.group(3), words))):
            return m.group(1) + m.group(3)
        if hyphened in words:
            return m.group(1) + "-" + m.group(2) + m.group(3)      # "120-foot- high": the word's own hyphen
        return m.group(0)
    # a word broken over two lines of a cell ("deter- mined"), inside one italic run too ("*Suc-* *cessful*")
    rows = [[re.sub(r"([A-Za-z]+)-(\**) \2([a-z]+)", mend, c) for c in row] for row in rows]
    rows = [[re.sub(r"(?<=\w)/(\**) \1(?=\w)", "/", c) for c in row] for row in rows]     # "*Enlarge/* *Reduce*"
    # and a run broken over two lines of a cell: "*Successful* *Save:*"
    return [[re.sub(r"(\*+)([^*\s][^*]*?)\1 \1(?=[^*\s])", r"\1\2 ", c) for c in row] for row in rows]


def blocks(lines, words):
    lines = defer_asides(lines)
    out = []
    cur = None
    title_level = 3
    last_heading = 2
    chapter = ""
    for ln in lines:
        role = ln.role
        if role == "table":
            caption = cur.text if cur and cur.kind == "ttitle" else ""
            if caption:
                out.pop()
            previous = next((b for b in reversed(out) if b.kind not in ("ttitle",)), None)
            header = ln.table.header
            # a table carried on under its header printed again, straight after its first part
            repeated = header is not None and not caption and bool(out) and out[-1] is previous \
                and previous.kind == "table" and previous.rows[0] == header
            if repeated or header is None and previous is not None and previous.kind == "table" \
                    and len(previous.rows[0]) == len(ln.table.rows[0]) \
                    and (not caption or caption == previous.text):
                # the rest of a table begun in the previous column or page
                previous.rows.extend(clean_cells(ln.table.rows, words))
                cur = None
                continue
            table = Block("table", caption, ln.left, ln.top, ln.page)
            table.rows = clean_cells([header or [""] * len(ln.table.rows[0])] + ln.table.rows, words)
            orphan = None
            for i in range(len(out) - 1, -1, -1):
                if out[i].kind == "table" or ln.page - out[i].page > 1:
                    break
                if out[i].kind == "ttitle":
                    orphan = i
                    break
            if not caption and header is not None and orphan is not None:
                # the table's title stands in the other column: the table goes where its title is
                table.text = out[orphan].text
                out[orphan] = table
            else:
                out.append(table)
            cur = None
            continue
        plain = ln.plain
        if role in ("folio", "empty", "toc", "thead") or not plain:
            continue
        if role == "h1":
            # a chapter title: the page split starts pages here; it is not printed
            if cur and cur.kind == "h1" and ln.page == cur.page:
                cur.text += " " + plain
            else:
                cur = Block("h1", plain, ln.left, ln.top, ln.page)
                out.append(cur)
            chapter = cur.text.upper().strip()
            continue
        text = styled(ln)
        gap = ln.top - cur.last_top if cur and ln.page == cur.page else 99
        if role in HEADINGS:
            if cur and cur.kind == role and 0 < gap < 34:
                cur.text = cur.text + " " + plain
            else:
                cur = Block(role, plain, ln.left, ln.top, ln.page)
                out.append(cur)
                last_heading = int(role[1])
                # in the monsters, a group heading ("Angels") does not push the titles after it down a level
                flat = chapter in ("MONSTERS A–Z", "ANIMALS") and last_heading <= 3
                title_level = 3 if flat else min(last_heading + 1, 6)
            cur.last_top = ln.top
            continue
        if role == "ttitle":
            if cur and cur.kind == "ttitle" and cur.page == ln.page and 0 < ln.top - cur.last_top <= 24 \
                    and abs(ln.left - cur.left) <= 6:
                # a title set over two lines ("Multiclass Spellcaster:" / "Spell Slots per Spell Level")
                cur.text = cur.text.rstrip() + " " + plain.strip()
                cur.last_top = ln.top
                continue
            cur = Block("ttitle", plain, ln.left, ln.top, ln.page)
            out.append(cur)
            continue
        if role == "title":
            if re.match(r"^CR\s", plain) and cur and cur.kind == "title":
                cur.cr = plain
                continue
            name, _, cr = re.match(r"^(.*?)(\s+(CR\s+[\d/]+.*))?$", plain).groups()
            cur = Block("title", name.strip(), ln.left, ln.top, ln.page)
            cur.level, cur.cr = title_level, cr or ""
            out.append(cur)
            continue
        if role == "section":
            cur = Block("section", plain, ln.left, ln.top, ln.page)
            cur.level = min(title_level + 1, 6)
            out.append(cur)
            continue
        if ABILITY_ROW.match(plain):
            cur = Block("abilities", "", ln.left, ln.top, ln.page)
            out.append(cur)
            continue
        if cur and cur.kind == "abilities":
            tokens = plain.split()
            if tokens and all(SIGNED.match(t) for t in tokens) and len(cur.rows) < 6:
                cur.rows.extend(tokens)
                continue
        if role == "grid":
            for item in ln.items:
                cur = Block("bullet", styled(item).strip(), item.left, item.top, ln.page)
                cur.closed = True
                out.append(cur)
            continue
        if role == "entry":
            cur = Block("bullet", text.strip(), ln.left, ln.top, ln.page)
            cur.closed = True
            out.append(cur)
            continue
        if plain.lstrip().startswith("•"):
            cur = Block("bullet", text.strip(), ln.left, ln.top, ln.page)
            out.append(cur)
            continue
        body = text.strip()
        if cur and cur.kind == "para" and cur.closed and re.fullmatch(r"\(\w+\)", plain) \
                and ln.page == cur.page and 0 < gap < 26:
            # a spell's school pushed onto the line below its circle and sources
            cur.text = cur.text.rstrip("*") + " " + plain + "*"
            cur.last_top = ln.top
            continue
        if FORMULA.search(plain):
            # a formula box ("Miles per hour = Speed ÷ 10"): one line each
            cur = Block("para", body, ln.left, ln.top, ln.page)
            cur.closed = cur.formula = True
            out.append(cur)
            continue
        if cur is not None and getattr(cur, "formula", False) and 0 < gap < 26 \
                and (plain[:1] in "×+" or plain[:1].islower()):
            cur.text += " " + body
            cur.last_top = ln.top
            continue
        if cur and cur.kind == "para" and getattr(cur, "italic", False) and ln.page == cur.page and 0 < gap < 26 \
                and all(f.font in ITALIC for f in ln.frags if f.text.strip()) \
                and (cur.italic_open or body.startswith("*(") or re.search(r"\b(?:Very|or|and)\*$", cur.text.rstrip())):
            # the rest of an italic subtitle set over two lines, as one italic run
            cur.text = re.sub(r"(?<=[^*])\* \*(?=[^*])", " ", join(cur.text, body, words))
            whole = re.sub(r"[*]", "", cur.text)
            cur.italic_open = whole.rstrip().endswith(",") or whole.count("(") > whole.count(")")
            cur.closed = not cur.italic_open
            cur.italic = True
            cur.last_top, cur.last_left, cur.last_width = ln.top, ln.left, ln.right - ln.left
            cur.lines += 1
            continue
        if cur and cur.kind in ("bullet", "para") and ln.page == cur.page and 0 < gap < 26 \
                and runs_on(cur, ln, body):
            # a bold or italic run broken over two lines ("... Short or Long" / "Rest).")
            cur.text = join(cur.text, body, words)
            cur.last_top, cur.last_left, cur.last_width = ln.top, ln.left, ln.right - ln.left
            cur.lines += 1
            continue
        # (a line after a trailing comma carries on its list: "*Detect Magic,*" / "*Scorching Ray*")
        if cur and cur.kind in ("bullet", "para") and not cur.closed \
                and (not starts_new(ln) or (re.search(r",\**$", cur.text.rstrip()) and ln.page == cur.page and 0 < gap < 26)):
            same_page = ln.page == cur.page
            new_column = same_page and (gap < -40 or ln.left > cur.last_left + 150)
            if cur.kind == "bullet":
                follows = same_page and 0 < gap < 26 and ln.left > cur.left + 4
            elif new_column or not same_page:
                # a paragraph running on into the next column or page
                follows = not cur.text.rstrip().endswith((".", "!", "?", "”", ":"))
            elif not 0 < gap < 26:
                follows = False
            elif cur.stat and ln.left <= cur.left + 3:
                # a stat-block line wraps under a hanging indent; text at its left edge is new
                follows = False
            elif cur.last_width < 200 and re.match(r"[*A-Z“(]", body):
                # the line above stopped well short of the column's edge: its paragraph ended
                follows = False
            elif cur.lines == 1:
                # second line: back out from an indented first line, or in under a hanging one
                follows = ln.left < cur.last_left - 3 or abs(ln.left - cur.last_left) <= 3 \
                    or (ln.left > cur.last_left + 3 and cur.hanging)
            else:
                follows = abs(ln.left - cur.last_left) <= 3
            if follows:
                cur.text = join(cur.text, body, words)
                cur.page, cur.last_top, cur.last_left = ln.page, ln.top, ln.left
                cur.last_width = ln.right - ln.left
                cur.lines += 1
                continue
        cur = Block("para", body, ln.left, ln.top, ln.page)
        cur.last_width = ln.right - ln.left
        # stat-block entries and named features wrap under a hanging indent
        cur.hanging = starts_new(ln)
        first = next((f for f in ln.frags if f.text.strip()), None)
        cur.stat = first is not None and is_stat(first)
        # a wholly italic line ("1st-Level Barbarian Feature", "Large Monstrosity") stands alone,
        # as does a spell's Duration, the last line of its header
        # (unless it breaks off mid-phrase: "Staff, Rare (Requires Attunement by a Bard, Cleric,")
        italic = all(f.font in ITALIC for f in ln.frags if f.text.strip())
        unfinished = plain.rstrip().endswith(",") or plain.count("(") > plain.count(")")
        cur.closed = (italic and not unfinished) or plain.startswith("Duration:") or whole_bold(ln)
        cur.italic_open = italic and unfinished
        cur.italic = italic
        out.append(cur)
        if cur.closed and OBJECT.match(plain) and len(out) > 1:
            name = out[-2]
            tail = re.search(r"\s(\*\*[^*]{1,40}\*\*)$", name.text) if name.kind == "para" else None
            if tail and not re.fullmatch(r"\*\*[^*]{1,40}\*\*", name.text.strip()):
                # the name ran on to the end of the paragraph above it
                name.text = name.text[:tail.start()].rstrip()
                name = Block("para", tail.group(1), cur.left, cur.top, cur.page)
                out.insert(len(out) - 1, name)
            if name.kind == "para" and re.fullmatch(r"\*\*[^*]{1,40}\*\*", name.text.strip()):
                # a siege weapon's name: set in bold body type, known by the size line under it
                name.kind, name.text = "title", name.text.strip().strip("*").strip()
                name.level, name.cr = title_level, ""
    return out


def table_md(rows):
    width = max(len(r) for r in rows)
    rows = [[c.replace("|", "\\|") for c in r] + [""] * (width - len(r)) for r in rows]
    head = "| " + " | ".join(title_case(c) for c in rows[0]) + " |"
    rule = "|" + "|".join("---" for _ in rows[0]) + "|"
    return "\n".join([head, rule] + ["| " + " | ".join(r) + " |" for r in rows[1:]])


def render(blocks_):
    md = []
    for b in blocks_:
        if b.kind == "h1":
            continue
        if b.kind in HEADINGS:
            md.append("#" * int(b.kind[1]) + " " + title_case(b.text).rstrip("."))
        elif b.kind == "title":
            md.append("#" * b.level + " " + title_case(b.text).rstrip("."))
            if b.cr:
                md.append("**" + b.cr + "**")
        elif b.kind == "section":
            md.append("#" * b.level + " " + title_case(b.text))
        elif b.kind == "ttitle":
            md.append("**" + title_case(b.text) + "**")
        elif b.kind == "table":
            if b.text:
                md.append("**" + title_case(b.text) + "**")
            md.append(table_md(b.rows))
        elif b.kind == "abilities":
            values = b.rows + [""] * (6 - len(b.rows))
            md.append(table_md([["STR", "DEX", "CON", "INT", "WIS", "CHA"], values]))
        elif b.kind == "bullet":
            md.append("- " + b.text)
        else:
            md.append(b.text)
    out = []
    for i, chunk in enumerate(md):
        if i and chunk.startswith("- ") and md[i - 1].startswith("- "):
            out.append("\n" + chunk)
        else:
            out.append(("\n\n" if i else "") + chunk)
    text = "".join(out).strip() + "\n"
    text = re.sub(r"\*\*\*[ \t]*\*\*\*", " ", text)
    text = re.sub(r"\*\*[ \t]*\*\*", " ", text)
    text = re.sub(r"(?<=[\w,.’])\* \*(?=[\w’“])", " ", text)
    text = re.sub(r":\*\*(?=\S)", ":** ", text)
    # a stat block's AC and Initiative, printed side by side: a line each, as in every other block
    text = re.sub(r"^(\*\*AC\*\* [^*\n]+?) (\*\*Initiative\*\*)", r"\1\n\n\2", text, flags=re.M)
    return re.sub(r"(?<=\S) {2,}(?=\S)", " ", text)
