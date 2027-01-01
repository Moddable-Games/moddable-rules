---
playable: true
title: Gygax Chess for Four
slug: gygax-four-player
original: true
board: "Three cross-shaped levels, 18×18 (a 12×12 centre and four 3×12 arms)"
players: "4"
parent: chess
win: Checkmate every other King
special: "A Moddable design: Gygax Chess's three stacked boards, each shaped as a cross, with four armies of 42 pieces and every seat playing for itself. A checkmated army leaves the board."
engine:
  topology:
    type: grid
    rows: 18
    cols: 18
    layers: 3
    layer_labels: ["Air", "Land", "Subterranean"]
    # The three levels are one volume, as in Gygax Chess. A direction is
    # [row, column, level] and a positive level step is downward.
    layerAdjacency: stacked
    # Each level is a cross: the corners of the 18×18 square are not board.
    voids: [[0,0],[0,1],[0,2],[0,15],[0,16],[0,17],[1,0],[1,1],[1,2],[1,15],[1,16],[1,17],[2,0],[2,1],[2,2],[2,15],[2,16],[2,17],[15,0],[15,1],[15,2],[15,15],[15,16],[15,17],[16,0],[16,1],[16,2],[16,15],[16,16],[16,17],[17,0],[17,1],[17,2],[17,15],[17,16],[17,17]]
  pieces:
    set: ryley-gygax
  # South Gold and North Scarlet, as the two sides of Gygax Chess; East White
  # and West Black. Each army is Gygax's own array on its own arm.
  players: [gold, scarlet, white, black]
  setup:
    - "5,sG,3,sR,3,sG,4/3,sS,1,sS,1,sS,1,sS,1,sS,1,sS,4/18/18/bG,bS,14,wS,wG/18/1,bS,14,wS,1/18/bR,bS,14,wS,wR/18/1,bS,14,wS,1/18/bG,bS,14,wS,wG/18/1,bS,14,wS,1/18/3,gS,1,gS,1,gS,1,gS,1,gS,1,gS,4/5,gG,3,gR,3,gG,4"
    - "3,sO,sU,sH,sT,sC,sM,sK,sP,sT,sH,sU,sO,3/3,sW,sW,sW,sW,sW,sW,sW,sW,sW,sW,sW,sW,3/18/bO,bW,14,wW,wO/bU,bW,14,wW,wU/bH,bW,14,wW,wH/bT,bW,14,wW,wT/bP,bW,14,wW,wP/bK,bW,14,wW,wK/bM,bW,14,wW,wM/bC,bW,14,wW,wC/bT,bW,14,wW,wT/bH,bW,14,wW,wH/bU,bW,14,wW,wU/bO,bW,14,wW,wO/18/3,gW,gW,gW,gW,gW,gW,gW,gW,gW,gW,gW,gW,3/3,gO,gU,gH,gT,gC,gM,gK,gP,gT,gH,gU,gO,3"
    - "5,sB,3,sE,3,sB,4/4,sD,1,sD,1,sD,1,sD,1,sD,1,sD,3/18/1,bD,14,wD,1/bB,16,wB/1,bD,14,wD,1/18/1,bD,14,wD,1/bE,16,wE/1,bD,14,wD,1/18/1,bD,14,wD,1/bB,16,wB/1,bD,14,wD,1/18/18/4,gD,1,gD,1,gD,1,gD,1,gD,1,gD,3/5,gB,3,gE,3,gB,4"
  render:
    cellSize: 16
    seatTurns: [0, "1/2", "1/4", "3/4"]
    layerColors:
      - cell-light: "#a0c8e8"
        cell-dark: "#6a9ec8"
      - cell-light: "#a8c890"
        cell-dark: "#6d9450"
      - cell-light: "#d4a080"
        cell-dark: "#a06848"
    zones:
      voids: [[0,0],[0,1],[0,2],[0,15],[0,16],[0,17],[1,0],[1,1],[1,2],[1,15],[1,16],[1,17],[2,0],[2,1],[2,2],[2,15],[2,16],[2,17],[15,0],[15,1],[15,2],[15,15],[15,16],[15,17],[16,0],[16,1],[16,2],[16,15],[16,16],[16,17],[17,0],[17,1],[17,2],[17,15],[17,16],[17,17]]
  # Clockwise round the board: South, West, North, East.
  turnOrder:
    cycle: [0, 3, 1, 2]
  castling: false
  enPassant: false
  doubleStep: false
  # "The Warrior has nearly the same move as the chess Pawn ... On reaching the
  # opponent's baseline, the Warrior promotes to a Hero only."
  pawnType: warrior
  # A game that stops: chess's fifty-move rule counted for each player, so
  # 200 turns with no capture and no Warrior move draw the game.
  quietLimit: { plies: 200 }
  promotionChoices: [hero]
  # "Though the Basilisk is restricted to the bottom board, it has the power to
  # freeze any opposing piece on the cell directly above it on the middle
  # board." The frozen piece's offset to the Basilisk is one level down.
  freeze:
    - by: basilisk
      at: [0, 0, 1]
  regions:
    air: { layers: [0, 0] }
    land: { layers: [1, 1] }
    below: { layers: [2, 2] }
    # Each army's six Sylph cells: South, North, East, West.
    sylphHome:
      layers: [0, 0]
      cells:
        - [[16, 3], [16, 5], [16, 7], [16, 9], [16, 11], [16, 13]]
        - [[1, 3], [1, 5], [1, 7], [1, 9], [1, 11], [1, 13]]
        - [[14, 16], [12, 16], [10, 16], [8, 16], [6, 16], [4, 16]]
        - [[14, 1], [12, 1], [10, 1], [8, 1], [6, 1], [4, 1]]
    # The far edge of each file, where a Warrior reaches an edge of the
    # board and promotes: South, North, East, West.
    farEdge:
      layers: [1, 1]
      cells:
        - [[0, 3], [0, 4], [0, 5], [0, 6], [0, 7], [0, 8], [0, 9], [0, 10], [0, 11], [0, 12], [0, 13], [0, 14], [3, 0], [3, 1], [3, 2], [3, 15], [3, 16], [3, 17]]
        - [[14, 0], [14, 1], [14, 2], [14, 15], [14, 16], [14, 17], [17, 3], [17, 4], [17, 5], [17, 6], [17, 7], [17, 8], [17, 9], [17, 10], [17, 11], [17, 12], [17, 13], [17, 14]]
        - [[0, 3], [1, 3], [2, 3], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 3], [16, 3], [17, 3]]
        - [[0, 14], [1, 14], [2, 14], [3, 17], [4, 17], [5, 17], [6, 17], [7, 17], [8, 17], [9, 17], [10, 17], [11, 17], [12, 17], [13, 17], [14, 17], [15, 14], [16, 14], [17, 14]]
  vocabulary:
    # R, B and P are the Dragon, Basilisk and Paladin here.
    rook: { symbols: {} }
    bishop: { symbols: {} }
    pawn: { symbols: {} }
    king: { symbols: { 0: gK, 1: sK, 2: wK, 3: bK } }
    sylph: { symbols: { 0: gS, 1: sS, 2: wS, 3: bS } }
    griffon: { symbols: { 0: gG, 1: sG, 2: wG, 3: bG } }
    dragon: { symbols: { 0: gR, 1: sR, 2: wR, 3: bR } }
    warrior: { symbols: { 0: gW, 1: sW, 2: wW, 3: bW } }
    oliphant: { symbols: { 0: gO, 1: sO, 2: wO, 3: bO } }
    unicorn: { symbols: { 0: gU, 1: sU, 2: wU, 3: bU } }
    hero: { symbols: { 0: gH, 1: sH, 2: wH, 3: bH } }
    thief: { symbols: { 0: gT, 1: sT, 2: wT, 3: bT } }
    cleric: { symbols: { 0: gC, 1: sC, 2: wC, 3: bC } }
    mage: { symbols: { 0: gM, 1: sM, 2: wM, 3: bM } }
    paladin: { symbols: { 0: gP, 1: sP, 2: wP, 3: bP } }
    basilisk: { symbols: { 0: gB, 1: sB, 2: wB, 3: bB } }
    elemental: { symbols: { 0: gE, 1: sE, 2: wE, 3: bE } }
    dwarf: { symbols: { 0: gD, 1: sD, 2: wD, 3: bD } }
  plugins:
    chess:
      playerCount: 4
      # Each army advances away from its own edge.
      advancement:
        0: [-1, 0]
        1: [1, 0]
        2: [0, -1]
        3: [0, 1]
      # Every seat plays for itself. A checkmated army leaves the board with
      # its King, and the last King standing wins.
      matedArmy: removed
      promotionRegion: farEdge
      # Every direction is listed in full. On a stacked board the named sets
      # ("orthogonal", "all", "knight") are those of a volume, and almost
      # every Gygax Chess piece moves on its own board only.
      pieces:
        warrior:
          movement: pawn
        sylph:
          directional: true
          type: positional
          cases:
            # "When not capturing, it moves one space diagonally towards the
            # opponent's side. It may capture by moving directly ahead one space
            # ... It may also capture by moving straight down to the middle
            # board."
            - in: air
              move:
                divergent:
                  move: { type: leaper, offsets: [[-1, -1], [-1, 1]] }
                  capture: { type: leaper, offsets: [[-1, 0], [0, 0, 1]] }
            # "While on the middle board, the Sylph cannot move at all except to
            # make a non-capturing move back to the top board."
            - in: land
              move:
                type: compose
                parts:
                  - divergent:
                      move: { type: leaper, offsets: [[0, 0, -1]] }
                      capture: { type: leaper, offsets: [] }
                  - { type: warp, to: sylphHome }
        griffon:
          type: positional
          cases:
            # "three squares one direction and then two squares perpendicularly
            # ... to any of the cells diagonally adjacent to the cell directly
            # below it."
            - in: air
              move:
                type: leaper
                offsets: [[-3, -2], [-3, 2], [-2, -3], [-2, 3], [2, -3], [2, 3], [3, -2], [3, 2], [-1, -1, 1], [-1, 1, 1], [1, -1, 1], [1, 1, 1]]
            # "one square diagonally, or return to the top board ... to one of
            # the cells diagonally adjacent to the cell above it."
            - in: land
              move:
                type: leaper
                offsets: [[-1, -1], [-1, 1], [1, -1], [1, 1], [-1, -1, -1], [-1, 1, -1], [1, -1, -1], [1, 1, -1]]
        # "The Dragon cannot move off the top board. It may move or capture with
        # the power of a chess Bishop or King. Instead of moving ... one enemy
        # piece that is either in the cell directly below the Dragon or
        # orthogonally adjacent to the cell below the Dragon is removed."
        dragon:
          type: compose
          parts:
            - { type: rider, dirs: [[-1, -1], [-1, 1], [1, -1], [1, 1]] }
            - { type: leaper, offsets: [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [-1, 1], [1, -1], [1, 1]] }
            - { type: shoot, dirs: [[0, 0, 1], [-1, 0, 1], [1, 0, 1], [0, -1, 1], [0, 1, 1]] }
        oliphant:
          type: rider
          dirs: [[-1, 0], [1, 0], [0, -1], [0, 1]]
        unicorn:
          type: leaper
          offsets: [[-2, -1], [-2, 1], [-1, -2], [-1, 2], [1, -2], [1, 2], [2, -1], [2, 1]]
        thief:
          type: rider
          dirs: [[-1, -1], [-1, 1], [1, -1], [1, 1]]
        hero:
          type: positional
          cases:
            # "one or two cells diagonally, jumping over a piece of either color
            # ... to a cell diagonally adjacent to the cell directly above or
            # below it."
            - in: land
              move:
                type: leaper
                offsets: [[-1, -1], [-1, 1], [1, -1], [1, 1], [-2, -2], [-2, 2], [2, -2], [2, 2], [-1, -1, -1], [-1, 1, -1], [1, -1, -1], [1, 1, -1], [-1, -1, 1], [-1, 1, 1], [1, -1, 1], [1, 1, 1]]
            # "While on the top or bottom board, the Hero cannot move except to
            # return to the middle board." Every corner step off the stack is
            # dropped, so the eight leave only the four back to the middle.
            # Off the middle board: the land case above did not match.
            - move:
                type: leaper
                offsets: [[-1, -1, -1], [-1, 1, -1], [1, -1, -1], [1, 1, -1], [-1, -1, 1], [-1, 1, 1], [1, -1, 1], [1, 1, 1]]
        # "exactly as a chess King does on whichever board it happens to be on.
        # It may also move or capture to the cell directly above or below it."
        cleric:
          type: leaper
          offsets: [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [-1, 1], [1, -1], [1, 1], [0, 0, -1], [0, 0, 1]]
        mage:
          type: positional
          cases:
            # "exactly as a chess Queen while on the middle board and may also
            # move and capture to the cell above and below it."
            - in: land
              move:
                type: compose
                parts:
                  - { type: rider, dirs: [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [-1, 1], [1, -1], [1, 1]] }
                  - { type: leaper, offsets: [[0, 0, -1], [0, 0, 1]] }
            # "one cell forward, backward, right or left ... one or two cells
            # straight up or down. It may NOT leap over a piece on the middle
            # board."
            # Off the middle board: the land case above did not match.
            - move:
                type: compose
                parts:
                  - { type: leaper, offsets: [[-1, 0], [1, 0], [0, -1], [0, 1]] }
                  - { type: rider, dirs: [[0, 0, -1], [0, 0, 1]], maxSteps: 2 }
        king:
          royal: true
          type: positional
          cases:
            # "the normal move and capture of a chess King and may also move and
            # capture to the cell above and below it."
            - in: land
              move:
                type: leaper
                offsets: [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [-1, 1], [1, -1], [1, 1], [0, 0, -1], [0, 0, 1]]
            # "the ONLY thing the King may do is move or capture to the cell
            # directly above it or below it back on the middle board."
            # Off the middle board: the land case above did not match.
            - move:
                type: leaper
                offsets: [[0, 0, -1], [0, 0, 1]]
        paladin:
          type: positional
          cases:
            # "as a chess King or Knight while on the middle board ... as a
            # chess King while on the top or bottom boards. It may move or
            # capture from board to board by making a 3d Knight's move."
            - in: land
              move:
                type: leaper
                offsets: [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [-1, 1], [1, -1], [1, 1], [-2, -1], [-2, 1], [-1, -2], [-1, 2], [1, -2], [1, 2], [2, -1], [2, 1], [-2, 0, -1], [2, 0, -1], [0, -2, -1], [0, 2, -1], [-2, 0, 1], [2, 0, 1], [0, -2, 1], [0, 2, 1], [-1, 0, -2], [1, 0, -2], [0, -1, -2], [0, 1, -2], [-1, 0, 2], [1, 0, 2], [0, -1, 2], [0, 1, 2]]
            # Off the middle board: the land case above did not match.
            - move:
                type: leaper
                offsets: [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [-1, 1], [1, -1], [1, 1], [-2, 0, -1], [2, 0, -1], [0, -2, -1], [0, 2, -1], [-2, 0, 1], [2, 0, 1], [0, -2, 1], [0, 2, 1], [-1, 0, -2], [1, 0, -2], [0, -1, -2], [0, 1, -2], [-1, 0, 2], [1, 0, 2], [0, -1, 2], [0, 1, 2]]
        dwarf:
          directional: true
          type: positional
          cases:
            # "capture one cell diagonally forward or move without capturing one
            # cell forward or laterally. It may move up to the middle board by
            # capturing to the cell directly above."
            - in: below
              move:
                divergent:
                  move: { type: leaper, offsets: [[-1, 0], [0, -1], [0, 1]] }
                  capture: { type: leaper, offsets: [[-1, -1], [-1, 1], [0, 0, -1]] }
            # "It may move back to the bottom board by making a non-capturing
            # move to the cell directly below."
            - in: land
              move:
                divergent:
                  move: { type: leaper, offsets: [[-1, 0], [0, -1], [0, 1], [0, 0, 1]] }
                  capture: { type: leaper, offsets: [[-1, -1], [-1, 1]] }
        # "move or capture one cell directly or diagonally forward and may also
        # move without capturing one cell straight backwards."
        basilisk:
          directional: true
          type: divergent
          divergent:
            move: { type: leaper, offsets: [[-1, 0], [-1, -1], [-1, 1], [1, 0]] }
            capture: { type: leaper, offsets: [[-1, 0], [-1, -1], [-1, 1]] }
        elemental:
          type: positional
          cases:
            # "one or two cells orthogonally. (It may NOT leap over occupied
            # cells.) It may also move but not capture one cell diagonally. It
            # may also make a capturing move to the middle board by moving one
            # cell orthogonally and then one cell up. The intermediate cell MUST
            # be empty."
            - in: below
              move:
                type: compose
                parts:
                  - { type: rider, dirs: [[-1, 0], [1, 0], [0, -1], [0, 1]], maxSteps: 2 }
                  - divergent:
                      move: { type: leaper, offsets: [[-1, -1], [-1, 1], [1, -1], [1, 1]] }
                      capture: { type: leaper, offsets: [[-1, 0, -1], [1, 0, -1], [0, -1, -1], [0, 1, -1]], lame: plane }
            # "The Elemental may not move while on the middle board except to
            # return to the bottom by moving or capturing one cell down and then
            # one cell orthogonally. The intermediate cell MUST be empty."
            - in: land
              move:
                type: leaper
                offsets: [[-1, 0, 1], [1, 0, 1], [0, -1, 1], [0, 1, 1]]
                lame: layer
