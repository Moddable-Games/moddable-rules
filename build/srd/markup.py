"""Layout helpers shared by the SRD transcribers (build/fitd, build/fatesrd).

Each changes layout only: no words of the source are added or removed.
"""

import re


def mark_headings(fragment, shift=1, levels="234"):
    """Source headings become markdown headings `shift` levels down.

    The page title is written as ##, so a source h2 becomes ### by default.
    The heading is emitted as a paragraph the markdown converter passes
    through; `unescape_headings` restores the '#' it escapes.
    """
    def heading(match):
        level = min(int(match.group(1)) + shift, 6)
        text = re.sub(r"<[^>]+>", "", match.group(2)).replace("&nbsp;", " ")
        text = re.sub(r"\s+", " ", text).strip()
        return f"<p>{'#' * level} {text}</p>" if text else ""
    return re.sub(rf"<h([{levels}])[^>]*>(.*?)</h\1>", heading, fragment, flags=re.S)


def drop_images(fragment):
    """Images and figure wrappers go; a figure's caption stays as its own paragraph."""
    fragment = re.sub(r"<img[^>]*>", "", fragment)
    fragment = re.sub(r"</?figure[^>]*>", "", fragment)
    return re.sub(r"<figcaption>(.*?)</figcaption>", r"<p>\1</p>", fragment, flags=re.S)


def tidy_markdown(md):
    """Invisible characters (and the export's object-replacement marks) out, headings un-escaped and un-emphasised, blank runs collapsed."""
    md = md.replace("\u200c", "").replace("\u200d", "").replace("\u00ad", "").replace("\ufffc", "").replace("\u00a0", " ")
    md = re.sub(r"(?m)^\\(#{3,6} )", r"\1", md)
    md = re.sub(r"(?m)^(#{3,6}) \*\*(.*?)\*\*\s*$", r"\1 \2", md)
    md = re.sub(r"(?m)^(#{3,6}) \*(.*?)\*\s*$", r"\1 \2", md)
    return re.sub(r"\n{3,}", "\n\n", md).strip()


def drop_trailing_breaks(fragment):
    """A <br> closing a list item or paragraph would end the block before its marker is written."""
    return re.sub(r"(?:<br\s*/?>\s*)+(</(?:li|p|h[1-6])>)", r"\1", fragment)


def drop_typed_list_numbers(fragment):
    """An <ol> whose items also type their own number ("1. Set the scene.") would print it twice.

    The typed number is dropped only where it equals the item's position, so
    the list's own numbering says exactly what the source says.
    """
    def fix(ol):
        items = re.findall(r"<li[^>]*>(.*?)</li>", ol.group(0), re.S)
        typed = [re.match(r"\s*(\d+)\.\s", re.sub(r"<[^>]+>", "", item)) for item in items]
        if not items or not all(t and int(t.group(1)) == n for n, t in enumerate(typed, 1)):
            return ol.group(0)
        return re.sub(r"(<li[^>]*>(?:\s*<[^/][^>]*>)*\s*)\d+\.\s", r"\1", ol.group(0))
    return re.sub(r"<ol[^>]*>.*?</ol>", fix, fragment, flags=re.S)


def unbold_table_headers(md):
    """A table's header row is bold already; bold typed inside its cells would only darken it."""
    return re.sub(r"(?m)^(\|.*\|)\n(?=\|[-| ]+\|$)", lambda m: m.group(1).replace("**", "") + "\n", md)
