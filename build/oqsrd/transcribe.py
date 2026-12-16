#!/usr/bin/env python3
"""Transcribe the official d100 fantasy System Resource Document into the d100-fantasy hub.

Source: the SRD's web pages at openquestrpg.com/srd (saved by hand or with a
plain download, one file per page, named by URL path with "/" as "__").
build/oqsrd/sources.json records every page's sha256.

    python3 build/oqsrd/transcribe.py <folder of saved SRD pages>

Licence: CC BY 4.0, with the publisher's additional requirements (see the
SRD's licensing page): text from the SRD only; the game's trademark appears
only in the attribution notice, never elsewhere; no logo; no reference to the
publisher's main rulebook. TRADEMARK_WORDING rewords the few sentences that
name the game, and a run fails if the name survives anywhere else.

Changes: layout (pages grouped by the SRD's sections, links between pages
pointed at this site), the trademark wording above, and the stray page-builder
codes one page carries.
"""

import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build" / "psrd"))
sys.path.insert(0, str(ROOT / "build" / "srd"))
sys.path.insert(0, str(ROOT / "build" / "oqsrd"))
from html_to_md import html_to_md  # noqa: E402
from markup import tidy_markdown, unbold_table_headers  # noqa: E402

HUB = ROOT / "games" / "d100-fantasy"
TRADEMARK = "OpenQuest"

