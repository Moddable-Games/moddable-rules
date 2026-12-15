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
              "misc", "description", "id"}

# How a stat field is labelled in a stat block. Unlisted fields are title-cased.
LABELS = {
    "cl": "CL", "bp": "BP", "lot": "Lots", "acr": "ACR", "dv": "DV", "om": "OM",
    "hp": "HP", "xp": "XP", "upgrade_to": "Upgrades to", "upgrade_from": "Upgrades from",
    "resource_create": "Create", "resource_limit": "Limit", "magic_items": "Magic Items",
    "cr": "CR", "trap_type": "Type", "disable_device": "Disable Device", "contracted": "Type",
    "initial_effect": "Initial Effect", "secondary_effect": "Secondary Effect",
}

# The order fields appear in, per record type. Fields not listed follow, sorted.
FIELD_ORDER = {
    "item": ["aura", "cl", "slot", "price", "weight"],
    "kingdom_resource": ["bp", "lot", "kingdom", "discount", "limit", "upgrade_from",
                         "upgrade_to", "magic_items", "settlement", "special", "resource_limit"],
    "army": ["xp", "alignment", "size", "creature_type", "hp", "acr", "dv", "om",
             "tactics", "resources", "special", "speed", "consumption", "note"],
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


def misc_lines(record):
    """PSRD keeps construction costs and the like in a nested 'misc' block."""
    lines = []
    for group, entries in (record.get("misc") or {}).items():
        if isinstance(entries, dict):
            text = "; ".join(f"**{k}** {decode(str(v))}" for k, v in entries.items())
            lines.append(f"**{group}:** {text}")
        else:
            lines.append(f"**{group}** {decode(str(entries))}")
    return lines


def heading(level, text):
    return f"{'#' * min(level, 6)} {text}"


def render(section, level, skip_names=(), in_record=False):
    """Render one section and everything under it, starting at heading `level`."""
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
    if is_table and name:
        # The table's own caption repeats the heading just written.
        body = re.sub(rf"^\*{re.escape(name)}\*\n\n", "", body)
    if body:
        out.append(body)
    for child in section.get("sections") or []:
        child_name = (child.get("name") or "").strip()
        if child_name in EXCLUDED:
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
