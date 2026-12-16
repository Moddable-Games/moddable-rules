"""
Render PSRD-Data section trees as rulebook markdown.

A PSRD chapter is a tree of sections. Each has a name, an HTML body, child
sections, and for typed records (items, traits, kingdom buildings, armies...)
a set of stat fields. Rules sections become headings and prose; typed records
become stat blocks in the order the book prints them.
"""

import re

from html_to_md import decode, html_to_md

# Fields that are structure, not statistics.
STRUCTURAL = {"name", "url", "source", "type", "subtype", "body", "sections", "abbrev",
              "misc", "description", "id", "image", "alt", "ability_types"}  # alt text names iconic characters

# How a stat field is labelled in a stat block. Unlisted fields are title-cased.
LABELS = {
    "cl": "CL", "bp": "BP", "lot": "Lots", "acr": "ACR", "dv": "DV", "om": "OM",
    "hp": "HP", "xp": "XP", "upgrade_to": "Upgrades to", "upgrade_from": "Upgrades from",
    "resource_create": "Create", "resource_limit": "Limit", "magic_items": "Magic Items",
    "caster_level": "Caster Level", "settlement_type": "Type", "base_value": "Base Value",
    "purchase_limit": "Purchase Limit", "minor_items": "Minor Items", "medium_items": "Medium Items",
    "major_items": "Major Items",
    "vehicle_type": "Type", "base_save": "Base Save", "maximum_speed": "Maximum Speed",
    "ramming_damage": "Ramming Damage", "driving_check": "Driving Check", "forward_facing": "Forward Facing",
    "driving_device": "Driving Device", "driving_space": "Driving Space", "cmb": "CMB", "cmd": "CMD", "ac": "AC",
    "cr": "CR", "trap_type": "Type", "disable_device": "Disable Device", "contracted": "Type",
    "initial_effect": "Initial Effect", "secondary_effect": "Secondary Effect",
    "hit_die": "Hit Die",
}

# The order fields appear in, per record type. Fields not listed follow, sorted.
FIELD_ORDER = {
    "item": ["aura", "cl", "slot", "price", "weight"],
    "kingdom_resource": ["bp", "lot", "kingdom", "discount", "limit", "upgrade_from",
                         "upgrade_to", "magic_items", "settlement", "special", "resource_limit"],
    "army": ["xp", "alignment", "size", "creature_type", "hp", "acr", "dv", "om",
             "tactics", "resources", "special", "speed", "consumption", "note"],
    "class": ["hit_die", "alignment"],
    "vehicle": ["size", "vehicle_type", "squares", "cost", "ac", "hardness", "hp", "base_save", "maximum_speed",
                "acceleration", "cmb", "cmd", "ramming_damage", "propulsion", "driving_check", "forward_facing",
                "driving_device", "driving_space", "decks", "crew", "weapons"],
    "haunt": ["cr", "xp", "alignment", "caster_level", "area", "notice", "hp", "weakness", "trigger",
              "reset", "effect", "destruction"],
    "settlement": ["alignment", "settlement_type", "corruption", "crime", "economy", "law", "lore", "society",
                   "qualities", "danger", "government", "population", "base_value", "purchase_limit",
                   "spellcasting", "minor_items", "medium_items", "major_items"],
    "trap": ["cr", "trap_type", "perception", "disable_device", "trigger", "duration",
             "reset", "effect"],
    "affliction": ["contracted", "save", "onset", "frequency", "initial_effect", "effect",
                   "secondary_effect", "cure", "cost"],
    "resource": ["earnings", "benefit", "create", "resource_create", "time", "size",
                 "rooms", "teams", "wage", "skills", "upgrade_from", "upgrade_to"],
}


# Section names left out of every page, record list and oracle: set per job,
# for content that is the publisher's Product Identity (OGL Section 7).
EXCLUDED = set()


# Set per job: leave out the named sample characters a stat block can carry
# (a name, a backstory, combat and roleplaying notes). Personal names are
# Product Identity in Paizo's declaration ("proper names (characters...)").
DROP_NAMED_CHARACTERS = False
CHARACTER_NOTES = {"Combat Encounters", "Roleplaying Suggestions", "Roleplaying Encounters"}


