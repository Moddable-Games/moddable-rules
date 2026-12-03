---
title: Brusky's Hexagonal Chess
slug: brusky
board: "84 hexes (horizontal, 10 files)"
players: "2"
parent: chess
win: Checkmate
special: "Horizontal 84-hex board. 10 pawns per side. Unmoved pawns may also capture straight forward. Blockage rule applies. Invented Yakov Brusky."
disputed:
  - feature: "Pawn blockage"
    readings:
      - source: "Wikipedia, Hexagonal chess (Brusky); the Chess Variant Pages' Brusky rules, checked against the Yefimov-Brusky game in Pritchard's Encyclopedia"
        says: "an enemy blocking one forward cell blocks both"
        describes: "If an enemy man blocks a pawn from moving in one of its two forward move directions, that pawn is automatically blocked from moving in the other direction as well."
      - source: "Greenchess and Jocly implementations (greenchess.net/rules.php?v=brusky)"
        says: "each forward direction is blocked on its own"
        describes: "pawns can move forward left or forward right to an adjacent field"
    engine: "an enemy blocking one forward cell blocks both"
    because: "The rule is stated in words by Wikipedia and by the Chess Variant Pages, which confirmed it from a recorded game; the two implementations only omit it."
engine:
  topology:
    type: hex
    orientation: pointy
    grid: [[-4,0],[-3,0],[-2,0],[-1,0],[0,0],[1,0],[2,0],[3,0],[4,0],[-5,1],[-4,1],[-3,1],[-2,1],[-1,1],[0,1],[1,1],[2,1],[3,1],[4,1],[-6,2],[-5,2],[-4,2],[-3,2],[-2,2],[-1,2],[0,2],[1,2],[2,2],[3,2],[4,2],[-7,3],[-6,3],[-5,3],[-4,3],[-3,3],[-2,3],[-1,3],[0,3],[1,3],[2,3],[3,3],[4,3],[-7,4],[-6,4],[-5,4],[-4,4],[-3,4],[-2,4],[-1,4],[0,4],[1,4],[2,4],[3,4],[4,4],[-7,5],[-6,5],[-5,5],[-4,5],[-3,5],[-2,5],[-1,5],[0,5],[1,5],[2,5],[3,5],[-7,6],[-6,6],[-5,6],[-4,6],[-3,6],[-2,6],[-1,6],[0,6],[1,6],[2,6],[-7,7],[-6,7],[-5,7],[-4,7],[-3,7],[-2,7],[-1,7],[0,7],[1,7]]
    files: 10
  surface:
    colors:
      cell-light: "#ffce9e"
      cell-dark: "#d18b47"
      cell-mid: "#e8ab6f"
      stroke: "rgba(0,0,0,0.15)"
      background: "#2c2c2c"
      border: "#6b4226"
  render:
    cellSize: 20
    cellColor: tricolor
    frame: true
  pieces:
    set: mce-fairy-complete
  players: [white, black]
  setup: "-1,0:q,-1,1:p,-1,6:P,-1,7:B,-2,0:b,-2,1:p,-2,6:P,-2,7:B,-3,0:n,-3,1:p,-3,6:P,-3,7:K,-4,0:r,-4,1:p,-4,6:P,-4,7:Q,-5,1:p,-5,6:P,-5,7:B,-6,6:P,-6,7:N,-7,6:P,-7,7:R,0,0:k,0,1:p,0,6:P,0,7:N,1,0:b,1,1:p,1,6:P,1,7:R,2,0:b,2,1:p,2,6:P,3,0:n,3,1:p,4,0:r,4,1:p"
  plugins:
    chess:
      # Wikipedia (Hexagonal chess): the King "slides two cells when castling
      # short; three cells when castling long". Each seat's back rank, listed
      # with its kingside Rook last.
      castlingRank:
        - ["-7,7", "-6,7", "-5,7", "-4,7", "-3,7", "-2,7", "-1,7", "0,7", "1,7"]
        - ["-4,0", "-3,0", "-2,0", "-1,0", "0,0", "1,0", "2,0", "3,0", "4,0"]
      castlingKingSteps: { king: 2, queen: 3 }
      # "A pawn on its initial cell may make an initial double step, two cells in the same direction. Pawns promote on the far edge of the board. En passant applies."
      enPassant: true
      doubleStep: true
      # The board's hexes point up, so a pawn has two forward cells. Wikipedia:
      # "A pawn moves forward to an adjacent cell, or (as its first-move
      # option), two cells forward in the same direction"; greenchess: "forward
      # left or forward right". Captures go diagonally forward along a Bishop
      # line, to a cell of the pawn's own colour: "A pawn captures diagonally
      # forward ... only a pawn on its initial cell may capture straight
      # forward; once a pawn has moved, it may capture only to the sides"
      # (Wikipedia); "plus one same-color cell forward if first move" (Jocly).
      # Promotion "on the opposite edge of the board" (greenchess): the far row.
      hexPawnConfig:
        forwardDir:
          0: [0,-1]
          1: [0,1]
        moveDirections:
          0: [[0,-1],[1,-1]]
          1: [[0,1],[-1,1]]
        captureDirections:
          0: [[2,-1],[-1,-1]]
          1: [[-2,1],[1,1]]
        initialCaptureDirections:
          0: [[1,-2]]
          1: [[-1,2]]
        enemyBlocksAllForward: true
        # Initial cells: each side's pawn row, so a pawn elsewhere has moved.
        startCells:
          0: ["-7,6", "-6,6", "-5,6", "-4,6", "-3,6", "-2,6", "-1,6", "0,6", "1,6", "2,6"]
          1: ["-5,1", "-4,1", "-3,1", "-2,1", "-1,1", "0,1", "1,1", "2,1", "3,1", "4,1"]
        promotionCells:
          0: ["-4,0", "-3,0", "-2,0", "-1,0", "0,0", "1,0", "2,0", "3,0", "4,0"]
          1: ["-7,7", "-6,7", "-5,7", "-4,7", "-3,7", "-2,7", "-1,7", "0,7", "1,7"]
