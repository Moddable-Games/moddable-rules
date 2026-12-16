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

# Setting names replaced in every book (Product Identity under the OGL).
COMMON_SUBSTITUTIONS = {"the Darklands": "the lands deep underground"}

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


# --- Advanced Player's Guide -------------------------------------------------

APG = "advanced_players_guide"
ENTITY, ENTITIES = "@entity", "@entities"
CORE_CLASSES = ["Barbarian", "Bard", "Cleric", "Druid", "Fighter", "Monk", "Paladin", "Ranger",
                "Rogue", "Sorcerer", "Wizard"]
APG_BASE = {"alchemist": "Alchemist", "cavalier": "Cavalier", "inquisitor": "Inquisitor",
            "oracle": "Oracle", "summoner": "Summoner", "witch": "Witch"}
APG_PRESTIGE = ["battle_herald", "holy_vindicator", "horizon_walker", "master_chymist",
                "master_spy", "nature_warden", "rage_prophet", "stalwart_defender"]


def apg_page(slug, title, intro, *sections, exclude=()):
    page = {"slug": slug, "title": title, "intro": intro, "sections": list(sections)}
    if exclude:
        page["exclude"] = list(exclude)
    return page


def class_options_page(slug, classes, intro):
    return apg_page(slug, f"Class Options: {', '.join(classes[:-1])} and {classes[-1]}", intro,
                    *[(APG, "core_classes", [c]) for c in classes])


APG_PAGES = [
    apg_page("apg-races", "Races: Advanced Player's Guide",
             "Racial attitudes, alternate racial traits and favored class options for the seven core races, from the Advanced Player's Guide.",
             *[(APG, "races", [s]) for s in ("Races", "Racial Attitudes", "Racial Traits", "Racial Favored Classes",
                                             "Dwarves", "Elves", "Gnomes", "Half-Elves", "Half-Orcs", "Halflings", "Humans")]),
] + [
    apg_page(f"apg-{slug}", name,
             f"The {name.lower()}, a base class from the Advanced Player's Guide: role, class skills, the full level progression and every class feature.",
             (APG, ENTITY, f"class/base/{slug}"))
    for slug, name in APG_BASE.items()
] + [
    apg_page("apg-antipaladin", "Antipaladin",
             "The antipaladin, the Advanced Player's Guide's evil counterpart to the paladin, written as an alternate class.",
             (APG, ENTITY, "class/npc/antipaladin")),
    apg_page("apg-prestige-classes", "Prestige Classes: Advanced Player's Guide",
             "The eight prestige classes of the Advanced Player's Guide, each with its requirements, level progression and class features.",
             (APG, "prestige_classes", ["Prestige Classes"]), (APG, "prestige_classes", ["Definition of Terms"]),
             *[(APG, ENTITY, f"class/prestige/{p}") for p in APG_PRESTIGE]),
    class_options_page("apg-class-options-1", ["Barbarian", "Bard", "Cleric"],
                       "New class features for the core classes from the Advanced Player's Guide (rage powers, bardic performances, domains and subdomains), and the archetypes for each class."),
    class_options_page("apg-class-options-2", ["Druid", "Fighter", "Monk"],
                       "New class features and archetypes for the druid, fighter and monk from the Advanced Player's Guide."),
    class_options_page("apg-class-options-3", ["Paladin", "Ranger", "Rogue"],
                       "New class features and archetypes for the paladin, ranger and rogue from the Advanced Player's Guide: mercies, combat styles, favored terrains and rogue talents."),
    class_options_page("apg-class-options-4", ["Sorcerer", "Wizard"],
                       "New bloodlines for the sorcerer and new arcane schools and discoveries for the wizard, from the Advanced Player's Guide."),
    apg_page("apg-feats", "Feats: Advanced Player's Guide",
             "Every feat in the Advanced Player's Guide, including its new teamwork feats, as full entries.",
             (APG, "feats", ["Types of Feats"]), (APG, ENTITIES, "feat")),
    apg_page("apg-gear", "Equipment: Advanced Player's Guide",
             "New weapons, armor and goods and services from the Advanced Player's Guide, with their statistics and descriptions.",
             *[(APG, "gear", [s]) for s in ("Equipment", "Weapons", "Armor", "Goods and Services")]),
    apg_page("apg-magic-items", "Magic Items: Advanced Player's Guide",
             "New magic armor and weapon abilities, specific armor and weapons, rings, rods and staves from the Advanced Player's Guide.",
             *[(APG, "magic_items", [s]) for s in ("Magic Items", "Armor", "Weapons", "Rings", "Rods", "Staves")]),
    apg_page("apg-wondrous-items", "Wondrous Items, Cursed Items and Artifacts: Advanced Player's Guide",
             "New wondrous items, cursed items and minor and major artifacts from the Advanced Player's Guide.",
             *[(APG, "magic_items", [s]) for s in ("Wondrous Items", "Cursed Items", "Minor Artifacts", "Major Artifacts")]),
    apg_page("apg-new-rules", "Combat Maneuvers and Hero Points",
             "The Advanced Player's Guide's new combat maneuvers and the optional hero point system, with its feats, spells and items.",
             (APG, "new_rules", ["Combat Maneuvers"]), (APG, "new_rules", ["Hero Points"])),
    apg_page("apg-traits", "Traits: Advanced Player's Guide",
             "The trait system as the Advanced Player's Guide first presented it, with its combat, faith, magic, social, race and regional traits.",
             (APG, "new_rules", ["Traits"])),
]

def spell_pages(book, prefix, label, ranges):
    """Full-text spell pages for one book, split by first letter."""
    return [apg_page(f"{prefix}-spells-{a}-{b}" if a != b else f"{prefix}-spells-{a}",
                     f"Spells {a.upper()}" + (f" to {b.upper()}" if a != b else "") + f": {label}",
                     f"{label} spells starting with " + (f"{a.upper()} to {b.upper()}" if a != b else a.upper())
                     + ", each with its full stat block and description.",
                     (book, ENTITIES, f"spell:{a}-{b}"))
            for a, b in ranges]


CORE_SPELL_PAGES = spell_pages("core_rulebook", "core", "Core Rulebook",
                               [("a", "b"), ("c", "d"), ("e", "g"), ("h", "m"), ("n", "r"), ("s", "s"), ("t", "z")])
APG_SPELL_PAGES = spell_pages(APG, "apg", "Advanced Player's Guide", [("a", "d"), ("e", "o"), ("p", "z")])

JOBS["core-spells"] = {
    "pages": CORE_SPELL_PAGES,
    "entities": [{"file": "spells.json", "mapper": "spell", "entities": [("core_rulebook", "spell")],
                  "link_pages": [p["slug"] for p in CORE_SPELL_PAGES]}],
}

JOBS["advanced-players-guide"] = {
    # Deity-bound traits are Product Identity, as in Ultimate Campaign. The
    # sample campaign traits belong to one Golarion adventure and its town.
    "exclude": ["Religion Traits", "Traits > Campaign Traits"],
    "substitute": {"the Golarion campaign world": "a campaign world"},
    "pages": APG_PAGES,
    "data": [
        {"file": "magic-items.json", "record_type": "item", "fields": ["aura", "cl", "slot", "price", "weight"],
         "sections": [(APG, "magic_items", [s], s.lower().rstrip("s") if s != "Staves" else "staff")
                      for s in ("Armor", "Weapons", "Rings", "Rods", "Staves")] +
                     [(APG, "magic_items", ["Wondrous Items"], "wondrous"), (APG, "magic_items", ["Cursed Items"], "cursed"),
                      (APG, "magic_items", ["Minor Artifacts"], "artifact"), (APG, "magic_items", ["Major Artifacts"], "artifact")]},
        {"file": "traits.json", "record_type": ("trait", "drawback"), "fields": [],
         "sections": [(APG, "new_rules", ["Traits"], None)]},
        {"file": "archetypes.json", "record_type": "class_archetype", "fields": [],
         "sections": [(APG, "core_classes", [c], c.lower()) for c in CORE_CLASSES]},
    ],
    "entities": [
        {"file": "classes.json", "mapper": "class", "entities": [(APG, "class")],
         "link_pages": [f"apg-{c}" for c in APG_BASE] + ["apg-antipaladin"]},
        {"file": "feats.json", "mapper": "feat", "entities": [("core_rulebook", "feat"), (APG, "feat")],
         "replaces_sources": ["Pathfinder 1e Core Rulebook (PFSRD)"],
         "link_pages": ["apg-feats", "feats-combat", "feats-general", "feats-other"]},
        {"file": "spells.json", "mapper": "spell", "entities": [(APG, "spell")],
         "link_pages": [p["slug"] for p in APG_SPELL_PAGES]},
    ],
}
JOBS["advanced-players-guide"]["pages"] += APG_SPELL_PAGES


