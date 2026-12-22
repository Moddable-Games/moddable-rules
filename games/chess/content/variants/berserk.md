---
playable: true
key: berserkChess
title: Berserk Chess
slug: berserk
original: true
board: "8×8"
players: "2"
parent: chess
win: Checkmate
special: Delivering check grants one bonus move with a different piece, which may not give check.
engine:
  topology:
    type: grid
    rows: 8
    cols: 8
  players: [white, black]
  setup: "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"
  # A check earns one more move, made by neither the piece that moved nor any
  # piece giving check, and giving no new check; with none possible the bonus
  # is forfeited.
  rules:
    - turn.continuation: { earns: 1, earnedBy: other, earnedMarked: forbidden }
---

## Berserk Chess

When you deliver check, you immediately get a bonus move with a different piece. Aggressive play is rewarded with extra tempo.


{{svg:berserk-board.svg "Berserk Chess — starting position"}}

### Setup

**Board:** Standard 8×8.

**Setup:** Standard chess starting position.

**FEN:** `rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1`

### Rules

- Standard chess movement applies.
- When a player delivers check, they immediately get one bonus move.
- The bonus move must be made by a DIFFERENT piece: not the piece that moved, and not any piece giving check (after a discovered check, neither the discovering piece nor the piece it uncovered may make the bonus). So the bonus can never capture the King.
- The bonus move may NOT give check (no cascading bonus moves): it may not put a piece into a checking position that was not already giving check.
- If the bonus move would deliver check, it is illegal — choose a different bonus move.
- If no legal non-checking bonus move exists, the bonus is forfeited.
- Castling, en passant, and promotion follow standard rules.

### Win Condition

Checkmate (standard).

### Strategy

Discovered checks are extremely powerful — the discovering piece delivers check, and the bonus move can develop or reposition another piece. Queen and Bishop batteries that create check threats dominate. Piece development should prioritise creating check potential. Being passive is very dangerous since the opponent gains extra tempo from every check.

### Attribution

Moddable Games original. No external provenance is claimed. Designed as a check-incentive multi-move variant to exercise the engine's turnLogic system.
