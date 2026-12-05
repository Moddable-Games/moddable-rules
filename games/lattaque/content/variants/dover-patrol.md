---
title: Dover Patrol
slug: dover-patrol
board: "8×12"
players: "2"
parent: lattaque
win: "Get both Flags — your own and the opponent's — onto your own Base"
special: "Naval CTF (Capture the Flag) game by H.P. Gibson & Sons. 40 pieces per player plus a separate Flag clip. The Flag starts on the Base inside the walled Harbour; seizing the enemy Flag and conveying it to your own Base wins. The Flying Boat uniquely crosses the Harbour Wall and moves 2 squares; Mine Layers are movable floating mines; Submarines sink all ships except Mine Layers and Motor Torpedo Boats."
published: true
playable: true
disputed:
  - feature: "How the Flying Boat moves"
    readings:
      - source: "This page's Movement section"
        says: "always two squares in a straight line"
      - source: "V&A Museum of Childhood, \"Dover Patrol or Naval Tactics\" (O26364): transcription of the rules booklet"
        says: "one square, or two when it flies over"
        describes: "It may also fly over a Mine if desired, and makes the move as in Draughts when one piece takes another. To do this it moves two squares really, instead of the usual one."
    engine: "one square, or two when it flies over"
    because: "The booklet calls two squares a privilege it is 'not advisable to use ... until necessary, as it gives away the position of the Flying Boat', which only makes sense if one square is its usual move."
  - feature: "Where each Base lies"
    readings:
      - source: "This page's Harbour table"
        says: "at the Harbour's inner corner (C3 and F10)"
      - source: "BoardGameGeek, Dover Patrol (boardgame 2606), and the board drawn on this page"
        says: "on the board's edge"
        describes: "A Base is shown on two of the opposite edges of the board. The area round each base is protected by a harbour wall."
    engine: "on the board's edge"
    because: "The drawn board and BoardGameGeek agree; the table gives no source for the corner squares."
approximations:
  - feature: "The gap in the Harbour Wall"
    source: "V&A Museum of Childhood, \"Dover Patrol or Naval Tactics\" (O26364): transcription of the rules booklet: the Harbour is 'partly surrounded by a wall', and 'once the enemy gets on the extreme edge and can move down into the Harbour, irreparable damage may be done'."
    engine: "The wall runs along the Harbour's two open faces and leaves one square open at the board's edge, the way in that hint describes; no source gives the gap's width. Pieces do not attack across the wall."
  - feature: "Setting up"
    source: "V&A Museum of Childhood, \"Dover Patrol or Naval Tactics\" (O26364): transcription of the rules booklet: pieces are 'arranged at the discretion of the Admiral on his nearest 5 rows, the odd piece ... going on any division of the 6th row'."
    engine: "Each side's 40 pieces are dealt into those squares at random; the player swaps any two, or moves one to an empty square in the same rows, as often as they like before declaring themselves ready."
  - feature: "Who moves first"
    source: "V&A Museum of Childhood, \"Dover Patrol or Naval Tactics\" (O26364): transcription of the rules booklet: the first move 'is usually settled by lot'."
    engine: "Blue sets up first and moves first."
  - feature: "A Flag carrier that loses its own attack"
    source: "V&A Museum of Childhood, \"Dover Patrol or Naval Tactics\" (O26364): transcription of the rules booklet: 'When an attack is successful, the flag is transferred to the vessel making it'."
    engine: "When the carrier is the attacker and loses, the Flag passes to the piece that beat it, as it does the other way round."
  - feature: "A Destroyer beside a Mine Layer"
    source: "V&A Museum of Childhood, \"Dover Patrol or Naval Tactics\" (O26364): transcription of the rules booklet: Mine Layers 'can be sunk only by a destroyer (4) ... any other piece attacking them or (with the exception of another Mine Layer) getting into the attacking position next to them is blown up'."
    engine: "A Destroyer moving beside a Mine Layer is not blown up, so that it can attack it."
  - feature: "The Flag on the board"
    source: "V&A Museum of Childhood, \"Dover Patrol or Naval Tactics\" (O26364): transcription of the rules booklet: the captured Flag is clipped to the carrying piece, so 'its whereabouts are known to all'."
    engine: "Where each Flag is - home, carried, or adrift on a square - is shown in each side's status line rather than drawn on the piece."
  - feature: "A game neither side can win"
    source: "V&A Museum of Childhood, \"Dover Patrol or Naval Tactics\" (O26364): transcription of the rules booklet: 'The winning player, however, must have his own flag on his own base, otherwise the game is drawn.' The booklet gives no end for a game neither side can win."
    engine: "Drawn as soon as neither side can ever get its own Flag back: an enemy ship holds it that nothing left on that side can sink, counting any other enemy ship it could be handed on to, or a mine left it adrift and no Mine Sweeper remains to lift it. The check counts only the pieces left on each side, never where they stand, so it never ends a game either side could still win. A game that is blocked but could still be won is left to the players: there is no move limit, because no source gives one."