# --- Advanced Race Guide -------------------------------------------------------

ARG = "advanced_race_guide"
ALL = ["*"]
ARG_RACES = {
    "core": ["dwarves", "elves", "gnomes", "half-elves", "half-orcs", "halflings", "humans"],
    "featured": ["aasimars", "catfolk", "dhampirs", "drow", "fetchlings", "goblins", "hobgoblins", "ifrits",
                 "kobolds", "orcs", "oreads", "ratfolk", "sylphs", "tengus", "tieflings", "undines"],
    "uncommon": ["changelings", "duergar", "gillmen", "gripplis", "kitsune", "merfolk", "nagaji", "samsarans",
                 "strix", "sulis", "svirfneblin", "vanaras", "vishkanyas", "wayangs"],
}
RACE_INTRO = {
    "core": "The Advanced Race Guide's full treatment of {name}: description, racial traits, alternate racial traits, favored class options, racial archetypes and new racial rules.",
    "featured": "{name}, a featured race from the Advanced Race Guide: description, racial traits, alternate racial traits, favored class options, racial archetypes and new racial rules.",
    "uncommon": "{name}, an uncommon race from the Advanced Race Guide: description, racial traits, alternate racial traits and favored class options.",
}


def race_title(file_slug):
    return "-".join(part.capitalize() for part in file_slug.split("-"))


ARG_PAGES = [
    apg_page("arg-races", "Races: Advanced Race Guide",
             "How the Advanced Race Guide presents its core, featured and uncommon races, and the alternate racial rules they share. Each race has its own page.",
             (ARG, "core_races", ALL), (ARG, "featured_races", ALL), (ARG, "uncommon_races", ALL)),
] + [
    apg_page(f"arg-{race}", race_title(race), RACE_INTRO[group].format(name=race_title(race)),
             (ARG, ENTITY, f"race/{group}_race/{race}"))
    for group, races in ARG_RACES.items() for race in races
] + [
    apg_page("arg-race-builder", "Race Builder",
             "The Advanced Race Guide's point-based system for building new races, with every racial quality and trait and its cost, and the example races built with it.",
             (ARG, "race_builder", ALL)),
    apg_page("arg-age-height-weight", "Age, Height and Weight",
             "Random starting ages, aging effects and random height and weight for the core, featured and uncommon races.",
             (ARG, "age_height__weight", ALL)),
    apg_page("arg-feats", "Feats: Advanced Race Guide",
             "Every feat in the Advanced Race Guide, most of them tied to a race, as full entries.",
             (ARG, ENTITIES, "feat")),
    apg_page("arg-spells", "Spells: Advanced Race Guide",
             "Every spell in the Advanced Race Guide, with its full stat block and description.",
             (ARG, ENTITIES, "spell")),
    apg_page("arg-equipment", "Equipment and Magic Items: Advanced Race Guide",
             "The racial equipment and magic items of the Advanced Race Guide, with their statistics and descriptions.",
             (ARG, ENTITIES, "item")),
]

JOBS["advanced-race-guide"] = {
    # Product Identity: the fiendish deities with their domains and weapons,
    # and the setting's underworld, which also names one feat.
    "exclude": ["Fiendish Patrons", "Darklands Stalker"],
    "pages": ARG_PAGES,
    "entities": [
        {"file": "races.json", "mapper": "race",
         "entities": [(ARG, "race/featured_race"), (ARG, "race/uncommon_race")]},
        {"file": "racial-traits.json", "mapper": "racial_trait", "entities": [(ARG, "racial_trait")]},
        {"file": "feats.json", "mapper": "feat", "entities": [(ARG, "feat")], "link_pages": ["arg-feats"]},
        {"file": "spells.json", "mapper": "spell", "entities": [(ARG, "spell")], "link_pages": ["arg-spells"]},
        {"file": "magic-items.json", "mapper": "item", "where": "magic", "entities": [(ARG, "item")],
         "fields": ["aura", "cl", "slot", "price", "weight"], "link_pages": ["arg-equipment"]},
        {"file": "equipment.json", "mapper": "item", "where": "mundane", "entities": [(ARG, "item")],
         "fields": ["price", "weight"], "link_pages": ["arg-equipment"]},
    ],
}


# --- Bestiary stat blocks ----------------------------------------------------------

def creature_pages(book, prefix, label, ranges):
    """Full stat block pages for one book, split by name: (first, last, title)."""
    return [apg_page(f"{prefix}-{first}-{last}" if first != last else f"{prefix}-{first}",
                     f"{label}: {title}",
                     f"{label} stat blocks for {title.lower().replace(' to ', ' to ')}, each in full: defense, offense, statistics, ecology, special abilities and description.",
                     (book, ENTITIES, f"creature:{first}-{last}"))
            for first, last, title in ranges]


BESTIARY_PAGES = creature_pages("bestiary", "bestiary", "Bestiary", [
    ("a", "b", "A to B"), ("c", "dem", "C to Demons"), ("der", "dq", "Derro to Dolphins"),
    ("dr", "dr", "Dragons and Dr"), ("du", "f", "Duergar to F"), ("g", "g", "G"), ("h", "l", "H to L"),
    ("m", "o", "M to O"), ("p", "r", "P to R"), ("s", "s", "S"), ("t", "z", "T to Z"),
])

JOBS["core-bestiary"] = {
    "pages": BESTIARY_PAGES,
    "entities": [{"file": "monsters.json", "mapper": "creature", "entities": [("bestiary", "creature")],
                  "keep_previous": True, "link_pages": [p["slug"] for p in BESTIARY_PAGES],
                  "link_aliases": {"Wererat": "Wererat (Human Form)"}}],
}


# --- Game Mastery Guide ------------------------------------------------------------

GMG = "game_mastery_guide"
GMG_PAGES = [
    apg_page("gmg-chases", "Chases", "Running a chase as a sequence of obstacle cards, from the Game Mastery Guide.",
             (GMG, "chases", ALL)),
    apg_page("gmg-disasters", "Disasters", "Volcanoes, tsunamis and undead uprisings as adventure hazards, from the Game Mastery Guide.",
             (GMG, "disasters", ALL)),
    apg_page("gmg-drugs-addiction", "Drugs and Addiction", "Drugs, addiction as a disease, and the Game Mastery Guide's sample drugs.",
             (GMG, "drugs_and_addiction", ALL)),
    apg_page("gmg-ship-combat", "Aquatic Adventures and Fast-Play Ship Combat", "Water adventures and the Game Mastery Guide's quick rules for battles between ships.",
             (GMG, "fast_play_ship_combat", ALL)),
    apg_page("gmg-haunts", "Haunts", "Haunt rules, the elements of a haunt and how to build one, with a sample haunt.",
             (GMG, "haunts", ALL)),
    apg_page("gmg-hazards", "Hazards", "Environmental hazards such as infestations and natural poisons, from the Game Mastery Guide.",
             (GMG, "hazards", ALL)),
    apg_page("gmg-npcs", "NPC Boons and Naming NPCs", "Boons that NPCs can grant, and advice on naming them, from the Game Mastery Guide.",
             (GMG, "npcs", ALL)),
    *[apg_page(f"gmg-npc-gallery-{a}-{b}", f"NPC Gallery: {a.upper()} to {b.upper()}",
               f"The Game Mastery Guide's ready-made NPCs from {a.upper()} to {b.upper()}, each as a full stat block with the boon it can grant.",
               (GMG, ENTITIES, f"creature:{a}-{b}")) for a, b in (("a", "k"), ("l", "z"))],
    apg_page("gmg-planar-adventures", "Planar Adventures", "What a plane is, the planar traits that define one, and a tour of the planes of the Great Beyond.",
             (GMG, "planar_adventures", ALL)),
    apg_page("gmg-sanity-madness", "Sanity and Madness", "Going insane, curing insanity, and the types of insanity as afflictions.",
             (GMG, "sanity_and_madness", ALL)),
    apg_page("gmg-settlements", "Settlements", "Settlement statistics, qualities and the sample settlements, from the Game Mastery Guide.",
             (GMG, "settlements", ALL)),
]
AFFLICTION_FIELDS = ["contracted", "save", "onset", "frequency", "initial_effect", "effect",
                     "secondary_effect", "cure", "cost"]

