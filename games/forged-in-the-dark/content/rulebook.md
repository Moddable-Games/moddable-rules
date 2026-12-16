---
title: "Forged in the Dark"
version: "0.1.1"
slug: "forged-in-the-dark"
players: "3-6"
duration: "varies"
age: "13+"
tagline: "The Blades in the Dark system: dice pools, position and effect, progress clocks and a crew that rises or falls"
type: "rpg"
status: "live"
updated: "2026-12-16"
published: true
variants: false
how_to_play: "Roll a pool of d6s equal to an action rating and read the highest die: 6 is a full success, two 6s a critical, 4-5 success with a consequence, 1-3 a bad outcome. The GM sets position (controlled, risky, desperate) and effect before the roll. Push yourself or take a Devil's Bargain for an extra die, resist consequences with stress, and track everything else on progress clocks."
mechanics: [dice, narrative, dice-pool, clocks, crew]
complexity: moderate
related: [dungeon-world, fate-core, ironsworn]
theme:
  surface: dark
  tint: cool
  texture: grain
  cover: solid
  typography: modern
  accent: slate
  section-divider: "✦"
engine:
  topology:
    type: none
  content:
    source: data/
    schema:
      type: category-list
---

<div class="section">

## Forged in the Dark

Forged in the Dark is the name One Seven Design gives to the system reference document (SRD) of John Harper's *Blades in the Dark*: the game's rules without its setting. Players build a crew of scoundrels and their characters, plan and run scores, then spend downtime recovering, indulging vices and dealing with the heat and entanglements their work brings. Rolls are pools of six-sided dice read by the single highest die, and the GM sets the position and effect of each action before the dice are rolled.

**Licence:** Creative Commons Attribution 3.0 Unported (CC BY 3.0).
**Attribution:** This work is based on Blades in the Dark (found at http://www.bladesinthedark.com/), product of One Seven Design, developed and authored by John Harper, and licensed for our use under the Creative Commons Attribution 3.0 Unported license (http://creativecommons.org/licenses/by/3.0/). Blades in the Dark™ is a trademark of One Seven Design.
**Source:** the SRD pages of bladesinthedark.com, transcribed 2026-12-16. The site's images are left out, since the text beside each states what it shows, and its rating dots are drawn as ● (filled) and ○ (empty). One heading the site tags at the wrong level ("Fortitude", a sample special ability) is put back among the abilities. The Fortune Roll summary's two "for each Major" lines end there on the site and are kept as published. Duskwall and the rest of the Blades setting are not part of the SRD and are not included.

</div>

<div class="section">

### Rules

**The Core System**

- [The Basics](rules/basics/) — The game, the players, the characters, the crew, the GM and a session of play
- [The Core System](rules/core-system/) — Judgment calls, rolling the dice and the game's structure
- [Actions & Attributes](rules/actions-attributes/) — Action ratings, attribute ratings, action and resistance rolls, and the twelve actions
- [Stress & Trauma](rules/stress-trauma/) — Stress, pushing yourself, trauma and the trauma conditions
- [Progress Clocks](rules/progress-clocks/) — Simple obstacles, danger, racing, linked, mission and tug-of-war clocks, long-term projects and faction clocks
- [Action Roll](rules/action-roll/) — The six steps of an action roll, from goal to result, with the summary by position and double-duty rolls
- [Effect](rules/effect/) — Effect levels, the factors that assess them, and trading position for effect
- [Setting Position & Effect](rules/setting-position-effect/) — How the GM sets position and effect together
- [Consequences & Harm](rules/consequences-harm/) — Reduced effect, complications, lost opportunities, worse position and harm
- [Resistance & Armor](rules/resistance-armor/) — Resistance rolls, armor and death
- [Fortune Roll](rules/fortune-roll/) — Rolling for the outcome of things no character controls
- [Gathering Information](rules/gathering-information/) — Investigation, with example questions for each action
- [Coin & Stash](rules/coin-stash/) — Coin, stash and retirement

**Factions and Advancement**

- [The Faction Game](rules/faction-game/) — Tier, hold, development, turf, faction status and claims
- [Advancement](rules/advancement/) — Character and crew advancement

**Characters and Crews**

- [The Characters](rules/characters/) — What every character can do
- [Character Creation](rules/character-creation/) — Creating playbooks, heritage, background, action dots, special ability, friend and rival, vice, and the summary
- [Character Sheet](rules/character-sheet/) — Blank character sheet (printable) with interactive generator
- [Character Playbook](rules/character-playbook/) — The playbook template, with starting builds, friends and rivals, sample special abilities and character items
- [The Crew](rules/crew/) — Crew creation, crew upgrades, cohorts and cohort harm
- [Crew Playbook](rules/crew-playbook/) — The crew playbook template, with starting upgrades, favored operations, contacts, sample upgrades, claims and crew special abilities

**The Score**

- [The Score](rules/score/) — What a score is
- [Planning & Engagement](rules/planning-engagement/) — Plans and their detail, loadouts, the engagement roll, linked plans, flashbacks and giving up on a score
- [Teamwork](rules/teamwork/) — Assist, lead a group action, set up and protect

**Downtime**

- [Downtime](rules/downtime/) — The downtime phase in order
- [Payoff](rules/payoff/) — Rep and coin from a score
- [Heat](rules/heat/) — Heat, wanted level, incarceration and prison claims
- [Entanglements](rules/entanglements/) — The entanglement tables by heat, and each entanglement
- [Downtime Activities](rules/downtime-activities/) — Acquire asset, long-term project, recover, reduce heat, train and indulge vice
- [Vice](rules/vice/) — Stress relief and indulging your vice
- [Downtime Activities in Play](rules/downtime-activities-play/) — NPC and faction downtime, and the summary of activity results

**The Supernatural**

- [Magnitude](rules/magnitude/) — The magnitude scale for area, scale, duration, range, quality and force
- [Rituals](rules/rituals/) — Finding, learning and performing a ritual
- [Crafting](rules/crafting/) — Inventing formulas and designs, and the crafting roll

</div>

<div class="section">

### Data

- [actions.json](../../games/forged-in-the-dark/data/actions.json) — The twelve actions, each with its attribute, what it does and the SRD's examples
- [special-abilities.json](../../games/forged-in-the-dark/data/special-abilities.json) — The SRD's sample special abilities for character and crew playbooks
- [crew-upgrades.json](../../games/forged-in-the-dark/data/crew-upgrades.json) — General crew upgrades and the crew playbook's sample upgrades
- [claims.json](../../games/forged-in-the-dark/data/claims.json) — Sample crew claims and prison claims
- [downtime-activities.json](../../games/forged-in-the-dark/data/downtime-activities.json) — The six downtime activities
- [entanglements.json](../../games/forged-in-the-dark/data/entanglements.json) — Each entanglement, with the ways to be rid of it
- [trauma-conditions.json](../../games/forged-in-the-dark/data/trauma-conditions.json) — The eight trauma conditions
- [vices.json](../../games/forged-in-the-dark/data/vices.json) — The seven vice types

### Oracles

- [roll-results.json](../../games/forged-in-the-dark/oracles/roll-results.json) — What each result means for action rolls by position, fortune, engagement, incarceration, crafting, acquire asset, long-term project and reduce heat rolls
- [entanglements.json](../../games/forged-in-the-dark/oracles/entanglements.json) — The three entanglement tables, by heat

</div>
