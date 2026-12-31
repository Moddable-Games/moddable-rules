# Moddable Rules

The official rulebook system for all games published by [Moddable Games](https://moddable.games). Each game gets its own themed rulebook built from a shared design system.

**[Browse Rulebooks](https://rules.moddable.games)**

---

## Games

| Game | Version | Players | Variants | Status |
|------|---------|---------|----------|--------|
| **Nukes** | 0.9.8 | 2–3 | 4 | Live |
| **Mongo** | 0.9.2 | 2–8 | — | Dev |
| **Endless Skies** | 0.4.0 | 2–8 | — | Dev |
| **Baristasaurus** | 0.1.2 | 2–5 | — | Playtest |
| **Harvesters** | 0.1.0 | 2–4 | — | Dev |

---

## Classics (24 games, 128 variants)

| Game | Variants | Status |
|------|----------|--------|
| **Draughts** | 20 | Live |
| **Go** | 14 | Live |
| **The Landlord's Game** | 5 | Live |
| **Pachisi** | 3 | Live |
| **Chaupar** | 1 | Live |
| **Halma** | 2 | Live |
| **Stern-Halma** | 5 | Live |
| **Reversi** | 3 | Live |
| **Mancala** | 8 | Live |
| **Backgammon** | 8 | Live |
| **Nine Men's Morris** | 7 | Live |
| **Shogi** | 24 | Live |
| **Xiangqi** | 9 | Live |
| **Tafl** | 4 | Live |
| **Hex** | 8 | Live |
| **Asalto** | 2 | Live |
| **L'Attaque** | 4 | Live |
| **Royal Game of Ur** | — | Live |
| **Fanorona** | — | Live |
| **Surakarta** | — | Live |
| **Agon** | — | Live |
| **Dou Shou Qi** | — | Live |
| **Nyout** | — | Live |
| **Senet** | 1 | Live |

---

## Component Hubs (6 hubs, 40 games)

| Hub | Games | Status |
|-----|-------|--------|
| **Standard 52-Card Deck** | 20 | Live |
| **Standard Dice** | 5 | Live |
| **Double-Six Dominoes** | 4 | Live |
| **Flower 48** | 4 | Live |
| **Mahjong** | 5 | Live |
| **Bavarian 32** | 2 | Live |

---

## RPGs (10 systems, 177 pages)

| Game | Pages | Status |
|------|-------|--------|
| **D&D 5e** | 50 | Live |
| **Pathfinder 1e** | 39 | Live |
| **Ironsworn** | 6 | Live |
| **Starforged** | 12 | Live |
| **Dungeon World** | 25 | Live |
| **Fate Core** | 13 | Live |
| **Cairn** | 16 | Live |
| **Basic Roleplaying** | 8 | Live |
| **Knave** | 5 | Live |
| **Maze Rats** | 3 | Live |

---

## Mods

| Mod | Base Game | Version | Variants | Status |
|-----|-----------|---------|----------|--------|
| **Moddable Chess** | Chess | 0.6.0 | 154 | Alpha |
| **Dungeon Chess** | Chess | 0.2.1 | — | Alpha |
| **Talisman Worlds** | Talisman 4e | 0.3.0 | — | Dev |
| **Hyper Imperium** | Twilight Imperium 4e | 0.7.0 | — | Live |
| **Econopoly** | Monopoly | 0.2.0 | — | Live |

---

## Project Structure

```
games/
  nukes/                 Full rulebook (live)
  mongo/                 Placeholder (content pending playtest)
  endless-skies/         Placeholder (content in development)
  baristasaurus/         Rulebook (playtest)
  dungeon-chess/         Full rulebook (alpha) — mod of Chess
  talisman-worlds/       Rulebook (dev) — mod of Talisman 4e
  hyper-imperium/        Full rulebook (live) — mod of TI4
  econopoly/             Full rulebook (live) — mod of Monopoly
  chess/                 Variant library hub + 154 sub-pages (alpha) — platform
shared/
  css/                   Design tokens, base styles, components
  fonts/                 Self-hosted WOFF2 web fonts
  templates/             Shared fallback shell template
  logos/                 Moddable brand assets
build/
  gen-og.py             OG image generator (blueprint aesthetic, Pillow)
js/
  build.mjs             Multi-game build system (+ variant sub-pages + search index)
  build-index.mjs       Standalone search index generator
  landing.js            Landing page filter pills
  pdf.mjs               PDF generation (Puppeteer)
  pdf-paginate.mjs      Manual pagination engine
  toc.js                Client-side TOC with scroll tracking
css/
  landing.css           Landing page styles
dist/                   BUILD OUTPUT (all games)
index.html             Landing page (game selector)
version.txt            Single-source version number
bump.sh                Version bump + query string propagation
```

Each game directory contains:
```
games/{slug}/
  content/rulebook.md    Canonical rules source
  content/variants/*.md  Sub-pages (if variants: true in frontmatter)
  templates/
    shell.html           Game-specific HTML shell
    variant-shell.html   Template for variant sub-pages
    partials/            Visual components (unit cards, etc.)
  diagrams/svg/          SVG illustrations
  theme.css              Game colour palette and overrides
  logos/                 Game-specific artwork
  pdf/                   Generated PDFs
```

Games with `variants: true` in their frontmatter get individual sub-pages built to `dist/{slug}/variants/{variant-slug}/index.html`.

---

## Build

Requires Node.js 18+.

```bash
npm install --ignore-scripts
npm run build              # Build all games → dist/ (includes search index)
npm run build:game nukes   # Build one game
npm run index              # Rebuild search index only
npm run pdf                # Generate all PDFs
npm run pdf:game nukes     # Generate PDF for one game
npm run og                 # Generate all OG images (requires Pillow)
```

The build reads each game's `content/rulebook.md`, resolves includes and SVGs, renders markdown to HTML, applies the game's theme, and outputs to `dist/{slug}/index.html`. It also generates `dist/rules-index.json` — a structured search index consumed by the Rules Referee widget on moddable.games.

### Search Index API

The build outputs `dist/rules-index.json` (also available via `npm run index`), served at:

```
https://rules.moddable.games/dist/rules-index.json
```

Each entry contains:
```json
{
  "game": "nukes",
  "gameTitle": "Nukes",
  "section": "Combat",
  "heading": "Calculating Strength",
  "content": "First ~200 chars of the section body...",
  "anchor": "calculating-strength"
}
```

Links to full rules: `https://rules.moddable.games/dist/{game}/#anchor`

---

## Adding a New Game

1. Create `games/{slug}/content/rulebook.md` with YAML frontmatter:
   ```yaml
   ---
   title: "Game Name — Official Rulebook"
   version: "0.1.0"
   slug: "game-slug"
   players: "2–4"
   duration: "60 min"
   age: "12+"
   tagline: "One-line description"
   ---
   ```
2. Create `games/{slug}/theme.css` (override CSS custom properties)
3. Create `games/{slug}/templates/shell.html` (or rely on `shared/templates/shell.html`)
4. Run `npm run build` — the system auto-discovers games with `content/rulebook.md`

---

## Design System

The shared CSS uses semantic custom properties that each game's theme overrides:

| Variable | Purpose |
|----------|---------|
| `--accent` | Primary accent colour |
| `--bg-primary` | Page background |
| `--bg-dark` | Dark sections (header, ref page) |
| `--heading-color` | H2 colour |
| `--text-primary` | Body text |
| `--divider-color` | Section borders |

---

## Changelog

#### 2026-12-31
- Gygax Chess for Four, a Moddable design: Gygax Chess's three stacked boards as crosses, four armies of 42, every seat for itself; a checkmated army leaves the board
- Gygax Chess and Raumschach diagrams show their top board's label
- Shako declares its Elephant is drawn as an elephant, so piece sets with an elephant can draw it

#### 2026-12-29
- Character sheets for the System Reference Document 5.2.1, Black Flag Reference Document, Masks and GUMSHOE hubs, each a printable page linked from its hub's index, with an interactive generator. SRD 5.2.1 rolls ability scores by its Random Generation method and Black Flag assigns its standard array; the Masks sheet holds what every playbook shares, with the five Labels from -2 to +3; the GUMSHOE sheet leaves its ability rows to be filled in, since the SRD leaves the lists to each game
- Character sheets with figures worked out from the ability scores (Armor Class, Initiative, Speed and the like) now print them under the scores; death saves print as a successes row and a failures row; a blank numbered track no longer comes with 0 circled. The Fifth Edition, Pathfinder, Ironsworn and Starforged sheets change with them
- Mausritter's index links its character sheet, as every other RPG hub's does
- Homepage: each filter shows how many games it holds, and a Playable switch narrows any filter to games the engine can play; cards say how many variants, games or rules pages they hold (Chess: 155 variants)
- Homepage: Chess sits with the classics, with a pawn for its logo; the Platforms filter is gone, and the six games with no filter of their own (Agon, Jungle, Nyout, Asalto, L'Attaque, Harvesters) now appear under Classics or Games
- GUMSHOE's QuickShock foes give their tags as a list, as every other hub does, where they were a single string
- SRD 5.2.1 and Black Flag tables: a cell run that crosses a column edge is split there even when its capitals push the estimate short, mending the Warlock row of the Class Overview, the Hand Crossbow's damage, three two-column tables and the armour captions, and Black Flag's Lightning and Citrine row; the Unaligned Creatures box now follows the nine alignments rather than splitting them

#### 2026-12-28
- New RPG hub: the System Reference Document 5.2.1, the 2024 fifth edition rules under CC BY 4.0, transcribed from the publisher's PDF beside the existing SRD 5.1 hub. 64 pages cover playing the game, character creation, the twelve classes with their tables and spell lists, backgrounds, species and feats, equipment and crafting, spellcasting and every spell, the rules glossary, the Game Master's toolbox, magic items, and the monsters and animals with their ability tables, with spells, monsters, magic items and conditions as JSON. The licence grants no trademark, so the three sentences that name the game are reworded and a check keeps the name out
- Black Flag's monster pages: ability lines whose names wrap are read as one row, a bold or bold-italic name broken over two lines is joined, and paragraphs no longer run together where a cleanup crossed a blank line
- New RPG hub: the Black Flag Reference Document 1.2, Kobold Press's open fantasy rules under CC BY 4.0, transcribed from the reference PDF. 70 pages cover lineages, heritages, backgrounds, talents, all sixteen classes with their progression tables, equipment, the rules of play, spellcasting with every spell and ritual, magic items, running the game and the monster chapters, with spells, monsters, magic items and conditions as JSON
- The broken-table check reads a table row as a line that begins with a pipe or holds a separator. A pipe inside running text is punctuation, as in Black Flag's stat blocks ("Resistant acid | Aberrant Resilience")
- New RPG hub: Masks: A New Generation, transcribed from the core book under its CC BY 4.0 grant. 32 pages cover the rules, every move, all ten playbooks with their sheets (starting Labels read from the highlighted value on each sheet), advancement, adult moves and the GM chapters, with playbooks, moves and conditions as JSON. The book keeps its setting and characters out of the grant, so the setting chapter and the example text are left out, and rules that name the city or a character in passing read "the city" or "a villain"; a reserved-names check keeps them out
- Wolf Chess and Nine Holes have their OG images
- Fox and Hounds (Square Grid), Nine Holes (Morris) and Wolf Chess written and playable, each from two sources: Wikipedia with BoardGameGeek, What Do We Do All Day, and Hans Bodlaender's transcription of von Wilpert's 1943 booklet. Where they differ (the fox's square, Wolf Chess's black array and promotions) both readings are recorded
- Giveaway now plays the FICS rules for losing chess, cited from Wikipedia and the Chess Variant Pages: a stalemate is won by the player with fewer pieces left, equal numbers draw, and a pawn may promote to King. It had made a stalemate a loss for the stalemated player, a rule no source gives. Antichess, Giveaway and Suicide Chess each name their rule set (International, FICS, AISE) in place of a sentence calling this library's own split authoritative
- Fox and Geese, Picaria, Clobber and Three Musketeers are playable, each with its board on its page. Picaria loses when a player cannot move, as every morris game the engine plays does; neither source gives a standard rule, so this is recorded as an approximation. So is a Three Musketeers draw when the enemies cannot move, a case the sources do not cover
- Embassy Chess shows its board, now that the Cardinal and Marshall are drawn with their own art. Grand Chess's board is corrected the same way, as are the Cannons on the Shako and Metamachy boards
- Seventeen chess boards draw each fairy piece with an image of that piece, where they had borrowed whatever image shared its letter: Camels, an Eagle, Khan's Kheshig, Shinobi's Monk and Chunin (a lance), Spartan's Captain, Synochess's Advisor and the Turkish Ratha (a chariot) from licensed art, and a lettered disc for the Mann, Crocodile, Centurion, Champion, Coordinator, Empire's Cardinal and Khan's Archer, which no set draws

#### 2026-12-23
- Picaria, the Zuni and Pueblo three-in-a-row game, joins the Morris family from Wikipedia and Math Central (two sources that differ only on whether the centre is barred at the start). Rules only until the engine plays it
- New hub, Square Grid & Counters: games for a board of squares of any size and plain counters. Clobber (Albert, Grossman and Nowakowski, 2001), from the inventors' paper and Science News, and Three Musketeers (Sackson's *A Gamut of Games*, 1969). Rules only until the engine plays them
- Embassy Chess (Kevin Hill, 2005): a 10×8 board with Marshall and Cardinal, and four ways to castle. The engine offers two of them, and its board stays off the page until the Cardinal is drawn with the right art
- Fox and Geese joins the Asalto family: fifteen geese and the rules from Masters Traditional Games, with Wikipedia's thirteen-geese version recorded where the two disagree. Rules only until the engine plays it
- Suicide Chess follows the AISE rules from the Chess Variant Pages: stalemate draws, and pawns may promote to King (previously barred)
- The SRD 5.1 hub (`dnd-5e`) is titled System Reference Document 5.1. The Creative Commons SRD licenses the rules, not the Dungeons & Dragons name
- Antichess says which losing-chess rules it plays (the International rules, where the stalemated player wins) and lists the FICS and joint stalemate rules
- Every character generator names the rules heading its dice come from, and a check fails one that doesn't. D&D 5e's 4d6-keep-three had no source: SRD 5.1 gives no method, so Using Ability Scores now carries SRD 5.2.1's three methods, credited as that SRD asks. Pathfinder's method was already on its Getting Started page. The D&D hub's credit line is now the exact SRD 5.1 statement
- Oracle recipes (Starforged's encounters, Maze Rats' NPC, Mausritter's weather by season and 23 more) are declared in each hub's rpg-manifest under `generators`, so the tools read them from the rules rather than keeping a copy
- Every table in `/api/oracles.json` names the category it came from. Starforged has four tables called First Look: a creature encounter had been describing a character, a starship encounter rolling a settlement's first contact, and a settlement rolling a faction's projects. A new check fails any recipe whose table could be more than one

#### 2026-12-17
- Four new deck hubs, one per pack, each game written from Pagat and Wikipedia with their differences listed under Variants: Tarot 78 (French Tarot, Königrufen), Italian 40 (Scopa, Briscola), Russian 36 (Durak) and French 32 (Belote). None is playable yet; each is in its hub's unsupported list with what the engine lacks. Königrufen leaves two points open where neither source is explicit (who leads in Trischaken, and Wikipedia's tournament values against Pagat's)
- GUMSHOE SRD hub: the Creative Commons GUMSHOE SRD (version 3, CC BY 3.0) transcribed in full by `build/gumshoe/transcribe.py` from the publisher's Word file, which it refuses unless its hash matches. Standard GUMSHOE, QuickShock and One-2-One on 21 pages, with data files for 138 abilities, 43 foes, 596 Injury and Shock cards and 110 Problem and Edge cards. The licence forbids nine of the publisher's game titles in derived works: every sentence that named one is reworded in `build/gumshoe/wording.py`, and the run fails if a title survives or a listed sentence no longer matches the source
- Mausritter hub: the Mausritter SRD 2.3.1 (CC BY 4.0) transcribed in full by `build/mausritter/transcribe.py`, which refuses any source file but the recorded one. Twelve pages, creature stat blocks framed, a character sheet, and data files for the 36 backgrounds, 15 spells, 11 creatures, 98 priced items and 52 roll tables. Every record links to the exact heading it is printed under
- Oh Hell, Pitch and Casino join the Standard 52-Card Deck, written from Pagat and Wikipedia. Where the two disagree (Pitch's minimum bid, target and Low; Casino's sweeps, target and leftover cards) both readings are recorded and the one played is named. All three are playable, each with a table diagram
- A roll table can name the heading it sits under, so search results for tables that share a heading (four seasons' Weather tables) land on the right one
- Search results for roll tables whose rows are objects read `[object Object]` (59 entries across Cairn, Dungeon World, Knave and Maze Rats); they now show the rows' text

#### 2026-12-16
- RPG data records with no rules page of their own now have one: each data category without a `linkPath` gets `{hub}/data/{category}/`, printed from its data file (Knave's 100 spells, Cairn's bestiary, Dungeon World's monster settings, the Ironsworn and Starforged oracles). Records already printed on the rules pages get no copy: a category whose every record has a heading there, and a table that names its source page, as the Pathfinder generators do. Every search result and data card for those 9,114 records links to its own heading, on a rules page for its category or on the data page, instead of to the hub
- The data pages have PDFs too, and each hub's complete PDF now ends with them: Knave's and Cairn's printed rulebooks carry their spells, bestiary and tables
- Each RPG hub has a sub-page search file, `/api/rules/{slug}/search.json`: every heading of its pages with the text beneath it. The rules text of the RPG hubs was not searchable; it stays out of the site-wide index, which every client downloads whole
- Ironsworn's moves and assets reach the search index: their categories were typed as tables, and their files key records by id, so both were skipped
- Search results for Chaupar's rules pointed at a variant page that single-variant games do not have
- Eleven broken links in the Maze Rats, Dungeon World, Cairn and D&D 5e pages fixed; Maze Rats and Knave link their tables and spell list to the new pages instead of raw JSON
- PDFs are split across releases: each RPG hub's go to its own (`pdfs-{slug}`), every other game's stay in `pdfs`. One release holds at most 1,000 assets, and `pdfs` had reached it, so GitHub refused every upload past that and new hubs' PDF links went nowhere
- Character sheets for Basic Fantasy, D100 Fantasy, the 3.5 SRD, Fate Condensed, Fate Accelerated and Forged in the Dark, each laid out from its own rules text. Where the Forged in the Dark SRD sets no number (stress and xp track lengths), the sheet leaves it to write in
- Fate Core's sheet shows its aspects, skill pyramid, stress and consequences: the renderer skipped those section types without a word, so the published sheet had only a name, refresh, stunts and notes. Its stress note now gives the SRD's rule (box 3 at Average or Fair), not "+1 box at Fair"
- `npm run sync:chargen` exports again: its file stub resolved every manifest two folders above the repo, so each sheet was skipped while the run reported success
- A chargen block may name its page (`chargen.page`) for a hub whose character pages are not under `rules/`
- D100 Fantasy skills data: the two headings naming two skills each (Culture, Language) now give a record per skill, and Sorcery Casting has its base (INT)
- 3.5 SRD feats data drops the chapter's "Feat Name [Type of Feat]" key to reading an entry, which had been listed as a feat
- Search index includes the entities of every RPG hub: it read only bare-array data files, so the records of thirteen hubs (wrapped with licence and attribution) were never searchable
- API Explorer page deploys at /api/ (the homepage's API link returned raw JSON); every directory endpoint has an index.json file list, since a static host serves no folder listing
- Board gallery shows a labelled card for entries without a diagram (RPG hubs, generated maps) instead of a broken image
- D&D 5e cantrips link to the Cantrips page (they pointed at a level-0 page that does not exist)
- D100 Fantasy System Resource Document hub: a CC BY 4.0 percentile SRD in full (characters, skills, equipment, three magic systems, combat, spot rules, loot, creatures) with skills, spells, weapons, armour, creatures and animals as data; its game's trademark appears only in the required attribution, enforced by the Product Identity check
- OG images leave out a player count or length the source does not give, instead of printing "varies"
- Basic Fantasy hub adds the Field Guide Omnibus (monsters, with their stat blocks as data) and the Equipment Emporium; the converter drops reviewers' comments and reads tracked edits as accepted
- Basic Fantasy Role-Playing Game hub: the 4th Edition core rulebook (Release 142, CC BY-SA 4.0) transcribed from the official ODT with no artwork, print page references linked, and spells, monsters, weapons, armor and equipment as data
- The three Fate hubs point to one another as editions of the same system; the SRD hub is titled 3.5 System Reference Document
- Pathfinder 1e no longer names D&D: its Open Game Content comes from the 3.5 SRD, whose licence bars naming Wizards of the Coast's marks; it links the SRD 3.5 hub instead, and the Product Identity check now covers those marks there
- Social previews fixed for every sub-page: rules pages and component games named a /variants/ URL and an image that did not exist; they now give their own URL and fall back to the hub's image. Hub titles no longer carry a literal <br> in their meta tags
- New RPG hub: System Reference Document 3.5 (OGL 1.0a), all 86 files of the 2003 SRD as 86 pages: core rules, spells, magic items, monsters, psionics, epic and divine rules. Data for tools: 605 spells, 386 feats, 534 monster stat blocks, 286 psionic powers and 37 conditions
- The Product Identity check can exempt a hub's legal page and the copyright notice the licence requires word for word
- Fate Condensed and Fate Accelerated gain their social preview images
- Forged in the Dark gets a logo of its own (it shared Knave's); its hub, and the two Fate hubs, link each data and oracle file
- New RPG hubs: Fate Condensed (9 pages) and Fate Accelerated (11 pages), transcribed from Evil Hat's official CC BY SRD files. Data for tools: Condensed's 19 skills and ladder; Accelerated's six approaches, ladder and four ready-to-play example characters
- Page headers keep their buttons on one line when a page title is long: the title now truncates instead
- New RPG hub: Forged in the Dark, the Blades in the Dark system reference document (CC BY 3.0), transcribed from the publisher's own SRD pages: 33 rules pages covering the core system, characters and crews, the score, downtime and the supernatural. Data for tools: the twelve actions with their attributes, sample special abilities, crew upgrades and claims, downtime activities, entanglements, trauma conditions and vices, plus oracle tables for every roll's results and the entanglement tables by heat
- Quoted examples in RPG rules (worked examples, designer notes) are now set off by an accent rule instead of running into the next paragraph
- Pathfinder 1e's NPC Codex leaves out the named sample characters attached to its stat blocks (personal names, backstories, combat and roleplaying notes), and Ultimate Equipment's Horns of Naraga become the Horns of the Undead Tyrant: Paizo declares characters' proper names Product Identity. Every stat block stays
- Pathfinder 1e's class data grows from the 11 core classes to 31: the base, alternate and hybrid classes of the Advanced Player's Guide, Ultimate Combat, Ultimate Magic and the Advanced Class Guide, each with hit die, skill ranks, save and base attack progressions read from its own progression table and a link to its page. The swashbuckler is left out because its source table has lost its column labels
- Pathfinder 1e gains the Advanced Class Guide: the ten hybrid classes (arcanist, bloodrager, brawler, hunter, investigator, shaman, skald, slayer, swashbuckler, warpriest), class options and archetypes for 29 classes, feats, spells, gear and magic items, and its class design guidance, over 25 pages. The source ships this book only as a database, so a new exporter rebuilds its entries; it reproduces seven other books' published files exactly
- The contents sidebar no longer runs off the left edge of windows between 1280 and 1340px wide: it now appears from 1380px, where it fits beside the page
- On windows too narrow for the contents sidebar (including phones), a floating button in the bottom-right corner opens the same section list as a dialog

#### 2026-12-15
- Pathfinder 1e gains the Core Rulebook's Magic Items chapter (five pages, every item as a stat block), the sample traps, and the sample curses, diseases and poisons, all of which were missing
- Pathfinder 1e gains Ultimate Campaign: downtime, kingdom building, mass combat, character backgrounds and the background generator, traits and drawbacks, and the campaign systems, over sixteen pages
- New Pathfinder data: magic items, traps, afflictions, traits, kingdom buildings, armies and downtime resources, each record linked to its entry on the page. New roll tables in oracle format: magic item generation, the background generator, downtime events, kingdom and campaign tables, each checked to cover its die with no gaps
- Pathfinder 1e gains the Advanced Player's Guide: the six new base classes and the antipaladin, eight prestige classes, new options and archetypes for every core class, races, feats, equipment, magic items, hero points and traits, over nineteen pages
- Pathfinder 1e gains Mythic Adventures over 17 pages: mythic heroes and the six paths, mythic feats and spells, running a mythic game, mythic monsters with 47 stat blocks, and mythic items, artifacts and legendary items. mythic-path-abilities.json and mythic-spells.json are new
- Pathfinder 1e gains Ultimate Equipment over 28 pages: arms and armor, adventuring gear, alchemy, magic arms and armor, rings, rods, staves, wondrous items by slot, artifacts, cursed and intelligent items, and the treasure generator, whose 68 roll tables are a new oracle file. Roll tables note where the printed ranges skip or overlap a number
- Stat blocks lose a "descriptor" placeholder label the source data left on 13 earlier pages, and construction costs fused to their requirements are split back apart. Source tables that stack two header rows now render as separate tables
- Pathfinder 1e gains Ultimate Magic: the magus, class options and archetypes for fourteen spellcasting and hybrid classes, feats, spells, spellblights, spell duels, construct modifications, binding outsiders, spellbooks, spell design, new familiars and the words of power system, over nineteen pages
- Pathfinder 1e gains Ultimate Combat: the gunslinger, ninja and samurai, class options and archetypes for fifteen classes, feats, spells, eastern, gladiator, primitive and firearm arms, duels, performance combat, siege engines, four variant rule systems and vehicles, over twenty pages. vehicles.json is new
- Pathfinder 1e gains Bestiary 2, 3 and 4: 856 creatures as full stat blocks over 30 pages, plus each book's construct building costs and its poisons and diseases. monsters.json now holds every creature, NPC and AI on the hub
- Pathfinder 1e gains the Monster Codex: twenty monster races (boggards to vampires), each with new rules, example stat blocks and encounters, and the appendix on modifying monsters
- Pathfinder 1e gains the NPC Codex: 310 ready-made NPCs as full stat blocks, twenty per core class from 1st to 20th level plus the NPC and prestige classes, over fifteen pages
- Pathfinder 1e gains the Technology Guide: technological weapons, armor, pharmaceuticals, cybertech, gear, hazards, AIs, artifacts, feats, spells, archetypes and the technomancer, over nine pages. technology.json is new
- Every core Bestiary creature now has its full stat block on the site (eleven pages, A to Z), with dragon and elemental family entries, and monsters.json links each to it. The data was regenerated from the source: it gains 18 missing entries (Will-o'-Wisp, the familiars, the half-celestial and half-fiend) and corrections such as the aasimar's *daylight*, which is 1/day, not at will
- Pathfinder 1e gains the Game Mastery Guide: chases, disasters, drugs, ship combat, haunts, hazards, NPC boons, planar adventures, sanity and settlements, and a two-page NPC gallery of full stat blocks. settlements.json and haunts.json are new
- Class features and hexes on the Advanced Player's Guide pages no longer show a raw "Ability types" line; each now starts with its (Ex), (Su) or (Sp) tag
- Pathfinder 1e gains the Advanced Race Guide: a page for each of its 37 races, the race builder, age, height and weight tables, and its feats, spells and equipment. races.json now covers every race, and racial-traits.json is new
- Every Pathfinder spell now has a full-text entry (stat block and description) on per-book spell pages, and spells.json links each one to it. Before, the site listed core spells by level with no spell text at all
- Tables the source marks up wrongly now render correctly: a missing caption, a header outside its cell (Ultimate Campaign's NPC Trust), a row whose first cell had lost its name (Workstation), and sidebars boxed in one-cell tables
- Pathfinder's spells and feats data now span both books. The core feats were regenerated: two were missing, the benefit of thirty had been cut off after its first paragraph, and every feat now carries its flavour line, Normal and Special
- Pathfinder pages and data are transcribed by a script from the PSRD-Data source, not retyped
- Open Game License compliance: Pathfinder 1e carries the full licence, Paizo's Product Identity declaration and every Section 15 notice; LICENSE.md no longer claims OGL content is CC BY-SA; a CI check keeps Paizo's deities and places out of the content
- Links into the RPG rulebooks from the engine's compendium used a /dist/ path that no longer exists, as did every game page's og:url
- bump.sh no longer overwrites each game card's version on the homepage with the site version

#### 2026-12-07
- PDFs publish only the games changed since the release was last brought up to date, one file at a time with retries. Uploading all 584 on every push hit GitHub's rate limit, and the failed runs had left 16 families' PDFs missing from the downloads
- Every game for three or more seats, and the two-player stars, says which way round each seat sees the board (`render.seatTurns`): quarter turns round the four-player boards, thirds round Yalta, sixths round the Stern-Halma star, half turns between teams
- The Landlord's Game rulebook, 1904 Original and Single Tax pages read without em dashes, including the tagline

#### 2026-12-06
- Prosperity is playable and its page is rewritten from the 1932 Adgame rules (seven cards and $350 each, auctions, Idle Land at $100 and $300, Improvements at $250, the Big Landlord at $2,000, Prosperity at $7,000 for the poorest player). The earlier description (a Chance cube, $500, a win at $3,000) is recorded as a disputed reading, as is the $300 the rules' opening paragraph gives
- The 1932 board's left-side lots are $75 land rent, as the board photograph shows
- Kriegspiel's page records that the engine now rules on each try a player makes; the referee's other announcements are still to come

#### 2026-12-05
- L'Attaque Standard is playable: its army, ranks, combat exceptions, lakes and deployment rows are declared for the engine, and where this page and Wikipedia differ (when an attack is made, a Scout attacking a Scout) both readings are recorded with the one played
- Dover Patrol, Aviation and Tri-Tactics are playable. Dover Patrol and Aviation are checked against the transcriptions of their original booklets held by the V&A Museum of Childhood, which correct this site in two places (the Flying Boat moves one square and flies two only over a wall or a mine; Troop Carriers move diagonally as well as straight), and both readings are recorded. Tri-Tactics plays its Value Table as printed
- Dover Patrol's board draws its Harbour Walls, open at the board's edge
- How each L'Attaque game ends where its source is silent is recorded: Dover Patrol is drawn once neither side can ever get its own Flag back, Aviation and Tri-Tactics count a side with no move as beaten, and no game has a move limit
- The Landlord's Game Single Tax page is corrected against the source: the 1906 end applies and the wealthiest player wins
- The 1906 Landlord's Game red CHANCE pack (13 cards), its ten Luxuries and the four Natural Opportunity spaces of Single Tax (wages and rent for each) are transcribed from a modern print-and-play replica and recorded as such. 1906 Commercial, Monarch of the World and Single Tax now wait only on engine work
- The Landlord's Game 1906 Commercial, Monarch of the World and Single Tax are playable. Each page records how the engine reads what the 1906 rules leave open (auction order, the Jail corner, the official pass, the Single Tax vote and railroad order) and what it does not offer (bargains, borrowing, prolonging the game)
- The 1906 rules are re-read against the Economic Game Company text: the game ends when a player has drawn his wages five times, a player who will not buy the Luxury moves backward, houses cost $100, and land rent doubles by section. Monarch of the World gives every player, the Landlord included, $100 and invents no other advantages
- Single Tax draws the 1906 board it is played on, and Timberland's rent is $0 as the replica prints it
- A PDF keeps a sentence that introduces a table or list on the same page as it

#### 2026-12-04
- Chaturaji is rebuilt from Raghunandana and al-Biruni via Murray (1913): the die names the piece, Kings are taken, and the Sinhasana and Chaturaji win. Where the sources leave a rule open, the reading played is recorded
- Tamerlane is rebuilt from Murray's great chess (pp. 344–5): allotted Pawns, the Pawns' Pawn, the King's change of place and the citadels. Its files are Murray's a–k, with the citadels at x9 and y2, and its three disagreeing arrangements are recorded
- Hostage Chess, Vierschach and Metamachy play their own rules: prisons and rescues, teams and side en passant, the Prince's push and the King's first leap
- Chak, Chennis and Mansindam are rebuilt from PyChess and Fairy-Stockfish; Fanorona Chess, Anti-King II and Hole Chess from their chessvariants pages; Flip Chess plays and Atranj follows Murray
- Morabaraba draws by repetition and by quiet moves, Asalto's rebels may huff, and Congkak plays in rounds with burnt holes
- Every board diagram and PDF is rebuilt from current frontmatter, so the freshness checks pass again

#### 2026-12-03
- Every playable variant's frontmatter was read against its own rules text and now declares what that text states: castling distances, hex double steps and en passant, bare-King rules, stalemate outcomes, promotion squares and choices
- Draughts (Italian, Ghanaian, Diagonal, Turkish), shogi (repetition, campmate, a royal Crown Prince, the JCSA repetition rule in the large variants), Go 13x13 komi, Toguz Korgool, Six Men's Morris, Nackgammon and Asalto are corrected where they disagreed with their sources
- Spartan, Oblong, Shatar and Byzantine are rebuilt from their sources; ring pawns run round the board in two groups; Shafran, Brusky and De Vasa castle as described

#### 2026-12-02
- Skat and Schafkopf name a German card back; Horde's summary gives White the 36 pawns, as its setup does

#### 2026-09-27
- All eight Backgammon variants are playable. Fevga, Plakoto and Nardi contradicted their own setups on which way each side travels and are corrected; Nardi states its head and six-block rules
- Cribbage for three and for four players have pages of their own, linked from the hub and from their boards. A component game directory may now hold several games, and every build step reads them from one list
- 31 variants show their own board. Most had shown another variant's: every draughts variant here showed the English board, and Tibetan Go showed 19×19. Nine chess variants showed none. A CI check now fails when a synced board is not shown
- A PDF page no longer loses content past its foot. Tables split at row boundaries with the header repeated, long lists split between items, boards taller than a page are scaled to fit, and a heading is no longer held together with more than a page. Every generated page is measured; a clipped page not on the known list fails the run
- Centennial Chess and Grande Acedrex declare their pieces, checked against their sources. Centennial's Murray Lion and Steward were described wrongly and are corrected from the author's own page
- The Landlord's Game's unplayable variants now say exactly what is missing and where it was looked for. The 1906 red CHANCE pack is not transcribed anywhere found; the 1932 lot prices exist only on the board and cards
- Nine Pathfinder tables rendered as run-on text: the equipment list, the alignment grid, the special-abilities grid and six terrain tables. They are real tables now, with every value unchanged, and a CI check fails if any markdown table renders as text again. No PDF page is clipped anywhere
- The homepage's game and variant counts come from stats.json, which now names the homepage figure (`content.variantsAndGames`); the page used to count for itself. The PDF count no longer includes superseded versioned files left on disk (it said 686; there are 667). A CI check fails if the homepage disagrees with stats.json
- A board sync refuses to write a board whose piece set or artwork is missing, and fails rather than recording it as fresh. L'Attaque named a piece set that never existed
- Taiwanese mahjong is playable, its rules and scoring restated from Mahjong Time. Where the Rack It! guide differs (dealer doubling, which honour pungs score, the base value, the dealer's streak) both readings are recorded. No mahjong game is unsupported any more

#### 2026-09-26
- Riichi mahjong is rewritten from the European Mahjong Association's Riichi Competition Rules (2016): the dead wall and dora, riichi and furiten, the yaku with open and closed values, fu, the limits, counters and noten payments
- Zung Jung is rewritten from Alan Kwan's v3.3 rules. The old page had most values wrong: All Pongs 6 (30), Half Flush 6 (40), Full Flush 24 (80), Seven Pairs 4 (30)
- American Classic is rewritten from Babcock's Red Book (1923), the book packed with the first American sets: 136 tiles, every hand scored, the losers settling among themselves. The jokers, Charleston and 152-tile set it described are not in the Red Book
- Chickenfoot, Mexican Train, Rummy, Gin Rummy, Canasta, Euchre, Bridge, Skat, Schafkopf, Bunco, Koi-Koi, Go-Stop and Oicho-Kabu pages are corrected from Pagat and Wikipedia; Schafkopf and Oicho-Kabu are rewritten, and Gin Rummy's bonus values are recorded as disputed
- A table taller than a PDF page lost its tail rows in the PDF; Zung Jung's pattern table is split in two
- Circular, Byzantine and Toroidal Byzantine Chess show their ring boards on their pages and in their PDFs. The diagrams existed and nothing included them
- The PDFs are current again, including Yalta Chess, Sankaku Shogi and the ring boards. Publishing had failed since 13 September because the PDFs and their hashes had not been rebuilt, so the release still carried the older versions

#### 2026-09-24
- Makpong starts from the Makruk position with Makruk's pieces, as pychess gives the game ("Pieces, win conditions, and other rules are the same as Makruk"). The page and its engine block declared the chess starting position while its plugin block declared Makruk's, so the diagram and every engine path except the play page started it from the chess position
- Dragon Chess holds its two Dragons in reserve and enters them on its own first rank through the shared drop rule. Captured pieces no longer go into the reserve: "If a Dragon on the board is captured, it is gone permanently"

#### 2026-09-22
- Delirious Bughouse is rewritten from Monteiro's own page and plays. The rulebook ran its later stages together as if they were one game and contradicted itself on how it ends; the source gives the base game's two rules and says the first checkmate decides it. Dice Chess, Worst Move and the fairy stages are described as the separate games they are
- Stupidhouse is rewritten from its source and plays. The rulebook said a received piece lands on a random square, which no source says. The source (Bodlaender, after John Beasley in Variant Chess, 1999) has partners play the same colour, so the partner must place a captured enemy piece on their own board instead of moving
- Tandem Chess plays. Its rulebook had the teams wrong: it paired the two White players, where the source has each partnership play one White and one Black, on different boards. Two things the engine plays differently from the live game are recorded: seats take turns in the source's own e-mail order rather than playing both boards at once, and a Rook dropped on its home square does not bring back castling
- Raumschach, Gygax Chess and Spherical Chess play, and their rulebooks were checked against the sources they cite on the way
- Raumschach's Queen moves as Rook, Bishop and Unicorn together; the rulebook had left out the Unicorn. Its pawn captures upward by changing file, Bb2 and Bd2 from Ac2, where the rulebook had it changing file and rank at once. Maack published four pawn move sets himself, so the pawn and its promotion rank are recorded as disputes with each reading
- Gygax Chess's setup was upside down against the source: Gold starts on ranks 1 and 2. The rulebook also numbered the boards the opposite way to the source, so "3g1" named the Dragon where the source has the Elemental, and it gave a Sylph on the middle board only its home squares to return to, not the square directly above. The board diagram is redrawn
- Spherical Chess records the five points its published versions disagree on, with each version's reading: the Bishop's pole crossing, the Knight beside a pole, castling, moves that return to their own square, and whether a King may cross a pole
- Gygax Chess's board diagram draws all fifteen pieces as themselves, in Gold and Scarlet, with Richard Ryley's piece icons in place of chess pieces borrowed by letter
- The tandem variants' reasons say what they actually need: two games live at once and a hand passed between partners, not a second board

#### 2026-09-13
- Taikyoku's board diagram draws the left and right Mountain Eagles as themselves. Both pairs had been drawn as a gote Silver General, so sente's eagles faced the wrong way

#### 2026-09-12
- Banqi plays, and its rulebook stops saying it cannot. The section describing what the engine could not do is gone: all 32 pieces are dealt face down, the first flip decides the colours, and capture compares the two pieces' ranks
- Phantom Go plays. Each player sees only their own stones and the referee announces captures to both, with the stones named. What it still cannot announce is recorded rather than left to be discovered: an illegal attempt is refused but the opponent is not told one was made, and atari is not announced at all
- Phantom Go's variant file carried `unsupported: "Fog of war is not modelled: both players see every stone"` on top of the family rulebook's own entry. Two declarations of the same gap, one of them now untrue
- Jieqi's setup description contradicted itself and the source the file cites. It said each player's 2 Advisors are dealt at random to the Advisor squares, and so on by type - which would mean a covered piece always matches its square and revelation reveals nothing. pychess.org/variants/jieqi, named in the file's own attribution, says the pieces are "randomly put on original positions": all 15 are shuffled together across the 15 squares, and that mismatch is the whole game. It plays now
- Kriegspiel records what the engine cannot do. Each player sees only their own pieces now, which is the variant's defining rule and was simply absent; what is still missing is the referee's announcements, heard by both players - the direction of a check, a capture and its square, a pawn try, an illegal attempt. That needs a third participant who is neither seat
- Spherical Chess said the poles were not modelled. They are modelled wrongly, which is worse: `wrap: spherical` wraps the rank like a torus and shifts the file, so a Rook stepping off rank 1 on the a-file arrives at e8 where every source says e1. A pole is a reflection - it keeps the rank and reverses the direction of travel - and a coordinate map cannot reverse a direction. The reason now says that, and names the transpolar Bishop as separately disputed across four published versions
- The gap check walked `content/variants/` only, and component games live in `content/games/<slug>/<variant>.md`. Six families took the `if (!existsSync(dir)) continue` whole, so forty games could neither be reported as unplayable nor be required to declare themselves playable. They were the only games in the corpus outside the check, and they were outside it silently
- All forty now declare `playable: false` and carry a reason in their family's `unsupported:` map. The reasons say what each game specifically needs rather than repeating one sentence forty times: Skat needs seats made asymmetric by an auction, Schafkopf a partnership nobody may name until the called Ace is played, Riichi the ura-dora nobody sees until the end, Chickenfoot a tableau that changes shape as it is played
- The identity in both shapes is the frontmatter `slug:`, not the filename. Cribbage is one directory holding three games that call themselves `cribbage`, `three-player-cribbage` and `four-player-cribbage`

#### 2026-09-10
- Alice Chess plays, though only one of its two boards is drawn yet. The two boards are one cell space with a layer coordinate, and the topology keeps every ray inside its own plane, so a piece can only move on the board it stands on; crossing is a rule, not geometry. After each move the piece transfers to the matching square on the other board, and the move is refused when that square is occupied
- A file past the twenty-sixth needs two letters, and the play page was indexing a 26-character alphabet and reading one character back. On Taikyoku Shogi, 36 files wide, every column past `z` was labelled "undefined" and hovering `aa11` reported an empty square while the board plainly drew a piece there
- Taikyoku Shogi plays. 36x36, 402 pieces a side, 209 piece types - the largest board game in the corpus, and the last shogi variant bar the one needing a triangular topology
- Its pieces could not be named from the English article, which gives no legend for the abbreviations in its own setup table and whose setup SVG is drawn paths rather than text. The Japanese article carries the whole array in kanji, position by position: joining it to this file's setup maps all 209 codes with **zero occupancy mismatches**, and the English piece tables turn those kanji into names
- That comparison found two more collisions of our own making: both mountain eagles were `[me]` though the source gives them mirror-opposite moves, and the two howling dogs shared a name. Each pair would have played as a single piece
- Tai Shogi plays. 25x25, 177 pieces a side, 93 piece types
- Its array is now verified against the published one rather than trusted. Joining this file's setup string to Wikipedia's setup table positionally maps 92 codes with **zero occupancy mismatches** - the two agree exactly on which squares hold pieces
- That comparison found a collision this corpus had made itself: `rc` named both the Reverse Chariot and the Right Chariot, two different pieces with different movement that would have rendered and played as one. The Reverse Chariot is `rv` now
- Maka-Dai-Dai Shogi plays. 19x19, 96 pieces a side, 50 types on the board and 26 more reachable by promotion
- Its Edo-era manuscripts disagree about **twenty-two** pieces, and all of it is now written down. A new `disputed:` block records every reading with the manuscript that gives it, what the engine plays, and why. These rulebooks are meant to be the authority someone else can build on, so recording only the reading we chose would make the next person repeat the research
- The decision rule is stated once rather than argued per piece: where the Edo-era manuscripts disagree, this corpus follows the reading two of the three share, which is also the one the source prints in its main table. Every dissenting reading is kept in full
- `check-gap-declarations` enforces the shape, and one check in particular: what the engine plays must be one of the readings recorded. It is now impossible to quietly play a rule no source describes

#### 2026-09-09
- Maka-Dai-Dai Shogi's Angry Boar was recorded as stepping sideways. Its source says "the angry boar can move one square in one of the four orthogonal directions", which is twice the piece. Found by cross-checking this file's own table against Wikipedia's: the two agree on the promotion target of 22 of the 23 pieces named in both, and on the movement shape of 25 of 26, so the one that disagreed was worth looking at
- Hex Shogi 91 plays. Its record said the starting setup had never been obtained and that per-piece hex movement was unverified; the chessvariants pages carry the full rules in text and answer to a browser User-Agent, and the array is a published image that was read directly. The second player's rook and bishop were the wrong way round: Shogi half-turns its array, so the two rooks sit on opposite sides of a diagram, but this game mirrors across the ranks and the image shows both rooks at the same horizontal position
- Tenjiku Shogi plays. 16x16, 78 pieces a side across 44 types, and three mechanics nothing else in the corpus has: generals that jump any number of pieces but only of lower rank and only to capture; a fire demon that removes every adjacent enemy wherever it stops, and removes anything that stops beside it; and moves of up to three steps that pass through empty squares and halt on the first capture
- Six of Chu Shogi's promoted pieces moved as the wrong piece, and two did not exist. A promoted kirin was a Queen where the source says "promoting a kirin turns it into a lion, and thereafter it behaves exactly like the original lion"; a promoted leopard was a Flying Ox where the leopard promotes to a Bishop; the Side Mover and Vertical Mover held each other's promoted forms; and the Soaring Eagle and Horned Falcon were absent, so the Dragon King and Dragon Horse promoted to nothing. All 34 piece types are now checked against Wikipedia's own table, by asking the plugin what each one plays rather than reading the frontmatter back
- Chu Shogi's Lion was a flat 24-square leaper: the right reach and none of the rest of the piece. Wikipedia writes it `NAD[aK]` and gives it two separate powers, a jump to any square two away that bypasses whatever stands between, and up to two King steps that may capture on each. Returning on the second step is igui, a capture without moving, and jitto, a pass. It plays all of them now. The lion-trading immunity rules are declared as an approximation rather than left silent
- Wa Shogi plays. Its record said the movement of all seventeen piece types existed only as diagram images and that "nobody can implement Wa Shogi without a human reading the diagrams". The Wikipedia article gives every piece's movement as prose and a parenthesised Betza string, and all seventeen types and fourteen promoted forms agree with the table that had been in the file since July. The engine reads that notation directly now
- Mortal Shogi plays. Its demotion ladder is not the inverse of its promotion table: a captured bishop becomes a gold general, which it could never have promoted from, and a captured pawn leaves the game. Promotion offers a choice, so its pawn may become a knight, lance, silver or gold
- The release check no longer compares PDF bytes. Two things build these now, this repo's laptop and a GitHub runner, and their Chrome renders different bytes for identical text: the agon rulebook is 142,615 bytes on the runner against 143,847 here. A check demanding byte equality would report drift forever. It asks instead whether each published PDF was built from the current source, recorded in `release-manifest.json` beside them
- The PDF uploader had been publishing nothing for two days. It read its file listing from `$RULES_ROOT`, which nothing sets; under `set -u` that failed inside a process substitution, so it killed only the subshell, the loop read no lines, and the script printed "Nothing uploaded" and exited 0. The publish-on-push workflow reported success on every run while the release stood still. It derives the repo root from its own location now, and staging nothing is an error rather than a quiet success
- `check-pdf-upload.mjs` asks the uploader, in a new `--dry-run` mode, whether it still stages what `pdf-assets.mjs` lists. It fails when the old bug is put back
- The same workflow had never rendered a page either: `js/pdf.mjs` launched Chrome from one hardcoded macOS path, so it died on the Linux runner every time. It looks through the usual locations now, honours `CHROME_PATH`, and says where it looked when it finds nothing
- Rengo and Yang Qi PDFs rebuilt after both variants became playable, and the go and xiangqi library PDFs that bind them; 28 assets replaced on the release rather than all 582

#### 2026-09-07 (later)
- Blind Chess was a Xiangqi game filed under chess, on a board rotated ninety degrees from the real one. Banqi is played with a Xiangqi set on half a Xiangqi board, 8 files by 4 ranks; our entry declared 4 files by 8 ranks and said so in its prose. It is `xiangqi/variants/banqi` now, the right way round, and the old URL redirects
- Its 32 pieces were rendering as 32 copies of one black chess piece, because the setup wrote `?` for a face-down piece and no schema knows that token, so every one of them fell through to a fallback glyph. The set has a face-down disc now - a blank back, which is what the game is about - and the board shows 32 of them
- Banqi is not playable and now says why. Its sibling Jieqi, the same hidden-piece mechanic on the full board, was already recorded correctly under Xiangqi
- Congo's rules described a river on rank 4 and a 3x3 castle at each end. Its diagram was a plain 7x7 chessboard. The river is drawn now, as a band across the middle rank that keeps the board's checkering, the way the source diagram does
- Congo declared two of its six gaps. It is marked playable, and the river, the drowning rule, the pawn's retreat across the river and the Superpawn promotion were all absent from the engine and absent from the file. All six are written down
- `scripts/check-terrain-drawn.mjs`: a grid board whose prose gives a river, palace, den, trap, lake or moat a heading or a bold label must draw it, or say in `approximations` that it does not. The batch that added Congo handled boards whose cells are *absent* correctly, because a missing cell makes the board the wrong shape; cells that are *present but different* were silent
- `scripts/check-gap-declarations.mjs`: three shapes for declaring a gap existed and nothing read any of them. There is one shape now - the family rulebook's `unsupported:` map for what cannot be played, a variant's top-level `approximations:` for what plays differently - and it is checked both ways. It immediately found six Shogi variants still listed as unsupported months after becoming playable, and nineteen unplayable variants with no reason recorded anywhere
- Twelve of those nineteen now carry the reason. Seven are held in a shrink-only backlog rather than given a reason invented for them
- Chak names a river between ranks 5 and 6 and draws none. Unlike Congo's, it is a line between two ranks rather than a rank of its own, which a board played inside its squares cannot draw at all, so it is declared instead
- `redirects.json`: a variant that changes family or slug leaves its old URL published, because the build writes pages and never deletes them. The build now writes a redirecting stub at the old path

#### 2026-09-07
- The diagrams gallery links out: a Rules link on every entry, and a Play link to the engine on the 220 variants it can start
- Twelve of those Rules links pointed at pages that were never built. A single-variant game has no `family/variants/slug/` page, only `family/index.html`, so each URL is now resolved against the site the build actually produced before it is written to the manifest
- Locally the gallery probes for the root that answers - a checkout serves its pages under `dist/`, the deploy tree flattens them to the root - because the same link cannot be correct in both without asking
- `scripts/assemble-site.sh` builds the deploy tree, and the workflow calls it instead of carrying its own copy inline. `npm run site` and `npm run serve` reproduce the published layout locally; that layout was the thing no one could test
- `npm run check:pdf-release` compares each local PDF's hash against the digest of the asset published in the `pdfs` release, and names what is behind, unpublished, or orphaned. All 582 PDFs in the release match the corpus

#### 2026-09-06
- Diagrams, dist pages and PDFs rebuilt for the eighteen variants the engine gained this session, so the published rules describe the games that are now playable rather than the ones that were

#### 2026-09-01
- Every PDF was last built 2026-08-07 while thirteen families changed their variants underneath, so 665 of them described a corpus that had moved on: the Dai Shogi PDF still showed the superseded starting position after the web page had been corrected. All variant PDFs rebuilt
- `check-pdf-freshness.mjs` hashes each variant file against the PDF built from it and runs in CI, so a content change without a rebuild now fails rather than shipping silently
- Dai Shogi's piece list said the Go-Betweens were at e5/k5 while its own starting position said e6/k6
- The six large shogi boards drew both camps in the other camp's pieces: a bracketed setup took a fourth position parser that called an uppercase symbol gote, when uppercase is sente. Chu Shogi uses single-character symbols, took a different parser, and was right all along, which is why the same piece set produced opposite results
- Dai Shogi's setup held 63 pieces a side while the same file said 65, from 2026-07-10 until now: the two go-betweens sat inside the pawn rank displacing two pawns, instead of standing on their own rank in front of them, and the position now matches the source exactly
- `check-piece-counts.mjs` compares every setup against the piece count its own file states, and runs in CI. It is the check that was missing: nothing compared the two statements, so every diagram, PDF and board rendered the wrong position faithfully for eight weeks
- Dai Shogi is playable: 29 piece types declared with movement, an explicit promotion map, and a corrected starting position
- wa-shogi stated both 23 and 27 pieces per side in the same file; the setup holds 27 and the total is corrected
- Piece tables for the large shogi variants folded into the variants they describe, following the convention grande-acedrex already used, rather than a separate content directory that published five standalone pages
- Betza notation key added once to the shogi rulebook, cited by each table
- Dai Shogi: the opposing camp is a 180-degree rotation, not a mirror, so the top player's Phoenix, Lion and Kirin sit opposite the bottom player's Kirin, Lion and Phoenix
- Tai Shogi has no promotion zone: promotion is compulsory at the end of a piece's first capturing move and resolves at end of turn, so a Lion capturing twice promotes once, afterwards
- Maka-Dai-Dai and Tai tables carry a `confidence` note recording that they came through an unreliable fetcher and must be re-verified against raw wikitext before use
- New `verified:` frontmatter key recording date, sources, decisions and what remains unverified, because nothing in the corpus distinguished "checked against a source" from "written from memory"
- Draughts: alquerque, bashni, dameo, frisian and lasca rewritten from named sources
- frisian carried a rule that produces the wrong game: Frisian weighs captures rather than counting them, and the federation's scale is non-linear above one king (2n - 1/2). Wikipedia and playstrategy disagree with it and with each other; the federation is followed and the conflict recorded
- dameo kings move queenwise but capture rookwise, which Wikipedia does not state, so a Wikipedia-only reading builds it backwards
- alquerque has no authoritative ruleset: the 1283 source shows the board and gives no rules. Compulsory capture and the huff are adopted as a Moddable decision; Bell's reconstruction rules are explicitly not
- Shogi: twelve variants carry sourced reasons, with three hard blockers named: wa-shogi's movements exist only as diagram images, mortal-shogi's demotion chain is unverified and the circulating one belongs to a different variant, and hex-shogi-91 is Duniho's 91-cell game, not Wikipedia's 85-cell Hexshogi
- taikyoku-shogi has no complete published rules, so promotion is configurable rather than chosen
- Unsupported reasons moved out of the rulebooks' shared blocks into the variants they describe

#### 2026-08-31
- thai declares `kingLandsBehindCapture`, the rule the variant exists for: its king flies to reach a capture but rests on the square immediately beyond it (refs engine#161)
- diagonal was a stale unplayable entry, not a gap: its anti-diagonal setup was already declared and correct
- romanchenkos-chess: corrected the setup FEN, which had its offset empty files on the wrong rows, so eight pieces began on squares that do not exist
- xiang-fu, klein-bottle-chess, mobius-strip-chess declare the capabilities they need (`dropZone`, wrap seams) and are now playable
- ultima: starting position corrected against chessvariants.com, and pincer pawns move as rooks rather than queens
- `check-fen-vocabulary.mjs` matched only the first symbol of each inline vocabulary block, reporting five false unmapped symbols on ultima
- flip-chess attributed to John William Brown and crazy-38s to Ben Good, with the flip mechanic the variant is named for added
- crazy-38s and flip-chess remain content-blocked: their 38-square shapes exist only as diagram images

#### 2026-08-28
- Declared 43 unsupported variants across 17 families with _family shared reasons (refs engine#109)
- Silent gap is now zero: every unplayable variant says why, ratcheted by CI

#### 2026-08-27
- Declared 11 unsupported chess variants with specific failure modes and missing capabilities (refs engine#109)
- Corrected blind-chess identification (Banqi, not blindfold chess)
- Identified centennial-chess and grande-acedrex as vocabulary gaps, not capability gaps

#### 2026-08-19
- Removed `dist/` from all public-facing URLs — game pages now serve from root (e.g. `/chess/variants/standard/`)
- Coordinated URL migration across moddable-rules, moddable-engine, moddable-tools, moddable-web
- Fixed diagram-hashes.json hash function that was blind to nested topology/setup fields (#267)
- Fixed fairy-piece case mismatch in moddable-engine (wdE→wDE, bdE→bDE, wdH→wDH, bdH→bDH) — resolved recurring sync:boards collision
- Merged PR #266 (restore fairy-piece symbols stripped by board sync)
- Version 1.4.0

#### 2026-08-16
- Search index: removed content truncation, added type discrimination and semantic section classification
- Fixed RPG data indexing bug (cat.dataType instead of manifest.dataType) — entries jumped from 2,472 to 8,902
- Added per-variant structured JSON endpoints (/api/rules/{slug}/variants/{variant}.json)
- Added per-game enriched data endpoints (/api/rules/{slug}/data.json)
- Added global enriched data endpoint (/api/data.json) and diagrams API (/api/diagrams.json)
- Added lightweight search index for autocomplete (/api/search-index-lite.json)
- Eliminated duplicated index build logic (build.mjs delegates to build-index.mjs)
- Fixed API page local dev path resolution
- API surface expanded from 155 to 204 endpoints

#### 2026-08-15
- Four-player shogi: added per-player advancement vectors and playerCount to engine frontmatter
- Board diagram sync: 6 shogi variants refreshed (dai-shogi, maka-dai-dai-shogi, tai-shogi, taikyoku-shogi, tenjiku-shogi, wa-shogi)

#### 2026-08-14
- Fixed shinobi.md build-breaking YAML error (duplicated type: key in jonin piece definition)
- Jonin corrected to King-move only (was erroneously declared as compose with knight leap)
- Board diagram sync: 334 exported from engine (17 stale variants refreshed)
- All CI checks green: attribution, FEN, voids, stats, diagram freshness

#### 2026-08-13
- Chigorin and Legan Chess corrected and restored to playable (engine#111 closed)
- Seven files misattributed to non-existent "Corey Clark" corrected to Couch Tomato
- Removed citations to shogunofgames.com (does not resolve)
- Shafran and Legan attributions corrected
- Nukes, Econopoly, and Dungeon Chess variants marked original: true
- Attribution CI check brought to green: hub inheritance, bare-domain matching, credit consistency
- Chess pieces namespace migrated to engine.plugins.chess.pieces (engine#89)
- 35 chess variants verified playable and marked (engine#109 Tier 0, chess 100 to 135)
- Romanchenkos-chess: fixed as 10x8 grid with topology voids (was flat 8x8 with ignored broken_columns)
- Dragon-chess: added piece definition and drop config (Archbishop gating now functional)
- Non-standard board cells: topology.voids added to 11 shaped-board variants; hole-chess split into 24 voids + 2 blockers
- Omega, citadel, gustav-iii, tamerlane: topology.voids migrated (18/14/18/3 illegal moves eliminated)
- Citadel-chess and tamerlane: declared doubleStep/castling/enPassant: false (Shatranj rules)
- Added check-voids.mjs CI guard (render.zones.voids must match topology.voids in plugin families)
- Added check-dist-freshness.mjs CI guard (rebuild and diff; catches stale dist commits)
- Missing theme layers now fail the build (was silent CSS comment with absolute path)
- Created crimson and navy accent layers (BRP, L'Attaque)
- Rebuilt dist: 37 variant pages gained engine play links (Tier 0 batch)

#### 2026-08-12
- Fixed PDF stats showing 0 in deployed stats.json (PDFs are gitignored; added committed pdf-manifest.json with 665 files, 9,739 pages, by-type breakdown)
- Added diagram freshness CI guard (hashes engine: frontmatter, fails if changed without sync:boards)
- Teleport-chess rewritten with correct per-piece-token rules (sourced from chessvariants.com)
- Antichess family: comparison table and naming note added to all 4 variants; omnicide stalemate resolved as draw
- Progressive chess: attribution corrected (Scottish not Italian), added in-check-escape rule
- Created `desktop-research` label; applied to #244 and all RPG corpus issues
- Closed #179 (redundant, tracked on engine), #243 (all items applied), #249 (CI guard), #255 (PDF stats)

#### 2026-08-09
- Discovery files (llms.txt, mcp.json, server-card.json) now generated at build time from catalogue data
- Full agent-readiness discovery layer: server-card.json, api-catalog (RFC 9727), agent-skills, auth.md
- Fixed deploy.yml to include robots.txt, sitemap.xml, llms.txt, auth.md in site artifact
- All HTML pages now include `<link>` elements for MCP/API/LLM discovery
- Sitemap expanded to 565 URLs including discovery endpoints
- robots.txt updated with Content-Signal directives
- Audited cross-project staleness; filed moddable-website#147 and moddable-tools#26
- api-catalog and agent-skills/index.json now dynamically generated (no hardcoded stats)
- Added `data.rpgSystems` to api/stats.json (derived from oracle + entity system keys)
- Added CI stats freshness check (`scripts/check-stats.mjs`) in validate workflow
- Closed #251, #253, #254

#### 2026-08-07
- PDFs moved to GitHub Releases (277 MB removed from Pages payload, artifact 253 MB to 69 MB)
- Engine play links now conditional on `playable: true` (6 families); URL corrected to `?family=&variant=`
- Component hub PDFs now include cover pages between games and hub rulebook prepended
- Board diagram sync: 334 exported, 0 errors (engine YAML parser fix)
- Fixed broken YAML offset arrays in courier.md and orda-chess.md
- Talisman Worlds stripped to mod layer (removed verbatim third-party content)
- Racing Kings expanded with full no-check and equalising rule specification
- Spantsiretti corrected: 15 pieces / 3 rows per side (sourced from Games::Checkers)
- Attribution corrections across 10+ chess variants
- Deploy switched to Actions-based path with branch-based fallback documented
- Stale branches cleaned (22 deleted)

#### 2026-07-22
- Added Fate Core System (CC BY 3.0) — 13 rules pages covering all core mechanics
- Character sheet pages for all 10 RPGs with blank SVG sheets rendered by moddable-engine
- New `npm run sync:chargen` command for automated character sheet SVG export
- Build script now processes `{{svg:...}}` includes in sub-pages
- All RPG consolidated PDFs now include character sheets
- 46 games, 358 manifest entries (344 rendered)

#### 2026-07-08
- Moddable Chess: 155 variants (was 102), added 53 new variants across multiple batches
- Shogi: expanded from 4 to 24 variants (Chu, Dai, Tenjiku, Maka-Dai-Dai, Taikyoku, Wa, and more)
- Xiangqi: expanded from 2 to 8 variants (Janggi, Jieqi, Manchu+, Minixiangqi, Yang Qi, others)
- L'Attaque: expanded from 3 to 4 variants (added Aviation); rewrote Dover Patrol and Tri-Tactics from original sources
- Component hubs expanded: Standard 52 (12→18 games), Standard Dice (3→5), D6 Dominoes (3→4), Flower 48 (3→4), Mahjong (4→5), Bavarian 32 (1→2)
- Added American Mahjong Classic, Go-Stop, Chickenfoot, Schafkopf, Bunco, Craps, and 12 more card games
- Generated OG images, PDFs, and rebuilt dist for all new content
- Site version 1.3.0, 41 games, 315+ variants/games total

#### 2026-06-23 (session 2)
- Added Sittuyin (Burmese Chess) and Absorption Chess variants to moddable-chess hub (73 total)
- Merged Fanorona, Surakarta, and Shatranj PRs into production
- Auto-alphabetical variant ordering: removed all manual order: numbers, build sorts by title
- Fixed hub index page: now lists all 73 variants (was only showing 54)
- PDF pagination engine: SVG+caption grouping, H2 orphan prevention
- Build safety nets: warns on missing variants from hub, missing PDFs, missing template links
- Added PDF links to 5 game templates that were missing them
- Fixed Surakarta board SVG (arc clipping, legend centering) and logo (symmetric loop-arc icon)
- Generated board SVGs via moddable-chess engine renderer (correct piece placement)
- Regenerated all 227 PDFs (1,190 pages total); Nukes unchanged at 20pp
- Fixed variants.json: order defaults to null when frontmatter omitted
- Created Phase 1 variant pipeline design issue (#112) with cross-project links
- Site version 1.1.17, 24 games, 147 variants, 1195 search index entries

#### 2026-06-23
- Converted Stern-Halma from variant hub to standalone single-page rulebook
- Added Ninuki-Renju variant to Go hub (14 variants total, all reordered alphabetically)
- Fixed Makruk FEN characters to match engine (m→f, s→g)
- Migrated all browser JS from IIFE/globals to native ESM (`<script type="module">`)
- Generated missing PDFs for Harvesters (10pp) and Baristasaurus (10pp)
- Fixed Harvesters PDF link (pointed to wrong filename)
- Removed stale dist pages (Stern-Halma variant, Atlantic City)
- Regenerated all OG images and Go variant library PDF (41pp)
- Synced rules-index.json to moddable-website MCP worker
- Site version 1.1.16, 22 games, 144 variants, 1164 search index entries

#### 2026-06-09
- Added Draughts (English standard + Turkish Draughts and Lasca variants)
- Added Go (standard rules + Toroidal Go and Phantom Go variants)
- New "Classics" category with gold accent colour and landing page filter pill
- Nukes v0.9.6: terminology pass (token/unit/platoon), team feedback fixes, 20-page PDF
- Fixed build system table-wrap regex (broke ref-page/appendix out of page container)
- Fixed Suicide Chess variant page formatting (issue #50)
- Site version 1.1.6, search index now 540 entries across 11 games

#### 2026-06-05
- Version bumps: Econopoly 0.2.0, Endless Skies 0.4.0, Hyper Imperium 0.7.0, Mongo 0.9.2
- Rebuilt dist/ (all 9 games, 70 variant pages, 492 search index entries)
- Fixed README version table (HI and Econopoly were out of sync with frontmatter)
- Site version 1.1.5

#### 2026-06-04
- Added Baristasaurus rulebook (playtest)
- Renamed Talisman Hexed to Talisman Worlds
- Mongo: rebuilt all 127 tile stats from verified PDF source (previous data was fabricated)
- Mongo: rebuilt unit stats with correct columns (Buy/Sell/Use/Build/Move/Hold/Attack/Defend/Range)
- Mongo: added Build/Harvest table and Faction Modifications
- Mongo: corrected city IDs (C01-C08), tile names, and commodity values
- Endless Skies: added 30 player ships across 5 factions with full stats
- Endless Skies: added 51 outfits (Human, Remnant, Wanderer, Coalition weapons)
- Endless Skies: added 9 space port board specs with room actions and income
- Endless Skies: added ship board production tracker (4/31 defined)
- Endless Skies: fixed Free Worlds starting system (Alkaid → Dabih)
- Endless Skies: added full system manifest (104 systems across 8 factions) with setup rules
- Mongo bumped to v0.9.1, Endless Skies bumped to v0.3.0

#### 2026-06-03
- PDF covers unified: dynamic print date on front, logo + first published + printed + version on back
- Fix Nukes meltdown discrepancy in Quick Reference (said surrounding destroyed; actually unaffected)
- Nukes bumped to v0.9.5
- Dungeon Chess: merged Cannon + Terrain sections (17→16 pages)
- Paginator: tighter subheading gaps, print font-size fix for ordered lists
- Landing page: reordered cards (Dungeon Chess first)
- Regenerated all PDFs with updated covers and paginator
- Refactored Nukes diagram generator: replaced eval() with proper require()

#### 2026-06-02
- Dungeon Chess: unit reference cards for all 24 units with per-species colour headers
- Dungeon Chess: polished card styling, padding, terrain info, alignment
- Back cover standardisation: logo, first published date, print date across all games
- Moddable Chess: added 6 new variant pages (70 total) — Crazyhouse, Immunization, Medusa, Poison, Recruitment, Teleportation
- All 70 variants renumbered alphabetically with SVG board diagrams
- Moddable Chess rulebook version bumped to 0.4.0
- Added `build/gen-og.py` — blueprint-style OG image generator (79 unique images)
- Per-game OG images with logo overlay, per-variant OG images with chess schematic
- Type-differentiated blueprints: red (games), blue (mods), purple (platforms), teal (variants)
- All shell templates updated to reference dedicated 1200×630 OG images
- Variant shell now uses per-variant OG images (`og-variants/{{slug}}.png`)
- PDFs regenerated at v0.4.0 (70 individual variants + 211-page combined library)
- Landing page CSS: added `text-wrap: pretty` for orphan prevention
- Site version bumped to 1.1.0

#### 2026-05-28
- Moddable Chess: synced with app v0.6.8 — added 10 new variant pages (64 total)
- New variants: Berolina, Cylinder, Displacement, Einstein, Hoppel-Poppel, Legan, Makruk, Orda, Shatar, Toroidal
- All 64 variants renumbered alphabetically, SVG board diagrams generated for new variants
- Moddable Chess rulebook version bumped to 0.3.0
- Complete OG and Twitter Card meta tags on all 8 game shell templates + variant shell
- OG/Twitter image URLs now absolute with `?v={{version}}` cache-busting
- CSS/JS `<link>` and `<script>` tags in all templates now include `?v={{version}}`
- Simplified bump.sh (game templates use build-time {{version}} placeholders, not literal strings)
- Closed #1 (orphan words — resolved via CSS `text-wrap: pretty`)
- Created #37 (dedicated 1200×630 OG images per game)

#### 2026-05-27
- Moddable Chess: added 15 new variant rulebook pages (54 total)
- New variants: Andernach, Benedict, Berserk, Checkless, Dark Chess, Dice Chess, Diana, Grid Chess, Half Chess, Madrasi, No Retreat, Omnicide, Patrol, Petty, Weak!
- All variants reordered alphabetically (Standard first, then A–Z)
- SVG board diagrams generated for all new variants including non-standard boards (Diana 6×6, Half 8×4, Petty 5×6)
- Variant PDFs regenerated for full 54-variant library
- Added `dist/rules-index.json` search index API (63 entries across published games)
- Index built as part of `npm run build` and available standalone via `npm run index`
- Serves as data source for moddable-website Rules Referee widget

#### 2026-05-26
- Moddable Chess: added 19 new variant rulebook pages (39 total), organised into categories
- All 39 variants: uniform section structure (Setup, Rules, Win Condition, Strategy, Attribution)
- All 39 variants: Staunton SVG board diagrams (matching app piece set), full-width with card frame
- All 39 variants: FEN strings for implementers
- Standard Chess: expanded with complete FIDE rules reference (piece movement, special moves, draw conditions)
- PDF generation: refactored to multi-game system, generates individual + combined variant library (118 pages)
- Dungeon Chess PDF generated (13 pages), broken PDF links removed from unpublished games
- Variant page headers: Markdown + PDF download links
- Table header contrast fix (accent-light on dark background)
- Variant count now dynamic in hub template (no hardcoded numbers)
- bump.sh now propagates version to game shell template OG image URLs

#### 2026-05-25
- Added version.txt + bump.sh cache-busting system with footer version display
- Moddable Chess: restructured as variant hub + 20 individual sub-pages with prev/next nav
- Moddable Chess: synced with app (20 variants, removed 7 rejected), added cover headers
- Moddable Chess: SVG board diagrams for Capablanca, Grand, Courier, Breakthrough
- Dungeon Chess: complete rulebook rewrite from source code (was entirely inaccurate)
- Dungeon Chess: balance pass — unique abilities and XP costs for all 24 units
- Dungeon Chess: SVG map diagrams for all 3 maps
- Build system: SVG injection moved pre-render, blank-line stripping, variant sub-page builder
- Header logo links to homepage on all pages
- Moddable Chess: synced with moddable-chess app (20 variants, removed 7 rejected variants)
- Build system: added variant sub-page generation for games with `variants: true`

#### 2026-05-23
- Added Moddable Chess combined variant library (12 variants: Regular, XiangQi, Capablanca, Hexagonal, Alice, Fog of War, 4-Player, Courier, Omega, Grand, 3-Board, 4-Board)
- GitHub Actions CI: auto-builds and deploys to Pages on push
- Live at rules.moddable.games (custom domain configured)
- RGB cube SVG favicon
- Published/unpublished filtering (only Nukes + Dungeon Chess visible in production)
- Cross-project sync script (npm run sync → moddable-website/data/games-sync.json)
- External links open in new tab (target="_blank")
- Integrated rulebook links into moddable-website game pages

#### 2026-05-22
- Restructured to multi-game ruleset system (games/, shared/, dist/)
- Added Dungeon Chess, Mongo, Endless Skies rulesets
- Added Talisman: Hexed, Hyper Imperium, Econopoly mod rulesets
- Shared design system: tokens, base, components CSS with per-game themes
- Landing page auto-generated from frontmatter with filter pills (Games/Mods)
- Multi-game build system with auto-discovery and template fallback chain
- Category colours on landing cards (red = game, blue = mod, green = expansion)
- Overhauled PDF pagination (manual JS page-break engine, 20-page A3 booklet)
- Self-hosted Google Fonts, responsive mobile breakpoints (768px/480px)
- ARIA landmarks, skip-to-content, TOC scroll highlighting

#### 2026-05-21
- Added markdown source + build system (markdown-it, gray-matter)
- PDF generation with Puppeteer (versioned output)
- Extracted images from base64, print CSS overhaul

#### 2026-05-20
- Initial commit — Nukes HTML rulebook with diagrams
- Structured for GitHub Pages (static files, relative paths)

---

## Licence

All content and artwork are copyright Moddable Games. All rights reserved.
