---
title: L'Attaque (Standard)
slug: standard
board: "9×10"
players: "2"
parent: lattaque
win: "Capture the opponent's Flag, or leave them with no movable pieces"
special: "Hidden-information land warfare game by Hermance Edan (1909). 36 pieces per player on a 9×10 board with three 1×2 lake areas. Higher rank defeats lower; Mines defeat all except Sappers; Spy defeats Commander-in-chief when Spy attacks."
published: true
playable: true
disputed:
  - feature: "When an attack is made"
    readings:
      - source: "This page's Combat section, after Solomon, Games & Puzzles No. 24 (May 1974)"
        says: "after moving a piece beside an enemy, its player may attack"
        describes: "when a player moves a piece adjacent to an enemy piece (back to back), the active player may choose to attack"
      - source: "Wikipedia, L'Attaque (Gameplay)"
        says: "the player whose turn it is may attack with a piece facing an enemy"
        describes: "If two pieces come face-to-face, the player whose turn it is can choose to attack. ... an attacking Scout returns to their space after attacking"
    engine: "the player whose turn it is may attack with a piece facing an enemy"
    because: "Wikipedia's wording covers both cases: a piece that has just been moved face to face attacks on its player's next turn, and so may the piece it now faces, on its owner's turn. An attack is the whole turn and neither piece moves, which is what 'an attacking Scout returns to their space' implies; a Scout attacks the first piece down a clear line."
  - feature: "A Scout attacking a Scout"
    readings:
      - source: "This page's Combat section"
        says: "equal ranks: both pieces are removed"
        describes: "Equal rank: both pieces are removed."
      - source: "Wikipedia, L'Attaque (piece table, Scout)"
        says: "a Scout cannot capture another Scout"
        describes: "cannot capture another Scout"
    engine: "a Scout cannot capture another Scout"
    because: "Wikipedia names the Scout as the exception to the equal-rank rule. The engine reads 'cannot capture' as neither being taken: both are shown, and both stay."
approximations:
  - feature: "Who moves first"
    source: "Neither this page nor Wikipedia says which side moves first; both say only that players alternate."
    engine: "Blue deploys first and moves first."
  - feature: "Setting up"
    source: "Each player positions all 36 pieces face-down on their own half of the board (the four rows nearest their side), in any arrangement they choose."
    engine: "Each side's 36 pieces are dealt into its four rows at random, and the player swaps any two of them as often as they like before declaring themselves ready, so any arrangement can be reached. The other side sees only covered pieces."
engine:
  topology:
    type: grid
    rows: 10
    cols: 9
  players: [blue, red]
  render:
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
            - type: lake
              at: [[4,2],[4,4],[4,6],[5,2],[5,4],[5,6]]
        typeColors:
          floor: floor
          lake: lake
        typeStrokes:
          floor: floor-stroke
          lake: lake-stroke
  pieces:
    set: mce-lattaque
    fenMap:
      C: wCommander
      c: bCommander
      B: wBrigadier
      b: bBrigadier
      O: wColonel
      o: bColonel
      M: wCommandant
      m: bCommandant
      A: wCaptain
      a: bCaptain
      L: wLieutenant
      l: bLieutenant
      G: wSergeant
      g: bSergeant
      P: wSapper
      p: bSapper
      S: wScout
      s: bScout
      Y: wSpy
      "y": bSpy
      F: wFlag
      f: bFlag
      X: wMine
      x: bMine
      H: wHidden
      h: bHidden
  plugins:
    lattaque:
      # Row 0 is Red's back row. Lists of two are Blue's, then Red's.
      army: { commander: 1, brigadier: 1, colonel: 2, commandant: 2, captain: 4, lieutenant: 4, sergeant: 4, sapper: 4, scout: 8, spy: 1, flag: 1, mine: 4 }
      ranks: { commander: 10, brigadier: 9, colonel: 8, commandant: 7, captain: 6, lieutenant: 5, sergeant: 4, sapper: 3, scout: 2, spy: 1, flag: 0, mine: 11 }
      movement: { scout: ride, flag: none, mine: none }
      rangedAttack: [scout]
      combat:
        # "Defeats the Commander-in-chief when the Spy attacks."
        - { attacker: spy, defender: commander, result: attacker }
        # "A Sapper attacking a Mine captures the Mine safely."
        - { attacker: sapper, defender: mine, result: attacker }
        # "A Scout cannot capture another Scout" (see disputed).
        - { attacker: scout, defender: scout, result: neither }
      goal:
        capture: [flag]
      impassable: [[4,2],[4,4],[4,6],[5,2],[5,4],[5,6]]
      deploy:
        rows: [[6,7,8,9],[0,1,2,3]]
      # What a piece is worth to the AI: a Mine that can stop a Commander is
      # worth more than its rank of 11 says it fights for, and the Spy more
      # than its rank of 1.
      values: { spy: 6, mine: 5, flag: 0 }
      vocabulary:
        commander: { symbols: { 0: C, 1: c } }
        brigadier: { symbols: { 0: B, 1: b } }
        colonel: { symbols: { 0: O, 1: o } }
        commandant: { symbols: { 0: M, 1: m } }
        captain: { symbols: { 0: A, 1: a } }
        lieutenant: { symbols: { 0: L, 1: l } }
        sergeant: { symbols: { 0: G, 1: g } }
        sapper: { symbols: { 0: P, 1: p } }
        scout: { symbols: { 0: S, 1: s } }
        spy: { symbols: { 0: Y, 1: "y" } }
        flag: { symbols: { 0: F, 1: f } }
        mine: { symbols: { 0: X, 1: x } }
        hidden: { symbols: { 0: H, 1: h } }