JOBS["game-mastery-guide"] = {
    "pages": GMG_PAGES,
    "data": [
        {"file": "afflictions.json", "record_type": "affliction", "fields": AFFLICTION_FIELDS,
         "sections": [(GMG, c, ALL, None) for c in ("drugs_and_addiction", "hazards", "sanity_and_madness")]},
        {"file": "settlements.json", "record_type": "settlement",
         "fields": ["alignment", "settlement_type", "corruption", "crime", "economy",
                                                          "law", "lore", "society", "qualities", "danger", "government",
                                                          "population", "base_value", "purchase_limit", "spellcasting",
                                                          "minor_items", "medium_items", "major_items"],
         "sections": [(GMG, "settlements", ALL, None)]},
        {"file": "haunts.json", "record_type": "haunt",
         "fields": ["cr", "xp", "alignment", "caster_level", "area", "notice", "hp", "weakness", "trigger",
                    "reset", "effect", "destruction"],
         "sections": [(GMG, "haunts", ALL, None)]},
    ],
    "entities": [{"file": "monsters.json", "mapper": "creature", "entities": [(GMG, "creature")],
                  "link_pages": ["gmg-npc-gallery-a-k", "gmg-npc-gallery-l-z"]}],
}


# --- Technology Guide ----------------------------------------------------------------

TG = "technology_guide"
TG_PAGES = [
    apg_page("tg-technology", "Technology in the World",
             "How technological equipment works (charges, timeworn items, identifying technology), the skills used with it, and crafting high-tech items, from the Technology Guide.",
             (TG, "equipment", ["Introduction"]), (TG, "technology_in_the_world", ["Skills"]),
             (TG, "technology_in_the_world", ["Crafting"])),
    apg_page("tg-weapons", "Technological Weapons", "Firearms, energy weapons and other technological weapons, with their statistics and descriptions.",
             (TG, "equipment", ["Weapons"])),
    apg_page("tg-armor-pharmaceuticals", "Technological Armor and Pharmaceuticals",
             "Technological armor and shields, and pharmaceuticals, with their statistics and descriptions.",
             (TG, "equipment", ["Armor"]), (TG, "equipment", ["Pharmaceuticals"])),
    apg_page("tg-cybertech", "Cybertech", "Cybernetic implants: slots, installation, implantation and every implant.",
             (TG, "equipment", ["Cybertech"])),
    apg_page("tg-gear", "Technological Gear", "Technological gear from batteries to robot control devices.",
             (TG, "equipment", ["Gear"])),
    apg_page("tg-hazards-ai", "Technological Hazards and Artificial Intelligences",
             "Timeworn technology and its glitches, technological hazards, and artificial intelligences.",
             (TG, "hazards_and_artifacts", ["Hazards"]), (TG, "hazards_and_artifacts", ["Artifical Intelligence"])),
    apg_page("tg-artifacts", "Technological Artifacts and Power Generators",
             "Technological artifacts and the power generators that run larger machines.",
             (TG, "hazards_and_artifacts", ["Artifacts"])),
    apg_page("tg-feats-spells", "Technology Feats and Spells", "Feats and spells for characters who use, build or fight technology.",
             (TG, "technology_in_the_world", ["Feats"]), (TG, "technology_in_the_world", ["Spells"])),
    apg_page("tg-archetypes-technomancer", "Technology Archetypes and the Technomancer",
             "Technology-themed archetypes and the technomancer prestige class.",
             (TG, "technology_in_the_world", ["Archtypes"]), (TG, "technology_in_the_world", ["Technomancer"])),
]

JOBS["technology-guide"] = {
    # Paizo's alien setting language and Golarion's languages are Product Identity.
    "exclude": ["Linguistics > Androffan"],
    "substitute": {
        "Abyssal, Aklo, Androffan, Common, Draconic, Dwarven, Elven, Giant, Gnome, Goblin, Halfling, Hallit, Kellish, Orc, Osiriani, Polyglot, Skald, Tien, Varisian, Vudrani":
            "Abyssal, Aklo, Common, Draconic, Dwarven, Elven, Giant, Gnome, Goblin, Halfling, Orc",
        "Androffan, Common, Hallit": "Common",
        "Note that many of these messages are written in Androffan. This language is spoken outside only rarely, and even within its borders, some have tried (quite unsuccessfully) to keep it a secret language.":
            "Note that many of these messages are written in an alien language.",
        "written in Androffan": "written in an alien language",
        "Androffan gear": "alien gear",
        "AIs speak Androffan.": "AIs speak an alien language.",
        "high-security Androffan facilities": "high-security alien facilities",
    },
    "pages": TG_PAGES,
    "data": [
        {"file": "technology.json", "record_type": "item", "fields": ["price", "weight", "slot", "aura", "cl"],
         "sections": [(TG, "equipment", [s], c) for s, c in (("Weapons", "weapon"), ("Armor", "armor"),
                                                             ("Pharmaceuticals", "pharmaceutical"),
                                                             ("Cybertech", "cybertech"), ("Gear", "gear"))]
                     + [(TG, "hazards_and_artifacts", ["Artifacts"], "artifact")]},
        {"file": "archetypes.json", "record_type": "class_archetype", "fields": [],
         "sections": [(TG, "technology_in_the_world", ["Archtypes"], None)]},
        {"file": "traps.json", "record_type": "trap",
         "fields": ["cr", "trap_type", "perception", "disable_device", "trigger", "duration", "reset", "effect"],
         "sections": [(TG, "hazards_and_artifacts", ["Hazards"], None)]},
    ],
    "entities": [
        {"file": "spells.json", "mapper": "spell", "entities": [(TG, "spell")], "link_pages": ["tg-feats-spells"]},
        {"file": "monsters.json", "mapper": "creature", "entities": [(TG, "creature")], "link_pages": ["tg-hazards-ai"]},
    ],
}


# --- NPC Codex ------------------------------------------------------------------------

NPC = "npc_codex"
PRESTIGE_CLASSES = ["Arcane Archer", "Arcane Trickster", "Assassin", "Dragon Disciple", "Duelist",
                    "Eldritch Knight", "Loremaster", "Mystic Theurge", "Pathfinder Chronicler", "Shadowdancer"]
NPC_PAGES = [
    apg_page("npc-codex", "NPC Codex: Using the NPCs",
             "How the NPC Codex's ready-made characters are built and how to use them as antagonists, allies or player characters, with notes on each class.",
             (NPC, "core_class_npcs", ["Core Classes"]), (NPC, "npc_class_npcs", ["NPC Classes"]),
             (NPC, "prestige_class_npcs", ["Prestige Classes"])),
] + [
    apg_page(f"npc-codex-{c.lower()}", f"NPC Codex: {c}s",
             f"Twenty ready-made {c.lower()}s from the NPC Codex, from 1st to 20th level, each as a full stat block.",
             (NPC, "core_class_npcs", [c]))
    for c in CORE_CLASSES
] + [
    apg_page("npc-codex-npc-classes", "NPC Codex: Adepts, Aristocrats, Commoners, Experts and Warriors",
             "Ready-made characters of the five NPC classes, each as a full stat block.",
             *[(NPC, "npc_class_npcs", [c]) for c in ("Adept", "Aristocrat", "Commoner", "Expert", "Warrior")]),
    apg_page("npc-codex-prestige-1", "NPC Codex: Arcane Archers to Eldritch Knights",
             "Ready-made prestige class characters from the arcane archer to the eldritch knight, each as a full stat block.",
             *[(NPC, "prestige_class_npcs", [c]) for c in PRESTIGE_CLASSES[:6]]),
    apg_page("npc-codex-prestige-2", "NPC Codex: Loremasters to Shadowdancers",
             "Ready-made prestige class characters from the loremaster to the shadowdancer, each as a full stat block.",
             *[(NPC, "prestige_class_npcs", [c]) for c in PRESTIGE_CLASSES[6:]]),
]

