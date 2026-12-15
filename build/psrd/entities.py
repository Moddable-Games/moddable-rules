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
