---
title: "Mausritter"
version: "0.1.1"
slug: "mausritter"
players: "3–6"
duration: "varies"
age: "varies"
tagline: "Sword-and-whiskers role-playing: brave mice in a dangerous world"
type: "rpg"
status: "live"
updated: "2026-12-29"
published: true
variants: false
how_to_play: "Roll a d20 equal to or under STR, DEX or WIL to Save. Attacks always hit: damage comes off HP, then STR. Inventory is a grid of paw, body and pack slots, and Conditions take up slots too. Spells are physical objects that run out and must be recharged."
mechanics: [dice, combat, exploration, narrative, classless]
complexity: simple
related: [cairn, knave, maze-rats]
theme:
  surface: light
  tint: warm
  texture: none
  cover: cosmic
  typography: modern
  accent: green
  section-divider: "❖"
engine:
  topology:
    type: none
  content:
    source: data/
    schema:
      type: category-list
---

<div class="section">

## Mausritter

Mausritter is a role-playing game by Isaac Williams. The players are mice who leave the safety of their settlements to adventure in a huge and dangerous world: one Game Master runs that world, and the others, between two and five of them, play the mice.

Characters have three attributes (STR, DEX, WIL) and HP, rolled together with a background that gives two starting items. To make a Save, roll a d20 and succeed on a result less than or equal to the attribute. Attacks always hit; damage comes off HP first and then STR. Everything a mouse carries goes in its paw, body and pack slots, and Conditions such as Exhausted or Frightened take up slots too. Spells are obsidian tablets with usage dots: once every dot is marked the spell is depleted until its recharge requirement is met.

These pages are the Mausritter System Reference Document, version 2.3.1 (last updated 21 February 2026), transcribed in full.

**Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0).
**Attribution:** This work is based on [Mausritter](https://mausritter.com), a product of Losing Games and Isaac Williams, and is licensed for use under the [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) licence. Source: [mausritter.com/srd/mausritter-srd-2.3.1.md](https://mausritter.com/srd/mausritter-srd-2.3.1.md).

This is not an official Mausritter product and is not endorsed by Losing Games or Games Omnivorous. The Mausritter book and its illustrations are not part of the SRD and are not used here.

</div>

<div class="section">

### Rules

- [Brave Mice in a Dangerous World](rules/brave-mice/) — what Mausritter is, what you need to play, dice notation
- [Make a Mouse](rules/make-a-mouse/) — attributes, HP, pips, the 36 backgrounds, birthsign, coat and details
- [Character Sheet](rules/character-sheet/) — a blank printable sheet, with an interactive generator that rolls a new mouse
- [Inventory](rules/inventory/) — paw, body and pack slots, Conditions, usage, encumbrance, banking, weapons, armour and essential items
- [How to Play](rules/how-to-play/) — Saves, combat, damage, rest and healing, time, overland travel, advancement and grit
- [Magic](rules/magic/) — casting, recharging and miscasting spells, and the list of spells
- [Recruiting Help](rules/recruiting-help/) — hirelings, warbands and battles, constructions
- [Gear and Prices](rules/gear-and-prices/) — tools, weapons and armour, light, clothing, lodging, transport and hired help

</div>

<div class="section">

### Running the Game

- [Running Mausritter](gm/running-mausritter/) — best practices, Saves and consequences, luck rolls, exploration, weather, encounters, reactions and morale
- [Creatures](gm/creatures/) — cats, centipedes, crows, faeries, frogs, ghosts, mice, owls, rats, snakes and spiders, each with a table of kinds
- [Hexcrawl Toolbox](gm/hexcrawl-toolbox/) — making and running a hexcrawl, hex contents, mouse settlements and factions
- [Adventure Site Toolbox](gm/adventure-site-toolbox/) — site themes, stocking rooms, treasure and magic swords
- [Useful Tables](gm/useful-tables/) — non-player mice, adventure seeds and the seasons

</div>

<div class="section">

### Data

Machine-readable JSON from the SRD's lists:

- [backgrounds.json](../../games/mausritter/data/backgrounds.json) — the 36 backgrounds with HP, pips and starting items
- [spells.json](../../games/mausritter/data/spells.json) — the 15 spells with effect and recharge
- [creatures.json](../../games/mausritter/data/creatures.json) — the 11 creatures: stat block, wants and table of kinds
- [gear.json](../../games/mausritter/data/gear.json) — every price list, with hirelings and constructions

### Tables

- [character-tables.json](../../games/mausritter/data/character-tables.json) — birthsign, coat colour and pattern, physical detail
- [running-tables.json](../../games/mausritter/data/running-tables.json) — weather and reactions
- [hexcrawl-tables.json](../../games/mausritter/data/hexcrawl-tables.json) — hex contents, landmarks, settlements, taverns
- [adventure-site-tables.json](../../games/mausritter/data/adventure-site-tables.json) — site history, denizens, rooms, treasure, magic swords
- [useful-tables.json](../../games/mausritter/data/useful-tables.json) — non-player mice, adventure seeds, seasonal weather and events

</div>
