---
playable: true
title: Fox and Geese
slug: fox-and-geese
board: "asalto-standard"
players: "2"
parent: asalto
win: "Geese: leave the Fox unable to move. Fox: capture geese until they are too few to trap it."
special: "The game Asalto grew from. One Fox against fifteen Geese on the 33-point cross. The Fox jumps to capture; the Geese never capture and may not move backwards."
published: true
engine:
  topology:
    type: graph
    structure: grid-cross
    params:
      rows: [[2,3,4],[2,3,4],[0,1,2,3,4,5,6],[0,1,2,3,4,5,6],[0,1,2,3,4,5,6],[2,3,4],[2,3,4]]
      # No fortress: Fox and Geese has no goal points.
      fortressRows: 0
      diagonals: true
  players: [fox, geese]
  # Masters Traditional Games: "The geese move first."
  firstPlayer: geese
  # The Fox on the centre point; the Geese on the lower arm, the seven-point
  # row above it and the two end points of the central row.
  setup: "n17:w,n14:b,n20:b,n21:b,n22:b,n23:b,n24:b,n25:b,n26:b,n27:b,n28:b,n29:b,n30:b,n31:b,n32:b,n33:b"
  plugins:
    asalto:
      goals: []
      seats:
        # The Fox steps along any line and jumps a Goose to take it, chaining
        # jumps if it likes. Capture is not compulsory, so it is never huffed.
        - { steps: all, hops: capture }
        # The Geese step forward, diagonally forward or sideways; they never jump.
        - { steps: { rows: [-1, 0] }, hops: none }
      # "A player loses ... by being reduced to two pieces or by being unable to move."
      fewerThan: [0, 3]
      noMovesLoses: true
disputed:
  - feature: "How many Geese, and how they move"
    readings:
      - source: "mastersofgames.com/rules/fox-geese-rules.htm (James Masters, Masters Traditional Games), read 2026-12-23"
        says: "15 geese; the geese are restricted to being able to move directly forwards, diagonally forwards or sideways only"
        describes: "Fifteen Geese fill one arm of the cross, the row next to it and the two end points of the central row. Geese move first."
      - source: "https://en.wikipedia.org/wiki/Fox_games, read 2026-12-23 (no source cited for this section)"
        says: "13 geese are placed on one side of the board; there are no restraints on the defender's (the geese's) movements"
        describes: "Thirteen Geese, moving to any adjacent point, diagonals included. Fifteen, seventeen or eighteen Geese, or two Foxes, are named as more balanced versions."
    engine: "15 geese; the geese are restricted to being able to move directly forwards, diagonally forwards or sideways only"
    because: "This page follows Masters Traditional Games, the fuller and attributed source; Wikipedia cites nothing for its version. This is the reading the engine plays."
---

## Fox and Geese

Fox and Geese dates back to the Middle Ages and is unusual in that the two sides are unequal. One player has a single Fox, which captures by jumping; the other has fifteen Geese, which cannot capture at all and must hem the Fox in so that it cannot move. It descends from the tafl games and is the predecessor of [Asalto](../standard/), played on the same cross-shaped board.

### Board

A cross-shaped board of 33 points: a 3×3 square of points in the middle, with a 2×3 block of points against each of its four sides. Pieces move from one point to the next only along the lines joining the points.

### Pieces

- **1 Fox** (black or red)
- **15 Geese** (white)

### Setup

The Geese fill all six points of one arm of the cross, the whole row of seven points next to that arm, and the two end points of the central row. The Fox starts on the centre point.

{{svg:fox-and-geese-board.svg "Fox and Geese — starting position"}}

Players toss a coin to decide who plays the Fox. The Geese move first.

### Movement

Players take turns to move either a Goose or the Fox to an adjacent empty point along a line.

- **The Fox** may move along any line, in any direction.
- **The Geese** may move only directly forwards, diagonally forwards or sideways (away from their own side of the board, never back towards it).

### Capture

On the Fox's turn, if a Goose is next to the Fox with an empty point directly behind it on the same line, the Fox may jump over the Goose to that empty point and remove it from the board. Captured Geese are never brought back.

The Geese cannot capture the Fox.

### Winning

The game ends when a player loses, either by being reduced to two pieces or by being unable to move. In practice:
- **The Geese win** by surrounding the Fox so that it has no move.
- **The Fox wins** by capturing Geese until it is impossible for them to trap it.

Because the sides are unequal, play an even number of games, each player taking the Fox and the Geese in turn. The player who wins the most games wins the match.

### Variations

From Masters Traditional Games:
- The Fox may start on any point not occupied by a Goose, chosen by the Fox's player.
- Thirteen, seventeen or twenty-two Geese can be tried.
- The Fox may be barred from moving diagonally, while still capturing diagonally.
- The Geese's movement can be limited further, for instance by forbidding diagonal moves.
- **Huffing**, played in the past: if the Fox can take a Goose but does not, a new Goose is added anywhere on the board by the Geese's player.

Wikipedia's *Fox games* describes the traditional game with thirteen Geese, which can move to any adjacent point, and says it favours the Fox. It names fifteen, seventeen or eighteen Geese, or two Foxes, as more balanced versions, and says a chain of jumps in one turn is possible and capturing is not mandatory.

### Attribution

Traditional, medieval. Public domain. Rules from "The Rules of Fox & Geese" by Masters Traditional Games (mastersofgames.com, copyright James Masters 2025), restated in our own words, and Wikipedia's *Fox games*.
