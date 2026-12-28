---
playable: true
title: Fox and Hounds
slug: fox-and-hounds
board: "8×8, dark squares only"
players: "2"
parent: square-grid
win: "The fox wins by reaching the hounds' starting row; the hounds win by leaving the fox no move"
special: "Four hounds against one fox on the dark squares of a chessboard. Every piece steps one square diagonally: the fox forward or back, a hound only forward. Nothing is ever captured."
engine:
  topology:
    type: grid
    rows: 8
    cols: 8
  render:
    cellSize: 48
  pieces:
    set: playstrategy-go-classic
    fenMap:
      F: wS
      h: bS
    drawnAs:
      fox: stone
      hound: stone
  players: [fox, hounds]
  # Hounds on b8, d8, f8 and h8; the fox on e1, and the fox moves first.
  setup: "1h1h1h1h/8/8/8/8/8/8/4F3"
  vocabulary:
    fox:
      symbols:
        0: F
    hound:
      symbols:
        1: h
  plugins:
    square-grid:
      noCheck: true
      castling: false
      enPassant: false
      # The fox wins on reaching the hounds' starting row (only its dark
      # squares, the hounds' own, can be reached). The hounds have no such row.
      regions:
        houndsHome: { rows: [[0, 0], [-1, -1]] }
      goal: { piece: fox, in: houndsHome }
      # A fox with no move has been trapped: the hounds win. Hounds that
      # cannot move draw (see approximations).
      stalemateMeaning: [loss, draw]
      pieces:
        # One step diagonally, forward or back; it never captures.
        fox:
          type: divergent
          divergent:
            move: { type: leaper, offsets: [[-1, -1], [-1, 1], [1, -1], [1, 1]] }
        # One step diagonally forward only, as a draughts man, never capturing.
        hound:
          type: divergent
          directional: true
          divergent:
            move: { type: leaper, offsets: [[-1, -1], [-1, 1]] }
approximations:
  - feature: "Hounds that cannot move"
    source: "Wikipedia, Fox games, and BoardGameGeek's Fox and Hounds page"
    says: "Neither source says what happens when the hounds, rather than the fox, are left with no move; Wikipedia notes only that a hound on the fox's home row \"will be unable to move further\"."
    engine: "If the hounds have no move on their turn, the game is drawn."
    because: "No source gives a rule, and a draw neither hands the fox a win nor the hounds one they did not earn."
disputed:
  - feature: "Where the fox starts"
    readings:
      - source: "https://en.wikipedia.org/wiki/Fox_games, read 2026-12-28 (cites Foster's Complete Hoyle, 1897)"
        says: "the fox is placed on any dark square on the opposite edge"
        describes: "The fox player chooses any dark square of the near row."
      - source: "https://boardgamegeek.com/boardgame/148180/fox-and-hounds, Mark's capture 2026-12-28"
        says: "Hounds are placed onto fields b8, d8, f8, and h8. Fox starts set onto e1. Fox moves first."
        describes: "The fox starts on e1."
    engine: "Hounds are placed onto fields b8, d8, f8, and h8. Fox starts set onto e1. Fox moves first."
    because: "e1 is one of the squares Wikipedia allows, so the engine plays a position both sources accept."
---

## Fox and Hounds

A hunt game for two on the dark squares of a chessboard: four hounds try to pen in a single fox, which tries to slip through their line to the far side. It is also known as Wolf and Sheep, Hounds and Hare, and Devil and Tailors.

{{svg:fox-and-hounds-board.svg "Fox and Hounds — starting position"}}

### Components

| Item | Qty | Notes |
|------|-----|-------|
| **Board** | 1 | A chessboard or draughts board; only the dark squares are used |
| **Hounds** | 4 | Pieces of one colour |
| **Fox** | 1 | A piece of the other colour |

### Setup

The four hounds stand on the dark squares of one edge: b8, d8, f8 and h8. The fox starts on e1, on the opposite edge.

### Play

- The fox moves first, then the players alternate.
- **The fox** moves one square diagonally, forward or backward, to an empty square.
- **The hounds** move one square diagonally forward only, towards the fox's edge. The hounds' player moves one hound each turn.
- There is no jumping, no capture and no promotion. A hound that reaches the fox's starting row can move no further.

### Winning

- **The fox** wins by reaching any square of the hounds' starting row.
- **The hounds** win by trapping the fox, so that it has no legal move.
- If the hounds have no move on their turn, the game is drawn (no source gives a rule for this; see the declared approximation).

With perfect play the hounds win.

### Attribution

Traditional, public domain. Rules from Wikipedia's *Fox games* (read 2026-12-28; it cites Foster's *Complete Hoyle*, 1897), and from BoardGameGeek's *Fox and Hounds* page (item 148180, captured 2026-12-28), which gives the starting squares and lists the publisher as public domain.