JOBS["npc-codex"] = {
    # Each stat block's sample character (name, backstory, combat and roleplaying
    # notes) is left out: personal names are Product Identity.
    "drop_named_characters": True,
    "substitute": {
        "as a contact in Cayden Cailean's church": "as a contact in his church",
        "to the church of Asmodeus": "to an evil church",
    },
    "pages": NPC_PAGES,
    "entities": [{"file": "monsters.json", "mapper": "creature", "entities": [(NPC, "creature")],
                  "link_pages": [p["slug"] for p in NPC_PAGES]}],
}


# --- Monster Codex ----------------------------------------------------------------------

MC = "monster_codex"
MC_CHAPTERS = {"boggards": "Boggards", "bugbears": "Bugbears", "drow": "Drow", "duergar": "Duergar",
               "fire_giants": "Fire Giants", "frost_giants": "Frost Giants", "ghouls": "Ghouls", "gnolls": "Gnolls",
               "goblins": "Goblins", "hobgoblins": "Hobgoblins", "kobolds": "Kobolds", "lizardfolk": "Lizardfolk",
               "ogres": "Ogres", "orcs": "Orcs", "ratfolk": "Ratfolk", "sahuagin": "Sahuagin",
               "serpentfolk": "Serpentfolk", "troglodytes": "Troglodytes", "trolls": "Trolls", "vampires": "Vampires"}
MC_PAGES = [
    apg_page(f"mc-{chapter.replace('_', '-')}", f"Monster Codex: {name}",
             f"{name} from the Monster Codex: their society and tactics, new rules (feats, spells, items and more), a range of example {name.lower()} as full stat blocks, and sample encounters.",
             (MC, chapter, ALL))
    for chapter, name in MC_CHAPTERS.items()
] + [
    apg_page("mc-modifying-monsters", "Monster Codex: Modifying Monsters",
             "The Monster Codex appendix on modifying monsters: adding class levels, simple templates and other quick adjustments.",
             (MC, "appendix", ALL)),
]
MC_LINKS = [p["slug"] for p in MC_PAGES]

JOBS["monster-codex"] = {
    "pages": MC_PAGES,
    "data": [{"file": "traps.json", "record_type": "trap",
              "fields": ["cr", "trap_type", "perception", "disable_device", "trigger", "duration", "reset", "effect"],
              "sections": [(MC, "kobolds", ALL, None)]}],
    "entities": [
        {"file": "monsters.json", "mapper": "creature", "entities": [(MC, "creature")], "link_pages": MC_LINKS},
        {"file": "spells.json", "mapper": "spell", "entities": [(MC, "spell")], "link_pages": MC_LINKS},
        {"file": "magic-items.json", "mapper": "item", "where": "magic", "entities": [(MC, "item")],
         "fields": ["aura", "cl", "slot", "price", "weight"], "link_pages": MC_LINKS},
        {"file": "equipment.json", "mapper": "item", "where": "mundane", "entities": [(MC, "item")],
         "fields": ["price", "weight"], "link_pages": MC_LINKS},
    ],
}


# --- Bestiary 2, 3 and 4 -------------------------------------------------------------

BESTIARY_RANGES = {
    'bestiary_2': [
        ('ac', 'ax', 'Achaierai to Axiomite'),
        ('az', "d'", "Azata to D'ziriak"),
        ('da', 'di', 'Daemon to Dinosaur'),
        ('dr', 'fr', 'Dragon Horse to Frost Worm'),
        ('fu', 'if', 'Fungal Crawler to Ifrit'),
        ('in', 'mu', 'Inevitable to Mu Spore'),
        ('ne', 'ql', 'Necrophidius to Qlippoth'),
        ('qu', 'sp', 'Quickling to Spriggan'),
        ('sw', 'zo', 'Swarm to Zombie'),
    ],
    'bestiary_3': [
        ('ad', 'ba', 'Adaro to Baykok'),
        ('be', 'da', 'Behemoth to Daemon'),
        ('de', 'di', 'Deathtrap Ooze to Div'),
        ('dr', 'fo', 'Dragon to Foo Lion'),
        ('ga', 'ja', 'Garden Ooze to Jackalwere'),
        ('je', 'lu', 'Jellyfish to Lukwata'),
        ('ma', 'pl', 'Maftet to Plasma Ooze'),
        ('po', 'sl', 'Popobala to Sleipnir'),
        ('sp', 'tz', 'Sphinx to Tzitzimitl'),
        ('va', 'zu', 'Valkyrie to Zuvembie'),
    ],
    'bestiary_4': [
        ('ab', 'cl', 'Abaia to Clockwork Steed'),
        ('co', 'do', 'Colour Out of Space to Dossenus'),
        ('dr', 'fe', 'Dragon to Festering Spirit'),
        ('fl', 'gi', 'Flesh Colossus to Giant'),
        ('go', 'ji', 'Golem to Jinmenju'),
        ('ju', 'ma', 'Juggernaut to Manitou'),
        ('mi', 'po', 'Mi-Go to Pooka'),
        ('ps', 'sn', 'Psychopomp to Snallygaster'),
        ('so', 'wa', 'Soulbound Mannequin to Wayang'),
        ('we', 'zo', 'Weasel to Zomok'),
    ],
}


def later_bestiary(book):
    number = book.rsplit("_", 1)[1]
    label, prefix = f"Bestiary {number}", f"bestiary-{number}"
    creature = [apg_page(f"{prefix}-{a.replace(chr(39), '')}-{b.replace(chr(39), '')}", f"{label}: {title}",
                         f"{label} stat blocks from {title.replace(' to ', ' to the ')}, each in full: defense, offense, statistics, ecology, special abilities and description.",
                         (book, ENTITIES, f"creature:{a}-{b}"))
                for a, b, title in BESTIARY_RANGES[book]]
    construction = apg_page(f"{prefix}-construction", f"{label}: Construction",
                            f"How to build the {label} constructs: price, caster level and construction requirements for each.",
                            (book, ENTITIES, "item"))
    afflictions = apg_page(f"{prefix}-afflictions", f"{label}: Poisons and Diseases",
                           f"Every poison and disease from the {label} monsters, as a full affliction entry.",
                           (book, ENTITIES, "affliction"))
    has_afflictions = book != "bestiary_4"   # Bestiary 4 has no affliction records
    pages = creature + [construction] + ([afflictions] if has_afflictions else [])
    entities = [
        {"file": "monsters.json", "mapper": "creature", "entities": [(book, "creature")],
         "link_pages": [p["slug"] for p in creature]},
        {"file": "magic-items.json", "mapper": "record", "category": "construct", "entities": [(book, "item")],
         "fields": ["aura", "cl", "slot", "price", "weight"], "link_pages": [construction["slug"]]},
    ]
    if has_afflictions:
        entities.append({"file": "afflictions.json", "mapper": "record", "entities": [(book, "affliction")],
                         "fields": AFFLICTION_FIELDS, "link_pages": [afflictions["slug"]]})
    return {"pages": pages, "entities": entities}


for _book in BESTIARY_RANGES:
    JOBS[_book.replace("_", "-")] = later_bestiary(_book)


# --- Ultimate Combat ---------------------------------------------------------------------

UCB = "ultimate_combat"


def chapter_sections(book, chapter, names):
    return [(book, chapter, [n]) for n in names]


