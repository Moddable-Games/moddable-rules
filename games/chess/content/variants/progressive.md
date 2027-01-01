---
playable: true
title: Progressive
slug: progressive
board: "8×8"
players: "2"
parent: chess
win: Checkmate
special: "Moves per turn escalate: 1, 2, 3, 4... Check ends your turn early."
engine:
  topology:
    type: grid
    rows: 8
    cols: 8
  players: [white, black]
  setup: "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"
  # Turns of 1, 2, 3, ... moves, one more each turn; a check ends a turn early.
  # A player left with no move partway through a turn is stalemated: a draw.
  rules:
    - turn.continuation: { moves: grows, early: ends, stuck: draw }
---

## Progressive

Each turn, the number of moves you make escalates: 1, 2, 3, 4, 5... Delivering check ends your turn early regardless of how many moves remain.


{{svg:progressive-board.svg "Progressive Chess — starting position"}}

### Setup

**Board:** Standard 8×8.

**Setup:** Standard chess starting position.

**FEN:** `rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1`
### Rules

- White's first turn: 1 move. Black's first turn: 2 moves. White's second turn: 3 moves. This pattern continues.
- If you deliver check at any point during your turn, your turn ends immediately. You cannot continue moving after giving check.
- A player who begins their turn in check must escape check with the **first move** of their series.
- You may not move into or through check on any individual move.
- Captures are normal — you can capture multiple pieces in a single turn.
- Castling counts as one of your moves for that turn.
- En passant is available only if the double-step happened on the opponent's immediately preceding sequence of moves.
- A player who has no legal move at any point in their turn, and is not in check, is stalemated, and the game is a draw. This holds partway through a series too: "If, during their turn, a player has no legal moves but is not in check, the game is a draw by progressive stalemate" ([Wikipedia](https://en.wikipedia.org/wiki/Progressive_chess), for both the Scottish and the Italian rules).

### Win Condition

Checkmate (delivered as part of giving check, which ends your turn).

### Strategy

Early turns play like normal chess, but the game explodes around turn 4-5. Planning multi-move sequences that culminate in check is the core skill. Leaving pieces undefended is catastrophic because your opponent's next turn gives them enough moves to reposition AND capture. Material sacrifices that limit the opponent's useful moves become strong.

### Attribution

Traditional variant (Scottish Progressive rules). Public domain.
