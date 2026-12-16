"""Rebuild PSRD-Data's per-entry JSON tree from one of its book-*.db files.

Most PSRD-Data books ship both as a folder tree (one JSON file per entry,
which ingest.py reads) and as a SQLite file. The Advanced Class Guide ships
only as book-acg.db. This module writes the same folder tree from a .db file,
following the layout and field shapes of PSRD-Parser's data_unload.py
(devonjones/PSRD-Parser @ cfa8f61), including its quirks: feat_types and
ability_types hold the last row as a dict, and empty fields are dropped.

It is checked by exporting a book that ships both ways and comparing the
result with the published folder tree (see compare_trees below):

    python3 build/psrd/db_export.py <psrd>/book-apg.db /tmp/out --check <psrd>/advanced_players_guide

Usage:
    python3 build/psrd/db_export.py <book.db> <output dir> [--check <published dir>]
"""

import json
import os
import sqlite3
import sys

# Section types that are parts of other entries, never files of their own
NOT_FILES = {"ability", "embed", "section", "table", "list", "link"}

# One-row detail tables: section type -> (table, its own id column)
DETAIL_TABLES = {
    "affliction": ("affliction_details", "affliction_details_id"),
    "animal_companion": ("animal_companion_details", "animal_companion_details_id"),
    "army": ("army_details", "army_detail_id"),
    "class": ("class_details", "class_details_id"),
    "creature": ("creature_details", "creature_details_id"),
    "haunt": ("haunt_details", "haunt_details_id"),
    "item": ("item_details", "item_details_id"),
    "kingdom_resource": ("kingdom_resource_details", "kingdom_resource_detail_id"),
    "mythic_spell": ("mythic_spell_details", "spell_detail_id"),
    "resource": ("resource_details", "resource_detail_id"),
    "settlement": ("settlement_details", "settlement_details_id"),
    "skill": ("skill_attributes", "skill_attribute_id"),
    "spell": ("spell_details", "spell_detail_id"),
    "trap": ("trap_details", "trap_details_id"),
    "vehicle": ("vehicle_details", "vehicle_details_id"),
}

SECTION_COLUMNS = ("section_id, type, subtype, name, abbrev, source, "
                   "description, body, image, alt, url")


def file_name(text):
    """PSRD-Parser's char_replace: the rule for file and folder names."""
    for char in ["(", ")", "[", "]", ",", "/", "'", ":", ";", "&"]:
        text = text.replace(char, "")
    return text.strip().replace(" ", "_").lower()


def connect(path):
    # Read-only, so the source file can never be altered
    conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


def rows(conn, sql, *args):
    return [dict(row) for row in conn.execute(sql, args)]


def add_details(conn, section):
    """Merge a section's detail rows into it, shaped as data_unload.py shapes them."""
    kind = section["type"]
    sid = section["section_id"]

    if kind in DETAIL_TABLES:
        table, own_id = DETAIL_TABLES[kind]
        found = rows(conn, f"SELECT * FROM {table} WHERE section_id = ?", sid)
        if found:
            detail = found[0]
            del detail[own_id], detail["section_id"]
            if kind == "skill":
                # data_unload.py sets both flags to True whatever the row says
                detail["armor_check_penalty"] = True
                detail["trained_only"] = True
            section.update(detail)

    if kind == "ability":
        found = rows(conn, "SELECT ability_type FROM ability_types WHERE section_id = ?", sid)
        if found:
            section["ability_types"] = found[-1]

    elif kind == "feat":
        found = rows(conn, "SELECT feat_type FROM feat_types WHERE section_id = ?", sid)
        if found:
            section["feat_types"] = found[-1]

    elif kind == "creature":
        spells = rows(conn, "SELECT name, body FROM creature_spells WHERE section_id = ?", sid)
        if spells:
            section["spells"] = [{s["name"]: s["body"]} for s in spells]

    elif kind == "item":
        misc = {}
        for row in rows(conn, "SELECT subsection, field, value FROM item_misc WHERE section_id = ?", sid):
            misc.setdefault(row["subsection"], {})[row["field"]] = row["value"]
        if misc:
            section["misc"] = misc

    elif kind == "spell":
        add_spell_lists(conn, section, sid)


def add_spell_lists(conn, section, sid):
    levels = rows(conn, "SELECT class, level FROM spell_lists WHERE section_id = ? ORDER BY class", sid)
    if levels:
        section["levels"] = levels
    subschools = rows(conn, "SELECT subschool FROM spell_subschools WHERE section_id = ?", sid)
    if subschools:
        section["subschool"] = [r["subschool"] for r in subschools]
    descriptors = rows(conn, "SELECT descriptor FROM spell_descriptors WHERE section_id = ?", sid)
    if descriptors:
        section["descriptor"] = [r["descriptor"] for r in descriptors]
    effects = rows(conn, "SELECT name, description FROM spell_effects WHERE section_id = ?", sid)
    if effects:
        section["effects"] = [{"name": e["name"], "text": e["description"]} for e in effects]
    components = []
    for row in rows(conn, "SELECT component_type, description FROM spell_components WHERE section_id = ?", sid):
        component = {"type": row["component_type"]}
        if row["description"]:
            component["text"] = row["description"]
        components.append(component)
    if components:
        section["components"] = components


