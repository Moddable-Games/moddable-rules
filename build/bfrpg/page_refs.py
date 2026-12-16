"""Turn the rulebook's print page references ("see page 43") into links.

The words stay as printed; only "page 43" becomes a link. Where the page is
comes from the PDF of the same release, read line by line in book order.

A reference links, in this order of preference, to a heading on the page (or
the page before, when an entry starts at the foot of one) that the sentence
names in bold, or whose main name (before any comma or bracket) the sentence
uses; otherwise to the first heading on the page; otherwise to the last
heading before it.
"""

import re
import subprocess
from collections import Counter


def printed_pages(pdf):
    """{printed page number: [lines of the page]}.

    Most pages print their number as their last line; pages of art or full-page
    tables do not, so the offset between PDF position and printed number is
    taken from the pages that do (nearly all must agree: a few end with a number
    from a table) and used for every page.
    """
    text = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    sheets = [[line.strip() for line in page.split("\n") if line.strip()] for page in text.split("\f")]
    offsets = Counter(i - int(lines[-1]) for i, lines in enumerate(sheets) if lines and lines[-1].isdigit())
    (offset, agree), = offsets.most_common(1)
    if agree < 0.95 * sum(offsets.values()):
        raise ValueError(f"printed page numbers do not follow PDF order: offsets {dict(offsets)}")
    return {i - offset: lines for i, lines in enumerate(sheets) if i - offset >= 1}


def normalise(text):
    return re.sub(r"[^a-z0-9]+", " ", text.lower().replace("\\*", "")).strip()


LOOKAHEAD = 600  # lines (about six pages); a match further on is a different use of the same words


def place_headings(order, pages_md, printed, anchors_of):
    """[(printed page, page slug, heading, anchor)] in book order.

    The PDF's lines are read in order: a heading is placed on the next unused
    line that starts with its words (a heading is set on its own line; a spell
    heading carries its range after it). Two-column pages come out of the PDF
    in a different line order, so each search starts again from the top of the
    page where the last heading was found. A heading not found within
    LOOKAHEAD lines is left unplaced, so one miss cannot carry the rest away.
    """
    lines = [(n, normalise(line)) for n in sorted(printed) for line in printed[n]]
    page_start = {}
    for k, (n, _line) in enumerate(lines):
        page_start.setdefault(n, k)
    placed, cursor, taken = [], 0, set()
    for slug, _title in order:
        md = pages_md[slug]
        anchors = anchors_of(md)
        used = {}
        for heading in re.findall(r"(?m)^#{2,6} (.+)$", md):
            heading = heading.replace("\\*", "*").strip()
            index = used.get(heading, 0)
            used[heading] = index + 1
            key = normalise(heading)
            for k in range(cursor, min(cursor + LOOKAHEAD, len(lines))):
                number, line = lines[k]
                if k not in taken and key and (line == key or line.startswith(key + " ")):
                    taken.add(k)
                    cursor = page_start[number]  # columns: the next heading may come earlier in the page's text
                    placed.append((number, slug, heading, anchors[heading][index]))
                    break
    return placed


def link_page_refs(pages_md, order, pdf, anchors_of):
    """pages_md with every 'page N' made a link; returns (pages_md, count linked, [unlinked refs])."""
    printed = printed_pages(pdf)
    placed = place_headings(order, pages_md, printed, anchors_of)
    total = sum(len(re.findall(r"(?m)^#{2,6} ", md)) for md in pages_md.values())
    print(f"  headings placed on printed pages: {len(placed)} of {total}")

    def target(number, sentence):
        near = [p for p in placed if p[0] in (number, number - 1)]
        near.sort(key=lambda p: p[0] != number)  # the page itself before the one before it
        named = [normalise(b) for b in re.findall(r"\*\*([^*]+)\*\*", sentence)]
        for page, slug, heading, anchor in near:
            key = normalise(heading)
            if any(key in (n, n + "s") or key.startswith(n + " ") for n in named):
                return slug, anchor
        words = f" {normalise(sentence)} "
        mentioned = [p for p in near if f" {normalise(re.sub(r'[(,].*', '', p[2]))} " in words]
        if mentioned:
            page, slug, heading, anchor = max(mentioned, key=lambda p: len(re.sub(r"[(,].*", "", p[2])))
            return slug, anchor
        on_page = [p for p in placed if p[0] == number]
        if on_page:
            return on_page[0][1], on_page[0][3]
        before = [p for p in placed if p[0] < number]
        return (before[-1][1], before[-1][3]) if before else None

    linked, missed = 0, []
    out = {}
    for slug, md in pages_md.items():
        head, body = md.split("\n---\n", 1)

        def sentence_links(match):
            nonlocal linked
            sentence = match.group(0)

            def one(ref):
                nonlocal linked
                found = target(int(ref.group(2)), sentence)
                if not found:
                    missed.append(f"{slug}: {ref.group(0)}")
                    return ref.group(0)
                linked += 1
                page_slug, anchor = found
                href = f"#{anchor}" if page_slug == slug else f"../{page_slug}/#{anchor}"
                return f"[{ref.group(1)} {ref.group(2)}]({href})"
            return re.sub(r"\b(page) (\d+)\b", one, sentence)

        out[slug] = head + "\n---\n" + re.sub(r"[^.\n]*\bpage \d+\b[^.\n]*", sentence_links, body)
    return out, linked, missed