def named_character(section):
    """A titled section with no text of its own, holding only prose and character notes."""
    name = (section.get("name") or "").strip()
    children = section.get("sections") or []
    if not name or name in CHARACTER_NOTES or (section.get("body") or "").strip() or not children:
        return False
    return all(not (c.get("name") or "").strip() or c["name"].strip() in CHARACTER_NOTES for c in children)


def excluded(parent_name, child_name):
    """Excluded by name, or by "Parent > Child" where a name alone is ambiguous."""
    return child_name in EXCLUDED or f"{parent_name} > {child_name}" in EXCLUDED


def label(field):
    return LABELS.get(field, field.replace("_", " ").capitalize())


def stat_line(record):
    order = FIELD_ORDER.get(record.get("type"), [])
    fields = [f for f in order if record.get(f)]
    fields += sorted(f for f in record if f not in STRUCTURAL and f not in order and record.get(f))
    parts = []
    for field in fields:
        value = record[field]
        if isinstance(value, list):
            value = ", ".join(str(v) for v in value)
        value = str(value)
        parts.append(f"**{label(field)}** {html_to_md(value) if '<' in value else decode(value)}")
    return "; ".join(parts)


def scrub(node):
    """Clear the placeholder name "descriptor" PSRD-Data's conversion left where
    a section's real name was lost; the section then renders unnamed."""
    if isinstance(node, dict):
        if (node.get("name") or "").strip() == "descriptor":
            node["name"] = None
        for child in node.get("sections") or []:
            scrub(child)
    return node


GLUED_COST = re.compile(r"^([\d,.]+ gp|\+\d+ bonus)\s*(Craft\b.*)$", re.S)


def tidy_misc(misc):
    """A record's misc block with PSRD-Data's conversion slips repaired.

    Construction blocks sometimes arrive as {"descriptor": "1,750 gpCraft
    Wondrous Item, ...", "Cost": ""}: the book's "Craft Wondrous Item, ...;
    Cost 1,750 gp" with the label lost. They are split back into Cost and
    Requirements, the shape every other item has; "Cost Varies" becomes
    Cost: Varies, and empty placeholders are dropped. No words are added.
    """
    tidy = {}
    for group, entries in (misc or {}).items():
        if not isinstance(entries, dict):
            tidy[group] = entries
            continue
        fixed, requirements = {}, None
        for key, value in entries.items():
            value = str(value)
            glued = GLUED_COST.match(value.strip())
            if glued:
                value, requirements = glued.group(1), " ".join(glued.group(2).split())
            if key == "descriptor":
                if not value.strip():
                    continue   # an empty placeholder; other empty entries are flags and stay
                key, value = "Cost", value[len("Cost "):] if value.startswith("Cost ") else value
            if value.strip() or not fixed.get(key):
                fixed[key] = value   # the empty "Cost" beside a repaired descriptor never wins
        if requirements and "Requirements" not in fixed:
            fixed["Requirements"] = requirements
        if fixed or not entries:
            tidy[group] = fixed
    return tidy


def misc_lines(record):
    """PSRD keeps construction costs and the like in a nested 'misc' block."""
    lines = []
    for group, entries in tidy_misc(record.get("misc")).items():
        if isinstance(entries, dict):
            text = "; ".join(f"**{k}** {decode(str(v))}" for k, v in entries.items())
            lines.append(f"**{group}:** {text}")
        else:
            lines.append(f"**{group}** {decode(str(entries))}")
    return lines


def heading(level, text):
    # Some names carry the book's literal "*" marker (e.g. rogue talents that
    # work with sneak attack); escaped, it shows as printed.
    return f"{'#' * min(level, 6)} {decode(text).replace('*', chr(92) + '*')}"


