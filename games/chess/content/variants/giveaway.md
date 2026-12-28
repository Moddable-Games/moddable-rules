---
playable: true
title: Giveaway (FICS rules)
slug: giveaway
board: "8×8"
players: "2"
parent: chess
win: Lose all pieces
special: "Losing chess under the FICS rules: forced captures, a King with no royal power, and a stalemate won by the player with fewer pieces left."
engine:
  topology:
    type: grid
    rows: 8
    cols: 8
  players: [white, black]
  setup: "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"
  # Captures are compulsory, and a player who has lost every piece wins:
  # shared rules, switched on here.
  rules:
    - forced-capture
    - win.no-pieces: { outcome: wins }
  plugins:
    chess:
      castling: false
      noCheck: true
      # FICS rules: a stalemate is won by the player with fewer pieces left;
      # equal numbers draw.
      stalemateMeaning: fewer-pieces
      # "A pawn may also be promoted to a king."
      promotionChoices: [queen, rook, bishop, knight, king]
---

## Giveaway (FICS rules)

Forced captures. Lose all your pieces to win. When a player cannot move, the player with fewer pieces left wins. These are the FICS rules for losing chess, one of the three ways servers settle a stalemate.

{{svg:giveaway-board.svg "Giveaway — starting position"}}

### Setup

**Board:** Standard 8×8.

**Setup:** Standard chess starting position.

**FEN:** `rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1`

### Rules

- If you can capture, you must capture. If more than one capture is available, you choose which.
- The King has no royal power: there is no check or checkmate, and the King can be captured like any other piece.
- No castling.
- A pawn promotes to a Queen, Rook, Bishop, Knight or King.

### Winning

- Lose all of your pieces, the King included, and you win.
- **Stalemate:** if the player to move has no legal move, the player with fewer pieces left wins. With equal numbers, the game is drawn.

### Strategy

You want to give pieces away, not protect them. Forced captures mean your opponent can force you to capture their pieces too, creating bizarre tactical lines. The ideal position has your pieces offering themselves while your opponent's pieces have no captures available. Pawns are hard to lose (they only capture diagonally) and become liabilities in the endgame. Under the FICS rules a stalemate is a race to have shed more pieces, so a blocked position late in the game is not a lottery.

### The losing chess family

| Variant | Captures forced | Stalemate | King promotion | Rules |
|---|---|---|---|---|
| Antichess | Yes | Win for the stalemated player | Yes | International |
| **Giveaway (FICS rules)** | Yes | Fewer pieces left wins; equal draws | Yes | FICS |
| Suicide Chess | Yes | Draw | Yes | AISE |
| Omnicide | No | Draw | No | |

Antichess, Giveaway, Suicide Chess and Losing Chess are used interchangeably in the wider world, and servers settle a stalemate differently under each name. Each page here names the rule set it plays.

### Attribution

Traditional variant, also known as giveaway chess. Public domain. Rules from Wikipedia's *Losing chess* (read 2026-12-28): "FICS rules resolve stalemate as a win for the player with the fewer number of pieces remaining", and "a pawn may also be promoted to a king". The Chess Variant Pages' *Losing Chess* gives the same FICS rule, with equal numbers drawing.
