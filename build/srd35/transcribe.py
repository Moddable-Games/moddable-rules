#!/usr/bin/env python3
"""Transcribe the System Reference Document v3.5 into the srd-35 hub.

Source: Wizards of the Coast's RTF files (the srd35 download, 86 files,
2003). WotC's own download page is gone; the same files survive in several
unrelated GitHub repositories (PCGen's pcgen-deprecated, afstanton/srds,
AnthologyDigital/OGC), byte-identical to each other. build/srd35/sources.json
records every file's git blob hash, so a later run can prove it read the same
bytes.

    python3 build/srd35/transcribe.py <folder of the 86 .rtf files>

macOS textutil turns each RTF into HTML. The RTFs carry heading levels as
font sizes, not styles, so a paragraph's size decides its heading level.
Layout changes only, with three exceptions, all printed and listed on the
hub: Product Identity named in the source (see SUBSTITUTIONS).
"""

import hashlib
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build" / "psrd"))
sys.path.insert(0, str(ROOT / "build" / "srd"))
from html_to_md import html_to_md  # noqa: E402
from markup import tidy_markdown  # noqa: E402
sys.path.insert(0, str(ROOT / "build" / "srd35"))
from data import write_data  # noqa: E402

HUB = ROOT / "games" / "srd-35"