UCB_PAGES = [
    apg_page("ucb-archetypes-1", "Class Options: Ultimate Combat (Alchemist, Bard, Cleric, Druid)",
             "How archetypes and alternate class features work, then Ultimate Combat's new options and archetypes for the alchemist, bard, cleric and druid.",
             *chapter_sections(UCB, "class_archetypes", ["Class Archetypes", "Alchemist", "Bard", "Cleric", "Druid"])),
    apg_page("ucb-archetypes-2", "Class Options: Ultimate Combat (Barbarian, Cavalier)",
             "Ultimate Combat's rage powers, cavalier orders and archetypes for the barbarian and cavalier.",
             *chapter_sections(UCB, "class_archetypes", ["Barbarian", "Cavalier"])),
    apg_page("ucb-archetypes-3", "Class Options: Ultimate Combat (Fighter, Gunslinger, Inquisitor)",
             "Ultimate Combat's fighter archetypes and expanded weapon groups, gunslinger archetypes, and inquisitions and inquisitor archetypes.",
             *chapter_sections(UCB, "class_archetypes", ["Fighter", "Gunslinger", "Inquisitor"])),
    apg_page("ucb-archetypes-4", "Class Options: Ultimate Combat (Magus, Monk)",
             "Ultimate Combat's magus arcana and archetypes, and monk archetypes.",
             *chapter_sections(UCB, "class_archetypes", ["Magus", "Monk"])),
    apg_page("ucb-archetypes-5", "Class Options: Ultimate Combat (Paladin, Ranger, Rogue, Wizard)",
             "Ultimate Combat's archetypes for the paladin, ranger and wizard, and rogue talents, advanced talents and archetypes.",
             *chapter_sections(UCB, "class_archetypes", ["Paladin", "Ranger", "Rogue", "Wizard"])),
] + [
    apg_page(f"ucb-{c}", c.capitalize(),
             f"The {c}, from Ultimate Combat: role, class skills, the full level progression and every class feature.",
             (UCB, ENTITY, f"class/{sub}/{c}"))
    for sub, c in (("base", "gunslinger"), ("base", "ninja"), ("base", "samurai"))
] + [
    apg_page("ucb-feats-a-l", "Feats A to L: Ultimate Combat",
             "The types of feats in Ultimate Combat (critical, grit, performance, style and teamwork among them), then every feat from A to L in full.",
             *chapter_sections(UCB, "feats", ["Types of Feats", "Feat Descriptions"]), (UCB, ENTITIES, "feat:a-l")),
    apg_page("ucb-feats-m-z", "Feats M to Z: Ultimate Combat", "Every Ultimate Combat feat from M to Z, in full.",
             (UCB, ENTITIES, "feat:m-z")),
    apg_page("ucb-spells-a-k", "Spells A to K: Ultimate Combat",
             "Notes on Ultimate Combat's spells, communal spells among them, then every spell from A to K with its full stat block.",
             (UCB, "spell_lists", ALL), (UCB, ENTITIES, "spell:a-k")),
    apg_page("ucb-spells-l-z", "Spells L to Z: Ultimate Combat", "Every Ultimate Combat spell from L to Z with its full stat block.",
             (UCB, ENTITIES, "spell:l-z")),
    apg_page("ucb-eastern-arms", "Eastern Armor and Weapons", "Ultimate Combat's eastern armor and weapons, with their statistics and descriptions.",
             (UCB, "mastering_combat", ["Mastering Combat"]), (UCB, "mastering_combat", ["Eastern Armor and Weapons"])),
    apg_page("ucb-firearms", "Firearms", "Firearms in a campaign, the firearm rules, every firearm and firearm magic items.",
             (UCB, "mastering_combat", ["Firearms"])),
    apg_page("ucb-gladiator-primitive", "Gladiator Weapons and Primitive Arms", "Gladiator weapons, and primitive materials, armor and weapons of the stone and bronze ages.",
             *chapter_sections(UCB, "mastering_combat", ["Gladiator Weapons", "Primitive Armor and Weapons"])),
    apg_page("ucb-duels-performance", "Duels and Performance Combat", "Rules for formal duels, and for fighting before a crowd.",
             *chapter_sections(UCB, "mastering_combat", ["Duels", "Performance Combat"])),
    apg_page("ucb-siege-engines", "Siege Engines", "Siege engine rules, every siege weapon, and structure hardness and hit points.",
             (UCB, "mastering_combat", ["Siege Engines"])),
    apg_page("ucb-variant-rules-1", "Variant Rules: Armor as Damage Reduction and Called Shots",
             "Optional rules from Ultimate Combat: armor that reduces damage instead of preventing hits, and called shots to specific body parts.",
             *chapter_sections(UCB, "variant_rules", ["Variant Rules", "Armor as Damage Reduction", "Called Shots"])),
    apg_page("ucb-variant-rules-2", "Variant Rules: Piecemeal Armor and Wounds and Vigor",
             "Optional rules from Ultimate Combat: armor assembled piece by piece, and hit points split into wounds and vigor.",
             *chapter_sections(UCB, "variant_rules", ["Piecemeal Armor", "Wounds and Vigor"])),
    apg_page("ucb-vehicles", "Vehicles", "Vehicle rules: drivers, propulsion, movement and combat, and every land, water and air vehicle.",
             (UCB, "vehicles", ALL)),
]
UCB_ARCHETYPE_CLASSES = ["Alchemist", "Bard", "Cleric", "Druid", "Barbarian", "Cavalier", "Fighter", "Gunslinger",
                         "Inquisitor", "Magus", "Monk", "Paladin", "Ranger", "Rogue", "Wizard"]
UCB_GEAR_PAGES = ["ucb-eastern-arms", "ucb-firearms", "ucb-gladiator-primitive", "ucb-siege-engines",
                  "ucb-variant-rules-2"]

JOBS["ultimate-combat"] = {
    "substitute": {
        "Pathfinder's world of Golarion uses the rules for emerging guns, which is also the default category of gun rarity detailed in this Pathfinder RPG supplement.":
            "Emerging guns are the default category of gun rarity detailed in this Pathfinder RPG supplement.",
    },
    "pages": UCB_PAGES,
    "data": [
        {"file": "archetypes.json", "record_type": "class_archetype", "fields": [],
         "sections": [(UCB, "class_archetypes", [c], c.lower()) for c in UCB_ARCHETYPE_CLASSES]},
        {"file": "vehicles.json", "record_type": "vehicle", "fields": ["size", "vehicle_type", "squares", "cost", "ac", "hardness", "hp", "base_save", "maximum_speed", "acceleration", "cmb", "cmd", "ramming_damage", "propulsion", "driving_check", "forward_facing", "driving_device", "driving_space", "decks", "crew", "weapons"],
         "sections": [(UCB, "vehicles", ALL, None)]},
    ],
    "entities": [
        {"file": "classes.json", "mapper": "class", "entities": [(UCB, "class")],
         "link_pages": ["ucb-gunslinger", "ucb-ninja", "ucb-samurai"]},
        {"file": "feats.json", "mapper": "feat", "entities": [(UCB, "feat")],
         "link_pages": ["ucb-feats-a-l", "ucb-feats-m-z", "ucb-variant-rules-1", "ucb-variant-rules-2"]},
        {"file": "spells.json", "mapper": "spell", "entities": [(UCB, "spell")],
         "link_pages": ["ucb-spells-a-k", "ucb-spells-l-z"]},
        {"file": "magic-items.json", "mapper": "item", "where": "magic", "entities": [(UCB, "item")],
         "fields": ["aura", "cl", "slot", "price", "weight"], "link_pages": UCB_GEAR_PAGES},
        {"file": "equipment.json", "mapper": "item", "where": "mundane", "entities": [(UCB, "item")],
         "fields": ["price", "weight"], "link_pages": UCB_GEAR_PAGES},
    ],
}


# --- Ultimate Magic ----------------------------------------------------------------------

UM = "ultimate_magic"
UM_WOP_FIRST = ["Becoming a Wordcaster", "Words of Power in the World", "Introducing Words of Power",
                "Learning Words of Power", "Class-Specific Rules", "Arranging Words of Power", "Casting Wordspells",
                "Magic Item Creation", "Examples", "Wordcaster Feats", "Experimental Spellcaster", "Extra Word",
                "Meta Word Mastery", "Class Word Lists"]


def um_options(slug, classes, intro):
    return apg_page(slug, f"Class Options: Ultimate Magic ({', '.join(classes)})", intro,
                    *chapter_sections(UM, "spellcasting_class_options", classes))


