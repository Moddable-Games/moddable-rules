"""How the System Reference Document 5.2.1 divides into hub pages.

Each page starts at a heading in the document: (kind, text) names it, kind
being the block kind markdown.py gives it ("h1" for a chapter title, which is
not printed) and text its words in capitals. A page runs to the start of the
next. Long alphabetical runs (the glossary, spells, magic items, monsters,
animals) are cut at the first entry of each letter range in ALPHABETICAL.
"""

PAGES = [
    # (start, folder, slug, title)
    (("h1", "PLAYING THE GAME"), "rules", "playing-the-game", "Playing the Game"),
    (("h2", "ACTIONS"), "rules", "actions", "Actions, Social Interaction and Exploration"),
    (("h2", "COMBAT"), "rules", "combat", "Combat"),
    (("h2", "DAMAGE AND HEALING"), "rules", "damage-and-healing", "Damage and Healing"),
    (("h1", "CHARACTER CREATION"), "rules", "character-creation", "Character Creation"),
    (("h2", "MULTICLASSING"), "rules", "multiclassing", "Multiclassing and Trinkets"),
    (("h1", "CLASSES"), "classes", "barbarian", "Barbarian"),
    (("h2", "BARD"), "classes", "bard", "Bard"),
    (("h2", "CLERIC"), "classes", "cleric", "Cleric"),
    (("h2", "DRUID"), "classes", "druid", "Druid"),
    (("h2", "FIGHTER"), "classes", "fighter", "Fighter"),
    (("h2", "MONK"), "classes", "monk", "Monk"),
    (("h2", "PALADIN"), "classes", "paladin", "Paladin"),
    (("h2", "RANGER"), "classes", "ranger", "Ranger"),
    (("h2", "ROGUE"), "classes", "rogue", "Rogue"),
    (("h2", "SORCERER"), "classes", "sorcerer", "Sorcerer"),
    (("h2", "WARLOCK"), "classes", "warlock", "Warlock"),
    (("h2", "WIZARD"), "classes", "wizard", "Wizard"),
    (("h1", "CHARACTER ORIGINS"), "origins", "backgrounds", "Character Backgrounds"),
    (("h2", "CHARACTER SPECIES"), "origins", "species", "Character Species"),
    (("h1", "FEATS"), "origins", "feats", "Feats"),
    (("h1", "EQUIPMENT"), "equipment", "equipment", "Coins, Weapons, Armor and Tools"),
    (("h2", "ADVENTURING GEAR"), "equipment", "adventuring-gear", "Adventuring Gear"),
    (("h2", "MOUNTS AND VEHICLES"), "equipment", "mounts-and-services", "Mounts, Vehicles and Services"),
    (("h2", "CRAFTING NONMAGICAL ITEMS"), "equipment", "crafting", "Crafting"),
    (("h1", "SPELLS"), "spells", "spellcasting", "Spellcasting"),
    (("h2", "SPELL DESCRIPTIONS"), "spells", None, "Spells"),
    (("h1", "RULES GLOSSARY"), "rules", None, "Rules Glossary"),
    (("h1", "GAMEPLAY TOOLBOX"), "gm", "gameplay-toolbox", "Gameplay Toolbox"),
    (("h2", "COMBAT ENCOUNTERS"), "gm", "combat-encounters", "Combat Encounters"),
    (("h1", "MAGIC ITEMS"), "magic-items", "using-magic-items", "Using Magic Items"),
    (("h2", "MAGIC ITEMS A–Z"), "magic-items", None, "Magic Items"),
    (("h1", "MONSTERS"), "monsters", "stat-blocks", "Monster Stat Blocks"),
    (("h1", "MONSTERS A–Z"), "monsters", None, "Monsters"),
    (("h1", "ANIMALS"), "monsters", None, "Animals"),
]

# Pages with slug None are cut into letter ranges by each entry's first
# letter: title -> (entry block kind, slug prefix, ranges). Monster entries are
# the h2 headings ("Aboleth", "Black Dragons"), which run in alphabetical order.
ALPHABETICAL = {
    "Rules Glossary": ("h4", "glossary-", ["a-c", "d-h", "i-r", "s-z"]),
    "Spells": ("h4", "", ["a-b", "c", "d-e", "f-h", "i-l", "m-o", "p-r", "s", "t-z"]),
    "Magic Items": ("h4", "", ["a-b", "c-d", "e-h", "i-o", "p-r", "s", "t-z"]),
    "Monsters": ("h2", "", ["a-b", "c", "d", "e-g", "h-l", "m-o", "p-r", "s", "t-z"]),
    "Animals": ("title", "animals-", ["a-b", "c-f", "g", "h-p", "r-z"]),
}

# Tables the document sets wherever they fit on the page, moved to the entry
# they belong to: caption -> the title or heading of that entry.
FLOATS = {}

# Tables set inside the section after the one they belong to, moved to just
# before the heading named.
FLOATS_BEFORE = {}

# Boxed sidebars the reading order puts inside the text they stand beside:
# heading -> (heading to move it before, paragraphs that go with it). The
# Unaligned Creatures box heads page 21, halfway through the nine alignments.
SIDEBARS = {
    "UNALIGNED CREATURES": ("STEP 5: CHARACTER CREATION DETAILS", 1),
}
