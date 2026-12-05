---
title: Aviation
slug: aviation
board: "8×11 (Aerodrome board)"
players: "2"
parent: lattaque
win: "Land a Troop Carrier on the opponent's Aerodrome. Draw if both sides lose all Troop Carriers."
special: "Hidden-information aerial warfare game by H.P. Gibson & Sons. 42 pieces per player: 32 numbered flying units plus 10 unnumbered Auxiliaries (Searchlights, Observation Balloons, Anti-Aircraft Guns). The Searchlight + Gun ranging system is unique: Searchlights reveal hidden pieces and enable AAA Guns to engage at range. Troop Carriers move only diagonally; are driven back (not removed) when attacked by a piece of value 5 or higher; win by reaching the opponent's Aerodrome."
published: true
playable: true
disputed:
  - feature: "How Troop Carriers move"
    readings:
      - source: "This page's Troop Carrier rules"
        says: "only diagonally"
      - source: "V&A Museum of Childhood, \"Aviation, The Aerial Tactics Game of Attack and Defence\" (O26367): transcription of the instructions booklet"
        says: "diagonally as well as forwards, backwards and sideways"
        describes: "These pieces have a special advantage in that they are allowed to move diagonally in addition to moving forwards, backwards and sideways."
    engine: "diagonally as well as forwards, backwards and sideways"
    because: "The booklet says so in words; this page gives no source for \"only\"."
approximations:
  - feature: "Setting up"
    source: "V&A Museum of Childhood, \"Aviation, The Aerial Tactics Game of Attack and Defence\" (O26367): transcription of the instructions booklet: pieces are 'arranged at the discretion of the Air Marshall, on his nearest 5 rows, the two odd pieces going on any two spaces of the sixth row'."
    engine: "The Troop Carriers start on their Aerodrome; the other 40 pieces are dealt into those squares at random, and the player swaps any two, or moves one to an empty square in the same rows, as often as they like before declaring themselves ready. Both sides' sixth row is the middle row."
  - feature: "Who moves first"
    source: "V&A Museum of Childhood, \"Aviation, The Aerial Tactics Game of Attack and Defence\" (O26367): transcription of the instructions booklet: the first move 'is usually settled by lot'."
    engine: "Blue sets up first and moves first."
  - feature: "A gun's own half"
    source: "V&A Museum of Childhood, \"Aviation, The Aerial Tactics Game of Attack and Defence\" (O26367): transcription of the instructions booklet: guns 'are only allowed to move within their own half of the board'."
    engine: "A gun moves only within the five rows its side set up in; the middle row is neither side's half."
  - feature: "Observation Balloons"
    source: "V&A Museum of Childhood, \"Aviation, The Aerial Tactics Game of Attack and Defence\" (O26367): transcription of the instructions booklet: when a piece moves beside a Balloon 'the player is allowed to shoot the piece down, if within range of an anti aircraft gun'."
    engine: "The Balloon always fires when a gun is in range. A Balloon attacked by anything but a Scout, Bomber or Searchlight is not brought down: the booklet does not say what happens."
  - feature: "A Searchlight that is attacked"
    source: "V&A Museum of Childhood, \"Aviation, The Aerial Tactics Game of Attack and Defence\" (O26367): transcription of the instructions booklet: a Searchlight attacks 'with the object of discovering the identity of the opposing piece ... The latter also applies when a searchlight is attacked'."
    engine: "Both pieces are shown and nothing else happens, unless the attacker is a Scout."
  - feature: "A side that cannot move"
    source: "V&A Museum of Childhood, \"Aviation, The Aerial Tactics Game of Attack and Defence\" (O26367): transcription of the instructions booklet: the game is won by landing a Troop Carrier on the enemy Aerodrome, and a side that has lost both Troop Carriers 'cannot win, and at best can only hope to do the same to his opponent and make the game a draw'. The booklet says nothing of a side left with no move."
    engine: "A side with no move on its turn loses, as in L'Attaque. Both sides without Troop Carriers is a draw. A game that is blocked but could still be won (a gun line no Bomber is left to break) is left to the players: there is no move limit, because no source gives one."