playable: true
---

## Brusky's Hexagonal Chess

Invented by Yakov Brusky. Played on an 84-hex horizontal board with 10 files and 10 pawns per side. Introduces an expanded pawn capture option for unmoved pawns.

### Setup

**Board:** 84-hex irregular hexagonal grid, horizontally oriented. 8 ranks with widths 9, 10, 11, 12, 12, 11, 10, 9 (bottom to top). Files a–i on the back ranks, expanding to a–l in the middle ranks.

**White pieces (rank 1, bottom):**
- King on f1
- Queen on d1
- Bishops on c1, e1, g1 (one per colour)
- Knights on b1, h1
- Rooks on a1, i1
- Pawns on a2, b2, c2, d2, e2, f2, g2, h2, i2, j2 (10 pawns on rank 2)

**Black pieces (rank 8, top — mirrored):**
- King on d8
- Queen on f8
- Bishops on c8, e8, g8 (one per colour)
- Knights on b8, h8
- Rooks on a8, i8
- Pawns on a7, b7, c7, d7, e7, f7, g7, h7, i7, j7 (10 pawns on rank 7)

{{svg:brusky-board.svg "Brusky's Hexagonal Chess — starting position"}}

### Castling

Castling is permitted. The King slides two cells toward the Rook (short) or three cells (long).

### Pawns

The board's cells point up, so a pawn has two forward cells: forward left and forward right. It moves to either. It captures diagonally forward along a Bishop line, to the nearest cell of its own colour on either side.

A pawn still on its initial cell has a third option: it may capture **straight forward**, to the same-colour cell directly ahead (between its two forward cells). Once it has moved it may capture only to the sides.

**Blockage rule:** a pawn blocked by an enemy piece in one of its forward directions is considered blocked in both forward directions. The blocked pawn cannot move forward at all, even if its other forward cell is clear. A friendly piece blocks only the cell it stands on.

A pawn on its initial cell may make an initial double step, two cells in the same direction. Pawns promote on the far edge of the board. En passant applies. Draws score 1/2 to each player.

### Rules

Identical to standard chess adapted for the hex grid except as noted.

### Win Condition

Checkmate.

### Attribution

Invented by Yakov Brusky in 1966. Documented at en.wikipedia.org/wiki/Hexagonal_chess. Public domain rules.
