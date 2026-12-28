"""How the Black Flag Reference Document divides into hub pages.

Each page starts at a heading in the document: (kind, text) names it, kind
being the block kind markdown.py gives it ("h1" for a chapter title, which is
not printed) and text its words in capitals. A page runs to the start of the
next. Long alphabetical runs (spells, rituals, magic items, monsters) are cut
at the first entry of each letter range in ALPHABETICAL.
"""

PAGES = [
    # (start, folder, slug, title)
    (("h1", "CHARACTER CREATION & LEVELING"), "rules", "character-creation", "Character Creation and Leveling"),
    (("h1", "CHARACTER CLASSES"), "classes", "barbarian", "Barbarian"),
    (("h2", "BARD"), "classes", "bard", "Bard"),
    (("h2", "CLERIC"), "classes", "cleric", "Cleric"),
    (("h2", "DRUID"), "classes", "druid", "Druid"),
    (("h2", "FIGHTER"), "classes", "fighter", "Fighter"),
    (("h2", "MECHANIST"), "classes", "mechanist", "Mechanist"),
    (("h2", "MONK"), "classes", "monk", "Monk"),
    (("h2", "PALADIN"), "classes", "paladin", "Paladin"),
    (("h2", "RANGER"), "classes", "ranger", "Ranger"),
    (("h2", "ROGUE"), "classes", "rogue", "Rogue"),
    (("h2", "SORCERER"), "classes", "sorcerer", "Sorcerer"),
    (("h2", "THEURGE"), "classes", "theurge", "Theurge"),
    (("h2", "VANGUARD"), "classes", "vanguard", "Vanguard"),
    (("h2", "WARLOCK"), "classes", "warlock", "Warlock"),
    (("h2", "WITCH"), "classes", "witch", "Witch"),
    (("h2", "WIZARD"), "classes", "wizard", "Wizard"),
    (("h1", "LINEAGE AND HERITAGE"), "rules", "lineage-and-heritage", "Lineage and Heritage"),
    (("h1", "BACKGROUNDS AND TALENTS"), "rules", "backgrounds-and-talents", "Backgrounds and Talents"),
    (("h1", "GODS & PANTHEONS"), "rules", "gods-and-pantheons", "Gods and Pantheons"),
    # Currency closes the gods chapter in the document; it is about coins, so it opens Equipment here
    (("h2", "CURRENCY"), "equipment", "equipment", "Equipment"),
    (("h2", "MOUNTS"), "equipment", "mounts-and-services", "Mounts and Services"),
    (("h2", "FIREARMS"), "equipment", "firearms", "Firearms"),
    (("h2", "SIEGE WEAPONS"), "equipment", "siege-weapons", "Siege Weapons"),
    (("h2", "VEHICLES"), "equipment", "vehicles", "Vehicles"),
    (("h2", "MAGIC ITEMS"), "magic-items", "using-magic-items", "Using Magic Items"),
    (("h3", "MAGIC ITEM DESCRIPTIONS"), "magic-items", None, "Magic Items"),
    (("h1", "PLAYING THE GAME"), "rules", "playing-the-game", "Playing the Game"),
    (("h2", "ADVENTURING"), "rules", "adventuring", "Adventuring"),
    (("h2", "PLANES OF EXISTENCE"), "rules", "planes-of-existence", "Planes of Existence"),
    (("h2", "LIFE AND DEATH"), "rules", "life-and-death", "Life and Death"),
    (("h2", "ENCOUNTER GAMEPLAY"), "rules", "encounter-gameplay", "Encounter Gameplay"),
    (("h2", "BETWEEN ADVENTURES"), "rules", "between-adventures", "Between Adventures"),
    (("h1", "RUNNING THE GAME"), "gm", "running-the-game", "Running the Game"),
    (("h2", "ENVIRONMENTAL HAZARDS"), "gm", "environmental-hazards", "Environmental Hazards"),
    (("h1", "SPELLCASTING"), "spells", "spellcasting", "Spellcasting"),
    (("h2", "SPELL LISTS"), "spells", "spell-lists", "Spell Lists"),
    (("h2", "SPELL DESCRIPTIONS"), "spells", None, "Spells"),
    (("h2", "RITUAL DESCRIPTIONS"), "spells", None, "Rituals"),
    (("h1", "MONSTERS"), "monsters", "stat-blocks", "Monster Stat Blocks"),
    (("h1", "MONSTERS A TO Z"), "monsters", None, "Monsters"),
    (("h3", "ANIMALS"), "monsters", None, "Animals"),
    (("h1", "CONDITIONS"), "rules", "conditions", "Conditions"),
]

# Pages with slug None are cut into smaller pages. A flat alphabetical run is
# cut into letter ranges by each entry's first letter. Monsters are cut at named
# entries instead: a group ("Demons") lists its members out of alphabetical
# order, and the dragons sort under D however their names begin.
ALPHABETICAL = {
    # title: (entry block kind, ranges)
    "Magic Items": ("h4", ["a-c", "d-h", "i-o", "p-r", "s-z"]),
    "Spells": ("title", ["a-b", "c", "d-e", "f-h", "i-m", "n-r", "s", "t-z"]),
    "Rituals": ("title", ["a-c", "d-h", "i-o", "p-w"]),
    "Animals": ("title", ["a-c", "d-l", "m-r", "s-w"]),
}

MONSTER_PAGES = [
    # (slug, title, first entry)
    ("a-c", "Monsters A–C", "ABOLETH"),
    ("d", "Monsters D", "DARKMANTLE"),
    ("dragons-black-to-bronze", "Dragons: Black to Bronze", "BLACK DRAGON WYRMLING"),
    ("dragons-copper-to-green", "Dragons: Copper to Green", "COPPER DRAGON WYRMLING"),
    ("dragons-red-to-white", "Dragons: Red to White", "RED DRAGON WYRMLING"),
    ("d-g", "Monsters D–G", "PSEUDODRAGON"),
    ("g-h", "Monsters G–H", "GIBBERING MOUTHER"),
    ("i-l", "Monsters I–L", "INSATIABLE BROOD"),
    ("m-o", "Monsters M–O", "MAGMIN"),
    ("p-s", "Monsters P–S", "PEGASUS"),
    ("s-z", "Monsters S–Z", "SPRITE"),
]

# Tables the document sets wherever they fit on the page, moved to the entry
# they belong to: caption -> the title or heading of that entry.
FLOATS = {
    "LEVERS ON THE APPARATUS": "APPARATUS OF THE CRAB",
    "PATCH EFFECTS": "ROBE OF USEFUL ITEMS",
    "WAND OF WONDER EFFECTS": "WAND OF WONDER",
    "CONFUSION EFFECTS": "CONFUSION",
}

# Tables set inside the section after the one they belong to, moved to just
# before the heading named.
FLOATS_BEFORE = {
    "WEAPONS": "WEAPON PROPERTIES",
}