engine:
  topology:
    type: grid
    rows: 11
    cols: 8
  render:
    cellSize: 34
    zones:
      fill: floor
      cells:
        - type: aerodrome
          at: [[0,3],[0,4],[10,3],[10,4]]
    ops:
      - op: rect
        fill: transparent
        scope: board
      - op: cells
        pattern: cellMap
        light: cell-light
        dark: cell-dark
        defaultFill: floor
        zones:
          cells:
            - type: aerodrome
              at: [[0,3],[0,4],[10,3],[10,4]]
        typeColors:
          floor: floor
          aerodrome: aerodrome
        typeStrokes:
          floor: floor-stroke
          aerodrome: aerodrome-stroke
  surface:
    colors:
      floor: "#8fa8bf"
      floor-stroke: "#6b8aa5"
      aerodrome: "#d4a843"
      aerodrome-stroke: "#a07c20"
  players: [blue, red]
  pieces:
    set: mce-aviation
    fenMap:
      "TQ": wTsfSquadron
      "tq": bTsfSquadron
      "SQ": wSsfSquadron
      "sq": bSsfSquadron
      "BQ": wBomberSquadron
      "bq": bBomberSquadron
      "TF": wTsfFlight
      "tf": bTsfFlight
      "SF": wSsfFlight
      "sf": bSsfFlight
      "AS": wAirship
      "as": bAirship
      "TC": wTroopCarrier
      "tc": bTroopCarrier
      "TW": wTwoSeater
      "tw": bTwoSeater
      "SS": wSingleSeater
      "ss": bSingleSeater
      "BO": wBomber
      "bo": bBomber
      "RC": wReconnaissance
      "rc": bReconnaissance
      "SL": wSearchlight
      "sl": bSearchlight
      "OB": wBalloon
      "ob": bBalloon
      "GA": wAaGun3
      "ga": bAaGun3
      "GB": wAaGun4
      "gb": bAaGun4
      "GC": wAaGun5
      "gc": bAaGun5
      "HH": wHidden
      "hh": bHidden
  plugins:
    lattaque:
      # Row 0 is Red's back row. Lists of two are Blue's, then Red's.
      attack: arrival
      army: { tsf-squadron: 1, ssf-squadron: 1, bomber-squadron: 1, tsf-flight: 2, ssf-flight: 2, airship: 3, troop-carrier: 2, two-seater: 3, single-seater: 3, bomber: 8, reconnaissance: 6, searchlight: 3, balloon: 3, aa-gun-3: 2, aa-gun-4: 1, aa-gun-5: 1 }
      ranks: { tsf-squadron: 10, ssf-squadron: 9, bomber-squadron: 8, tsf-flight: 7, ssf-flight: 6, airship: 5, troop-carrier: 4.5, two-seater: 4, single-seater: 3, bomber: 2, reconnaissance: 1 }
      groups:
        guns: [aa-gun-3, aa-gun-4, aa-gun-5]
      # Troop Carriers "are allowed to move diagonally in addition to moving forwards, backwards and sideways"; Balloons "remain stationary".
      movement: { troop-carrier: king, balloon: none }
      # Guns "are only allowed to move within their own half of the board and are not allowed to attack".
      noAttack: [guns]
      confine: { guns: half }
      regions:
        aerodrome: [[[10,3],[10,4]], [[0,3],[0,4]]]
        half: [{ rows: [6,7,8,9,10] }, { rows: [0,1,2,3,4] }]
      # "No piece may at any time move into the two spaces occupied by the Aerodrome, except ... the Troop Carrier"; once it has left its own, "it is not permitted to return unless driven there".
      entry:
        aerodrome: { own: never, enemy: [troop-carrier] }
      # "when the piece is higher they are driven back to the aerodrome"
      repel: { types: [troop-carrier], to: aerodrome }
      goal:
        occupy:
          - { region: aerodrome, types: [troop-carrier] }
        drawWithout: [troop-carrier]
      proximity:
        # Guns: "When ... an opposing piece is moved into the attacking position it is brought down whether it has attacked the gun or not"; a Bomber that does not attack, and a gun, are left alone.
        - { type: guns, spares: [bomber, guns] }
        # Balloons: a piece "other than a Scout (1) or a Bomber (2)" moving beside one is shot down "if within range of an anti aircraft gun".
        - { type: balloon, spares: [reconnaissance, bomber], needsSupport: true }
      support:
        ranges: { aa-gun-3: 3, aa-gun-4: 4, aa-gun-5: 5 }
        # "the Balloon is not counted as an obstruction to the gun"; "a searchlight is not counted as an obstruction".
        through: [searchlight, balloon]
        # "The gun need not be brought into operation ... if the attacked piece is found to be a bomber (2)".
        spares: [bomber]
      combat:
        # Searchlights: "In the event of their attacking or being attacked by a Scout, THEY ARE PUT OUT OF ACTION"
        - { attacker: searchlight, defender: reconnaissance, result: defender }
        - { attacker: reconnaissance, defender: searchlight, result: attacker }
        # "when Searchlight attacks Searchlight ... nothing happens"; a Balloon "attacked by a Searchlight, nothing happens"
        - { attacker: searchlight, defender: [searchlight, balloon], result: neither }
        # A Searchlight attacks so that a gun within range can shoot the piece down; a longer gun disables a shorter one
        - { attacker: searchlight, result: support, repel: false }
        - { defender: searchlight, result: neither }
        # "When attacked by a Bomber (2) the gun is put out of action and removed from the board"
        - { attacker: bomber, defender: guns, result: attacker }
        # A Balloon "attacked by either a Scout or Bomber ... is brought down"
        - { attacker: [reconnaissance, bomber], defender: balloon, result: attacker }
        - { defender: [guns, balloon], result: neither }
        # Airships "can attack a Troop Carrier when it is in its aerodrome ... and is removed from the board"
        - { attacker: airship, defender: troop-carrier, result: attacker, defenderIn: aerodrome, repel: false }
        # "When Troop Carriers attack each other nothing happens"
        - { attacker: troop-carrier, defender: troop-carrier, result: neither }
      deploy:
        rows: [[6,7,8,9,10],[0,1,2,3,4]]
        # "the two odd pieces going on any two spaces of the sixth row"; "The two spaces marked as an aerodrome are occupied by the two Troop Carriers."
        spare: { rows: [[5],[5]], count: 2 }
        fixed: { troop-carrier: aerodrome }
      values: { troop-carrier: 14, searchlight: 4, balloon: 3, aa-gun-3: 4, aa-gun-4: 5, aa-gun-5: 6 }
      vocabulary:
        tsf-squadron: { symbols: { 0: "TQ", 1: "tq" } }
        ssf-squadron: { symbols: { 0: "SQ", 1: "sq" } }
        bomber-squadron: { symbols: { 0: "BQ", 1: "bq" } }
        tsf-flight: { symbols: { 0: "TF", 1: "tf" } }
        ssf-flight: { symbols: { 0: "SF", 1: "sf" } }
        airship: { symbols: { 0: "AS", 1: "as" } }
        troop-carrier: { symbols: { 0: "TC", 1: "tc" } }
        two-seater: { symbols: { 0: "TW", 1: "tw" } }
        single-seater: { symbols: { 0: "SS", 1: "ss" } }
        bomber: { symbols: { 0: "BO", 1: "bo" } }
        reconnaissance: { symbols: { 0: "RC", 1: "rc" } }
        searchlight: { symbols: { 0: "SL", 1: "sl" } }
        balloon: { symbols: { 0: "OB", 1: "ob" } }
        aa-gun-3: { symbols: { 0: "GA", 1: "ga" } }
        aa-gun-4: { symbols: { 0: "GB", 1: "gb" } }
        aa-gun-5: { symbols: { 0: "GC", 1: "gc" } }
        hidden: { symbols: { 0: "HH", 1: "hh" } }