# (file, slug, title, section) in reading order. Section groups the hub's list.
PAGES = [
    ("Basics", "the-basics", "The Basics", "Characters"),
    ("Races", "races", "Races", "Characters"),
    ("ClassesI", "classes-i", "Classes I", "Characters"),
    ("ClassesII", "classes-ii", "Classes II", "Characters"),
    ("SkillsI", "skills-i", "Skills I", "Characters"),
    ("SkillsII", "skills-ii", "Skills II", "Characters"),
    ("Feats", "feats", "Feats", "Characters"),
    ("Description", "description", "Description", "Characters"),
    ("Equipment", "equipment", "Equipment", "Characters"),
    ("SpecialMaterials", "special-materials", "Special Materials", "Characters"),
    ("NPCClasses", "npc-classes", "NPC Classes", "Characters"),
    ("PrestigeClasses", "prestige-classes", "Prestige Classes", "Characters"),
    ("CombatI", "combat-i", "Combat I", "Playing the Game"),
    ("CombatII", "combat-ii", "Combat II", "Playing the Game"),
    ("CarryingandExploration", "carrying-and-exploration", "Carrying and Exploration", "Playing the Game"),
    ("AbilitiesandConditions", "abilities-and-conditions", "Special Abilities and Conditions", "Playing the Game"),
    ("WildernessandEnvironment", "wilderness-and-environment", "Wilderness and Environment", "Playing the Game"),
    ("Traps", "traps", "Traps", "Playing the Game"),
    ("Planes", "planes", "Planes", "Playing the Game"),
    ("Treasure", "treasure", "Treasure", "Playing the Game"),
    ("MagicOverview", "magic-overview", "Magic Overview", "Magic"),
    ("SpellListI", "spell-list-i", "Spell Lists I", "Magic"),
    ("SpellListII", "spell-list-ii", "Spell Lists II", "Magic"),
    ("SpellsA-B", "spells-a-b", "Spells A–B", "Magic"),
    ("SpellsC", "spells-c", "Spells C", "Magic"),
    ("SpellsD-E", "spells-d-e", "Spells D–E", "Magic"),
    ("SpellsF-G", "spells-f-g", "Spells F–G", "Magic"),
    ("SpellsH-L", "spells-h-l", "Spells H–L", "Magic"),
    ("SpellsM-O", "spells-m-o", "Spells M–O", "Magic"),
    ("SpellsP-R", "spells-p-r", "Spells P–R", "Magic"),
    ("SpellsS", "spells-s", "Spells S", "Magic"),
    ("SpellsT-Z", "spells-t-z", "Spells T–Z", "Magic"),
    ("MagicItemsI", "magic-items-i", "Magic Items I: Basics and Creation", "Magic Items"),
    ("MagicItemsII", "magic-items-ii", "Magic Items II: Armor and Weapons", "Magic Items"),
    ("MagicItemsIII", "magic-items-iii", "Magic Items III: Potions, Rings and Rods", "Magic Items"),
    ("MagicItemsIV", "magic-items-iv", "Magic Items IV: Scrolls, Staffs and Wands", "Magic Items"),
    ("MagicItemsV", "magic-items-v", "Magic Items V: Wondrous Items", "Magic Items"),
    ("MagicItemsVI", "magic-items-vi", "Magic Items VI: Intelligent, Cursed and Artifacts", "Magic Items"),
    ("MonstersIntro-A", "monsters-intro-a", "Monsters: Introduction and A", "Monsters"),
    ("MonstersB-C", "monsters-b-c", "Monsters B–C", "Monsters"),
    ("MonstersD-De", "monsters-d-de", "Monsters D–De", "Monsters"),
    ("MonstersDi-Do", "monsters-di-do", "Monsters Di–Do", "Monsters"),
    ("MonstersDr-Dw", "monsters-dr-dw", "Monsters Dr–Dw", "Monsters"),
    ("MonstersE-F", "monsters-e-f", "Monsters E–F", "Monsters"),
    ("MonstersG", "monsters-g", "Monsters G", "Monsters"),
    ("MonstersH-I", "monsters-h-i", "Monsters H–I", "Monsters"),
    ("MonstersK-L", "monsters-k-l", "Monsters K–L", "Monsters"),
    ("MonstersM-N", "monsters-m-n", "Monsters M–N", "Monsters"),
    ("MonstersO-R", "monsters-o-r", "Monsters O–R", "Monsters"),
    ("MonstersS", "monsters-s", "Monsters S", "Monsters"),
    ("MonstersT-Z", "monsters-t-z", "Monsters T–Z", "Monsters"),
    ("MonstersAnimals", "monsters-animals", "Animals", "Monsters"),
    ("MonstersVermin", "monsters-vermin", "Vermin", "Monsters"),
    ("TypesSubtypesAbilities", "types-subtypes-abilities", "Types, Subtypes and Special Abilities", "Monsters"),
    ("Improving Monsters", "improving-monsters", "Improving Monsters", "Monsters"),
    ("MonsterFeats", "monster-feats", "Monster Feats", "Monsters"),
    ("MonstersasRaces", "monsters-as-races", "Monsters as Races", "Monsters"),
    ("PsionicRaces", "psionic-races", "Psionic Races", "Psionics"),
    ("PsionicClasses", "psionic-classes", "Psionic Classes", "Psionics"),
    ("PsionicSkills", "psionic-skills", "Psionic Skills", "Psionics"),
    ("PsionicsFeats", "psionic-feats", "Psionic Feats", "Psionics"),
    ("PowersOverview", "psionic-powers-overview", "Psionic Powers Overview", "Psionics"),
    ("PowerList", "psionic-power-list", "Psionic Power Lists", "Psionics"),
    ("PsionicPowersA-C", "psionic-powers-a-c", "Psionic Powers A–C", "Psionics"),
    ("PsionicPowersD-F", "psionic-powers-d-f", "Psionic Powers D–F", "Psionics"),
    ("PsionicPowersG-P", "psionic-powers-g-p", "Psionic Powers G–P", "Psionics"),
    ("PsionicPowersQ-W", "psionic-powers-q-w", "Psionic Powers Q–W", "Psionics"),
    ("PsionicItems", "psionic-items", "Psionic Items", "Psionics"),
    ("PsionicMonsters", "psionic-monsters", "Psionic Monsters", "Psionics"),
    ("PsionicSpells", "psionic-spells", "Psionic Spells", "Psionics"),
    ("EpicLevelBasics", "epic-level-basics", "Epic Level Basics", "Epic"),
    ("EpicClasses", "epic-classes", "Epic Classes", "Epic"),
    ("EpicPrestigeClasses", "epic-prestige-classes", "Epic Prestige Classes", "Epic"),
    ("EpicSkills", "epic-skills", "Epic Skills", "Epic"),
    ("EpicFeats", "epic-feats", "Epic Feats", "Epic"),
    ("EpicSpells", "epic-spells", "Epic Spells", "Epic"),
    ("EpicMagicItems1", "epic-magic-items-i", "Epic Magic Items I", "Epic"),
    ("EpicMagicItems2", "epic-magic-items-ii", "Epic Magic Items II", "Epic"),
    ("EpicMonsters(A-E)", "epic-monsters-a-e", "Epic Monsters A–E", "Epic"),
    ("EpicMonsters(G-W)", "epic-monsters-g-w", "Epic Monsters G–W", "Epic"),
    ("EpicObstacles", "epic-obstacles", "Epic Obstacles", "Epic"),
    ("DivineRanksandPowers", "divine-ranks-and-powers", "Divine Ranks and Powers", "Divine"),
    ("DivineAbilitiesandFeats", "divine-abilities-and-feats", "Divine Abilities and Feats", "Divine"),
    ("DivineDomainsandSpells", "divine-domains-and-spells", "Divine Domains and Spells", "Divine"),
    ("DivineMinions", "divine-minions", "Divine Minions", "Divine"),
    ("Legal", "legal-information", "Legal Information", "Legal"),
]