def render_feat(feat, level):
    """A feat as the core feat pages print it: name, type, flavour, labelled lines."""
    out = [heading(level, feat["name"].strip())]
    feat_type = (feat.get("feat_types") or {}).get("feat_type")
    if feat_type:
        out.append(f"*{feat_type}*")
    if feat.get("description"):
        out.append(decode(feat["description"].strip()))
    for part in feat.get("sections") or []:
        name = (part.get("name") or "").strip()
        text = html_to_md(part["body"]) if part.get("body") else decode((part.get("description") or "").strip())
        if name and text:
            out.append(f"**{name}:** {text}")
        elif text:
            out.append(text)
    return "\n\n".join(out)


def render_spell(spell, level):
    """A spell with its stat block, as the books print it."""
    out = [heading(level, spell["name"].strip())]
    school = spell.get("school") or ""
    if spell.get("subschool"):
        school += f" ({', '.join(spell['subschool'])})"
    if spell.get("descriptor"):
        school += f" [{', '.join(spell['descriptor'])}]"
    levels = ", ".join(f"{l['class'].lower()} {l['level']}" for l in spell.get("levels") or [])
    lines = [f"**School** {school}" + (f"; **Level** {levels}" if levels else "")]
    for key, label_text in (("casting_time", "Casting Time"), ("component_text", "Components"), ("range", "Range")):
        if spell.get(key):
            lines.append(f"**{label_text}** {decode(spell[key])}")
    for effect in spell.get("effects") or []:
        lines.append(f"**{effect['name']}** {decode(effect.get('text', ''))}")
    if spell.get("duration"):
        lines.append(f"**Duration** {decode(spell['duration'])}")
    resist = [f"**{t}** {decode(spell[k])}" for k, t in (("saving_throw", "Saving Throw"),
                                                        ("spell_resistance", "Spell Resistance")) if spell.get(k)]
    if resist:
        lines.append("; ".join(resist))
    out.append("  \n".join(lines))
    if spell.get("body"):
        out.append(html_to_md(spell["body"]))
    for child in spell.get("sections") or []:
        out.append(render(child, level + 1))
    return "\n\n".join(o for o in out if o.strip())


def field_text(value):
    """A stat block field as markdown (some carry HTML, most are plain text)."""
    if value is None:
        return ""
    value = str(value)
    return html_to_md(value).replace("\n\n", "  \n") if "<" in value else decode(value)


def creature_spells(record):
    """[(label, markdown)] from PSRD's spells field: a list of {label: html}."""
    blocks = []
    for entry in record.get("spells") or []:
        for label, text in entry.items():
            body = html_to_md(text).replace("\n\n", "  \n")
            blocks.append((" ".join(w[:1].upper() + w[1:] for w in label.split(" ")).replace("-like", "-Like"), body))
    return blocks


def joined(record, pairs, sep="; "):
    """**Label** value pairs for the fields present, on one line."""
    parts = [f"**{label}** {field_text(record[key])}" for key, label in pairs if record.get(key)]
    return sep.join(parts)


ABILITY_TYPES = {"Extraordinary": "Ex", "Supernatural": "Su", "Spell-Like": "Sp"}