---

## Aviation

{{svg:aviation-board.svg "Aviation — starting position"}}

Published by H.P. Gibson & Sons Ltd., London. One of the four games in the Gibson hidden-rank warfare series (alongside L'Attaque, Dover Patrol, and Tri-Tactics). This description is sourced from the original H.P. Gibson Aviation rulebook (recovered from a 2004-digitised scan).

---

### Board

**8 columns (A–H) × 11 rows (1–11).** The entire playing surface is the aerial theatre (no land/sea distinction for movement).

Each player has an **Aerodrome** — a 2-square area in the middle of their back rank. The Aerodrome is the victory capture point; a Troop Carrier landing here wins the game.

**Aerodrome positions:**

| Player | Aerodrome squares | Row |
|--------|-------------------|-----|
| Player 1 | D1–E1 (cols 4–5, middle of row 1) | Row 1 (back rank) |
| Player 2 | D11–E11 (cols 4–5, middle of row 11) | Row 11 (back rank) |

**Setup:** Each player places their 42 pieces face-down on their nearest 5 rows (rows 1–5 for Player 1, rows 7–11 for Player 2). Row 6 is the neutral mid-board row.

---

### Pieces (42 per player)

**Fleet — 32 numbered flying units:**

| Count | Name | Value |
|---|---|---|
| 1 | T.S.F. Squadron | 10 |
| 1 | S.S.F. Squadron | 9 |
| 1 | Bomber Squadron | 8 |
| 2 | Flight of T.S. Fighters | 7 |
| 2 | Flight of S.S. Fighters | 6 |
| 3 | Airships | 5 |
| 2 | Troop Carriers | 4½ |
| 3 | Twin-Seater Fighters | 4 |
| 3 | Single-Seater Fighters | 3 |
| 8 | Bombers | 2 |
| 6 | Reconnaissance Planes | 1 |

**Auxiliaries — 10 unnumbered support pieces:**

| Count | Name | Role |
|---|---|---|
| 3 | Searchlights | Reveal hidden pieces; enable AAA Gun ranging |
| 3 | Observation Balloons | Stationary; spotting role |
| 2 | Anti-Aircraft Guns (3-mile range) | Engage pieces revealed by Searchlights |
| 1 | Anti-Aircraft Gun (4-mile range) | As above, extended range |
| 1 | Anti-Aircraft Gun (5-mile range) | As above, extended range |

**Total per player: 42 pieces.**

---

### Troop Carrier Special Rules

- Troop Carriers move **only diagonally** (one square diagonal per move).
- When attacked by a piece of **value 5 or higher** (Airship, Flight of S.S. Fighters, Flight of T.S. Fighters, Bomber Squadron, S.S.F. Squadron, T.S.F. Squadron): Troop Carrier is **driven back** one square (not removed). If driven back onto own Aerodrome, it remains there.
- When attacked by a piece of value **below 5**: normal combat rules apply.
- Win condition: move a Troop Carrier onto the **opponent's Aerodrome** square.
- If both sides lose all Troop Carriers: draw.

---

### Searchlight and Anti-Aircraft Gun System

The Searchlight + AAA Gun ranging system is unique to Aviation:
- A **Searchlight** may illuminate an area around it, revealing the identity of hidden enemy pieces within a defined radius.
- An **Anti-Aircraft Gun** can engage enemy pieces that have been **revealed** by a Searchlight, at range up to the Gun's rated distance (3-mile, 4-mile, or 5-mile).
- **Observation Balloons** are stationary support pieces; they assist spotting but cannot move.
- AAA Guns auto-defeat any piece moving adjacent to them except for Bombers (which destroy the Gun instead).

---

### Movement

- One square per turn: orthogonal (forwards, backwards, sideways). **Never diagonally** — except Troop Carriers which move diagonally only.
- Pieces stand face-down throughout; hidden from opponent until revealed by combat or Searchlight.

---

### Combat

- Attack declared when moving adjacent to an enemy piece. Both reveal; higher value wins; equal values: both removed.
- Troop Carrier exception: driven back rather than removed when attacked by value 5+.
- Airships can attack Troop Carriers in their own Aerodrome.

---

### Attribution

Aviation. Published by H.P. Gibson & Sons Ltd., London. Part of the Gibson hidden-rank warfare series alongside L’Attaque, Dover Patrol, and Tri-Tactics. Also included as the air component of Tri-Tactics (revised edition uses “Battle of Britain” theme with different piece names). Public domain rule set. Source: original H.P. Gibson Aviation rulebook (scanned from physical copy, 2004 digitisation). The engine's rules were checked on 2026-12-05 against the transcription of the original rules booklet in the V&A Museum of Childhood's record for "Aviation" (collections.vam.ac.uk/item/O26367/, read through api.vam.ac.uk/v2/museumobject/O26367); where it differs from this page, the readings are recorded under disputed and approximations.