engine:
  topology:
    type: grid
    rows: 12
    cols: 8
  render:
    cellSize: 34
    overlays:
      # The Harbour Walls, along square edges, open at the board's edge.
      - type: wall
        corners: [[9,1],[9,3],[12,3]]
        stroke: "#2b2b2b"
        width: 5
      - type: wall
        corners: [[3,7],[3,5],[0,5]]
        stroke: "#2b2b2b"
        width: 5
    zones:
      fill: sea
      cells:
        - type: base
          at: [[0,5],[11,2]]
        - type: harbour
          at: [[0,6],[0,7],[1,5],[1,6],[1,7],[2,5],[2,6],[2,7],[9,0],[9,1],[9,2],[10,0],[10,1],[10,2],[11,0],[11,1]]
    ops:
      - op: rect
        fill: transparent
        scope: board
      - op: cells
        pattern: cellMap
        light: cell-light
        dark: cell-dark
        defaultFill: sea
        zones:
          cells:
            - type: base
              at: [[0,5],[11,2]]
            - type: harbour
              at: [[0,6],[0,7],[1,5],[1,6],[1,7],[2,5],[2,6],[2,7],[9,0],[9,1],[9,2],[10,0],[10,1],[10,2],[11,0],[11,1]]
        typeColors:
          sea: sea
          base: base
          harbour: harbour
        typeStrokes:
          sea: sea-stroke
          base: base-stroke
          harbour: harbour-stroke
  surface:
    colors:
      sea: "#3a6e9e"
      sea-stroke: "#2a5580"
      harbour: "#5a8ab5"
      harbour-stroke: "#3a6a95"
      base: "#c8a832"
      base-stroke: "#9a8020"
  players: [blue, red]
  pieces:
    set: mce-dover-patrol
    fenMap:
      "FS": wFlagship
      "fs": bFlagship
      "VF": wViceFlagship
      "vf": bViceFlagship
      "BQ": wBattleSquadron
      "bq": bBattleSquadron
      "BS": wBattleship
      "bs": bBattleship
      "BC": wBattleCruiser
      "bc": bBattleCruiser
      "LC": wLightCruiser
      "lc": bLightCruiser
      "DS": wDestroyer
      "ds": bDestroyer
      "AC": wAuxiliaryCruiser
      "ac": bAuxiliaryCruiser
      "MT": wMotorTorpedoBoat
      "mt": bMotorTorpedoBoat
      "PV": wPatrolVessel
      "pv": bPatrolVessel
      "ML": wMineLayer
      "ml": bMineLayer
      "MS": wMineSweeper
      "ms": bMineSweeper
      "SM": wSubmarine
      "sm": bSubmarine
      "FB": wFlyingBoat
      "fb": bFlyingBoat
      "MI": wMine
      "mi": bMine
      "HH": wHidden
      "hh": bHidden
  plugins:
    lattaque:
      # Row 0 is Red's back row. Lists of two are Blue's, then Red's.
      attack: arrival
      army: { flagship: 1, vice-flagship: 1, battle-squadron: 1, battleship: 2, battle-cruiser: 3, light-cruiser: 4, destroyer: 4, auxiliary-cruiser: 4, motor-torpedo-boat: 5, patrol-vessel: 5, mine-layer: 1, mine-sweeper: 2, submarine: 3, flying-boat: 1, mine: 3 }
      ranks: { flagship: 10, vice-flagship: 9, battle-squadron: 8, battleship: 7, battle-cruiser: 6, light-cruiser: 5, destroyer: 4, auxiliary-cruiser: 3, motor-torpedo-boat: 2, patrol-vessel: 1 }
      movement: { mine: none, flying-boat: hop }
      # "It may also fly over a Mine if desired"; it is "the only piece to which the Harbour Wall does not act as a barrier".
      hopOver: [mine]
      noAttack: [mine-layer]
      proximity:
        # "Any piece, except a Mine Sweeper, Mine Layer or Flying Boat, when moved into the attacking position next to an enemy mine is immediately blown up"
        - { type: mine, spares: [mine-sweeper, mine-layer, flying-boat] }
        - { type: mine-layer, spares: [mine-layer, mine-sweeper, submarine, flying-boat, destroyer] }
      combat:
        # "Flying Boat Flying Boat, nothing happens"
        - { attacker: flying-boat, defender: flying-boat, result: neither }
        # "can be brought down only by a Motor Torpedo Boat (2) or a Destroyer (4) ... When attacked by, or attacking, any other piece ... including the mines - nothing happens"
        - { attacker: flying-boat, defender: [motor-torpedo-boat, destroyer], result: defender }
        - { attacker: [motor-torpedo-boat, destroyer], defender: flying-boat, result: attacker }
        - { attacker: flying-boat, result: neither }
        - { defender: flying-boat, result: neither }
        # Mine Layers "can be sunk only by a destroyer (4) ... if attacked by a Mine Sweeper, Submarine or Flying Boat, nothing happens, but any other piece attacking them ... is blown up"
        - { attacker: destroyer, defender: mine-layer, result: attacker }
        - { attacker: [mine-sweeper, submarine], defender: mine-layer, result: neither }
        - { defender: mine-layer, result: defender }
        # "If a Mine Sweeper ... declares the attack on a mine, the latter is destroyed"
        - { attacker: mine-sweeper, defender: mine, result: attacker }
        - { defender: mine, result: defender }
        # "Submarine attacks Submarine ... nothing happens"; "Submarines sink all ships with the exception of Mine Layers ... and Motor Torpedo Boats (2) which sink them"
        - { attacker: submarine, defender: submarine, result: neither }
        - { attacker: motor-torpedo-boat, defender: submarine, result: attacker }
        - { attacker: submarine, defender: motor-torpedo-boat, result: defender }
        - { attacker: submarine, result: attacker }
        - { defender: submarine, result: defender }
        # Mine Sweepers: "If attacked by a Mine Layer, Flying Boat, or another Mine Sweeper, nothing takes place, but any other piece sinks them"
        - { attacker: mine-sweeper, defender: mine-sweeper, result: neither }
        - { defender: mine-sweeper, result: attacker }
        - { attacker: mine-sweeper, result: defender }
      walls: [[[9, 1], [9, 3], [12, 3]], [[3, 7], [3, 5], [0, 5]]]
      flags:
        base: [[11,2],[0,5]]
        side: [[6,7,8,9,10,11],[0,1,2,3,4,5]]
        # "If when carrying a flag the vessel is blown up by a mine ... [it] can be recovered only by a Mine Sweeper"
        recover: [mine-sweeper]
      deploy:
        rows: [[7,8,9,10,11],[0,1,2,3,4]]
        # "the odd piece (dispossessed of a space by the Flag) going on any division of the 6th row"
        spare: { rows: [[6],[5]], count: 1 }
      values: { mine: 4, mine-layer: 5, mine-sweeper: 4, submarine: 7, flying-boat: 6 }
      vocabulary:
        flagship: { symbols: { 0: "FS", 1: "fs" } }
        vice-flagship: { symbols: { 0: "VF", 1: "vf" } }
        battle-squadron: { symbols: { 0: "BQ", 1: "bq" } }
        battleship: { symbols: { 0: "BS", 1: "bs" } }
        battle-cruiser: { symbols: { 0: "BC", 1: "bc" } }
        light-cruiser: { symbols: { 0: "LC", 1: "lc" } }
        destroyer: { symbols: { 0: "DS", 1: "ds" } }
        auxiliary-cruiser: { symbols: { 0: "AC", 1: "ac" } }
        motor-torpedo-boat: { symbols: { 0: "MT", 1: "mt" } }
        patrol-vessel: { symbols: { 0: "PV", 1: "pv" } }
        mine-layer: { symbols: { 0: "ML", 1: "ml" } }
        mine-sweeper: { symbols: { 0: "MS", 1: "ms" } }
        submarine: { symbols: { 0: "SM", 1: "sm" } }
        flying-boat: { symbols: { 0: "FB", 1: "fb" } }
        mine: { symbols: { 0: "MI", 1: "mi" } }
        hidden: { symbols: { 0: "HH", 1: "hh" } }