def render_creature(creature, level):
    """A creature's stat block, laid out as the bestiaries print it."""
    out = [heading(level, creature["name"].strip())]
    if creature.get("description"):
        out.append(f"*{decode(creature['description'].strip())}*")
    lines = [f"**{decode(creature['name'].strip())}** **CR {creature.get('cr', '—')}**"
             + (f"; **MR** {creature['mr']}" if creature.get("mr") else "")]
    if creature.get("xp"):
        lines.append(f"**XP** {creature['xp']}")
    if creature.get("super_race"):
        lines.append(decode(creature["super_race"]))
    kind = creature.get("creature_type", "").lower()
    if creature.get("creature_subtype"):
        kind += f" ({decode(creature['creature_subtype'])})"
    lines.append(" ".join(x for x in (creature.get("alignment"), creature.get("size"), kind) if x))
    first = joined(creature, (("init", "Init"), ("senses", "Senses")))
    if first:
        lines.append(first)
    if creature.get("aura"):
        lines.append(f"**Aura** {field_text(creature['aura'])}")
    out.append("  \n".join(lines))

    defense = [joined(creature, (("ac", "AC"),)), joined(creature, (("hp", "hp"),)),
               joined(creature, (("fortitude", "Fort"), ("reflex", "Ref"), ("will", "Will")), ", "),
               joined(creature, (("defensive_abilities", "Defensive Abilities"), ("dr", "DR"), ("immune", "Immune"),
                                 ("resist", "Resist"), ("sr", "SR"))),
               joined(creature, (("weaknesses", "Weaknesses"),))]
    offense = [joined(creature, (("speed", "Speed"),)), joined(creature, (("melee", "Melee"),)),
               joined(creature, (("ranged", "Ranged"),)),
               joined(creature, (("space", "Space"), ("reach", "Reach"))),
               joined(creature, (("special_attacks", "Special Attacks"),))]
    offense += [f"**{label}** {text}" for label, text in creature_spells(creature)]
    scores = ", ".join(f"**{abbr}** {creature.get(key) or '—'}" for key, abbr in (
        ("strength", "Str"), ("dexterity", "Dex"), ("constitution", "Con"),
        ("intelligence", "Int"), ("wisdom", "Wis"), ("charisma", "Cha")) if key in creature)
    statistics = [scores, joined(creature, (("base_attack", "Base Atk"), ("cmb", "CMB"), ("cmd", "CMD"))),
                  joined(creature, (("feats", "Feats"),)),
                  joined(creature, (("skills", "Skills"), ("racial_modifiers", "Racial Modifiers"))),
                  joined(creature, (("languages", "Languages"),)), joined(creature, (("special_qualities", "SQ"),)),
                  joined(creature, (("combat_gear", "Combat Gear"), ("other_gear", "Other Gear"), ("gear", "Gear")))]
    ecology = [joined(creature, ((k, k.capitalize()),)) for k in ("environment", "organization", "treasure")]
    for title, block in (("Defense", defense), ("Offense", offense), ("Statistics", statistics), ("Ecology", ecology)):
        block = [b for b in block if b]
        if block:
            out.append(f"**{title}**  \n" + "  \n".join(block))
    if creature.get("boon"):
        out.append(f"**Boon** {field_text(creature['boon'])}")
    out += creature_sections(creature, level)
    return "\n\n".join(o for o in out if o and o.strip())


def render_family(family, level):
    """A family's lead-in (dragon colour, elemental type): type, ecology and base statistics."""
    out = [heading(level, family["name"].strip())]
    if family.get("description"):
        out.append(f"*{decode(family['description'].strip())}*")
    kind = family.get("creature_type", "").lower()
    if family.get("creature_subtype"):
        kind += f" ({decode(family['creature_subtype'])})"
    lines = [" ".join(x for x in (family.get("alignment"), kind) if x),
             joined(family, (("environment", "Environment"), ("organization", "Organization"), ("treasure", "Treasure")))]
    base = joined(family, (("cr", "CR"), ("size", "Size"), ("hit_dice", "Hit Dice"), ("speed", "Speed"),
                           ("natural_armor", "Natural Armor"), ("breath_weapon", "Breath Weapon")))
    scores = ", ".join(f"**{abbr}** {family[key]}" for key, abbr in (
        ("strength", "Str"), ("dexterity", "Dex"), ("constitution", "Con"),
        ("intelligence", "Int"), ("wisdom", "Wis"), ("charisma", "Cha")) if family.get(key))
    if base or scores:
        lines.append("**Base Statistics** " + "; ".join(x for x in (base, scores) if x))
    out.append("  \n".join(l for l in lines if l))
    out += creature_sections(family, level)
    return "\n\n".join(o for o in out if o and o.strip())


def ability_tag(section):
    """"Su", "Ex", "Sp" (or several) from a section's ability_types."""
    kinds = (section.get("ability_types") or {}).get("ability_type")
    kinds = [kinds] if isinstance(kinds, str) else (kinds or [])
    return ", ".join(ABILITY_TYPES.get(k, k) for k in kinds)


def ability_entry(ability):
    """**Name (Ex)** text, as stat blocks print a special ability."""
    tag = ability_tag(ability)
    name = decode(ability["name"].strip()) + (f" ({tag})" if tag else "")
    return f"**{name}** {html_to_md(ability.get('body') or '').strip()}".strip()


