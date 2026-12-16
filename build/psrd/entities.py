"""
Map PSRD entity records (spells, feats) onto the fields of the hub's shared
spells.json and feats.json, so records from every book read alike.

The spell mapping was checked against the 623 core spells already in
spells.json: levels, short_description and effects come out identical, and the
descriptions differ only where this converter is more faithful to the source
(a minus sign kept, no space before commas).
"""

import glob
import json
import os
import re

from html_to_md import decode, html_to_md
from render import excluded, scrub



def slug(name):
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def underscores(markdown):
    """spells.json writes italics as _x_; match it."""
    return re.sub(r"(?<![*\\])\*([^*]+?)\*(?!\*)", r"_\1_", markdown)


def load_records(source_root, book, folder):
    """Every record in a book's entity folder (subfolders included), by name."""
    paths = glob.glob(os.path.join(source_root, book, folder, "**", "*.json"), recursive=True)
    records = [scrub(json.load(open(p))) for p in paths]
    return sorted(records, key=lambda r: r["name"].lower())


def text_of(section):
    """A section's prose: its body, or the short 'description' some sections use."""
    if section.get("body"):
        return html_to_md(section["body"])
    return decode((section.get("description") or "").strip())


def spell_row(record):
    levels = record.get("levels") or []
    return {
        "name": record["name"],
        "school": record.get("school"),
        "subschool": record.get("subschool") or [],
        "descriptor": record.get("descriptor") or [],
        "levels": levels,
        "casting_time": record.get("casting_time"),
        "components": record.get("components") or [],
        "component_text": record.get("component_text"),
        "range": record.get("range"),
        "effects": {e["name"]: decode(e.get("text", "")) for e in record.get("effects") or []},
        "duration": record.get("duration"),
        "saving_throw": record.get("saving_throw"),
        "spell_resistance": record.get("spell_resistance"),
        "short_description": decode(record.get("description") or ""),
        "description": underscores(html_to_md(record.get("body") or "")),
        "source": record.get("source"),
        "min_level": min((l["level"] for l in levels), default=None),
    }


# Feat sections printed as labelled lines, and the field each becomes.
FEAT_PARTS = {
    "prerequisites": "prerequisites", "prerequisite": "prerequisites",
    "benefits": "benefit", "benefit": "benefit",
    "normal": "normal", "special": "special",
    "goal": "goal", "completion benefit": "completion_benefit",
}


def feat_row(record):
    row = {
        "index": slug(record["name"]),
        "name": record["name"],
        "type": ((record.get("feat_types") or {}).get("feat_type") or "").lower() or None,
        "description": decode((record.get("description") or "").strip()),
        "prerequisites": None,
        "benefit": None,
    }
    for section in record.get("sections") or []:
        field = FEAT_PARTS.get((section.get("name") or "").strip().lower())
        if not field:
            continue
        text = underscores(text_of(section)).strip()
        if field == "prerequisites":
            text = text.rstrip(".")
        row[field] = text or None
    row["source"] = record.get("source")
    return row


MAPPERS = {"spell": spell_row, "feat": feat_row}


def page_slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


ABILITY_LINE = re.compile(r"^[+-]\d+ (Strength|Dexterity|Constitution|Intelligence|Wisdom|Charisma)\b")


def paragraphs(markdown):
    return [p.strip() for p in markdown.split("\n\n") if p.strip()]