---

## L'Attaque (Standard)

{{svg:standard-board.svg "L'Attaque (Standard) — starting position"}}

Designed by Hermance Edan. Patent filed France 26 November 1908; game first sold 1910 by Au Jeu Retrouvé. Rights acquired 1925 by H.P. Gibson & Sons, London, who published it in Britain until at least the 1970s. The first mass-market hidden-information rank game; direct ancestor of Stratego.

### Board

9 columns × 10 rows. Three lake areas in the centre of the board are impassable — no piece may enter or pass through a lake square. Each lake occupies 1 column × 2 rows. The three lakes are positioned in the two middle rows (rows 5–6), spaced across the board at columns 3, 5, and 7, with two clear columns on each outer edge and one clear column between each lake. This layout is distinct from the 2×2 lake blocks of Stratego (1946).

### Piece Set (36 per player)

| Rank | Piece | Count | Movement | Special Ability |
|---|---|---|---|---|
| 10 | **Commander-in-chief** | 1 | 1 step ortho | Defeated only by Mine or by an attacking Spy. Beats Spy if Commander-in-chief attacks first. |
| 9 | **Brigadier General** | 1 | 1 step ortho | Standard capture. |
| 8 | **Colonel** | 2 | 1 step ortho | Standard capture. |
| 7 | **Commandant** | 2 | 1 step ortho | Standard capture. |
| 6 | **Captain** | 4 | 1 step ortho | Standard capture. |
| 5 | **Lieutenant** | 4 | 1 step ortho | Standard capture. |
| 4 | **Sergeant** | 4 | 1 step ortho | Standard capture. |
| 3 | **Sapper** | 4 | 1 step ortho | Only piece that can capture a Mine without being removed. |
| 2 | **Scout** | 8 | Slides unlimited ortho | May not leap over pieces or lake squares. |
| 1 | **Spy** | 1 | 1 step ortho | Defeats the Commander-in-chief when the Spy attacks. Loses to the Commander-in-chief if Commander-in-chief attacks first; loses to all other pieces. |
|  | **Flag** | 1 | Immovable | Capturing the opponent's Flag wins the game. |
|  | **Mine** | 4 | Immovable | Any piece attacking a Mine is removed — except a Sapper, which captures the Mine safely. |

**Total: 36 per player.** (Commander-in-chief 1 + Brigadier General 1 + Colonel 2 + Commandant 2 + Captain 4 + Lieutenant 4 + Sergeant 4 + Sapper 4 + Scout 8 + Spy 1 + Flag 1 + Mine 4 = 36)

### Setup

Each player positions all 36 pieces face-down on their own half of the board (the four rows nearest their side), in any arrangement they choose. The opponent cannot see piece ranks. Lake squares remain empty.

### Movement

Players alternate turns. On each turn, a player moves one piece:
- **Most pieces:** 1 step orthogonally (up, down, left, right). Cannot enter a lake square or a square occupied by any piece.
- **Scout:** Slides any number of squares orthogonally in one direction. Cannot leap over other pieces or lake squares; must stop before any occupied square or lake.
- **Mines and Flag:** May not move.

### Combat

Pieces cannot move into a square occupied by another piece. Instead, when a player moves a piece adjacent to an enemy piece (back to back), the active player may **choose to attack**.

If the player chooses to attack:
1. Both pieces are flipped face-up and ranks are revealed.
2. The lower-ranked piece is permanently removed from the board.
3. Equal rank: both pieces are removed.

**Special combat rules:**
- **Spy vs. Commander-in-chief:** If the Spy attacks the Commander-in-chief, the Spy wins. If the Commander-in-chief attacks the Spy, the Commander-in-chief wins.
- **Any piece vs. Mine:** Any piece (except Sapper) that attacks a Mine is removed; the Mine remains in place. A Sapper attacking a Mine captures the Mine safely.
- Capturing the Flag immediately wins the game.

Wikipedia (L'Attaque) words the attack as a turn of its own: "If two pieces come face-to-face, the player whose turn it is can choose to attack." It adds that "an attacking Scout returns to their space after attacking", and that a Scout "cannot capture another Scout". Where this differs from the reading above, both are recorded in this page's `disputed` list, with the one the engine plays.

### Hidden Information

Piece ranks remain hidden from the opponent until revealed in combat. Once a piece has been revealed in combat, its identity is known to both players.

### Win Conditions

- Capture the opponent's Flag: immediate win.
- Leave the opponent with no movable pieces (all remaining pieces are Mines and Flag): win.

### Attribution

L'Attaque. Designed by Hermance Edan. French patent No. 396,795 filed 26 November 1908. First published 1910 by Au Jeu Retrouvé, France. Rights acquired 1925 by H.P. Gibson & Sons, London. Public domain rule set. Sources: Wikipedia (L'Attaque); Solomon, Eric, *Games & Puzzles* No. 24 (May 1974); V&A Museum collection; patent diagram (lake positions confirmed from original patent No. 396,795). The attack and Scout rules from Wikipedia were added on 2026-12-05, when the game became playable.
