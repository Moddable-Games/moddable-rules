#!/usr/bin/env python3
"""
Generate the Pathfinder 1e OGL appendix from PSRD-Data's book-ogl.db.

The licence text and every Section 15 copyright notice are copied from the
database, never retyped, so the notices stay exact (OGL Section 6).

Usage:
  python3 build/gen-psrd-ogl.py <path/to/PSRD-Data/book-ogl.db> <section-15-title> [...]

Each extra argument is the exact Section 15 line our own hub adds, e.g.
  "Moddable Rules: Pathfinder 1st Edition. (c) 2026, Moddable.Games."

Source: devonjones/PSRD-Data at 76ea4784604145ba3dea40eb56f83bb904759467.
"""

import html
import re
import sqlite3
import sys

OUTPUT = "games/pathfinder-1e/content/rules/appendix-ogl.md"

# Rows 139-140 are the PSRD app's own Community Use notice, not Section 15.
NOT_SECTION_15 = {"Community Use License"}


def plain(fragment):
    """Strip tags and decode entities from one HTML fragment."""
    text = re.sub(r"<[^>]+>", "", fragment or "")
    return html.unescape(text).strip()


def paragraphs(body):
    return [plain(p) for p in re.findall(r"<p>(.*?)</p>", body, re.S) if plain(p)]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    db = sqlite3.connect(sys.argv[1])
    own_notices = sys.argv[2:]
    rows = {sid: (name, body) for sid, name, body in
            db.execute("select section_id, name, body from sections")}

    product_identity = plain(rows[3][1])
    open_content = paragraphs(rows[4][1])

    # open_content: [declaration, title, preamble, "1. ...", ..., "15. COPYRIGHT NOTICE", first notice]
    declaration = open_content[0]
    preamble = open_content[2]
    clauses = [p for p in open_content if re.match(r"^\d+\. ", p)]
    first_notice = open_content[-1]

    notices = [first_notice]
    for sid in sorted(rows):
        name, body = rows[sid]
        if sid < 5 or name in NOT_SECTION_15:
            continue
        name, text = html.unescape(name), plain(body)
        # A few rows carry the whole notice in the name and an empty body.
        # Bodies usually open with "." or ", (c)"; otherwise a space is needed.
        if not text:
            notices.append(name)
        elif text[0] in ".,":
            notices.append(f"{name}{text}")
        else:
            notices.append(f"{name} {text}")
    notices.extend(own_notices)

    out = [
        "---",
        'title: "Appendix: Open Game License"',
        "slug: appendix-ogl",
        "parent: pathfinder-1e",
        "published: true",
        "---",
        "",
        "## Open Game Content",
        "",
        "The rules text and data on this hub are Open Game Content, used under the Open Game License "
        "Version 1.0a below. They are transcribed from the Pathfinder Roleplaying Game Reference "
        "Document via the PSRD-Data project. Navigation, page introductions and site furniture are "
        "not part of the Open Game Content. This material is not covered by the CC BY-SA 4.0 licence "
        "that applies to Moddable.Games' own rules.",
        "",
        "### Paizo's declarations",
        "",
        f"**Product Identity:** {product_identity}",
        "",
        f"**Open Content:** {declaration}",
        "",
        "## Open Game License Version 1.0a",
        "",
        preamble,
        "",
    ]
    for clause in clauses:
        number, _, rest = clause.partition(" ")
        heading, sep, text = rest.partition(": ")
        if sep:
            out += [f"**{number} {heading}:** {text}", ""]
        else:
            out += [f"**{number} {rest}**", ""]
    out += [f"- {n}" for n in notices]
    out.append("")

    with open(OUTPUT, "w") as f:
        f.write("\n".join(out))
    print(f"Wrote {OUTPUT}: {len(clauses)} clauses, {len(notices)} Section 15 notices")


if __name__ == "__main__":
    main()