def creature_sections(creature, level):
    """Special abilities (with Ex/Su/Sp tags), prose, and any titled sections."""
    out = []
    for child in creature.get("sections") or []:
        if child.get("subtype") == "special_abilities":
            entries = []
            for ability in child.get("sections") or []:
                if ability.get("name") and ability.get("type") in ("ability", "section", None):
                    entries.append(ability_entry(ability))
                else:
                    entries.append(render(ability, level + 1))   # an unnamed note, a table
            if entries:
                out.append("**Special Abilities**")
                out += entries
        elif not child.get("name"):
            out.append(html_to_md(child.get("body") or ""))
        elif DROP_NAMED_CHARACTERS and named_character(child):
            continue
        else:
            out.append(render(child, level + 1))
    return out


def render(section, level, skip_names=(), in_record=False):
    """Render one section and everything under it, starting at heading `level`."""
    if section.get("type") == "creature":
        # A stat block has initiative (an AI has no hit points); a family lead-in has neither.
        is_stat_block = section.get("hp") or section.get("init")
        return render_creature(section, level) if is_stat_block else render_family(section, level)
    if section.get("type") == "spell" and section.get("school"):
        return render_spell(section, level)
    if section.get("type") == "feat":
        return render_feat(section, level)
    out = []
    name = (section.get("name") or "").strip()
    typed = section.get("type") not in (None, "section", "table", "list")
    is_table = section.get("type") == "table"

    if name and name not in skip_names:
        # A table inside a stat block is captioned, not given a heading of its own.
        out.append(f"**{name}**" if is_table and in_record else heading(level, name))
    if typed:
        line = stat_line(section)
        if line:
            out.append(line)
    if section.get("description") and typed:
        out.append(html_to_md(section["description"]))
    body = html_to_md(section.get("body"))
    tag = ability_tag(section)
    if tag and body:
        # The book prints "Blight (Su): ..."; the heading keeps the name. A body
        # opening with a table or list keeps the tag in a paragraph of its own.
        opens_block = body.lstrip().startswith(("|", "#", ">", "- ", "1. ", "*Table"))
        body = f"({tag})\n\n{body}" if opens_block else f"({tag}) {body}"
    if is_table and name:
        # The table's own caption repeats the heading just written.
        body = re.sub(rf"^\*{re.escape(name)}\*\n\n", "", body)
    if body:
        out.append(body)
    for child in section.get("sections") or []:
        child_name = (child.get("name") or "").strip()
        # "link" sections are empty pointers to other books' material.
        if excluded(name, child_name) or child.get("type") == "link":
            continue
        # A record's own "Description" heading adds nothing under the record's name.
        inside = in_record or typed
        if typed and child_name.lower() == "description":
            out.append(render(child, level + 1, (child_name,), inside))
        else:
            out.append(render(child, level + 1 if child_name else level, (), inside))
    if typed:
        out.extend(misc_lines(section))
    return "\n\n".join(part for part in out if part)


def find(section, path):
    """Follow a list of section names down a chapter tree."""
    for name in path:
        matches = [c for c in section.get("sections") or [] if (c.get("name") or "").strip() == name]
        if not matches:
            raise KeyError(f"No section {name!r} under {section.get('name')!r}")
        section = matches[0]
    return section


def plain_text(markdown):
    """Strip emphasis for data fields that are read as plain prose."""
    text = re.sub(r"(?<!\\)\*{1,2}([^*]+?)(?<!\\)\*{1,2}", r"\1", markdown)
    return text.replace("\\*", "*")


DIE = re.compile(r"^(d%|%|d\d+)$")


def roll_range(text):
    """'01-20' -> (1, 20); '96-100' -> (96, 100); '07' -> (7, 7); '00' -> (100, 100)."""
    numbers = [int(n) for n in re.findall(r"\d+", text)]
    if not numbers:
        return None
    numbers = [100 if n == 0 and len(text.strip()) == 2 else n for n in numbers]
    return numbers[0], numbers[-1]
