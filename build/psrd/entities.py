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



def slug(name):
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def underscores(markdown):
    """spells.json writes italics as _x_; match it."""
    return re.sub(r"(?<![*\\])\*([^*]+?)\*(?!\*)", r"_\1_", markdown)


def load_records(source_root, book, folder):
    """Every record in a book's entity folder (subfolders included), by name."""
    paths = glob.glob(os.path.join(source_root, book, folder, "**", "*.json"), recursive=True)
    records = [json.load(open(p)) for p in paths]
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
