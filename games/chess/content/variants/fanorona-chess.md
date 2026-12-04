---
playable: true
title: Fanorona Chess
slug: fanorona-chess
board: "5×9 double Alquerque"
players: "2"
parent: chess
win: Checkmate
special: "Chess on the 5×9 Alquerque board of Fanorona, with Fanorona's capture: by approach and withdrawal, never by replacement, taking only the first piece in the line. A piece that moves so that it could capture must capture. Stalemate is a loss; no castling, double step or en passant; a Pawn promotes only to a piece its side has lost. Created by Peter Aronson, 2004."
engine:
  surface:
    colors:
      cell-light: "#d9b483"
      stroke: "rgba(0,0,0,0.35)"
  # "The board is 5x9 with only every other square (a1, a3, a5, b2, b4, etc.)
  # having diagonal connectivity." Peter Aronson,
  # chessvariants.com/other.dir/fanorona-chess.html, from a capture of the page
  # 2026-12-04.
  topology:
    type: grid
    rows: 9
    cols: 5
    layout: intersections
    diagonals: alternating
  players: [white, black]
  render:
    cellSize: 48
    pieceScale: 0.78
    boardStyle: alquerque
    ops:
      - op: rect
        fill: cell-light
        scope: board
        rx: 4
      - op: grid-lines
        grouped: false
        order: hv
        color: stroke
        width: 2
      - op: diagonals
        pattern: alternating
        color: stroke
        width: 1.5
      - op: markers
        allCells: true
        radius: 3
        fill: stroke
        hits:
          radiusFactor: 0.4
          idStyle: algebraic
  # "Yellow pieces occupy the first row, and are ordered: Knight, Rook, King,
  # Rook, Knight. On the second row ... empty space, Bishop, Queen, Bishop,
  # then an empty space again. Yellow Pawns occupy all of the third row. Red
  # pieces occupy the ninth and eighth rows in the same order ... and Red pawns
  # occupy the seventh row."
  setup: "nrkrn/1bqb1/ppppp/5/5/5/PPPPP/1BQB1/NRKRN"
  plugins:
    chess:
      # "Capturing is by withdrawal and by approach instead of FIDE Chess'
      # usual method of capture by replacement."
      captureBy: [approach, withdrawal]
      # "there is no castling, but Kings may make a noncapturing Knight's move
      # as their first move if they are not in check at the time."
      castling: false
      kingFirstLeap: [[-2, -1], [-2, 1], [-1, -2], [-1, 2], [1, -2], [1, 2], [2, -1], [2, 1]]
      # "The Pawn moves one step forward or (when possible) diagonally forward.
      # There is no additional double-step for their first move, and thus no
      # en-passant capture."
      pawnMoveDirections:
        0: [[-1, 0], [-1, -1], [-1, 1]]
        1: [[1, 0], [1, -1], [1, 1]]
      doubleStep: false
      enPassant: false
      # "If a Pawn reaches the far rank, it promotes, changing into any piece
      # previously lost by that player. If there are no pieces to promote to,
      # the Pawn may not enter the back rank." Promoting uses the lost piece up.
      promotionChoices: lost
      # "stalemate is a loss for the stalemated player rather than a draw."
      stalemateMeaning: loss
---

## Fanorona Chess

{{svg:fanorona-chess-board.svg "Fanorona Chess — starting position"}}

Fanorona Chess is a chess variant by Peter Aronson (2004) played on the double Alquerque board used for **Fanorona** — the traditional strategy game of Madagascar. The key innovation: captures follow Fanorona's **approach and withdrawal** mechanics instead of chess's normal replacement capture.

### The Board

A 5×9 double Alquerque board (45 points total). Only **every other point** has diagonal connectivity — points alternate between those that are connected diagonally (have 8 neighbours including diagonals) and those that are connected orthogonally only (have 4 neighbours, no diagonals). Pieces may only move along existing connecting lines.

Effectively: think of the board as a grid where the diagonal moves are selectively available, creating a rich tactical texture where the type of square your piece occupies matters.

### Starting Position

**Yellow (standard setup):**
- Rank 1: Knight, Rook, King, Rook, Knight (a1–e1)
- Rank 2: [empty], Bishop, Queen, Bishop, [empty] (b2, c2, d2)
- Rank 3: 5 Pawns (a3–e3)

**Red:** Ranks 9, 8, 7 (mirror).

*Alternate setup: Bishop, Rook, King, Rook, Bishop (rank 1); Knight, [empty], Queen, [empty], Knight (rank 2). Allows all pieces to move on the first turn but was found inferior in testing.*

### Movement

All pieces move along the connecting lines of the board (ortho + diagonal where available). Pieces cannot enter a point not connected by a line.

- **King:** 1 step in any connected direction. May make a non-capturing Knight’s move as its **first move** if not in check
- **Queen, Rook, Bishop:** slide along connected lines (stops at captures or blockers)
- **Knight:** traces a path (not a leap) — 1 step diag then 1 step ortho outward, OR 1 step ortho then 1 step diag outward; first square may be occupied
- **Pawn:** 1 step forward or forward-diagonally (where lines exist); no double step; no en passant

### Capture: Approach and Withdrawal

This is the core mechanic. **Replacement capture does not exist** — pieces cannot move onto occupied squares.

- **Approach capture:** when a piece moves toward an adjacent enemy piece (in the same direction of movement), that enemy piece is captured
- **Withdrawal capture:** when a piece moves away from an adjacent enemy piece (directly opposite its direction of movement), that enemy piece is captured
- Only **one type** of capture may be chosen per move — approach OR withdrawal, not both
- Only the **first piece** in the line is captured (not the entire line, as in traditional Fanorona)

**Capture is mandatory** if any capture is possible with the piece being moved. A player is not required to choose a move that enables a capture, but if the piece they move could capture, they must do so.

### Rules

- **No castling**
- **No en passant**
- **No double Pawn first step**
- **Pawn promotion:** upon reaching the far rank, the Pawn promotes to any piece previously lost by that player, which it then replaces: a lost Knight can be brought back once. If no such pieces exist, the Pawn cannot enter the last rank
- **Stalemate:** a stalemated player **loses** (not a draw)
- Win: Checkmate the opponent's King

### Double Fanorona Chess

A larger variant by Peter Aronson using a 9×9 quadruple Alquerque board. Adds the **Chancellor** (moves as Rook or Knight) and allows initial double Pawn steps (non-capturing only).

Setup: Rook, Knight, Bishop, Queen, King, Chancellor, Bishop, Knight, Rook on rank 1; Pawns on rank 2. Red mirrors this on ranks 9 and 8, except that its Queen and Chancellor are switched.

### Attribution

Fanorona Chess was created by Peter Aronson, 2004. Source: chessvariants.com/other.dir/fanorona-chess.html
