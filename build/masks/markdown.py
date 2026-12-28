"""Turn Masks' lines (layout.py) into markdown blocks.

Headings come from the font a line is set in, paragraphs from indentation and
vertical gaps, list items from the bullet or checkbox a line starts with.
Example text (the blue type that follows named characters through play) is left
out: those characters are fictional elements unique to Masks, which the book
keeps out of its Creative Commons grant.
"""

import re

from layout import BOLD, ITALIC, TITLE, ROLES

LABEL_ROW = re.compile(r"^(DANGER|FREAK|SAVIOR|SUPERIOR|MUNDANE)\s+[-+]?\d")

SMALL = {"a", "an", "and", "as", "at", "but", "by", "for", "from", "in", "into", "of",
         "on", "or", "the", "to", "vs", "with", "your"}
KEEP = {"GM": "GM", "GMS": "GMs", "PC": "PC", "PCS": "PCs", "NPC": "NPC", "NPCS": "NPCs",
        "PC-NPC-PC": "PC-NPC-PC", "VS": "vs", "VS.": "vs.", "MASKS": "Masks"}


def title_case(text):
    mixed = [w for w in text.split() if w != w.upper() and w.strip("“”\"'‘’(…:,.?!") not in KEEP.values()]
    if mixed:
        return text
    words = text.split()
    out = []
    for i, w in enumerate(words):
        bare = w.strip("“”\"'‘’(…:,.?!")
        if bare.upper() in KEEP:
            out.append(w.replace(bare, KEEP[bare.upper()]))
        elif i and bare.lower() in SMALL:
            out.append(w.lower())
        else:
            lower = w.lower()
            out.append(re.sub(r"[a-zà-ÿ]", lambda m: m.group(0).upper(), lower, count=1))
    return " ".join(out)


def styled(line):
    """A line's text with bold, italic and the book title marked up."""
    parts = []
    for f in line.frags:
        t = f.text
        if not t.strip():
            parts.append(t)
            continue
        lead, core, trail = re.match(r"^(\s*)(.*?)(\s*)$", t, re.S).groups()
        if f.font in TITLE:
            core = "*Masks*" if core.upper() == "MASKS" else core
        elif f.font in BOLD:
            core = f"**{core}**"
        elif f.font in ITALIC:
            core = f"*{core}*"
        parts.append(lead + core + trail)
    text = ""
    for part in parts:
        # runs in different fonts sometimes meet without the space between sentences
        if re.search(r"[a-z][.?!:]$", text) and re.match(r"[A-Z]", part):
            text += " "
        text += part
    return re.sub(r"\*\*\s*\*\*", " ", text).replace("****", "")


def join(a, b, words):
    """Join two lines of one paragraph. A line ending in a hyphen loses it when
    the joined word occurs elsewhere in the book without one."""
    a = a.rstrip()
    b = b.lstrip()
    m = re.search(r"([A-Za-z]+)-$", a)
    n = re.match(r"([A-Za-z]+)", b)
    if m and n and (m.group(1) + n.group(1)).lower() in words:
        return a[:-1] + b
    if a.endswith(("-", "—", "/")):
        return a + b
    return a + " " + b


class Block:
    def __init__(self, kind, text="", left=0, top=0, page=0):
        self.kind, self.text, self.left, self.top, self.page = kind, text, left, top, page
        self.last_left, self.last_top = left, top
        self.children = []   # sub-bullets and trailing text inside a list item


def label_starts(lines):
    """(page, top) of each label row on a playbook sheet -> its starting value,
    the one number in the row set in the highlight colour (font 49)."""
    starts = {}
    for ln in lines:
        for f in ln.frags:
            if f.font == "49":
                starts[(ln.page, f.top)] = f.text.strip()
    return starts