---

## Gygax Chess for Four

A Moddable design, not a published variant. It takes [Gygax Chess](../gygax/) (Gary Gygax, *Dragon Magazine* No. 100, 1985) to four players: the same three stacked boards and the same fifteen pieces, with each board shaped as a cross so that four armies can face one another. Every seat plays for itself.

{{svg:gygax-four-player-board.svg "Gygax Chess for Four — three-level starting position"}}

### The Board

Three levels, stacked as in Gygax Chess: Air above, Land in the middle, Subterranean below. Each level is a cross, an 18×18 square with a 3×3 block missing from each corner: a 12×12 centre with an arm three squares deep on each side. Pieces cross between levels exactly as they do in Gygax Chess.

The cross shape follows [Vierschach](../vierschach/), scaled to Gygax's twelve files.

### The Armies

Four armies of 42 pieces, each set out on its own arm exactly as one side sets out in Gygax Chess: its two ranks on each level, Air, Land and Subterranean.

| Seat | Colour | Edge |
|------|--------|------|
| South | Gold | bottom |
| North | Scarlet | top |
| East | White | right |
| West | Black | left |

Gold and Scarlet are the two sides of Gygax Chess and keep their places. Opposite armies face each other the way Gold and Scarlet do: each King stands across the board from the other's.

