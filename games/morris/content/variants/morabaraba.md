---
playable: true
title: Morabaraba
slug: morabaraba
board: Three concentric squares (24 intersections)
players: "2"
parent: morris
order: 6
win: Reduce opponent to 2 cows or block all their moves
special: South African national game. Cows instead of men. Special rules for the three-cow endgame.
engine:
  topology:
    type: graph
    structure: concentric-rings
    params:
      rings: 3
      midpoints: true
      diagonals: true
  players: [white, black]
  plugins:
    morris:
      # Twelve cows a side on the diagonal board, and the three-cow endgame
      # is the flying rule.
      piecesPerPlayer: 12
      # Both draws hold (engine#219, decided 2026-12-04). The prose: "The game
      # is a draw when a position repeats five times." Wikipedia (Morabaraba):
      # "If either player has only three cows and neither player shoots a cow
      # within ten moves, the game is drawn"; ten moves by each player.
      repetitionDraw: 5
      quietDraw: { pieces: 3, moves: 10 }
  setup: ""
---

## Morabaraba

The national board game of South Africa, played across the country and particularly popular among Zulu, Sotho, and Ndebele communities. The game is a direct descendent of Nine Men's Morris brought to southern Africa during colonial trade contact, but it has developed distinct rules and a rich local tradition. It is played as a recognised sport with national championships. Pieces are called *cows* (*inkomo*) rather than men.


{{svg:morabaraba-board.svg "Morabaraba — board layout"}}
### Components

| Item | Qty | Notes |
|------|-----|-------|
| **Board** | 1 | Three concentric squares joined at midpoints; 24 intersections |
| **Cows** | 24 | 12 per player in contrasting colours |

### Phase 1 — Placement

Players alternate placing one cow per turn onto any empty intersection until each has placed all 12 cows. Completing a mill (three cows in a row along a board line) during placement lets you remove any one opponent cow not in a mill.

### Phase 2 — Movement

Players alternate moving one cow to an adjacent empty intersection (along a connecting line).

**Mill and removal:** Completing a mill during movement triggers removal of one opponent cow (same rules as placement).

**Protected mills:** A cow in a mill may not be captured unless all opponent cows not in mills have already been captured.

### The Three-Cow Endgame (Flying)

When a player is reduced to exactly 3 cows, they may move any cow to any empty intersection on the board — not just adjacent ones. This mirrors Nine Men's Morris flying.

**Special three-cow rule:** When both players have 3 cows, if a player forms a mill, they may remove any opponent cow, including one in a mill. The mill protection rule is suspended in the three-cow endgame.

### Winning

A player wins when the opponent is reduced to 2 cows (cannot form a mill) or cannot move.

### Draws

The game is drawn:

- when a position repeats five times;
- when either player is down to three cows and neither player shoots a cow within ten moves each (Wikipedia, Morabaraba);
- when both players agree.

### Attribution

Morabaraba. South African national game. Public domain. Source: Mind Sports South Africa official rules; Wikipedia (CC-BY-SA).