# Product Identity the source names despite its own notice, each replaced
# with the SRD's own wording for the same thing.
SUBSTITUTIONS = {
    "MonstersB-C": [("Ever-Changing Chaos of Limbo", "A chaotic-aligned plane")],
    "MonstersS": [("(after that, refer to the drowning rules on page 304 of the <i>Dungeon Master ’s Guide</i>)",
                   "(after that, refer to the drowning rules)")],
    "PsionicPowersD-F": [("(see page 307 of the <i>Player’s Handbook</i>)", "(see Disabled under Conditions)")],
}

# A line the source breaks in two paragraphs mid-word.
MARKUP_FIXES = {
    "PsionicPowersG-P": [('[Mind-</p>\n<p class="p1">Affecting]', "[Mind-Affecting]")],
}

OGC_NOTICE = "This material is Open Game Content, and is licensed for public use under the terms of the Open Game License v1.0a."

SMALL_WORDS = {"a", "an", "and", "as", "at", "by", "for", "from", "in", "into", "of", "on", "or", "the", "to", "vs", "with"}
ACRONYMS = {"AC", "XP", "HP", "DC", "NPC", "NPCS", "CR", "SR", "PC", "PCS", "EL", "DR", "II", "III", "IV", "VI", "GP"}


def title_case(text):
    """Headings set in capitals in the source read in title case; mixed-case headings are left alone."""
    if re.search(r"[a-z]", text):
        return text
    words = re.split(r"(\s+|-|/|\(|,|\.)", text)
    out = []
    for i, word in enumerate(words):
        bare = word.strip("[]():,.")
        if not bare or not bare[0].isalpha():
            out.append(word)
        elif bare.upper() in ACRONYMS:
            out.append(word)
        elif i and bare.lower() in SMALL_WORDS:
            out.append(word.lower())
        else:
            out.append(re.sub(r"[A-Z][A-Z’']*", lambda m: m.group(0)[0] + m.group(0)[1:].lower(), word, count=1))
    return "".join(out)


def rtf_to_html(rtf):
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "page.html"
        subprocess.run(["textutil", "-convert", "html", "-output", str(out), str(rtf)], check=True)
        return out.read_text(encoding="utf-8")


def capitals_subhead(text):
    """A short body-size line set wholly in capitals ("FAMILIARS") is a subhead in the source."""
    letters = re.sub(r"[^A-Za-z]", "", text)
    return 4 <= len(letters) and letters.isupper() and len(text) <= 60 and not text.endswith(".")


