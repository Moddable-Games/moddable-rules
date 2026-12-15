"""
Ingestion jobs: which source sections become which pages and data files.

Each page lists (book folder, chapter file, path of section names). Each data
spec lists (book folder, chapter file, path, category) for the sections whose
typed records it collects.
"""

CR = "core_rulebook"
MI = "magic_items"

MAGIC_ITEM_FIELDS = ["aura", "cl", "slot", "price", "weight"]

JOBS = {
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
