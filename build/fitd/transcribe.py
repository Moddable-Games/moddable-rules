"""Transcribe the Blades in the Dark SRD into the forged-in-the-dark hub.

Source: the SRD pages of https://bladesinthedark.com/ (One Seven Design),
released under Creative Commons Attribution 3.0 Unported. The pages are
fetched by hand into one folder (`{slug}.html`, as saved from the site) and
this script reads only that folder:

    python3 build/fitd/transcribe.py <folder>

Each page's article body is converted to markdown with the same converter
the Pathfinder pipeline uses. Nothing is written that is not in the source:
the only changes are layout (headings shifted one level so the page title
sits above them, dot-rating graphics drawn as ● and ○, images left out
because the text beside each one states what it shows).
"""

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build" / "psrd"))
from html_to_md import html_to_md  # noqa: E402
from ingest import heading_anchors  # noqa: E402  (build/psrd/ingest.py: ids as js/build.mjs makes them)

GAME = ROOT / "games" / "forged-in-the-dark"
SOURCE_URL = "https://bladesinthedark.com"

# The SRD section of the site's menu, in its order: (slug, title).
PAGES = [
    ("basics", "The Basics"),
    ("core-system", "The Core System"),
    ("actions-attributes", "Actions & Attributes"),
    ("stress-trauma", "Stress & Trauma"),
    ("progress-clocks", "Progress Clocks"),
    ("action-roll", "Action Roll"),
    ("effect", "Effect"),
    ("setting-position-effect", "Setting Position & Effect"),
    ("consequences-harm", "Consequences & Harm"),
    ("resistance-armor", "Resistance & Armor"),
    ("fortune-roll", "Fortune Roll"),
    ("gathering-information", "Gathering Information"),
    ("coin-stash", "Coin & Stash"),
    ("faction-game", "The Faction Game"),
    ("advancement", "Advancement"),
    ("characters", "The Characters"),
    ("character-creation", "Character Creation"),
    ("character-playbook", "Character Playbook"),
    ("crew", "The Crew"),
    ("crew-playbook", "Crew Playbook"),
    ("score", "The Score"),
    ("planning-engagement", "Planning & Engagement"),
    ("teamwork", "Teamwork"),
    ("downtime", "Downtime"),
    ("payoff", "Payoff"),
    ("heat", "Heat"),
    ("entanglements", "Entanglements"),
    ("downtime-activities", "Downtime Activities"),
    ("vice", "Vice"),
    ("downtime-activities-play", "Downtime Activities in Play"),
    ("magnitude", "Magnitude"),
    ("rituals", "Rituals"),
    ("crafting", "Crafting"),
]


def article_body(page_html):
    """The page's own text: the article's body field, without the site's menus."""
    match = re.search(r'<article[^>]*>.*?<div class="text-long">(.*?)</div>\s*</div>\s*</article>', page_html, re.S)
    if not match:
        match = re.search(r'<div class="text-long">(.*)</article>', page_html, re.S)
    if not match:
        raise ValueError("no article body found")
    return match.group(1)


DOT_FILLED = '<i class="icon-circle filled">\u200c</i>'
DOT_EMPTY = '<i class="icon-circle">\u200c</i>'


def draw_dots(fragment):
    """Rating dots: the site draws them as icons; a row's dot cells become one cell of ● and ○."""
    fragment = fragment.replace(DOT_FILLED, "●").replace(DOT_EMPTY, "○")

    def merge(row):
        cells = re.findall(r"<td[^>]*>(.*?)</td>", row.group(0), re.S)
        dots = [c for c in cells if c.strip() in ("●", "○")]
        if not dots:
            return row.group(0)
        rest = [c for c in cells if c.strip() not in ("●", "○")]
        return "<tr><td>" + "".join(d.strip() for d in dots) + "</td>" + "".join(f"<td>{c}</td>" for c in rest) + "</tr>"

    return re.sub(r"<tr>.*?</tr>", merge, fragment, flags=re.S)


def fit_title_rows(fragment):
    """A table whose first row is one heading cell spanning more columns than the table has.

    The heading's colspan is cut to the table's real width. Where the next
    row is the table's column labels (every cell bold, as in Magnitude), the
    heading is written above the table and those labels become its header.
    """
    def fix(table):
        html = table.group(0)
        rows = re.findall(r"<tr>.*?</tr>", html, re.S)
        if not rows:
            return html
        title = re.fullmatch(r'<tr>\s*<th colspan="\d+">(.*?)</th>\s*</tr>', rows[0], re.S)
        if not title:
            return html
        widths = [len(re.findall(r"<t[dh][ >]", r)) for r in rows[1:]]
        width = max(widths) if widths else 1
        labels = re.findall(r"<td[^>]*>(.*?)</td>", rows[1], re.S) if len(rows) > 1 else []
        if labels and all(re.fullmatch(r"\s*<strong>[^<]*</strong>\s*", c) for c in labels):
            header = "<tr>" + "".join(f"<th>{re.sub(r'</?strong>', '', c).strip()}</th>" for c in labels) + "</tr>"
            body = html.replace(rows[0], "", 1).replace(rows[1], header, 1)
            return f"<p><strong>{title.group(1).strip()}</strong></p>" + body
        return html.replace(rows[0], f'<tr><th colspan="{width}">{title.group(1)}</th></tr>', 1)

    return re.sub(r"<table.*?</table>", fix, fragment, flags=re.S)