def race_row(record, page_prefix="arg-"):
    """A race in the shape of the core races already in races.json."""
    row = {"index": slug(record["name"]), "name": record["name"],
           "category": (record.get("subtype") or "").replace("_race", "") or None,
           "desc": paragraphs(underscores(html_to_md(record.get("body") or ""))),
           "traits": {}, "racial_traits": [], "alternate_racial_traits": []}
    for section in record.get("sections") or []:
        name = (section.get("name") or "").strip()
        if name == "Description":
            for part in section.get("sections") or []:
                row["traits"][slug(part["name"])] = underscores(text_of(part))
        elif name.endswith("Racial Traits") and name != "Alternate Racial Traits":
            for part in section.get("sections") or []:
                text = underscores(text_of(part))
                if ABILITY_LINE.match(part["name"]):
                    row["racial_traits"].append({"name": "Attributes", "desc": text, "modifier": part["name"]})
                else:
                    row["racial_traits"].append({"name": part["name"], "desc": text, "modifier": None})
        elif name == "Alternate Racial Traits":
            row["alternate_racial_traits"] = [p["name"] for p in section.get("sections") or []
                                              if p.get("type") == "racial_trait" and not excluded(name, p["name"])]
    row["description"] = row["desc"][0] if row["desc"] else None
    row["page"] = page_prefix + page_slug(record["name"])
    row["source"] = record.get("source")
    return row


def racial_trait_row(record, page_prefix="arg-"):
    """An alternate racial trait, linked to its race's page (named in its PSRD url)."""
    race = record["url"].split("/")[4]
    return {"index": slug(record["name"]), "name": record["name"], "category": race,
            "description": underscores(text_of(record)),
            "page": page_prefix + page_slug(race), "source": record.get("source")}


MAPPERS.update({"race": race_row, "racial_trait": racial_trait_row})


ABILITY_KEYS = (("strength", "str"), ("dexterity", "dex"), ("constitution", "con"),
                ("intelligence", "int"), ("wisdom", "wis"), ("charisma", "cha"))
# PSRD field -> monsters.json field, for plain text fields copied as they are.
CREATURE_FIELDS = {
    "creature_type": "creature_type", "creature_subtype": "creature_subtype", "cr": "cr", "xp": "xp",
    "mr": "mr", "alignment": "alignment", "size": "size", "init": "init", "senses": "senses",
    "aura": "aura", "languages": "languages", "ac": "ac", "hp": "hp", "defensive_abilities": "defensive_abilities",
    "dr": "dr", "immune": "immune", "resist": "resist", "sr": "sr", "weaknesses": "weaknesses",
    "speed": "speed", "melee": "melee", "ranged": "ranged", "space": "space", "reach": "reach",
    "special_attacks": "special_attacks", "base_attack": "base_attack", "cmb": "cmb", "cmd": "cmd",
    "feats": "feats", "skills": "skills", "racial_modifiers": "racial_modifiers",
    "special_qualities": "special_qualities", "super_race": "npc_class_levels", "combat_gear": "combat_gear",
    "other_gear": "other_gear", "gear": "gear", "boon": "boon", "environment": "environment",
    "organization": "organization", "treasure": "treasure",
}


def score(value):
    """An ability score as an int; "-" for none, as the Bestiary rows write it."""
    value = (value or "").strip()
    return int(value) if re.fullmatch(r"-?\d+", value) else "-"


def plain_marks(text):
    """Superscript marks (a cleric's domain spells' D) as "(D)", for data."""
    return re.sub(r"\s*<sup>([^<]+)</sup>", r" (\1)", text)


def creature_row(record):
    """A creature in the shape of the Bestiary records already in monsters.json."""
    from render import creature_spells, field_text
    if not (record.get("hp") or record.get("init")):
        return None   # a family's lead-in (age table, shared abilities), not a creature
    row = {"name": record["name"]}
    for source_key, key in CREATURE_FIELDS.items():
        if record.get(source_key):
            row[key] = underscores(field_text(record[source_key]))
    row["saving_throws"] = {"fort": record.get("fortitude"), "ref": record.get("reflex"), "will": record.get("will")}
    row["ability_scores"] = {short: score(record.get(long)) for long, short in ABILITY_KEYS}
    spells = creature_spells(record)
    if spells:
        row["spellcasting"] = [{"type": label.lower(), "text": plain_marks(underscores(text)).replace("  \n", "\n")}
                               for label, text in spells]
    if record.get("description"):
        row["description"] = decode(record["description"].strip())
    abilities, ecology = [], []
    for section in record.get("sections") or []:
        if section.get("subtype") == "special_abilities":
            for ability in section.get("sections") or []:
                kinds = (ability.get("ability_types") or {}).get("ability_type")
                abilities.append({"name": decode(ability["name"].strip()) if ability.get("name") else None,
                                  "type": kinds if isinstance(kinds, str) else ", ".join(kinds or []) or None,
                                  "description": underscores(html_to_md(ability.get("body") or ""))})
        elif not section.get("name") and section.get("body"):
            ecology.append(underscores(html_to_md(section["body"])))
    if abilities:
        row["special_abilities"] = abilities
    if ecology:
        row["ecology"] = "\n\n".join(ecology)
    row["source"] = record.get("source")
    return row