---

## Dover Patrol

{{svg:dover-patrol-board.svg "Dover Patrol — starting position"}}

Also titled **Naval Tactics**. Published by H.P. Gibson & Sons, London. One of the four games in the Gibson hidden-rank warfare series (alongside L'Attaque, Aviation, and Tri-Tactics).

Dover Patrol is a Capture the Flag game, not a piece-elimination game. The object is to seize the opponent's Flag from their Base and convey it to your own Base, while keeping your own Flag safe.

An Australian edition was published under licence by Moldex Ltd as **Pacific Patrol**, using HMAS ship names at equivalent ranks.

---

### Board

**8 columns (A–H) × 12 rows (1–12).** The entire playing surface is Sea; there is no land terrain. All movement and combat uses naval rules throughout.

Each player's side has a **Harbour** — a 3×3 walled area in the corner of their side of the board. The Harbours are in **opposite corners** of the board (not symmetric on the same side). Within each Harbour is the **Base**: the single square where the Admiral's Flag is placed at the start of the game.

**Harbour positions (1-indexed, A=col 1, H=col 8):**

| Player | Harbour columns | Harbour rows | Base square |
|--------|----------------|-------------|-------------|
| Player 1 | A–C (cols 1–3) | Rows 1–3 | C3 (inner corner, facing open sea) |
| Player 2 | F–H (cols 6–8) | Rows 10–12 | F10 (inner corner, facing open sea) |

The **Harbour Wall** runs along the open faces of the 3×3 Harbour area (the top and right faces for Player 1; the bottom and left faces for Player 2), forming a partial enclosure. The single gap or the Wall itself blocks normal piece movement. Only the **Flying Boat** can cross the Harbour Wall via its 2-square jumping move.

**Setup:** Each player places their 40 pieces face-down on their nearest 5 rows. Player 1 sets up on rows 1–5 (the Flag on Base = C3); Player 2 sets up on rows 8–12 (Flag on Base = F10). Rows 6–7 are the open contest zone. Each player has their Harbour on the left (row 1 or row 12).

---

### Pieces (40 per player, plus 1 Flag)

**The FLAG** is a separate clip (not a standing piece). It is placed on the Base at the start of the game. It is not a piece in its own right but is clipped to whichever ship carries it.

**Fleet — 30 numbered ships:**

| Count | Vessel | Value |
|---|---|---|
| 1 | Flagship | 10 |
| 1 | Vice-Flagship | 9 |
| 1 | Battle Squadron | 8 |
| 2 | Battleship | 7 |
| 3 | Battle Cruisers | 6 |
| 4 | Light Cruisers | 5 |
| 4 | Destroyers | 4 |
| 4 | Auxiliary Cruisers | 3 |
| 5 | Motor Torpedo Boats | 2 |
| 5 | Patrol Vessels | 1 |

**Fleet Auxiliaries — 6 unnumbered ships** (part of the 36-piece Fleet):

| Count | Vessel | Role |
|---|---|---|
| 1 | Mine Layer | Movable floating mine |
| 2 | Mine Sweepers | Remove Mines; carry the Flag |
| 3 | Submarines | Sink all ships except Mine Layers and Motor Torpedo Boats |

**Special pieces — 4 pieces** (outside the Fleet):

| Count | Piece | Role |
|---|---|---|
| 1 | Flying Boat | Crosses Harbour Wall; 2-square move; Scout |
| 3 | Mines | Stationary; blow up any ship that approaches |

**Total per player: 40 ships + 1 Flag clip.**

---

### Movement

Players alternate turns. Each piece moves **one square** — forwards, backwards, or sideways. **Never diagonally.** This applies even when carrying a Flag.

**Flying Boat exception**: The Flying Boat moves **two squares** in a straight line (as in Draughts when taking a piece — it physically passes through the intermediate square). It can move two squares backwards, forwards, or sideways, but not diagonally. This two-square move allows it to cross the Harbour Wall, which blocks all other pieces.

---

### Combat

Pieces cannot move into an occupied square. When a piece moves adjacent (back to back) to an enemy piece, the player **may choose to attack** by declaring “Attack!” Attacking is optional; the move passes whether or not an attack is declared. A player who declines to attack cannot be attacked back by that same piece without the opponent first moving away.

**Combat result**: Both pieces are revealed. The lower-valued ship is **sunk** (removed). The higher-valued ship remains on the square from which it attacked. Equal values: both sunk.

This rule applies to numbered Fleet pieces. For Auxiliaries, see special rules below.

---

### Special Piece Rules

**MINES** (stationary):
- Mines never move. Pretending to move a Mine to deceive the opponent is not permitted.
- Any ship — except Mine Sweepers, Mine Layers, and Flying Boats — that moves into the attacking position adjacent to a Mine is immediately **blown up**. This is automatic regardless of whether “Attack!” is declared.
- Mine Sweeper declares “Attack!” on a Mine: Mine is **destroyed** (removed).
- Flying Boat moves adjacent to a Mine: nothing happens.

**MINE SWEEPERS** (unnumbered):
- Used primarily to destroy Mines.
- Also useful for carrying the Flag.
- Cannot be sunk by Mine Layers, other Mine Sweepers, or Flying Boats (nothing happens).
- Any other piece sinks them.

**MINE LAYERS** (unnumbered):
- Act as **floating Mines**: any ship (other than another Mine Layer) that moves into attacking position adjacent to a Mine Layer is **blown up**.
- May move like any other ship.
- **Cannot attack** — Mine Layers never declare “Attack!”
- Can only be sunk by a **Destroyer (4)**.
- Mines have no effect on Mine Layers.
- Mine Sweepers, Submarines, and Flying Boats adjacent to Mine Layers: nothing happens.

**SUBMARINES** (unnumbered):
- Sink **all ships** except Mine Layers (see above) and **Motor Torpedo Boats (2)**, which sink Submarines instead.
- Submarines are blown up by Mines.
- Submarine vs Submarine, Submarine vs Mine Sweeper, Submarine vs Flying Boat: nothing happens.

**FLYING BOAT** (special):
- Moves **two squares** in a straight orthogonal line only; always moves two squares.
- The only piece that can **cross the Harbour Wall**, enabling it to reach the Base from outside.
- When flying over the Harbour Wall, this must be declared.
- May fly over a Mine if desired.
- Can be **brought down only by a Motor Torpedo Boat (2) or a Destroyer (4)**.
- Used as a **Scout**: when it attacks or is attacked by any piece other than 2s or 4s (including Mines), nothing happens and both remain — but both pieces must be shown, revealing their identities.

---

### The Flag and the Harbour

**Capturing the Flag:**
- The Flag remains on the Base until a ship moves onto the Base square to capture it.
- Only the Flying Boat can approach the Base through the Harbour Wall. All other ships must enter the Harbour from the open side.
- The capturing ship must move off the Base on its **next move**, carrying the Flag. If enemy pieces prevent this, the ship is **run aground** (removed) and the Flag remains on the Base.

**Carrying the Flag:**
- A ship carrying a Flag cannot attack the ship carrying the other Flag.
- If a Flag-carrying ship is attacked by an equal-valued ship: both are sunk. The Flag is placed on the square the escort had occupied.
- If a Flag-carrying ship is blown up by a Mine: the Flag is placed on the escort’s square. Only a Mine Sweeper can then recover it from this position.
- Once the Flag has left the Base, the holder may transfer it to any adjacent ship (not diagonally) — this counts as a move.

**Winning:**
- A player wins by getting **both Flags** — their own and the enemy’s — onto their own Base.
- A player **cannot** deposit the enemy Flag on their Base unless their own Flag is already in their possession and on their own side of the board.
- A player also wins if their opponent cannot move any piece on their turn, **provided** the winner’s own Flag is on their own Base. If not, the game is a draw.

---

### Shorter Game Variants

The rulebook includes four shorter variants:

1. **First Capture**: Same rules but the winner is the first player to capture the opponent’s Flag (occupy the opponent’s Base).
2. **Flagship Hunt**: Ignore the Harbour Wall; the first player to capture the opponent’s Flagship wins.
3. **Pitched Battle**: Ignore the Harbour Wall; victory goes to the side that sinks the entire opposing Fleet and Auxiliaries (excluding Mines).
4. **Capturing the Base** (24 pieces each): A reduced-set game using 3 back rows for setup. No Flag; win by first occupying the opponent’s Base. Attack declaration is mandatory (not optional). Piece set: 1 Vice-Flagship, 1 Battle Squadron, 1 Battleship, 2 Battle Cruisers, 2 Light Cruisers, 2 Destroyers, 1 Auxiliary Cruiser, 4 Motor Torpedo Boats, 3 Patrol Vessels, 1 Mine Sweeper, 1 Mine Layer, 2 Mines, 2 Submarines, 1 Flying Boat.

---

### Attribution

The “Dover Patrol” or Naval Tactics. Published by H.P. Gibson & Sons Ltd., London. Part of the Gibson hidden-rank warfare series alongside L’Attaque, Aviation, and Tri-Tactics. Public domain rule set. Source: original H.P. Gibson & Sons rulebook (scanned from physical copy). The engine's rules were checked on 2026-12-05 against the transcription of the original rules booklet in the V&A Museum of Childhood's record for "Dover Patrol or Naval Tactics" (collections.vam.ac.uk/item/O26364/, read through api.vam.ac.uk/v2/museumobject/O26364); where it differs from this page, the readings are recorded under disputed and approximations.