UM_PAGES = [
    apg_page("um-magus", "Magus", "The magus, from Ultimate Magic: role, class skills, the full level progression and every class feature.",
             (UM, ENTITY, "class/base/magus")),
    apg_page("um-class-options-1", "Class Options: Ultimate Magic (Alchemist, Bard)",
             "How Ultimate Magic's alternate class features and spellcaster archetypes work, then new discoveries, masterpieces and archetypes for the alchemist and bard.",
             *chapter_sections(UM, "spellcasting_class_options", ["Spellcasting Class Options", "Alchemist", "Bard"])),
    um_options("um-class-options-2", ["Cleric", "Druid"],
               "Variant channeling and cleric archetypes; animal and terrain domains, vermin companions and druid archetypes."),
    um_options("um-class-options-3", ["Inquisitor", "Magus", "Monk", "Paladin"],
               "New inquisitions, magus archetypes, monk vows and paladin options and archetypes from Ultimate Magic."),
    um_options("um-class-options-4", ["Oracle", "Ranger", "Sorcerer"],
               "New oracle mysteries, ranger traps and sorcerer bloodlines, with each class's archetypes."),
    um_options("um-class-options-5", ["Summoner", "Witch", "Wizard"],
               "Eidolon models and evolutions, new hexes and patron themes, arcane discoveries and elemental schools, with each class's archetypes."),
    apg_page("um-feats", "Feats: Ultimate Magic", "The types of feats in Ultimate Magic, then every feat in full.",
             *chapter_sections(UM, "feats", ["Types of Feats", "Feat Descriptions"]), (UM, ENTITIES, "feat")),
] + [
    apg_page(f"um-spells-{a}-{b}", f"Spells {a.upper()} to {b.upper()}: Ultimate Magic",
             f"Every Ultimate Magic spell from {a.upper()} to {b.upper()} with its full stat block.",
             (UM, ENTITIES, f"spell:{a}-{b}"))
    for a, b in (("a", "c"), ("d", "l"), ("m", "r"), ("s", "z"))
] + [
    apg_page("um-spellblights-duels", "Spellblights and Spell Duels",
             "Magical afflictions that corrupt a caster's spells, and rules for formal duels between spellcasters.",
             *chapter_sections(UM, "mastering_magic", ["Mastering Magic", "Spellblights", "Spell Duels"])),
    apg_page("um-familiars", "New Familiars",
             "Statistics for Ultimate Magic's new familiars, from the blue-ringed octopus and the donkey rat to the king crab and the turtle.",
             (UM, ENTITIES, "creature")),
    apg_page("um-constructs", "Building and Modifying Constructs",
             "Building new constructs, repairing them, and construct modifications.",
             (UM, "mastering_magic", ["Building and Modifying Constructs"])),
    apg_page("um-binding-outsiders", "Binding Outsiders", "Calling and binding outsiders, true names, bargaining with them, and the categories of outsider.",
             (UM, "mastering_magic", ["Binding Outsiders"])),
    apg_page("um-spellbooks", "Spellbooks and Preparation Rituals", "Preparation rituals and sample spellbooks with their rituals.",
             (UM, "mastering_magic", ["Spellbooks"])),
    apg_page("um-designing-spells", "Designing Spells",
             "Guidelines for designing new spells: spell research, terminology, level, damage and targets, with Ultimate Magic's new spell descriptors and updated improved familiar list.",
             (UM, "mastering_magic", ["Designing Spells"]), (UM, "updates", ALL)),
    apg_page("um-words-of-power-1", "Words of Power", "The words of power system: learning words, class rules, building and casting wordspells, wordcaster feats and the class word lists.",
             *chapter_sections(UM, "words_of_power", UM_WOP_FIRST)),
    apg_page("um-words-of-power-2", "Words of Power: Effect, Meta and Target Words", "Every effect word, meta word and target word.",
             *chapter_sections(UM, "words_of_power", ["Effect Words", "Meta Words", "Target Words"])),
]
UM_OPTION_CLASSES = ["Alchemist", "Bard", "Cleric", "Druid", "Inquisitor", "Magus", "Monk", "Paladin", "Oracle",
                     "Ranger", "Sorcerer", "Summoner", "Witch", "Wizard"]
UM_LINKS = [p["slug"] for p in UM_PAGES]

JOBS["ultimate-magic"] = {
    "pages": UM_PAGES,
    "data": [
        {"file": "archetypes.json", "record_type": "class_archetype", "fields": [],
         "sections": [(UM, "spellcasting_class_options", [c], c.lower()) for c in UM_OPTION_CLASSES]},
        {"file": "traps.json", "record_type": "trap",
         "fields": ["cr", "trap_type", "perception", "disable_device", "trigger", "duration", "reset", "effect"],
         "sections": [(UM, "spellcasting_class_options", ["Ranger"], None)]},
    ],
    "entities": [
        {"file": "classes.json", "mapper": "class", "entities": [(UM, "class")], "link_pages": ["um-magus"]},
        {"file": "feats.json", "mapper": "feat", "entities": [(UM, "feat")], "link_pages": ["um-feats", "um-words-of-power-1"]},
        {"file": "spells.json", "mapper": "spell", "entities": [(UM, "spell")],
         "link_pages": [s for s in UM_LINKS if s.startswith("um-spells-")]},
        {"file": "magic-items.json", "mapper": "item", "where": "magic", "entities": [(UM, "item")],
         "fields": ["aura", "cl", "slot", "price", "weight"], "link_pages": UM_LINKS},
        {"file": "equipment.json", "mapper": "item", "where": "mundane", "entities": [(UM, "item")],
         "fields": ["price", "weight"], "link_pages": UM_LINKS},
        {"file": "monsters.json", "mapper": "creature", "entities": [(UM, "creature")], "link_pages": ["um-familiars"]},
    ],
}


# --- Ultimate Equipment ------------------------------------------------------------------

UE = "ultimate_equipment"


def ue_page(slug, title, intro, chapter, *paths):
    return apg_page(slug, title, intro, *[(UE, chapter, p if isinstance(p, list) else [p]) for p in paths])


WONDROUS_INTRO = ["Slotted Wondrous Items", "Other Wondrous Items", "Special Wondrous Items", "Activation",
                  "Extradimensional Spaces"]