MAPPERS["creature"] = creature_row


# --- Classes: the shape of the core classes already in classes.json -------------------------
# Every field is read from the class's own record: hit die, skill ranks, and from the
# progression table, saves (+2 at 1st level is good, +0 poor) and base attack bonus
# progression (+20 at 20th level is full, +15 three-quarter, +10 half).

from html_to_md import parse_tables  # noqa: E402
from render import plain_text  # noqa: E402

BAB_AT_20 = {"+20": "full", "+15": "three-quarter", "+10": "half"}
SAVE_AT_1 = {"+2": "good", "+0": "poor"}


def walk(section):
    yield section
    for child in section.get("sections") or []:
        yield from walk(child)


def first_bonus(cell):
    """'+20/+15/+10/+5' -> '+20'."""
    return cell.split("/")[0].strip()


def hit_die(record):
    """The class record's hit_die field, or its "Hit Die" section ("d10.") where the field is missing."""
    text = record.get("hit_die")
    if not text:
        section = next((s for s in walk(record) if s.get("name") == "Hit Die"), None)
        text = plain_text(html_to_md(section.get("body") or "")) if section else ""
    found = re.match(r"\s*d(\d+)", text)
    if not found:
        raise ValueError(f"{record['name']}: no hit die")
    return int(found.group(1))


def class_row(record):
    """A 20-level class as a classes.json row; None for prestige classes and others without one."""
    table = None
    for section in walk(record):
        if section.get("type") == "table":
            for parsed in parse_tables(section.get("body") or ""):
                header = [h.lower() for h in parsed["header"]]
                if "base attack bonus" in header and "fort save" in header:
                    table = parsed
                    break
        if table:
            break
    ranks = next((s for s in walk(record) if (s.get("name") or "").lower() == "skill ranks per level"), None)
    if not table or not ranks:
        return None
    header = [h.lower() for h in table["header"]]
    levels = {row[0].strip(): row for row in table["rows"]}
    if "1st" not in levels or "20th" not in levels:
        return None
    first, last = levels["1st"], levels["20th"]

    def column(name):
        # Brawler and hunter tables say "Reflex Save" where the rest say "Ref Save"
        return header.index(name) if name in header else header.index(name.replace("ref ", "reflex "))

    ranks_match = re.match(r"\s*(\d+)", plain_text(html_to_md(ranks.get("body") or "")))
    bab = BAB_AT_20.get(first_bonus(last[column("base attack bonus")]))
    saves = {s: SAVE_AT_1.get(first[column(f"{s} save")].strip()) for s in ("fort", "ref", "will")}
    if not ranks_match or bab is None or None in saves.values():
        raise ValueError(f"{record['name']}: progression not recognised")
    prose = " ".join(plain_text(html_to_md(record.get("body") or "")).split())
    return {
        "index": slug(record["name"]),
        "name": record["name"],
        "hit_die": hit_die(record),
        "skill_ranks_per_level": int(ranks_match.group(1)),
        "bab_progression": bab,
        "fort_save": saves["fort"],
        "ref_save": saves["ref"],
        "will_save": saves["will"],
        "description": prose[:300],
        "source": record["source"],
    }


MAPPERS["class"] = class_row