# (saved file stem, folder, slug, title) in the SRD's own order. The section
# index pages that are only menus are left out; the Equipment one carries the
# currency rules, so it is kept.
PAGES = [
    ("characters__chracter-generation", "characters", "character-generation", "Character Generation"),
    ("characters__non-human-adventurers-optional", "characters", "non-human-adventurers", "Non-Human Adventurers (Optional)"),
    ("characters__ready-made-concepts", "characters", "ready-made-concepts", "Ready-Made Concepts"),
    ("characters__character-growth", "characters", "character-growth", "Character Growth"),
    ("skills__skill-rules", "skills", "skill-rules", "Skill Rules"),
    ("skills__difficulty", "skills", "difficulty", "Difficulty"),
    ("skills__skill-descriptions", "skills", "skill-descriptions", "Skill Descriptions"),
    ("equipment", "equipment", "equipment-lists", "Equipment Lists and Currency"),
    ("equipment__armour", "equipment", "armour", "Armour"),
    ("equipment__close-combat-weapons", "equipment", "close-combat-weapons", "Close Combat Weapons"),
    ("equipment__ranged-weapons", "equipment", "ranged-weapons", "Ranged Weapons"),
    ("equipment__other-equipment", "equipment", "other-equipment", "Other Equipment"),
    ("magic__personal-magic__personal-magic-rules", "magic", "personal-magic-rules", "Personal Magic Rules"),
    ("magic__personal-magic__shamanism", "magic", "shamanism", "Shamanism"),
    ("magic__personal-magic__the-wise", "magic", "the-wise", "The Wise"),
    ("magic__personal-magic__personal-magic-spells-a-to-d", "magic", "personal-magic-spells-a-to-d", "Personal Magic Spells A to D"),
    ("magic__personal-magic__personal-magic-spells-e-to-h", "magic", "personal-magic-spells-e-to-h", "Personal Magic Spells E to H"),
    ("magic__personal-magic__personal-magic-spells-i-to-l", "magic", "personal-magic-spells-i-to-l", "Personal Magic Spells I to L"),
    ("magic__personal-magic__personal-magic-spells-m-to-p", "magic", "personal-magic-spells-m-to-p", "Personal Magic Spells M to P"),
    ("magic__personal-magic__personal-magic-spells-q-to-t", "magic", "personal-magic-spells-q-to-t", "Personal Magic Spells Q to T"),
    ("magic__personal-magic__personal-magic-spells-u-to-z", "magic", "personal-magic-spells-u-to-z", "Personal Magic Spells U to Z"),
    ("magic__divine-magic__religons", "magic", "religions", "Religions"),
    ("magic__divine-magic__divine-magic-rules", "magic", "divine-magic-rules", "Divine Magic Rules"),
    ("magic__divine-magic__divine-magic-spells-a-to-d", "magic", "divine-magic-spells-a-to-d", "Divine Magic Spells A to D"),
    ("magic__divine-magic__divine-magic-spells-e-to-h", "magic", "divine-magic-spells-e-to-h", "Divine Magic Spells E to H"),
    ("magic__divine-magic__divine-magic-spells-i-to-l", "magic", "divine-magic-spells-i-to-l", "Divine Magic Spells I to L"),
    ("magic__divine-magic__divine-magic-spells-m-to-q", "magic", "divine-magic-spells-m-to-q", "Divine Magic Spells M to Q"),
    ("magic__divine-magic__divine-magic-spells-r-to-z", "magic", "divine-magic-spells-r-to-z", "Divine Magic Spells R to Z"),
    ("magic__sorcery__types-of-sorcerer", "magic", "types-of-sorcerer", "Types of Sorcerer"),
    ("magic__sorcery__sorcery-rules", "magic", "sorcery-rules", "Sorcery Rules"),
    ("magic__sorcery__sorcery-spells-a-to-d", "magic", "sorcery-spells-a-to-d", "Sorcery Spells A to D"),
    ("magic__sorcery__sorcery-spells-e-to-h", "magic", "sorcery-spells-e-to-l", "Sorcery Spells E to L"),
    ("magic__sorcery__sorcery-spells-m-to-q", "magic", "sorcery-spells-m-to-q", "Sorcery Spells M to Q"),
    ("magic__sorcery__sorcery-spells-r-to-z", "magic", "sorcery-spells-r-to-z", "Sorcery Spells R to Z"),
    ("combat__social-combat", "combat", "social-combat", "Social Combat"),
    ("combat__physical-combat", "combat", "physical-combat", "Physical Combat"),
    ("combat__combat-rules", "combat", "combat-rules", "Combat Rules"),
    ("combat__combat-actions-summary", "combat", "combat-actions-summary", "Combat Actions (Summary)"),
    ("combat__close-combat-actions", "combat", "close-combat-actions", "Close Combat Actions"),
    ("combat__movement-combat-actions", "combat", "movement-combat-actions", "Movement Combat Actions"),
    ("combat__other-actions", "combat", "other-actions", "Other Actions"),
    ("combat__defensive-reactions", "combat", "defensive-reactions", "Defensive Reactions"),
    ("combat__ranged-combat-actions", "combat", "ranged-combat-actions", "Ranged Combat Actions"),
    ("combat__unarmed-combat-actions", "combat", "unarmed-combat-actions", "Unarmed Combat Actions"),
    ("combat__special-combat-results", "combat", "special-combat-results", "Special Combat Results"),
    ("combat__special-combat-rules", "combat", "special-combat-rules", "Special Combat Rules"),
    ("combat__ending-the-combat", "combat", "ending-the-combat", "Ending the Combat"),
    ("combat__magical-combat", "combat", "magical-combat", "Magical Combat"),
    ("spot-rules__breaking-inanimate-objects", "spot-rules", "breaking-inanimate-objects", "Breaking Inanimate Objects"),
    ("spot-rules__burning", "spot-rules", "burning", "Burning"),
    ("spot-rules__disease", "spot-rules", "disease", "Disease"),
    ("spot-rules__encumbrance", "spot-rules", "encumbrance", "Encumbrance"),
    ("spot-rules__falling", "spot-rules", "falling", "Falling"),
    ("spot-rules__fatigue", "spot-rules", "fatigue", "Fatigue"),
    ("spot-rules__healing", "spot-rules", "healing", "Healing"),
    ("spot-rules__illumination-and-darkness", "spot-rules", "illumination-and-darkness", "Illumination and Darkness"),
    ("spot-rules__poison", "spot-rules", "poison", "Poison"),
    ("spot-rules__ships-and-sailing", "spot-rules", "ships-and-sailing", "Ships and Sailing"),
    ("spot-rules__suffocation", "spot-rules", "suffocation", "Suffocation"),
    ("spot-rules__travel", "spot-rules", "travel", "Travel"),
    ("loot", "loot", "loot", "Loot"),
    ("creatures__creature-format", "creatures", "creature-format", "Creature Format"),
    ("creatures__animal-list", "creatures", "animal-list", "Animal List"),
    ("creatures__creatures-a-to-c", "creatures", "creatures-a-to-c", "Creatures A to C"),
    ("creatures__creatures-d-to-f", "creatures", "creatures-d-to-f", "Creatures D to F"),
    ("creatures__creatures-g", "creatures", "creatures-g", "Creatures G"),
    ("creatures__creatures-h-to-m", "creatures", "creatures-h-to-m", "Creatures H to M"),
    ("creatures__creatures-n-to-t", "creatures", "creatures-n-to-t", "Creatures N to T"),
    ("creatures__creatures-s", "creatures", "creatures-s", "Creatures S"),
    ("creatures__creatures-u-to-x", "creatures", "creatures-u-to-x", "Creatures U to X"),
]