Play passes clockwise: South, West, North, East.

### Movement

Every piece moves as in [Gygax Chess](../gygax/). "Forward" is away from a player's own edge, so the pieces with a direction (the Sylph, Warrior, Dwarf and Basilisk) advance up the board for South, down for North, left for East and right for West.

A Sylph may return to any of its own army's six starting cells on the Air level, as in Gygax Chess.

A Warrior promotes to a Hero when it reaches the far edge of the file it stands on: the end of an arm, or the side of the centre where a file runs into another arm. This follows Vierschach's rule for a cross.

The Basilisk freezes any other army's piece above it, as in Gygax Chess. With every seat for itself, every other army is an opponent.

### Check and Checkmate

A King may be checked by any other army. A player whose King is checkmated is out, and their whole army leaves the board with the King. A mate is settled when that player's turn comes, so another player may still break the check first. This follows [Los Alamos Vierschach](../los-alamos-vierschach/).

The last player with a King on the board wins.

### A Game That Stops

If 200 turns pass, fifty for each player, with no capture and no Warrior move, the game is drawn. This is chess's fifty-move rule counted for each player.

### Design Notes

- **Board:** three cross-shaped levels, chosen over an arm of three levels per seat meeting at a shared centre. The cross keeps Gygax's one stack of three boards.
- **Seats:** every seat for itself, chosen over teams of two.
- **A mated army:** removed, chosen over freezing it in place or handing it to the player who gave mate.
- **A game that stops:** fifty moves each, chosen over fifty moves in all, so that each player has as long to make progress as in a game of two.
