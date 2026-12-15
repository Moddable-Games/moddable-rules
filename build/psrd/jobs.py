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


# --- Ultimate Campaign ------------------------------------------------------

UC = "ultimate_campaign"
DT, KW, CB, CS = "downtime", "kingdoms_and_war", "character_background", "campaign_systems"
BG = "Background Generator"
BG_STEP_2 = "Step 2-Adolescence And Training"
BG_STEP_3 = "Step 3-Moral Conflicts, Relationships, and Drawbacks"
UC_ATTRIBUTION = ("Pathfinder Roleplaying Game Ultimate Campaign, copyright 2013, Paizo Publishing, LLC. "
                  "Open Game Content under OGL 1.0a; see the hub's Open Game License appendix.")


def uc_page(slug, title, intro, chapter, *paths, exclude=()):
    page = {"slug": slug, "title": title, "intro": intro,
            "sections": [(UC, chapter, list(p) if isinstance(p, tuple) else [p]) for p in paths]}
    if exclude:
        page["exclude"] = list(exclude)
    return page


UC_PAGES = [
    uc_page("downtime", "Downtime",
            "Ultimate Campaign's system for what characters do between adventures: the terminology, the four kinds of capital (goods, influence, labor and magic), earning and spending it, the downtime phases, and the activities a character can spend a day on.",
            DT, "Downtime", "Downtime Activities"),
    uc_page("downtime-buildings", "Downtime: Buildings, Organizations, Rooms and Teams",
            "The buildings and organizations a character can own, the rooms and teams they are built from, and managers who run them, each with its earnings, cost and construction time.",
            DT, "Buildings And Organizations", "Rooms And Teams", "Managers"),
    uc_page("downtime-events", "Downtime Events",
            "The d% event tables rolled during the downtime event phase: generic building events, events for each kind of building, and events for each kind of organization.",
            DT, "Downtime Events"),
    uc_page("kingdom-building", "Kingdom Building",
            "Founding and running a kingdom: its terminology, the leadership roles and what happens when they are vacant, build points, and the optional rules for diplomacy, trade, vassalage, government, fame and independence.",
            KW, "Kingdoms And War", "Kingdom Building", "Optional Kingdom Rules"),
    uc_page("kingdom-turn", "Kingdom Turn Sequence",
            "The monthly kingdom turn (upkeep, edict, income and event phases), terrain improvements, settlements and districts, every building a settlement can hold, and the kingdom event tables.",
            KW, "Kingdom Turn Sequence"),
    uc_page("mass-combat", "Mass Combat",
            "Armies as single combatants: army statistics, tactics, commanders and boons, resources, battlefield conditions, special abilities, and every sample army stat block.",
            KW, "Mass Combat"),
    uc_page("character-background", "Character Background",
            "How to build a background for a character: creating a concept, then the questions of early life, family, adolescence and adulthood that give a character a history.",
            CB, "Character Background", "Early Life", "Adolescence", "Adulthood"),
    uc_page("background-generator", "Background Generator: Homeland, Family and Childhood",
            "Ultimate Campaign's random background generator. This page gives the overview of all three steps and the full tables for the first: homeland, parents, siblings, circumstance of birth, parents' profession and major childhood event.",
            CB, BG, exclude=(BG_STEP_2, BG_STEP_3)),
    uc_page("background-generator-training", "Background Generator: Adolescence and Training",
            "Step 2 of the background generator: the training each class receives in its youth, and the influential associates who shaped it.",
            CB, (BG, BG_STEP_2)),
    uc_page("background-generator-conflicts", "Background Generator: Conflicts, Relationships and Drawbacks",
            "Step 3 of the background generator: a major moral conflict and how it was resolved, crime and punishment, romantic relationships, relationships with fellow adventurers, and a character drawback.",
            CB, (BG, BG_STEP_3)),
    uc_page("traits", "Traits and Drawbacks",
            "Traits are small background benefits, two per character, from the combat, faith, magic, social, race and regional lists. Drawbacks are optional flaws that pay for a third trait.",
            CB, "Traits"),
    uc_page("campaign-alignment-companions", "Campaign Systems: Alignment, Bargaining and Companions",
            "Rules for alignment and changing it, bargaining over prices, and running companions: controlling, advancing, remembering, reviving and replacing them.",
            CS, "Campaign Systems", "Alignment", "Bargaining", "Companions"),
    uc_page("campaign-contacts-exploration", "Campaign Systems: Contacts, Exploration and Honor",
            "Contacts and how trust and risk govern them, hex-based exploration and terrain, and the honor point system with its codes.",
            CS, "Contacts", "Exploration", "Honor"),
    uc_page("campaign-investment-lineage", "Campaign Systems: Investment, Lineage and Magic Item Creation",
            "Investing in ventures, building a family lineage across generations, and Ultimate Campaign's additional magic item creation rules: upgrading and altering items, crafting for profit and talismanic components.",
            CS, "Investment", "Lineage", "Magic Item Creation"),
    uc_page("campaign-relationships-reputation", "Campaign Systems: Relationships, Reputation and Retirement",
            "Relationships and how they grow, reputation and fame with the awards fame unlocks, and retiring a character.",
            CS, "Relationships", "Reputation And Fame", "Retirement"),
    uc_page("campaign-retraining-taxation", "Campaign Systems: Retraining, Taxation and Young Characters",
            "Retraining feats, skills, class features and levels, taxation and types of service, and playing characters younger than adulthood.",
            CS, "Retraining", "Taxation", "Young Characters"),
]


