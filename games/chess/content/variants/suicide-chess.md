---
playable: true
key: suicideChess
title: Suicide Chess
slug: suicide-chess
board: "8×8"
players: "2"
parent: chess
win: Lose all pieces
special: Losing Chess under the AISE rules. Forced captures, a King with no royal power, promotion to King allowed, and stalemate is a draw.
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
      # The Chess Variant Pages, Losing Chess: "Pawns may also promote to Kings."
      promotionChoices:
        - "queen"
        - "rook"
        - "bishop"
        - "knight"
        - "king"
---

## Suicide Chess

Losing Chess played under the AISE rules: forced captures, lose all your pieces to win, and a stalemate is a draw. The Chess Variant Pages' *Losing Chess* names this stalemate rule after AISE, alongside the International rules (the stalemated player wins, played here as [Antichess](../antichess/)) and the FICS rules (the player with fewer pieces wins).


{{svg:suicide-chess-board.svg "Suicide Chess — starting position"}}

### Setup

**Board:** Standard 8×8.

**Setup:** Standard chess starting position.

**FEN:** `rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1`
### Rules

- If you can capture, you MUST capture. If multiple captures are available, you choose which one.
- The King is not royal; there is no check or checkmate. The King can be captured like any other piece.
- No castling.
- Pawns may promote to King, as well as to Queen, Rook, Bishop or Knight.
- Stalemate = draw (the AISE rule).

### Win Condition

Lose all of your pieces (including the King).

### Difference from Antichess

The only rule difference from Antichess is the stalemate condition. In Antichess, being stalemated means you win. In Suicide Chess, stalemate is a draw. This seemingly small change has significant strategic implications: reaching a position where neither side can force their remaining pieces to be captured is a valid defensive resource.

### The Antichess Family

| Variant | Captures forced | Stalemate | King promotion |
|---|---|---|---|
| Antichess | Yes | Win for the stalemated player | Yes |
| Giveaway | Yes | Loss for the stalemated player | No |
| **Suicide Chess** | Yes | Draw | Yes |
| Omnicide | No | Draw | No |

Antichess, Giveaway, Suicide Chess and Losing Chess are used interchangeably in the wider world, and different servers implement different rule combinations under each name. This library treats them as four distinct rulesets, differing on forced captures, the meaning of stalemate, and whether pawns may promote to King. Where an external source appears to contradict one of these files, it is most likely describing a different member of the family under a shared name. The table above is authoritative for this library.

### Strategy

Similar to Giveaway, but the draw-by-stalemate option adds a defensive layer. If you're losing (i.e., your opponent is losing pieces faster than you), you can aim for a stalemate position. This makes the endgame more complex and gives the "losing" side more fighting chances.

### Attribution

Traditional variant. Public domain. Rules from "Losing Chess" on The Chess Variant Pages (chessvariants.com/diffobjective.dir/giveaway.html; written by Hans Bodlaender, rewritten by Antoine Fourrière), which gives the common rules and the AISE stalemate rule.
