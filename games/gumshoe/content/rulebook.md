---
title: "GUMSHOE SRD"
short_title: "GUMSHOE"
version: "0.1.1"
slug: "gumshoe"
players: "2+"
duration: "varies"
age: "varies"
tagline: "Investigative roleplaying in which the clues are never left to a roll"
type: "rpg"
status: "live"
updated: "2026-12-29"
published: true
variants: false
how_to_play: "Investigative abilities always find the clues a scene needs, without a roll; points spent from them buy extra benefits. General abilities are tested with one six-sided die against a Difficulty Number the GM does not reveal beforehand. QuickShock swaps hit points for Injury and Shock cards and spends for Pushes; One-2-One is for one player and one GM, with Edge and Problem cards."
mechanics: [dice, narrative, combat, investigation]
complexity: moderate
related: [forged-in-the-dark, fate-core, brp]
theme:
  surface: light
  tint: cool
  texture: none
  cover: minimal
  typography: modern
  accent: slate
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

## GUMSHOE SRD

GUMSHOE is a rules system for investigative roleplaying, developed by Robin D. Laws. Its animating principle is that failing to get key information is never interesting: a character with the right ability who looks in the right place always finds the clue the story needs, so play turns on what the clues mean rather than whether they turn up.

Characters have investigative abilities, which gather information, and general abilities, which keep them alive while they do it. Each ability has a rating and a pool of points that is spent during play. All die rolls use a single six-sided die, and the GM does not reveal Difficulty Numbers beforehand.

The SRD holds three versions of the rules: standard GUMSHOE, QuickShock GUMSHOE (faster, player-facing combat with Pushes and Injury and Shock cards in place of hit points) and GUMSHOE One-2-One (one player and one GM, with Edge and Problem cards). It is written as a reference for designers building their own games, and notes in square brackets give them guidance.

These pages are the GUMSHOE SRD, Creative Commons version 3, transcribed in full. The licence withholds nine Pelgrane trademarks, which may not appear in derived works; the sentences that named them have been reworded to say the same thing without the name, and a few page references to the printed book now link to the section meant. The SRD's Simple Tests section omits the paragraph describing the roll itself; it is not supplied here.

**Licence:** Creative Commons Attribution 3.0 Unported (CC BY 3.0).
**Attribution:** This work is based on the GUMSHOE SRD (found at [https://pelgranepress.com/2013/10/24/the-gumshoe-system-reference-document/](https://pelgranepress.com/2013/10/24/the-gumshoe-system-reference-document/)), a product of Pelgrane Press, developed, written, and edited by Robin D. Laws with additional material by Kenneth Hite and Kevin Kulp, and licensed for our use under the Creative Commons Attribution 3.0 Unported license ([http://creativecommons.org/licenses/by/3.0/](http://creativecommons.org/licenses/by/3.0/)).

"GUMSHOE" is a trademark of Pelgrane Press, used under the SRD's licence. This site is not affiliated with or endorsed by Pelgrane Press or Robin D. Laws, and does not use the GUMSHOE logo.

</div>

<div class="section">

### Standard GUMSHOE

- [Introduction](rules/introduction/) — what the SRD is for and how its designer notes work
- [Your Character](rules/your-character/) — concept, packages, investigative and general build points, ratings and pools
- [Character Sheet](rules/character-sheet/) — a blank printable sheet with rating and pool boxes, and an interactive generator
- [Investigative Abilities](rules/investigative-abilities/) — Academic, Interpersonal and Technical abilities and what each can find
- [General Abilities](rules/general-abilities/) — Physical, Focus and Presence abilities, exotic abilities and Drives
- [The GUMSHOE Rules System](rules/the-gumshoe-rules-system/) — mystery structure, gathering clues, spends, tests and Difficulty Numbers
- [Contests](rules/contests/) — fighting, weapons, Health, Stability and Chronal Stability
- [Regaining Pool Points and Improvement](rules/pools-and-improvement/) — refreshing pools, Stitches, improving your character
- [Opponents and Hazards](rules/opponents-and-hazards/) — opponent statistics, special abilities and hazards
- [Gear](rules/gear/) — standard issue gear for a time agency

</div>

<div class="section">

### Running the Game

- [Designing Scenarios](gm/designing-scenarios/) — clues, clue types and scene types
- [Running Scenarios](gm/running-scenarios/) — giving out clues, the right ability in the right place, ending scenes

</div>

<div class="section">

### QuickShock GUMSHOE

- [QuickShock GUMSHOE](quickshock/quickshock-gumshoe/) — getting clues, Pushes, tests, time increments and refreshing
- [Fighting](quickshock/fighting/) — the player-facing fight system, Shocks and Injuries, special cases
- [Hazards, Recovery and Advancement](quickshock/hazards-and-advancement/) — hazards, regaining Pushes and points, improving abilities, replacing characters
- [Foes](quickshock/foes/) — sample foes with Difficulties, Tolls and Injury cards
- [Injury and Shock Cards](quickshock/injury-and-shock-cards/) — the full card tables

</div>

<div class="section">

### GUMSHOE One-2-One

- [GUMSHOE One-2-One](one-2-one/one-2-one-rules/) — quick reference, Pushes, character cards, investigative abilities and Sources
- [General Abilities](one-2-one/general-abilities/) — Mental, Manual and Physical abilities
- [Tests, Death and Improvements](one-2-one/tests/) — Challenges, Quick Tests, Edges and Problems, death, improvements
- [GMing One-2-One](one-2-one/gming-one-2-one/) — running Sources and Challenges, creating investigators and scenarios
- [Sample Problem and Edge Cards](one-2-one/sample-cards/) — starting and scenario Problems, Edges

</div>

<div class="section">

### Data

Machine-readable JSON from the SRD's lists:

- [investigative-abilities.json](../../games/gumshoe/data/investigative-abilities.json) — standard investigative abilities with category and example uses
- [general-abilities.json](../../games/gumshoe/data/general-abilities.json) — standard general abilities with category
- [quickshock-foes.json](../../games/gumshoe/data/quickshock-foes.json) — QuickShock foes: numbers, Difficulty, adjustments, Toll, tags and Injury cards
- [quickshock-cards.json](../../games/gumshoe/data/quickshock-cards.json) — every Injury and Shock card with its mate and degree
- [one-2-one-abilities.json](../../games/gumshoe/data/one-2-one-abilities.json) — One-2-One general abilities
- [one-2-one-cards.json](../../games/gumshoe/data/one-2-one-cards.json) — sample Problem and Edge cards

</div>