def uc_paths(chapter):
    """Every (book, chapter, path) a UC page renders from one chapter."""
    return [s for page in UC_PAGES for s in page["sections"] if s[1] == chapter]


JOBS["ultimate-campaign"] = {
    # Paizo's deities are Product Identity (OGL Section 7); the trait lists
    # and the generator's religion table are built around them.
    "exclude": ["Religion Traits", "Deity and Religious Philosophy"],
    # Three Downtime worked examples are set in a named Golarion town.
    "substitute": {"Sandpoint": "the town"},
    "pages": UC_PAGES,
    "data": [
        {"file": "traits.json", "record_type": ("trait", "drawback"),
         "fields": [], "sections": [(UC, CB, ["Traits"], None)]},
        {"file": "kingdom-buildings.json", "record_type": "kingdom_resource",
         "fields": ["bp", "lot", "kingdom", "discount", "limit", "upgrade_from", "upgrade_to",
                    "magic_items", "settlement", "special", "resource_limit"],
         "sections": [(UC, KW, ["Kingdom Turn Sequence"], "building")]},
        {"file": "armies.json", "record_type": "army",
         "fields": ["xp", "alignment", "size", "creature_type", "hp", "acr", "dv", "om",
                    "tactics", "resources", "special", "speed", "consumption", "note"],
         "sections": [(UC, KW, ["Mass Combat"], "army")]},
        {"file": "downtime-resources.json", "record_type": "resource",
         "fields": ["earnings", "benefit", "create", "resource_create", "time", "size",
                    "rooms", "teams", "wage", "skills", "upgrade_from", "upgrade_to"],
         "sections": [(UC, DT, [p], None) for p in ("Buildings And Organizations", "Rooms And Teams", "Managers")]},
    ],
    "oracles": [
        {"file": "background-generator.json", "name": "Pathfinder 1e: Background Generator",
         "usage_note": "Ultimate Campaign's three-step background generator. Step 1 rolls homeland, parents, siblings, circumstance of birth, parents' profession and a major childhood event (tables vary by race). Step 2 rolls the training for the character's class and an influential associate. Step 3 rolls a moral conflict, its subject, motivation and resolution, crime and punishment, relationships and a drawback. Some results grant a trait; conflict results carry conflict points (CP) that set alignment.",
         "attribution": UC_ATTRIBUTION, "sections": uc_paths(CB)},
        {"file": "downtime-events.json", "name": "Pathfinder 1e: Downtime Events",
         "usage_note": "Roll during the downtime event phase: the generic building table, then the table for the building or organization type where the event happens.",
         "attribution": UC_ATTRIBUTION, "sections": uc_paths(DT)},
        {"file": "kingdoms-and-war.json", "name": "Pathfinder 1e: Kingdom and Mass Combat Tables",
         "usage_note": "Kingdom event tables for the event phase of the kingdom turn, with the other roll tables from Ultimate Campaign's kingdom building and mass combat rules.",
         "attribution": UC_ATTRIBUTION, "sections": uc_paths(KW)},
        {"file": "campaign-systems.json", "name": "Pathfinder 1e: Campaign System Tables",
         "usage_note": "Roll tables from Ultimate Campaign's campaign systems: contacts, exploration, honor, investment, lineage, relationships, reputation and the rest.",
         "attribution": UC_ATTRIBUTION, "sections": uc_paths(CS)},
    ],
}