UE_PAGES = [
    ue_page("ue-armor", "Armor and Special Materials: Ultimate Equipment",
            "Armor statistics and every suit of armor and shield, then the special materials arms and armor can be made from.",
            "arms_and_armor", "Arms and Armor", "Armor", "Special Materials"),
    ue_page("ue-weapons-a-h", "Weapons A to H: Ultimate Equipment",
            "Weapon statistics and tables, then every weapon from A to H.",
            "arms_and_armor", ["Weapons", "@a-h"]),
    ue_page("ue-weapons-i-z", "Weapons I to Z: Ultimate Equipment", "Every weapon from I to Z.",
            "arms_and_armor", ["Weapons", "@i-z"]),
    ue_page("ue-gear-a-f", "Adventuring Gear A to F: Ultimate Equipment",
            "Kits and the adventuring gear tables, then every piece of adventuring gear from A to F.",
            "gear", ["Adventuring Gear", "@a-f"]),
    ue_page("ue-gear-g-z", "Adventuring Gear G to Z: Ultimate Equipment", "Every piece of adventuring gear from G to Z.",
            "gear", ["Adventuring Gear", "@g-z"]),
    ue_page("ue-tools-animals", "Tools, Skill Kits, Animals and Mounts",
            "Tools and skill kits, then animals, mounts, tack and transports.",
            "gear", "Tools and Skill Kits", "Animals, Mounts, and Related Gear"),
    ue_page("ue-clothing-food-services", "Clothing, Trade Goods, Food and Services",
            "Clothing, entertainment and trade goods, food and drink, and lodging and services.",
            "gear", "Clothing", "Entertainment and Trade Goods", "Food and Drink", "Lodging and Services"),
    ue_page("ue-alchemy", "Alchemical Items and Poisons",
            "Alchemical remedies, tools and weapons, and poisons and how to apply them.",
            "gear", "Alchemical Remedies", "Alchemical Tools", "Alchemical Weapons", "Poisons"),
    ue_page("ue-armor-abilities", "Magic Armor and Shield Special Abilities",
            "Caster level, activation and armor for unusual creatures, then every magic armor and shield special ability.",
            "magic_arms_and_armor", "Armor Special Abilities"),
    ue_page("ue-specific-armor", "Specific Magic Armor and Shields", "Every specific magic armor and shield.",
            "magic_arms_and_armor", "Specific Magic Armor and Shields"),
    ue_page("ue-weapon-abilities", "Magic Weapon Special Abilities", "Every magic weapon special ability.",
            "magic_arms_and_armor", "Weapon Special Abilities"),
    ue_page("ue-specific-weapons", "Specific Magic Weapons", "Every specific magic weapon.",
            "magic_arms_and_armor", "Specific Magic Weapons"),
    ue_page("ue-rings", "Rings: Ultimate Equipment", "How rings work, then every magic ring.",
            "rings_rods__staves", "Rings, Rods, and Staves", "Rings"),
    ue_page("ue-rods", "Rods: Ultimate Equipment", "Every rod, metamagic rods among them.", "rings_rods__staves", "Rods"),
    ue_page("ue-staves", "Staves: Ultimate Equipment", "How staves work, then every staff.", "rings_rods__staves", "Staves"),
    ue_page("ue-wondrous-belt-body", "Wondrous Items: Belt and Body",
            "Wondrous item slots, activation and extradimensional spaces, then every belt and body slot item.",
            "wondrous_items", *WONDROUS_INTRO, "Belt", "Body"),
    ue_page("ue-wondrous-chest-feet", "Wondrous Items: Chest, Eyes and Feet", "Every chest, eyes and feet slot item.",
            "wondrous_items", "Chest", "Eyes", "Feet"),
    ue_page("ue-wondrous-hands-head", "Wondrous Items: Hands and Head", "Every hands and head slot item.",
            "wondrous_items", "Hands", "Head"),
    ue_page("ue-wondrous-headband-neck", "Wondrous Items: Headband and Neck", "Every headband and neck slot item.",
            "wondrous_items", "Headbands", "Neck"),
    ue_page("ue-wondrous-shoulders-wrists", "Wondrous Items: Shoulders and Wrists", "Every shoulders and wrists slot item.",
            "wondrous_items", "Shoulders", "Wrists"),
] + [
    ue_page(f"ue-slotless-{a}-{b}", f"Slotless Wondrous Items {a.upper()} to {b.upper()}",
            ("Slotless wondrous item tables, then every slotless item from A to C." if a == "a"
             else f"Every slotless wondrous item from {a.upper()} to {b.upper()}."),
            "wondrous_items", ["Slotless", f"@{a}-{b}"])
    for a, b in (("a", "c"), ("d", "g"), ("h", "m"), ("n", "z"))
] + [
    ue_page("ue-artifacts", "Artifacts: Ultimate Equipment", "Every minor and major artifact.",
            "artifacts_and_other_items", "Artifacts"),
    ue_page("ue-cursed-items", "Cursed Items: Ultimate Equipment",
            "Identifying and removing cursed items, common curse effects, and every specific cursed item.",
            "artifacts_and_other_items", "Cursed Items"),
    ue_page("ue-intelligent-items", "Intelligent Items: Ultimate Equipment",
            "Designing intelligent items: alignment, ability scores, languages, senses, powers, purpose and ego, with specific intelligent items.",
            "artifacts_and_other_items", "Intelligent Items"),
    ue_page("ue-treasure-generator", "Treasure Generator",
            "Ultimate Equipment's three-step treasure generator: the treasure budget, treasure types, and the tables for generating each type.",
            "appendix", "Treasure Generator"),
]
UE_LINKS = [p["slug"] for p in UE_PAGES]

JOBS["ultimate-equipment"] = {
    "substitute": {"Darklands Goggles": "Deepdark Goggles", "Darklands goggles": "Deepdark goggles",
                   "Horns of Naraga": "Horns of the Undead Tyrant"},
    "pages": UE_PAGES,
    "data": [
        {"file": "traps.json", "record_type": "trap",
         "fields": ["cr", "trap_type", "perception", "disable_device", "trigger", "duration", "reset", "effect"],
         "sections": [(UE, "gear", ["Adventuring Gear"], None), (UE, "gear", ["Tools and Skill Kits"], None)]},
    ],
    "entities": [
        {"file": "magic-items.json", "mapper": "item", "where": "magic", "entities": [(UE, "item")],
         "fields": ["aura", "cl", "slot", "price", "weight"], "link_pages": UE_LINKS},
        {"file": "equipment.json", "mapper": "item", "where": "mundane", "entities": [(UE, "item")],
         "fields": ["price", "weight"], "link_pages": UE_LINKS},
    ],
    "oracles": [
        {
            "file": "treasure-generator.json",
            "name": "Pathfinder 1e: Treasure Generator",
            "usage_note": "Ultimate Equipment's random treasure tables. Set a budget from Treasure Values per Encounter, choose treasure types for the creatures, then roll on the type tables and the random armor, weapon, potion, scroll and item tables they point to. Full item descriptions are on the Ultimate Equipment pages.",
            "attribution": "Pathfinder Roleplaying Game Ultimate Equipment, copyright 2012, Paizo Publishing, LLC. Open Game Content under OGL 1.0a; see the hub's Open Game License appendix.",
            "sections": [(UE, "appendix", ["Treasure Generator"])],
        },
    ],
}


# --- Mythic Adventures -------------------------------------------------------------------

MA = "mythic_adventures"
MYTHIC_PATHS = ["Archmage", "Champion", "Guardian", "Hierophant", "Marshal", "Trickster"]


def ma_page(slug, title, intro, *sections):
    return apg_page(slug, title, intro, *sections)


MA_PAGES = [
    ma_page("myth-heroes", "Mythic Heroes",
            "Mythic terms, creating a mythic character, mythic paths, base mythic abilities, gaining tiers and the universal path abilities.",
            (MA, "glossary", ALL), (MA, "mythic_heroes", ["Mythic Heroes"])),
] + [
    ma_page(f"myth-{a.lower()}-{b.lower()}", f"Mythic Paths: {a} and {b}",
            f"The {a.lower()} and {b.lower()} mythic paths: role, classes, bonus hit points, path features, every path ability by tier, and sample builds.",
            (MA, "mythic_heroes", [a]), (MA, "mythic_heroes", [b]))
    for a, b in zip(MYTHIC_PATHS[::2], MYTHIC_PATHS[1::2])
] + [
    ma_page("myth-feats-a-h", "Mythic Feats A to H", "How mythic feats work, then every mythic feat from A to H.",
            *chapter_sections(MA, "mythic_feats", ["Types of Feats", "Feat Descriptions"]), (MA, ENTITIES, "feat:a-h")),
    ma_page("myth-feats-i-z", "Mythic Feats I to Z", "Every mythic feat from I to Z.", (MA, ENTITIES, "feat:i-z")),
    ma_page("myth-spells-a-d", "Mythic Spells A to D",
            "Learning, casting and augmenting mythic spells, the new spells Mythic Adventures adds, then the mythic version of every spell from A to D.",
            (MA, "mythic_spells", ALL), (MA, ENTITIES, "spell"), (MA, ENTITIES, "mythic_spell:a-d")),
    ma_page("myth-spells-e-m", "Mythic Spells E to M", "The mythic version of every spell from E to M.",
            (MA, ENTITIES, "mythic_spell:e-m")),
    ma_page("myth-spells-n-z", "Mythic Spells N to Z", "The mythic version of every spell from N to Z.",
            (MA, ENTITIES, "mythic_spell:n-z")),
    ma_page("myth-game-1", "Running a Mythic Game",
            "Mythic atmosphere and scale, mythic story structure, mythic themes, and designing and rewarding mythic encounters.",
            *chapter_sections(MA, "mythic_game", ["Running a Mythic Game", "Mythic Story Structure", "Mythic Themes",
                                                  "Designing Encounters"])),
    ma_page("myth-game-2", "Mythic Trials, Boons, Flaws and Adventure Ideas",
            "Mythic trials, boons, recurring villains, mythic flaws, and ideas for mythic adventures.",
            *chapter_sections(MA, "mythic_game", ["Mythic Trials", "Mythic Boons", "Recurring Mythic Villains",
                                                  "Mythic Flaws", "Ideas for Mythic Adventures"])),
    ma_page("myth-monsters", "Mythic Monsters",
            "Mythic monster origins and rank, reading a mythic stat block, mythic simple templates, building a mythic creature and new universal monster rules.",
            (MA, "mythic_monsters", ALL)),
] + [
    ma_page(f"myth-bestiary-{a}-{b}", f"Mythic Bestiary: {a.upper()} to {b.upper()}",
            f"Full stat blocks for the mythic monsters from {a.upper()} to {b.upper()}.", (MA, ENTITIES, f"creature:{a}-{b}"))
    for a, b in (("a", "d"), ("e", "l"), ("m", "z"))
] + [
    ma_page("myth-items", "Mythic Magic Items",
            "Mythic magic items: armor and weapon special abilities, specific armor, shields and weapons, and other magic items.",
            *chapter_sections(MA, "mythic_items", ["Mythic Items", "Magic Items"])),
    ma_page("myth-artifacts-legendary", "Mythic Artifacts and Legendary Items",
            "Minor and major mythic artifacts, then legendary items: becoming legendary, legendary abilities and legendary surge.",
            *chapter_sections(MA, "mythic_items", ["Artifacts", "Legendary Items"])),
]
MA_LINKS = [p["slug"] for p in MA_PAGES]