def heading_level(size):
    """Font size (px) to markdown level. The page title is ##, so the source's 18px chapter heads are ## too."""
    if size >= 18:
        return 2
    if size >= 12:
        return 3
    if size >= 11:
        return 4
    if size >= 10.5:
        return 5
    return 0


def lift_table_titles(fragment):
    """A table's title sits in a one-cell first row; it becomes a bold caption above the table."""
    return re.sub(r"<table[^>]*>\s*<tbody>\s*<tr>\s*(<td[^>]*>(?:(?!</td>).)*</td>)\s*</tr>", lift_check, fragment, flags=re.S)


def lift_check(match):
    """Only a single-cell row that names a table is a title row."""
    cell = match.group(1)
    title = html.unescape(re.sub(r"<[^>]+>", "", cell)).strip()
    if not title.startswith("Table"):
        return match.group(0)
    return f"<p><b>{html.escape(title, quote=False)}</b></p>\n<table><tbody>"


def lift_span_sizes(body, sizes, span_sizes):
    """A short paragraph that opens in larger type ("<span 12px>AGILE </span>[GENERAL]") is a heading at that size.

    The paragraph is given a class carrying the span's size, so the heading pass sees it.
    """
    def lift(match):
        cls, span, opening, rest = match.groups()
        text = html.unescape(re.sub(r"<[^>]+>", "", opening + rest)).strip()
        size = span_sizes.get(span, 0)
        opening_text = html.unescape(re.sub(r"<[^>]+>", "", opening))
        if size < 10.5 or size <= sizes[cls] or len(text) > 90 or len(re.findall(r"[A-Za-z]", opening_text)) < 2:
            return match.group(0)
        sizes[f"span-{span}"] = size
        return f'<p class="span-{span}">{opening}{rest}</p>'
    pattern = r'<p class="(p\d+)"><span class="(s\d+)">((?:(?!</span>).)*)</span>((?:(?!</p>).)*)</p>'
    return re.sub(pattern, lift, body, flags=re.S)


def symbol_font_characters(body, file):
    """Characters typed in Word's Symbol font arrive as U+F0xx; the low byte is the Latin-1 character meant.

    The SRD uses three: U+F020 (space), U+F028 "(" and U+F0D7 "×" (a critical multiplier, "1d8+3/×3").
    """
    found = re.findall(r"[\uf000-\uf0ff]", body)
    if found:
        print(f"  {file}: {len(found)} Symbol-font characters read as Latin-1")
    return re.sub(r"[\uf000-\uf0ff]", lambda m: chr(ord(m.group(0)) - 0xF000), body)


def unbold_table_headers(md):
    """A table's header row is bold already; bold typed inside its cells would only darken it."""
    return re.sub(r"(?m)^(\|.*\|)\n(?=\|[-| ]+\|$)", lambda m: m.group(1).replace("**", "") + "\n", md)


def drop_empty_inline(fragment):
    """Empty <b></b>, <i></i>, <sup></sup> (Word leaves many) go; bold around a footnote mark goes; emphasis ends at a word end."""
    previous = None
    while previous != fragment:
        previous = fragment
        fragment = re.sub(r"<(b|i|sup|sub)>(\s*)</\1>", r"\2", fragment)
        fragment = re.sub(r"</(b|i)>(\s*)<\1>", r"\2", fragment)
        fragment = re.sub(r"<(b|i)>(<sup>[^<]*</sup>)</\1>", r"\2", fragment)
    # Word often ends italic a letter or two before the word does ("longbo</i>w"): finish the word first.
    return re.sub(r"([A-Za-z])</(b|i)>([A-Za-z]+)", r"\1\3</\2>", fragment)