def mark_headings(fragment):
    """Site h2-h4 become markdown headings one level down (the page title is ##)."""
    def heading(match):
        level = int(match.group(1)) + 1
        text = re.sub(r"<[^>]+>", "", match.group(2)).replace("&nbsp;", " ").strip()
        return f"<p>{'#' * level} {text}</p>" if text else ""
    return re.sub(r"<h([234])[^>]*>(.*?)</h\1>", heading, fragment, flags=re.S)


def drop_images(fragment):
    """Images and figure wrappers go; a figure's caption stays as its own paragraph."""
    fragment = re.sub(r"<img[^>]*>", "", fragment)
    fragment = re.sub(r"</?figure[^>]*>", "", fragment)
    return re.sub(r"<figcaption>(.*?)</figcaption>", r"<p>\1</p>", fragment, flags=re.S)


# Heading tags the site's page gets wrong, put right before conversion (layout
# only; no words change). "Fortitude" is one of the sample special abilities,
# tagged as a page section, which would cut the list of abilities in two.
MARKUP_FIXES = {
    '<h2 id="fortitude">Fortitude</h2>': '<h3 id="fortitude">Fortitude</h3>',
}


def to_markdown(body):
    for wrong, right in MARKUP_FIXES.items():
        body = body.replace(wrong, right)
    body = drop_images(mark_headings(fit_title_rows(draw_dots(body))))
    md = html_to_md(body)
    md = md.replace("\u200c", "").replace("\u00ad", "").replace("\u00a0", " ")
    # A heading the converter emphasised ("### **Short description**") keeps its words only.
    md = re.sub(r"(?m)^(#{3,6}) \*\*(.*?)\*\*\s*$", r"\1 \2", md)
    # The converter escapes "#" at the start of a paragraph; headings marked above are real.
    md = re.sub(r"(?m)^\\(#{3,6} )", r"\1", md)
    return re.sub(r"\n{3,}", "\n\n", md).strip()


def page_markdown(slug, title, body):
    front = f'---\ntitle: "{title}"\nslug: {slug}\nparent: forged-in-the-dark\npublished: true\n---\n\n'
    return front + f"## {title}\n\n" + to_markdown(body) + "\n"


def headings_of(markdown):
    """The page's own section headings, for the hub's one-line summary of it."""
    return [h for h in re.findall(r"(?m)^### (.+)$", markdown)]


def write_pages(folder):
    """Every SRD page, plus a record of what was read (file hash per page)."""
    out = GAME / "content" / "rules"
    out.mkdir(parents=True, exist_ok=True)
    pages, sources = {}, {}
    for slug, title in PAGES:
        raw = (folder / f"{slug}.html").read_bytes()
        sources[slug] = {"url": f"{SOURCE_URL}/{slug}", "sha256": hashlib.sha256(raw).hexdigest()}
        markdown = page_markdown(slug, title, article_body(raw.decode("utf-8")))
        (out / f"{slug}.md").write_text(markdown, encoding="utf-8")
        pages[slug] = markdown
        print(f"  page {slug:28} {len(markdown):>7,} chars")
    return pages, sources


# --- Data files for tools --------------------------------------------------
# Every value below is read back out of the transcribed pages, so a data file
# can never say something its page does not.

LICENCE = "CC BY 3.0"
ATTRIBUTION = ("This work is based on Blades in the Dark (found at http://www.bladesinthedark.com/), "
               "product of One Seven Design, developed and authored by John Harper, and licensed for our use "
               "under the Creative Commons Attribution 3.0 Unported license (http://creativecommons.org/licenses/by/3.0/).")


def section(markdown, heading):
    """The text under a heading, up to the next heading of the same or a higher level."""
    match = re.search(rf"(?m)^(#+) {re.escape(heading)}\s*$", markdown)
    if not match:
        raise ValueError(f"heading not found: {heading}")
    level = len(match.group(1))
    rest = markdown[match.end():]
    end = re.search(rf"(?m)^#{{1,{level}}} ", rest)
    return rest[:end.start()] if end else rest


