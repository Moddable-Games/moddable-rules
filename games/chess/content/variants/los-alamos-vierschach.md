---
playable: true
title: Los Alamos Vierschach
slug: los-alamos-vierschach
board: "84-square cross (6×6 core + 2×6 extensions)"
players: "4 (2 teams of 2)"
parent: chess
win: "Checkmate both opposing Kings"
special: "4-player chess by Jörg Knappen combining Los Alamos Chess (6×6, no Bishops, no castling) with the Vierschach 4-player format. Non-competing entry to the 84 Squares Contest. Board: a 6×6 grid extended by 2×6 squares on each of the four sides, identical to the Quintessential Chess board (84 squares total). Four Los Alamos armies arranged as in Vierschach with allied teams side by side. Pawns gain initial double-step since the promotion path is longer than in standard Los Alamos; en passant applies. No castling."
approximations:
  - feature: "Turn order"
    source: "4 players take turns in sequence. All Vierschach rules apply."
    engine: "Vierschach's batting order: South (red), North (yellow), West (blue), East (green), so the two teams alternate."
  - feature: "The army of a checkmated player"
    source: "A player whose King is checkmated is eliminated."
    engine: "The mated player's whole army leaves the board with its King. A mate is settled when that player's turn comes, so a partner may still save them first."
  - feature: "Promotion"
    source: "The page asks for a pawn double step because the path to promotion is longer, but does not say where pawns promote. All Vierschach rules apply."
    engine: "As in Vierschach, a pawn promotes on the far edge of the file it stands on: the end of an arm, or the far side of the central square for the files that run into an arm's side."
engine:
  topology:
    type: grid
    rows: 10
    cols: 10
    voids: [[0,0],[0,1],[0,8],[0,9],[1,0],[1,1],[1,8],[1,9],[8,0],[8,1],[8,8],[8,9],[9,0],[9,1],[9,8],[9,9]]
  players: [red, yellow, green, blue]
  pieces:
    set: mce-4player
  vocabulary:
    king:
      symbols: { 0: rK, 1: yK, 2: gK, 3: bK }
    queen:
      symbols: { 0: rQ, 1: yQ, 2: gQ, 3: bQ }
    rook:
      symbols: { 0: rR, 1: yR, 2: gR, 3: bR }
    knight:
      symbols: { 0: rN, 1: yN, 2: gN, 3: bN }
    pawn:
      symbols: { 0: rP, 1: yP, 2: gP, 3: bP }
  setup: "2,yR,yN,yQ,yK,yN,yR,2/2,yP,yP,yP,yP,yP,yP,2/bR,bP,6,gP,gR/bN,bP,6,gP,gN/bQ,bP,6,gP,gK/bK,bP,6,gP,gQ/bN,bP,6,gP,gN/bR,bP,6,gP,gR/2,rP,rP,rP,rP,rP,rP,2/2,rR,rN,rQ,rK,rN,rR,2"
  # The prose: no castling.
  castling: false
  render:
    seatTurns: [0, "1/2", "1/4", "3/4"]
    cellSize: 30
    zones:
      voids: [[0,0],[0,1],[0,8],[0,9],[1,0],[1,1],[1,8],[1,9],[8,0],[8,1],[8,8],[8,9],[9,0],[9,1],[9,8],[9,9]]
  notation: algebraic
  # "All Vierschach rules apply": the batting order South, North, West, East.
  turnOrder:
    cycle: [0, 1, 3, 2]
  plugins:
    chess:
      playerCount: 4
      advancement:
        0: [-1, 0]
        1: [1, 0]
        2: [0, -1]
        3: [0, 1]
      # "Adjacent pairs are allied per Vierschach convention": South with
      # West, North with East, as in Vierschach.
      teams: [[0, 3], [1, 2]]
      # "A player whose King is checkmated is eliminated ... both opposing
      # Kings must be checkmated for a team to win."
      matedArmy: removed
      # "Pawns have an initial double-step move"; "En passant is possible",
      # lasting until the pushing army moves again, as in Vierschach.
      doubleStep: true
      enPassantLasts: round
      # The far edge of each file, as Vierschach places promotion.
      promotionRegion: farEdge
      regions:
        farEdge:
          cells:
            - [[2, 0], [2, 1], [2, 8], [2, 9], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [0, 7]]
            - [[7, 0], [7, 1], [7, 8], [7, 9], [9, 2], [9, 3], [9, 4], [9, 5], [9, 6], [9, 7]]
            - [[0, 2], [1, 2], [8, 2], [9, 2], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0]]
            - [[0, 7], [1, 7], [8, 7], [9, 7], [2, 9], [3, 9], [4, 9], [5, 9], [6, 9], [7, 9]]
published: true
---

## Los Alamos Vierschach

{{svg:los-alamos-vierschach-board.svg "Los Alamos Vierschach — starting position"}}

Los Alamos Vierschach is a 4-player chess variant by Jörg Knappen combining **Los Alamos Chess** (the famous 6×6 variant developed at Los Alamos National Laboratory in the 1950s) with the **Vierschach** 4-player format. It was submitted as a non-competing entry to the 84 Squares Contest.

### The Board

The board consists of a 6×6 checkered grid extended by 2×6 squares on each of the four sides. This gives:

- Central 6×6 area: 36 squares
- Four 2×6 arms (one per side): 4 × 12 = 48 squares
- Total: 84 squares

This board is identical to the one used in Quintessential Chess. The lower-left corner is a dark square.

### Teams and Armies

Four armies, two allied teams — arranged as in Vierschach: allies play from adjacent sides (not opposite sides). Each player commands a Los Alamos Chess army.

**Los Alamos Chess piece set (per player):**
- 1 King
- 1 Queen
- 2 Rooks
- 2 Knights
- 6 Pawns
- No Bishops (Los Alamos Chess omits Bishops)

Players are notionally: North, East, South, West. Adjacent pairs are allied per Vierschach convention.

### Starting Position

Each player's army is set up in their arm of the cross-shaped board, as in Vierschach:
- Back rank (innermost row of the arm): Rook, Knight, Queen, King, Knight, Rook
- Front rank: 6 Pawns

Pawns advance toward the centre of the board.

### Rules

All Vierschach rules apply, combined with Los Alamos Chess rules:

**From Los Alamos Chess:**
- No Bishops
- No castling
- Standard FIDE movement for all other pieces

**From Vierschach:**
- 4 players take turns in sequence
- Allied teams: checkmating one of the two opposing Kings does not immediately end the game — both opposing Kings must be checkmated for a team to win
- A player whose King is checkmated is eliminated

**Modified for the extended board:**
- **Pawns have an initial double-step move** (the path to promotion is longer than in 2-player Los Alamos Chess, so the double-step is added to compensate)
- **En passant** is possible

### Win Condition

A team wins by checkmating **both** opposing Kings.

### Notes

The combination is natural: Los Alamos Chess provides a compact, fast-playing piece set well suited to the extended 84-square cross board; Vierschach provides the 4-player relay format. The cross-shaped board accommodates 4 armies without requiring an unusually large grid.

### Attribution

Los Alamos Vierschach was designed by Jörg Knappen as a non-competing entry to the 84 Squares Contest. HTML by Hans Bodlaender. Source: chessvariants.com/large.dir/contest84/losalamos4.html
