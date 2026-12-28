---
playable: true
title: Three Musketeers
slug: three-musketeers
board: "5×5"
players: "2"
parent: square-grid
win: "Enemies: force all three musketeers into one row or column. Musketeers: be left with no move."
special: "Three musketeers against 22 enemies on a 5×5 board. A musketeer must capture on every move; an enemy may only step onto an empty square. The two sides are trying for opposite things."
engine:
  topology:
    type: grid
    rows: 5
    cols: 5
  render:
    cellSize: 56
  pieces:
    set: playstrategy-go-classic
    fenMap:
      M: wS
      e: bS
  players: [musketeers, enemies]
  # Musketeers on the bottom-left corner, the centre and the top-right corner;
  # an enemy on every other square. The musketeers move first.
  setup: "eeeeM/eeeee/eeMee/eeeee/Meeee"
  vocabulary:
    musketeer:
      symbols:
        0: M
    enemy:
      symbols:
        1: e
  rules:
    # "The enemies win if all three musketeers are ever in the same row or the
    # same column", after either side's move.
    - win.aligned: { seats: [0], outcome: loses }
  plugins:
    square-grid:
      noCheck: true
      # "The musketeers win if, on their turn, none of them can move."
      stalemateMeaning: [win, draw]
      castling: false
      enPassant: false
      pieces:
        # A musketeer must capture: onto an orthogonally adjacent enemy, never
        # onto an empty square.
        musketeer:
          type: divergent
          divergent:
            capture: { type: leaper, offsets: [[-1, 0], [1, 0], [0, -1], [0, 1]] }
        # An enemy steps orthogonally to an empty square and never captures.
        enemy:
          type: divergent
          divergent:
            move: { type: leaper, offsets: [[-1, 0], [1, 0], [0, -1], [0, 1]] }
approximations:
  - feature: "Enemies with no move"
    source: "This page's Winning section, from Wikipedia, BoardGameGeek and Board Game Rules"
    says: "The musketeers win if, on their turn, none of them can move, because no musketeer is next to an enemy piece."
    engine: "If the enemies cannot move on their turn, the game is drawn."
    because: "The sources give no rule for enemies left without a move; it can happen only when every empty square is walled in by musketeers and the board's edge."
---

## Three Musketeers

A game of unequal forces, credited to Haar Hoolim and first published in Sid Sackson's *A Gamut of Games* (1969). One player has three musketeers, the other the twenty-two men of Cardinal Richelieu. The musketeers cannot help capturing, and win only when they have run out of captures to make. The game has been solved: with best play the enemies can always force a win.

### Equipment

- A board of 5×5 squares.
- 3 pieces for the musketeers, and 22 of another kind for the enemies.

### Setup

The musketeers stand on the bottom-left corner, the centre square and the top-right corner. An enemy piece fills every one of the other 22 squares.

{{svg:three-musketeers-board.svg "Three Musketeers — starting position (musketeers light, enemies dark)"}}

### Play

The musketeers move first, and the players then take turns, each moving one piece.

- **Musketeers** must move one musketeer onto a square directly next to it, horizontally or vertically, that holds an enemy piece. The enemy piece is captured and removed. A musketeer can never move to an empty square.
- **Enemies** move one enemy piece to a square directly next to it, horizontally or vertically, that is empty. Enemies never capture.

### Winning

- **The enemies win** if all three musketeers are ever in the same row or the same column.
- **The musketeers win** if, on their turn, none of them can move, because no musketeer is next to an enemy piece.

### Attribution

Haar Hoolim; first published in Sid Sackson, *A Gamut of Games* (1969). Rules from Wikipedia's account of *A Gamut of Games*, BoardGameGeek's *Three Musketeers* page and Board Game Rules' *Three Musketeers* page, which agree on every rule given here.