def subsections(markdown, heading):
    """(name, text) for each heading one level below `heading`, in order."""
    body = section(markdown, heading)
    # The highest level below the heading: a page may skip one (## then ####).
    levels = [len(h) for h in re.findall(r"(?m)^(#+) ", body)]
    if not levels:
        return []
    level = min(levels)
    parts = re.split(rf"(?m)^{'#' * level} (.+)$", body)
    return [(parts[i].strip(), parts[i + 1].strip()) for i in range(1, len(parts), 2)]


def named_items(text):
    """List items or paragraphs written "Name: text" (or "**Name:** text")."""
    items = []
    for line in text.splitlines():
        match = re.match(r"^(?:- )?(?:\*\*(.+?):\*\*|([A-Z][^:*]{1,40}):)\s+(.+)$", line.strip())
        if match:
            items.append(((match.group(1) or match.group(2)).strip(), match.group(3).strip()))
    return items


def anchor_for(pages, slug, heading):
    return heading_anchors(pages[slug])[heading][0]


def actions(pages):
    """The twelve actions: attribute from the rating tables, text from the Actions section."""
    md = pages["actions-attributes"]
    attribute_of = {}
    for attribute in ("Insight", "Prowess", "Resolve"):
        table = re.search(rf"(?m)^\| {attribute} \|.*\n\|[-| ]+\|\n((?:\|.*\|\n?)+)", md)
        for row in table.group(1).strip().splitlines():
            attribute_of[row.strip("| ").split("|")[-1].strip()] = attribute
    rows = []
    body = section(md, "Actions")
    for match in re.finditer(r"(?m)^When you (\w+), (.+)\n\n((?:> .*\n?)+)", body):
        name = match.group(1)
        examples = " ".join(line[2:].strip() for line in match.group(3).strip().splitlines()).strip("*")
        rows.append({"name": name, "attribute": attribute_of[name], "description": f"When you {name}, {match.group(2)}",
                     "examples": examples, "page": "actions-attributes", "anchor": anchor_for(pages, "actions-attributes", "Actions")})
    if len(rows) != 12 or set(attribute_of) != {r["name"] for r in rows}:
        raise ValueError(f"expected the 12 actions, read {len(rows)}")
    return rows


def headed_entries(pages, slug, heading, extra=None):
    """Each sub-heading under `heading` as {name, text, page, anchor}."""
    rows = []
    for name, text in subsections(pages[slug], heading):
        row = {"name": name, "text": text, "page": slug, "anchor": anchor_for(pages, slug, name)}
        rows.append({**row, **(extra or {})})
    return rows


def listed_entries(pages, slug, heading, extra=None, bullets_only=False):
    """Each "Name: text" item under `heading` as {name, text, page, anchor}.

    With bullets_only, only list items count (paragraphs below, such as a
    sub-section's claims, are left out).
    """
    anchor = anchor_for(pages, slug, heading)
    text = section(pages[slug], heading)
    if bullets_only:
        text = "\n".join(line for line in text.splitlines() if line.startswith("- "))
    return [{"name": n, "text": t, "page": slug, "anchor": anchor, **(extra or {})} for n, t in named_items(text)]



# Result lists (Critical / 6 / 4/5 / 1-3): where each starts, and its name.
# (id, name, page, the line or heading the list follows, how the pool is built)
ROLL_TABLES = [
    ("action-controlled", "Action Roll: Controlled", "action-roll", "**Controlled**", "Action roll from a controlled position"),
    ("action-risky", "Action Roll: Risky", "action-roll", "**Risky**", "Action roll from a risky position"),
    ("action-desperate", "Action Roll: Desperate", "action-roll", "**Desperate**", "Action roll from a desperate position"),
    ("fortune", "Fortune Roll", "fortune-roll", "#### Fortune Roll", "Fortune roll: 1d per trait rating"),
    ("engagement", "Engagement Roll", "planning-engagement", "**Engagement Roll**", "Engagement roll: 1d for sheer luck, plus or minus 1d per major advantage or disadvantage"),
    ("incarceration", "Incarceration Roll", "heat", "**Incarceration Roll**", "Incarceration roll: the crew's Tier as the dice pool"),
    ("acquire-asset", "Acquire Asset", "downtime-activities-play", "#### Acquire Asset", "Roll the crew's Tier; the result is the asset's quality"),
    ("long-term-project", "Long-Term Project", "downtime-activities-play", "**long-term project**", "Segments to mark on the project's clock"),
    ("reduce-heat", "Reduce Heat", "downtime-activities-play", "#### Reduce Heat", "Heat cleared by the action roll"),
    ("crafting", "Crafting Roll", "crafting", "#### Crafting Roll", "Crafting roll: 1d per Tinker action dot; the result is the item's quality"),
]
ROLL_TYPE = "dice pool: roll the dice and read the highest; two or more 6s are a critical. With zero dice, roll 2d6 and take the lowest (no critical)."
RESULT_RANGES = {"Critical": (6, 6), "6": (6, 6), "4/5": (4, 5), "1-3": (1, 3)}


