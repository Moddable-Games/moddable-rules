---
playable: true
title: "Nine Holes"
slug: nine-holes
board: "3×3 points joined by lines, no diagonals (9 points)"
players: "2"
parent: morris
order: 9
win: Make a row of three, across or down
special: "English three-in-a-row game played since the Middle Ages. Place three pieces each, then step them along the lines; diagonal rows do not count, and there are no diagonal lines to move along."
engine:
  topology:
    type: graph
    structure: concentric-rings
    params:
      rings: 1
      midpoints: true
  render:
    canvasSize: 200
  players: [white, black]
  plugins:
    morris:
      # Three pieces each, placed and then stepped point to point along the
      # lines; a row of three across or down wins at once.
      piecesPerPlayer: 3
      movement: adjacent
      winOnMill: true
      flying: false
      # A player boxed in with no move draws (the author of the second source,
      # answering a reader).
      stalemateMeaning: draw
---

## Nine Holes

A three-in-a-row game for two, played in England since the Middle Ages. The name comes from the nine holes cut into a board, or into the ground, to take the pieces. It is a close relative of Three Men's Morris, played on a board with no diagonal lines.

{{svg:nine-holes-board.svg "Nine Holes — board layout"}}

### Components

| Item | Qty | Notes |
|------|-----|-------|
| **Board** | 1 | A 3×3 grid of points (the "holes") joined by lines across and down |
| **Pieces** | 6 | 3 per player in two colours |

### Setup

The board begins empty.

### Play

1. **Placing.** Players take turns placing one of their pieces on an empty point until all six are on the board.
2. **Moving.** Players then take turns moving one of their own pieces along a line to the next point, if it is empty. There is no jumping and no capture.

### Winning

- The first player to make a row of three of their own pieces across or down wins, whether while placing or while moving.
- Diagonal rows do not count.
- A player who has no move on their turn cannot win, and the game is drawn.

### Attribution

Traditional, public domain. Rules from Wikipedia's *Nine holes* (read 2026-12-17: three pieces each on a 3×3 board, placed then moved, three in a row across or down) and from "Nine Holes: A 3 in a Row Game for Kids", What Do We Do All Day (whatdowedoallday.com/nine-holes-game, read 2026-12-28): "To be the first player to make a row with 3 tokens. Diagonal rows are not allowed", with pieces moved "along the lines (from "hole" to "hole")". The draw for a trapped player is the page's author answering a reader ("Yes, that would be a draw"), not part of the rules text.