def body_html(page_html, file):
    """Clean HTML: headings from font sizes, spans and classes gone, notices dropped."""
    css = dict(re.findall(r"p\.(p\d+) \{([^}]*)\}", page_html))
    sizes = {cls: float(re.search(r"font: ([\d.]+)px", rule).group(1)) for cls, rule in css.items()}
    span_sizes = {cls: float(size) for cls, size in re.findall(r"span\.(s\d+) \{font: ([\d.]+)px", page_html)}
    body = page_html.split("<body>", 1)[1].rsplit("</body>", 1)[0]
    body = lift_span_sizes(body, sizes, span_sizes)
    for old, new in SUBSTITUTIONS.get(file, []):
        if old not in body:
            raise ValueError(f"{file}: substitution text not found: {old}")
        body = body.replace(old, new)
        print(f"  {file}: Product Identity replaced: {re.sub('<[^>]+>', '', old)!r} -> {new!r}")
    for old, new in MARKUP_FIXES.get(file, []):
        if old not in body:
            raise ValueError(f"{file}: markup fix not found: {old}")
        body = body.replace(old, new)
    body = symbol_font_characters(body, file)
    body = re.sub(r'<span class="Apple-converted-space">(.*?)</span>', r"\1", body)
    body = re.sub(r"</?span[^>]*>", "", body)
    body = drop_empty_inline(body)
    body = lift_table_titles(body)

    table_depth = 0
    out = []
    for token in re.split(r"(</?table[^>]*>|<p class=\"(?:p|span-s)\d+\">.*?</p>)", body, flags=re.S):
        if token.startswith("<table"):
            table_depth += 1
        elif token.startswith("</table"):
            table_depth -= 1
        match = re.match(r'<p class="((?:p|span-s)\d+)">(.*?)</p>', token, re.S)
        if not match:
            out.append(token)
            continue
        inner = match.group(2)
        text = html.unescape(re.sub(r"<[^>]+>", "", inner)).replace("\u00a0", " ").strip()
        if not text or text == OGC_NOTICE:
            continue
        level = 0 if table_depth or file == "Legal" else heading_level(sizes[match.group(1)])
        if not level and not table_depth and file != "Legal" and capitals_subhead(text):
            level = 4
        if level:
            text = re.sub(r"\s+", " ", text)
            out.append(f"<p>{'#' * level} {html.escape(title_case(text), quote=False)}</p>")
        elif not table_depth and text.startswith("•"):
            out.append(f"<li>{drop_bullet(inner)}</li>")
        else:
            out.append(f"<p>{inner}</p>")
    return wrap_lists("".join(out))


def drop_bullet(inner):
    """The typed "•" goes (keeping any tag it sits inside); the list marker replaces it."""
    return re.sub(r"\u2022\s*", "", inner, count=1)


def wrap_lists(fragment):
    """Runs of bullet items (the source types a "•" in each paragraph) become one list."""
    return re.sub(r"((?:<li>.*?</li>)+)", r"<ul>\1</ul>", fragment, flags=re.S)


def page_markdown(slug, title, body):
    md = unbold_table_headers(tidy_markdown(html_to_md(body)))
    md = re.sub(r"\A\s*## [^\n]*\n", "", md)  # the source's own chapter head; the page title replaces it
    return f"""---
title: "{title}"
slug: "{slug}"
parent: srd-35
published: true
---

## {title}

{md.strip()}
"""


def git_blob_hash(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def main():
    folder = Path(sys.argv[1])
    out = HUB / "content" / "rules"
    out.mkdir(parents=True, exist_ok=True)
    sources = {}
    pages = {}
    for file, slug, title, _ in PAGES:
        rtf = folder / f"{file}.rtf"
        data = rtf.read_bytes()
        sources[file] = {"slug": slug, "git_blob": git_blob_hash(data), "sha256": hashlib.sha256(data).hexdigest()}
        md = page_markdown(slug, title, body_html(rtf_to_html(rtf), file))
        (out / f"{slug}.md").write_text(md, encoding="utf-8")
        pages[slug] = md
        print(f"  {slug:32} {len(md.split()):7} words")
    write_data(HUB, pages)
    (ROOT / "build" / "srd35" / "sources.json").write_text(json.dumps(sources, indent=2) + "\n", encoding="utf-8")
    return pages


if __name__ == "__main__":
    main()