# Sentences that name the game: reworded so the trademark appears only in the attribution notice.
TRADEMARK_WORDING = {
    "characters__chracter-generation": [
        ("OpenQuest character generation is", "Character generation is"),
        ("commonly known as a ‘campaign’ or Saga as OpenQuest calls it", "commonly known as a ‘campaign’ or Saga as this game calls it"),
    ],
    "loot": [
        ("Most magic items in OpenQuest come", "Most magic items in this game come"),
        ("in play in a game of OpenQuest", "in play in a game"),
        ("skill in OpenQuest", "skill in this game"),
    ],
    "skills__skill-rules": [
        ("that does everything in OpenQuest", "that does everything in this game"),
    ],
}

# The Equipment page points at a chapter of the main rulebook, which the licence asks us not to refer to.
OTHER_FIXES = {
    "equipment": [("Encumbrance rules are given in The Quest chapter.", 'Encumbrance rules are given under <a href="https://openquestrpg.com/srd/spot-rules/encumbrance/">Encumbrance</a>.')],
}


def entry_content(page_html):
    match = re.search(r'<div class="entry-content[^"]*">(.*?)</div><!-- \.entry-content', page_html, re.S)
    if not match:
        raise ValueError("no entry-content block")
    body = match.group(1)
    body = re.sub(r"\[/?et_pb[^\]]*\]", "", body)  # page-builder codes left in one page's text
    body = re.sub(r"<p>(?:&nbsp;|\s|\u00a0)*</p>", "", body)
    # "<strong><em>Combat </em></strong>": spaces inside emphasis would leave stray asterisks
    previous = None
    while previous != body:
        previous = body
        body = re.sub(r"(\s|&nbsp;)+(</(?:em|strong|b|i)>)", r"\2 ", body)
    return body


def replace_all(body, pairs, stem):
    for old, new in pairs:
        if old not in body:
            raise ValueError(f"{stem}: expected text not found: {old!r}")
        body = body.replace(old, new)
    return body


def link_targets():
    """Last URL path segment on the SRD -> (folder, slug) here; the SRD's own links sometimes skip a level."""
    targets = {}
    for stem, folder, slug, _title in PAGES:
        targets[stem.split("__")[-1]] = (folder, slug)
    return targets


def relink(body, here_folder, targets):
    def one(match):
        url = match.group(1)
        segment = url.rstrip("/").split("/")[-1].split("#")[0]
        if segment in targets:
            folder, slug = targets[segment]
            return f'href="../../{folder}/{slug}/"'
        return f'href="{url}"'
    return re.sub(r'href="(https?://openquestrpg\.com/srd/[^"]*)"', one, body)


def shift_headings(body):
    """The page title is ##, so the page's highest heading level becomes ###."""
    levels = [int(level) for level in re.findall(r"<h([1-6])[\s>]", body)]
    if not levels:
        return body
    shift = 3 - min(levels)
    return re.sub(r"<(/?)h([1-6])([^>]*)>", lambda m: f"<{m.group(1)}h{min(int(m.group(2)) + shift, 6)}>", body)


def to_markdown(body):
    body = shift_headings(body)
    body = re.sub(r"<h([3-6])>(.*?)</h\1>",
                  lambda m: f"<p>{'#' * int(m.group(1))} {html.unescape(re.sub('<[^>]+>', '', m.group(2))).strip()}</p>",
                  body, flags=re.S)
    return unbold_table_headers(tidy_markdown(html_to_md(body)))


def main():
    folder = Path(sys.argv[1])
    targets = link_targets()
    pages, sources = {}, {}
    for stem, section, slug, title in PAGES:
        raw = (folder / f"{stem}.html").read_bytes()
        sources[stem] = hashlib.sha256(raw).hexdigest()
        body = entry_content(raw.decode("utf-8"))
        body = replace_all(body, TRADEMARK_WORDING.get(stem, []), stem)
        body = replace_all(body, OTHER_FIXES.get(stem, []), stem)
        body = relink(body, section, targets)
        md = to_markdown(body)
        if TRADEMARK in md:
            raise ValueError(f"{stem}: the trademark is still in the text")
        doc = f'---\ntitle: "{title}"\nslug: "{slug}"\nparent: d100-fantasy\npublished: true\n---\n\n## {title}\n\n{md.strip()}\n'
        pages[(section, slug)] = doc
    for (section, slug), doc in pages.items():
        out = HUB / "content" / section
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{slug}.md").write_text(doc, encoding="utf-8")
        print(f"  {section}/{slug:40} {len(doc.split()):6} words")
    (ROOT / "build" / "oqsrd" / "sources.json").write_text(json.dumps(sources, indent=2) + "\n", encoding="utf-8")
    return pages


if __name__ == "__main__":
    main()
