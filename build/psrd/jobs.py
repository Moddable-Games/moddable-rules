"""
Ingestion jobs: which source sections become which pages and data files.

Each page lists (book folder, chapter file, path of section names). Each data
spec lists (book folder, chapter file, path, category) for the sections whose
typed records it collects.
"""

CR = "core_rulebook"
MI = "magic_items"

MAGIC_ITEM_FIELDS = ["aura", "cl", "slot", "price", "weight"]

ENV = "environment"
GL = "glossary"
SA = ["Special Abilities"]

JOBS = {
    "core-traps-afflictions": {
        "pages": [
            {
                "slug": "afflictions",
                "title": "Afflictions: Curses, Diseases and Poisons",
                "intro": "How afflictions work, then every sample curse, disease and poison in the Core Rulebook as a full stat block: how it is contracted, the save, onset, frequency, effect and cure.",
                "sections": [(CR, GL, SA + ["Afflictions"]), (CR, GL, SA + ["Curses"]),
                             (CR, GL, SA + ["Diseases"]), (CR, GL, SA + ["Poison"])],
            },
            {
                "slug": "sample-traps",
                "title": "Sample Traps",
                "intro": "The Core Rulebook's ready-made traps from CR 1 to CR 20, mechanical and magic, each with its Perception and Disable Device DCs, trigger, reset and effect. The rules for building your own are on the Dungeons and Traps page.",
                "sections": [(CR, ENV, ["Sample Traps"])],
            },
        ],
        "data": [
            {
                "file": "traps.json",
                "record_type": "trap",
                "fields": ["cr", "trap_type", "perception", "disable_device", "trigger",
                           "duration", "reset", "effect"],
                "sections": [(CR, ENV, ["Sample Traps"], "sample")],
            },
            {
                "file": "afflictions.json",
                "record_type": "affliction",
                "fields": ["contracted", "save", "onset", "frequency", "initial_effect",
                           "effect", "secondary_effect", "cure", "cost"],
                "sections": [(CR, GL, SA + ["Curses"], "curse"), (CR, GL, SA + ["Diseases"], "disease"),
                             (CR, GL, SA + ["Poison"], "poison")],
            },
        ],
    },
    "core-magic-items": {
        "pages": [
            {
                "slug": "magic-items",
                "title": "Magic Items",
                "intro": "How magic items work in play (identifying, using, wearing, saving against and damaging them, and buying them), followed by the full rules for creating them: gold piece values, crafting costs and the requirements for each item type.",
                "sections": [(CR, MI, ["Magic Items"]), (CR, MI, ["Magic Item Creation"])],
            },
            {
                "slug": "magic-items-armor-weapons",
                "title": "Magic Armor and Weapons",
                "intro": "Enhancement bonuses, special abilities and specific named items for magic armor, shields and weapons, with the random generation tables for each.",
                "sections": [(CR, MI, ["Armor"]), (CR, MI, ["Weapons"])],
            },
            {
                "slug": "magic-items-potions-rings-rods",
                "title": "Potions, Rings, Rods, Scrolls, Staves and Wands",
                "intro": "The spell-storing and charged item types, with costs, activation rules and every specific ring, rod and staff in the Core Rulebook.",
                "sections": [(CR, MI, ["Potions"]), (CR, MI, ["Rings"]), (CR, MI, ["Rods"]),
                             (CR, MI, ["Scrolls"]), (CR, MI, ["Staves"]), (CR, MI, ["Wands"])],
            },
            {
                "slug": "magic-items-wondrous",
                "title": "Wondrous Items",
                "intro": "Every wondrous item in the Core Rulebook, from the amulet of mighty fists to the winged boots, with the minor, medium and major random generation tables.",
                "sections": [(CR, MI, ["Wondrous Items"])],
            },
            {
                "slug": "magic-items-cursed-artifacts",
                "title": "Intelligent Items, Cursed Items and Artifacts",
                "intro": "Rules for generating intelligent items, common curses and how to remove them, the specific cursed items, and the minor and major artifacts.",
                "sections": [(CR, MI, ["Intelligent Items"]), (CR, MI, ["Cursed Items"]),
                             (CR, MI, ["Specific Cursed Items"]), (CR, MI, ["Artifacts"])],
            },
        ],
        "oracles": [
            {
                "file": "magic-item-generation.json",
                "name": "Pathfinder 1e: Random Magic Item Generation",
                "usage_note": "The Core Rulebook's d% tables for generating magic items. Roll on the table for the item type (armor, weapons, potions, rings, rods, scrolls, staves, wands or wondrous items) at the minor, medium or major grade; special ability tables chain from the armor and weapon results. Full item descriptions are on the Magic Items pages.",
                "attribution": "Pathfinder Roleplaying Game Core Rulebook, copyright 2009, Paizo Publishing, LLC. Open Game Content under OGL 1.0a; see the hub's Open Game License appendix.",
                "sections": [(CR, MI, [s]) for s in ("Magic Items", "Armor", "Weapons", "Potions", "Rings", "Rods",
                                                     "Scrolls", "Staves", "Wands", "Wondrous Items",
                                                     "Intelligent Items", "Cursed Items",
                                                     "Specific Cursed Items")],
            },
        ],
        "data": [
            {
                "file": "magic-items.json",
                "record_type": "item",
                "fields": MAGIC_ITEM_FIELDS,
                "sections": [
                    (CR, MI, ["Armor"], "armor"),
                    (CR, MI, ["Weapons"], "weapon"),
                    (CR, MI, ["Rings"], "ring"),
                    (CR, MI, ["Rods"], "rod"),
                    (CR, MI, ["Staves"], "staff"),
                    (CR, MI, ["Wondrous Items"], "wondrous"),
                    (CR, MI, ["Specific Cursed Items"], "cursed"),
                    (CR, MI, ["Artifacts"], "artifact"),
                ],
            },
        ],
    },
}