def result_list(markdown, marker):
    """The first Critical / 6 / 4/5 / 1-3 list after the marker line."""
    start = markdown.find(marker)
    if start < 0:
        raise ValueError(f"marker not found: {marker}")
    items = re.findall(r"(?m)^- \*\*(Critical|6|4/5|1-3):\s*\*\*\s*(.+)$", markdown[start:])[:4]
    if [k for k, _ in items] != ["Critical", "6", "4/5", "1-3"]:
        raise ValueError(f"no complete result list after {marker}")
    return [{"min": RESULT_RANGES[k][0], "max": RESULT_RANGES[k][1], "critical": k == "Critical", "result": text.strip()}
            for k, text in items]


def oracle(name, usage, tables):
    return {"name": f"Forged in the Dark: {name}", "usage_note": usage, "game": "forged-in-the-dark",
            "licence": LICENCE, "attribution": ATTRIBUTION, "tables": tables}


def roll_results(pages):
    tables = [{"id": tid, "name": name, "section": usage, "roll_type": ROLL_TYPE, "page": slug,
               "entries": result_list(pages[slug], marker)} for tid, name, slug, marker, usage in ROLL_TABLES]
    return oracle("Roll Results", "What each result of the game's rolls means: action rolls by position, "
                  "fortune, engagement, incarceration, crafting and downtime rolls.", tables)


def entanglement_tables(pages):
    md = pages["entanglements"]
    tables = []
    for heat in ("Heat 0-3", "Heat 4-5", "Heat 6"):
        block = re.search(rf"(?m)^\| {heat} \|.*\n\|[-| ]+\|\n((?:\|.*\|\n?)+)", md).group(1)
        entries = []
        for row in block.strip().splitlines():
            roll, result = [c.strip() for c in row.strip("|").split("|")[:2]]
            low, high = (roll.split("-") + [roll])[:2]
            entries.append({"min": int(low), "max": int(high), "result": result})
        tables.append({"id": heat.lower().replace(" ", "-"), "name": f"Entanglements: {heat}", "section": "Entanglements",
                       "roll_type": "Roll dice equal to the crew's wanted level and read the highest; at wanted level 0, roll 2d6 and take the lowest.",
                       "page": "entanglements", "entries": entries})
    return oracle("Entanglements", "After payoff and heat, find the column for the crew's heat and roll to see which entanglement comes calling.", tables)


def data_files(pages):
    """{file: (array key, rows)} for every entity file."""
    claims = (listed_entries(pages, "crew-playbook", "Make a Claim Map for the Crew. Sample claims include:", {"kind": "crew"})
              + headed_entries(pages, "heat", "Prison claims", {"kind": "prison"}))
    return {
        "actions.json": ("actions", actions(pages)),
        "trauma-conditions.json": ("conditions", listed_entries(pages, "stress-trauma", "Trauma Conditions")),
        "vices.json": ("vices", listed_entries(pages, "character-creation", "Choose your vice")),
        "entanglements.json": ("entanglements", headed_entries(pages, "entanglements", "Entanglements")),
        "special-abilities.json": ("abilities", headed_entries(pages, "character-playbook", "Special abilities", {"kind": "character"})
                                   + headed_entries(pages, "crew-playbook", "Crew special abilities", {"kind": "crew"})),
        "crew-upgrades.json": ("upgrades", listed_entries(pages, "crew", "Crew upgrade Examples", {"kind": "general"}, True)
                               + listed_entries(pages, "crew-playbook", "Crew upgrades", {"kind": "crew type"}, True)),
        "claims.json": ("claims", claims),
        "downtime-activities.json": ("activities", headed_entries(pages, "downtime-activities", "Downtime Activities")),
    }


def main():
    folder = Path(sys.argv[1])
    pages, sources = write_pages(folder)
    data = GAME / "data"
    data.mkdir(exist_ok=True)
    for name, (key, rows) in data_files(pages).items():
        if not rows:
            raise ValueError(f"{name}: no rows read")
        doc = {"licence": LICENCE, "attribution": ATTRIBUTION, key: rows}
        (data / name).write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  data {name:28} {len(rows)} records")
    oracles = GAME / "oracles"
    oracles.mkdir(exist_ok=True)
    for name, doc in (("roll-results.json", roll_results(pages)), ("entanglements.json", entanglement_tables(pages))):
        (oracles / name).write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  oracles {name:25} {len(doc['tables'])} tables")
    (ROOT / "build" / "fitd" / "sources.json").write_text(json.dumps(sources, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