def blocks(lines, words, keep_examples=False):
    out = []
    cur = None
    starts = label_starts(lines)
    for ln in lines:
        name = [f for f in ln.frags if f.font == "48" and LABEL_ROW.match(f.text.strip() + " 0")]
        if name:
            ln.frags = [type(f)(f.top, f.left, f.width, f.font, f.text.split()[0]) for f in name]
        ln.frags = [f for f in ln.frags
                    if not (f.font in ("48", "49", "51") and re.fullmatch(r"[-+\d\s❑]*", f.text))]
        if not ln.frags:
            continue
        role = ln.role
        text = styled(ln)
        plain = ln.plain
        if role in ("folio", "empty", "toc") or not plain:
            continue
        if role == "example" and not keep_examples:
            cur = None
            continue
        label = LABEL_ROW.match(plain + " 0")
        if label and len(plain.split()) == 1:
            start = next((v for (pg, top), v in starts.items()
                          if pg == ln.page and abs(top - ln.top) <= 4), None)
            if cur is None or cur.kind != "labels":
                cur = Block("labels", "", ln.left, ln.top, ln.page)
                cur.rows = []
                out.append(cur)
            cur.rows.append((label.group(1).title(), start))
            cur.last_top = ln.top
            continue
        if plain.startswith("HERO NAME") or plain.startswith("REAL NAME"):
            continue
        if plain.replace("❑", "").strip() == "":
            continue
        gap = ln.top - cur.last_top if cur and ln.page == cur.page else 99
        if role in ("h2", "h3", "h4"):
            if cur and cur.kind == role and 0 < gap < 32:
                cur.text = cur.text + " " + plain
            else:
                cur = Block(role, plain, ln.left, ln.top, ln.page)
                out.append(cur)
            cur.last_top = ln.top
            if cur.text.upper().startswith("INSPIRATION"):
                # one source per line under "Inspiration for ..."
                out.append(Block("list-lines", "", ln.left, ln.top, ln.page))
                out[-1].rows = []
                cur = out[-1]
            continue
        body = text.lstrip("❑ ").strip()
        if plain.startswith("❑"):
            cur = Block("item", body, ln.left, ln.top, ln.page)
            out.append(cur)
            continue
        if cur and cur.kind == "list-lines" and gap < 30:
            cur.rows.append(body)
            cur.last_top = ln.top
            continue
        if plain.startswith("•"):
            cur = Block("bullet", body.lstrip("• ").strip(), ln.left, ln.top, ln.page)
            out.append(cur)
            continue
        if plain.startswith("- ") or plain.startswith("-  "):
            sub = re.sub(r"^-\s+", "", body)
            if cur and cur.kind in ("item", "bullet"):
                cur.children.append(["sub", sub])
                cur.last_top, cur.last_left = ln.top, ln.left
            else:
                cur = Block("bullet", sub, ln.left, ln.top, ln.page)
                out.append(cur)
            continue
        if cur and cur.kind in ("item", "bullet") and ln.left > cur.left + 4 and gap < 30:
            if cur.children:
                if cur.children[-1][0] == "tail":
                    cur.children[-1][1] = join(cur.children[-1][1], body, words)
                else:
                    cur.children.append(["tail", body])
            else:
                cur.text = join(cur.text, body, words)
            cur.last_top, cur.last_left = ln.top, ln.left
            continue
        if (cur and cur.kind == "para" and gap < 30 and ln.page == cur.page
                and ln.left <= cur.last_left + 10):
            cur.text = join(cur.text, body, words)
            cur.last_top, cur.last_left = ln.top, ln.left
            continue
        if cur and cur.kind == "para" and ln.page != cur.page and ln.left <= cur.last_left + 10 \
                and not cur.text.rstrip().endswith((".", "!", "?", "”", ":", ")")):
            # a paragraph running over a page break
            cur.text = join(cur.text, body, words)
            cur.page, cur.last_top, cur.last_left = ln.page, ln.top, ln.left
            continue
        cur = Block("para", body, ln.left, ln.top, ln.page)
        out.append(cur)
    return out


def render(blocks_, level_shift=0):
    md = []
    for b in blocks_:
        if b.kind in ("h2", "h3", "h4"):
            n = int(b.kind[1]) + level_shift
            md.append("#" * n + " " + title_case(b.text).rstrip("."))
        elif b.kind == "labels":
            md.append("| Label | Start |\n|---|---|\n" + "\n".join(f"| {n} | {v} |" for n, v in b.rows))
        elif b.kind == "list-lines":
            if b.rows:
                md.append("\n".join("- " + r for r in b.rows))
        elif b.kind in ("item", "bullet"):
            lines = ["- " + b.text]
            for kind, t in b.children:
                lines.append(("    - " if kind == "sub" else "\n    ") + t)
            md.append("\n".join(lines))
        else:
            md.append(b.text)
    # list items sit together; everything else is separated by a blank line
    out = []
    for i, chunk in enumerate(md):
        if i and chunk.startswith("- ") and md[i - 1].startswith("- "):
            out.append("\n" + chunk)
        else:
            out.append(("\n\n" if i else "") + chunk)
    text = "".join(out).strip() + "\n"
    text = re.sub(r"\*\*\s+\*\*", " ", text)
    text = re.sub(r"(?<=[\w,.’])\* \*(?=[\w’“])", " ", text)   # one italic phrase broken over two lines
    text = re.sub(r":\*\*\s+", ":** ", text)
    return re.sub(r"(?<=\S) {2,}(?=\S)", " ", text)