def build_section(conn, section):
    """A section with its details and its whole subtree, empty fields dropped."""
    add_details(conn, section)
    children = rows(conn, f"SELECT {SECTION_COLUMNS} FROM sections WHERE parent_id = ? ORDER BY lft",
                    section["section_id"])
    built = [build_section(conn, child) for child in children]
    if built:
        section["sections"] = built
    del section["section_id"]
    return {key: value for key, value in section.items() if value}


def write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path):
        sys.stderr.write(f"File {path} already exists\n")
    with open(path, "w") as handle:
        json.dump(data, handle, indent=4)


def export_entries(conn, out):
    """One file per entry, at <type>/<subtype>/<name>.json, for every type that is an entry."""
    types = [r["type"] for r in rows(conn, "SELECT DISTINCT type FROM sections")]
    for kind in sorted(set(types) - NOT_FILES):
        where, args = "type = ?", [kind]
        if kind == "animal_companion":
            where += " AND subtype = 'base'"
        for section in rows(conn, f"SELECT {SECTION_COLUMNS} FROM sections WHERE {where} ORDER BY lft", *args):
            entry = build_section(conn, section)
            folder = os.path.join(out, file_name(kind))
            if entry.get("subtype"):
                folder = os.path.join(folder, entry["subtype"])
            write_json(os.path.join(folder, file_name(entry["name"]) + ".json"), entry)


def export_rules(conn, out):
    """Each chapter under the 'Rules' list, and every named, addressed section inside it, as files."""
    chapters = rows(conn, f"SELECT {', '.join('s.' + c.strip() for c in SECTION_COLUMNS.split(','))} "
                          "FROM sections s JOIN sections p ON s.parent_id = p.section_id "
                          "WHERE p.name = 'Rules' AND p.type = 'list' ORDER BY s.lft")
    for chapter in chapters:
        write_rule(out, build_section(conn, chapter), ["rules"])


def write_rule(out, section, path):
    deeper = list(path)
    if "url" in section and "name" in section:
        folder = os.path.join(out, *[file_name(p) for p in path])
        write_json(os.path.join(folder, file_name(section["name"]) + ".json"), section)
        deeper.append(section["name"])
    else:
        deeper.append("_")
    for child in section.get("sections", []):
        write_rule(out, child, deeper)


def export(db_path, out):
    conn = connect(db_path)
    try:
        export_entries(conn, out)
        export_rules(conn, out)
    finally:
        conn.close()


def load_tree(root):
    tree = {}
    for folder, _, files in os.walk(root):
        for name in files:
            if name.endswith(".json"):
                path = os.path.join(folder, name)
                with open(path) as handle:
                    tree[os.path.relpath(path, root)] = json.load(handle)
    return tree


def first_difference(a, b, where=""):
    """Path and values of the first place two JSON values differ, or None."""
    if type(a) is not type(b):
        return where, a, b
    if isinstance(a, dict):
        for key in sorted(set(a) | set(b)):
            if key not in a or key not in b:
                return f"{where}.{key}", a.get(key, "<missing>"), b.get(key, "<missing>")
            found = first_difference(a[key], b[key], f"{where}.{key}")
            if found:
                return found
        return None
    if isinstance(a, list):
        if len(a) != len(b):
            return f"{where}[len]", len(a), len(b)
        for i, (x, y) in enumerate(zip(a, b)):
            found = first_difference(x, y, f"{where}[{i}]")
            if found:
                return found
        return None
    return None if a == b else (where, a, b)


def compare_trees(ours, published):
    """Print how our export differs from a published tree; return the number of differing files."""
    mine, theirs = load_tree(ours), load_tree(published)
    only_mine = sorted(set(mine) - set(theirs))
    only_theirs = sorted(set(theirs) - set(mine))
    differing = []
    for path in sorted(set(mine) & set(theirs)):
        found = first_difference(mine[path], theirs[path])
        if found:
            differing.append((path, found))
    print(f"files: ours {len(mine)}, published {len(theirs)}, identical "
          f"{len(set(mine) & set(theirs)) - len(differing)}")
    print(f"only ours: {len(only_mine)}  only published: {len(only_theirs)}  differing: {len(differing)}")
    for path in only_mine[:10]:
        print("  only ours:", path)
    for path in only_theirs[:10]:
        print("  only published:", path)
    for path, (where, a, b) in differing[:15]:
        print(f"  {path} at {where}: ours {str(a)[:120]!r} / published {str(b)[:120]!r}")
    return len(only_mine) + len(only_theirs) + len(differing)


if __name__ == "__main__":
    args = sys.argv[1:]
    check = None
    if "--check" in args:
        i = args.index("--check")
        check = args[i + 1]
        del args[i:i + 2]
    if len(args) != 2:
        sys.exit(__doc__)
    export(args[0], args[1])
    if check:
        sys.exit(1 if compare_trees(args[1], check) else 0)