JOBS["mythic-adventures"] = {
    "substitute": {
        "If your game is set on Golarion (or some other established world),": "If your game is set in an established world,",
        "Bow of Erastil": "Bow of the Hunter",
        "Cayden's Cup": "Reveler's Cup",
    },
    "pages": MA_PAGES,
    "data": [
        {"file": "mythic-path-abilities.json", "record_type": "ability", "fields": [],
         "sections": [(MA, "mythic_heroes", ["Mythic Heroes"], "universal")]
                     + [(MA, "mythic_heroes", [p], p.lower()) for p in MYTHIC_PATHS]},
    ],
    "entities": [
        {"file": "feats.json", "mapper": "feat", "entities": [(MA, "feat")], "link_pages": ["myth-feats-a-h", "myth-feats-i-z"]},
        {"file": "spells.json", "mapper": "spell", "entities": [(MA, "spell")], "link_pages": ["myth-spells-a-d"]},
        {"file": "mythic-spells.json", "mapper": "record", "entities": [(MA, "mythic_spell")], "fields": ["spell_source"],
         "category": "mythic spell", "link_pages": ["myth-spells-a-d", "myth-spells-e-m", "myth-spells-n-z"]},
        {"file": "magic-items.json", "mapper": "item", "where": "magic", "entities": [(MA, "item")],
         "fields": ["aura", "cl", "slot", "price", "weight"], "link_pages": MA_LINKS},
        {"file": "equipment.json", "mapper": "item", "where": "mundane", "entities": [(MA, "item")],
         "fields": ["price", "weight"], "link_pages": MA_LINKS},
        {"file": "monsters.json", "mapper": "creature", "entities": [(MA, "creature")],
         "link_pages": [s for s in MA_LINKS if s.startswith("myth-bestiary-")]},
    ],
}


# --- Advanced Class Guide ------------------------------------------------------------------
# PSRD-Data ships this book only as book-acg.db; ingest.py writes its folder tree
# with db_export.py first (checked byte for byte against seven books that ship both ways).

ACG = "advanced_class_guide"
ACG_CLASSES = ["arcanist", "bloodrager", "brawler", "hunter", "investigator", "shaman", "skald", "slayer",
               "swashbuckler", "warpriest"]
ACG_OPTION_GROUPS = [
    ["Class Options", "Alchemist", "Arcanist", "Barbarian", "Bard", "Bloodrager"],
    ["Brawler", "Cavalier", "Cleric", "Druid", "Fighter", "Gunslinger"],
    ["Hunter", "Inquisitor", "Investigator", "Magus", "Monk"],
    ["Oracle", "Paladin", "Ranger", "Rogue", "Shaman"],
    ["Skald", "Slayer", "Sorcerer", "Summoner"],
    ["Swashbuckler", "Warpriest", "Witch", "Wizard"],
]


def acg_options(number, names):
    classes = [n for n in names if n != "Class Options"]
    intro = ("How the Advanced Class Guide's archetypes and class options work, then " if "Class Options" in names
             else "") + f"new options and archetypes for the {', '.join(c.lower() for c in classes[:-1])} and {classes[-1].lower()}."
    return apg_page(f"acg-class-options-{number}", f"Class Options: Advanced Class Guide ({', '.join(classes)})",
                    intro[0].upper() + intro[1:], *chapter_sections(ACG, "class_options", names))


ACG_PAGES = [
    apg_page("acg-hybrid-classes", "Hybrid Classes",
             "How the Advanced Class Guide's ten hybrid classes are built from two parent classes, and favored class options for the core races.",
             (ACG, "hybrid_classes", ALL)),
] + [
    apg_page(f"acg-{c}", c.capitalize(),
             f"The {c}, a hybrid class from the Advanced Class Guide: role, class skills, the full level progression and every class feature.",
             (ACG, ENTITY, f"class/hybrid/{c}"))
    for c in ACG_CLASSES
] + [acg_options(i, names) for i, names in enumerate(ACG_OPTION_GROUPS, 1)] + [
    apg_page("acg-feats-a-l", "Feats A to L: Advanced Class Guide",
             "The types of feats in the Advanced Class Guide, then every feat from A to L in full.",
             *chapter_sections(ACG, "feats", ["Types of Feats", "Feat Descriptions"]), (ACG, ENTITIES, "feat:a-l")),
    apg_page("acg-feats-m-z", "Feats M to Z: Advanced Class Guide", "Every Advanced Class Guide feat from M to Z, in full.",
             (ACG, ENTITIES, "feat:m-z")),
    apg_page("acg-spells-a-k", "Spells A to K: Advanced Class Guide",
             "Notes on the Advanced Class Guide's spells, then every spell from A to K with its full stat block.",
             (ACG, "spell_lists", ALL), (ACG, ENTITIES, "spell:a-k")),
    apg_page("acg-spells-l-z", "Spells L to Z: Advanced Class Guide", "Every Advanced Class Guide spell from L to Z with its full stat block.",
             (ACG, ENTITIES, "spell:l-z")),
    apg_page("acg-gear", "Gear: Advanced Class Guide",
             "New adventuring gear and alchemical remedies, tools and weapons from the Advanced Class Guide.",
             *chapter_sections(ACG, "gear", ["Gear", "Adventuring Gear", "Alchemical Remedies", "Alchemical Tools", "Alchemical Weapons"])),
    apg_page("acg-magic-items", "Magic Items: Advanced Class Guide",
             "New specific armor, shields and weapons, armor and weapon special abilities, rings, rods and staves from the Advanced Class Guide.",
             *chapter_sections(ACG, "gear", ["Specific Armors & Shields", "Armor Special Abilities", "Specific Weapons",
                                             "Weapon Special Abilities", "Rings", "Rods", "Staves"])),
    apg_page("acg-wondrous-items", "Wondrous Items: Advanced Class Guide", "The Advanced Class Guide's wondrous items.",
             (ACG, "gear", ["Wondrous Items"])),
    apg_page("acg-designing-classes", "Designing Classes",
             "Guidance on choosing between a class, an archetype and a prestige class, then designing each: hit dice, skills, saves, features and balance.",
             (ACG, "designing_classes", ALL)),
]
ACG_OPTION_CLASSES = [n for group in ACG_OPTION_GROUPS for n in group if n != "Class Options"]
ACG_GEAR_PAGES = ["acg-gear", "acg-magic-items", "acg-wondrous-items"]

JOBS["advanced-class-guide"] = {
    "from_db": {ACG: "book-acg.db"},
    "pages": ACG_PAGES,
    "data": [
        {"file": "archetypes.json", "record_type": "class_archetype", "fields": [],
         "sections": [(ACG, "class_options", [c], c.lower()) for c in ACG_OPTION_CLASSES]},
    ],
    "entities": [
        {"file": "classes.json", "mapper": "class", "entities": [(ACG, "class")],
         "link_pages": [f"acg-{c}" for c in ACG_CLASSES]},
        {"file": "feats.json", "mapper": "feat", "entities": [(ACG, "feat")], "link_pages": ["acg-feats-a-l", "acg-feats-m-z"]},
        {"file": "spells.json", "mapper": "spell", "entities": [(ACG, "spell")],
         "link_pages": ["acg-spells-a-k", "acg-spells-l-z"]},
        {"file": "magic-items.json", "mapper": "item", "where": "magic", "entities": [(ACG, "item")],
         "fields": ["aura", "cl", "slot", "price", "weight"], "link_pages": ACG_GEAR_PAGES},
        {"file": "equipment.json", "mapper": "item", "where": "mundane", "entities": [(ACG, "item")],
         "fields": ["price", "weight"], "link_pages": ACG_GEAR_PAGES},
    ],
}
