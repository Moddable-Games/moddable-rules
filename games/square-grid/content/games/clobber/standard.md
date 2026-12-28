---
playable: true
title: Clobber
slug: clobber
board: "5×6 (any rectangle)"
players: "2"
parent: square-grid
win: "The last player able to move wins: a player who cannot move on their turn loses"
special: "Every square starts with a stone, coloured to match its square. A move picks up one of your stones and puts it on an orthogonally adjacent enemy stone, which is removed. There is no other kind of move."
engine:
  topology:
    type: grid
    rows: 5
    cols: 6
  render:
    cellSize: 48
  pieces:
    set: playstrategy-go-classic
    fenMap:
      S: wS
      s: bS
  players: [white, black]
  # Every square holds a stone of its own colour: white on the light squares.
  setup: "SsSsSs/sSsSsS/SsSsSs/sSsSsS/SsSsSs"
  vocabulary:
    stone:
      symbols:
        0: S
        1: s
  plugins:
    square-grid:
      # No King, so nothing is in check; a player who cannot move loses.
      noCheck: true
      stalemateMeaning: loss
      castling: false
      enPassant: false
      pieces:
        # A stone moves only by clobbering: onto an orthogonally adjacent
        # enemy stone, which is removed. There is no move to an empty square.
        stone:
          type: divergent
          divergent:
            capture: { type: leaper, offsets: [[-1, 0], [1, 0], [0, -1], [0, 1]] }
---

## Clobber

Clobber was invented in 2001 by the combinatorial game theorists Michael H. Albert, J. P. Grossman and Richard J. Nowakowski at the Games-at-Dal conference in Halifax, Nova Scotia, and introduced at the 2002 Dagstuhl seminar on combinatorial game theory, where it was played on a 5×6 board. It is easy to learn and has been an event at the Computer Olympiad since 2005.

### Equipment

- A rectangular board of squares, chequered in two colours. Any size will do: 5×6 is the usual size for people, 6×7 shows every feature of the game, and computers play on 10×10.
- One white or black stone for every square.

### Setup

Every square holds a stone of the same colour as the square: white stones on the white squares, black stones on the black squares. The colours of the stones therefore alternate along every row and column.

{{svg:clobber-board.svg "Clobber — starting position (5×6)"}}

### Play

White moves first, and the players then take turns.

On your turn you must **clobber**: pick up one of your own stones and move it onto a square directly next to it, horizontally or vertically, that holds one of your opponent's stones. The opponent's stone is removed from the game and your stone takes its place. Diagonal moves are not allowed, and there is no move onto an empty square.

Every move removes one stone, so the board empties as the game goes on and the stones break up into separate groups.

### Winning

The game ends when the player whose turn it is cannot move, because none of their stones is next to an enemy stone. That player loses: **the last player to move wins**. There are no draws.

### Variants

- **Other boards:** Clobber can be played on a rectangle of any size, and the inventors note that its rules apply on any network of points joined by lines.
- **Cannibal Clobber** (Ingo Althöfer, 2003): a stone may clobber a stone of its own colour as well as an enemy one.
- **Other starting positions:** the stones need not start in alternating colours.

### Attribution

Michael H. Albert, J. P. Grossman and Richard J. Nowakowski, 2001; BoardGameGeek lists its publisher as public domain. Rules from M. H. Albert, J. P. Grossman, R. J. Nowakowski and D. Wolfe, "An Introduction to Clobber", *INTEGERS: Electronic Journal of Combinatorial Number Theory* 5(2) (2005), #A01; Ivars Peterson, "Getting Clobbered", *Science News*, 24 April 2002; Ingo Althöfer, "Computer Olympiad 2011: The Clobber Competition"; and Wikipedia's *Clobber*.
