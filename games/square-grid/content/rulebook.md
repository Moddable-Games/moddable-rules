---
title: "Square Grid & Counters"
short_title: "Square Grid"
version: "0.1.0"
slug: "square-grid"
players: "2"
duration: "10–30 min"
age: "8+"
tagline: "Games for a board of squares, any size, and a handful of counters"
type: "component"
status: "live"
updated: "2026-12-23"
published: true
hub_type: component
how_to_play: "A board ruled into squares and two colours of counters (draughts men, Go stones or coins all serve) play a family of modern abstract games: Clobber, where every move captures and the last player able to move wins, Three Musketeers, where three pieces face twenty-two, and Fox and Hounds, where four hounds pen in a fox."
mechanics: [abstract-strategy, capture, grid]
complexity: simple
related: [draughts, go, chess]
theme:
  surface: light
  tint: neutral
  texture: none
  cover: minimal
  typography: classical
  accent: teal
engine:
  topology:
    type: grid
  surface: wood-classic
  pieces:
    set: playstrategy-go-classic
  players: [white, black]
  # Pieces that move or capture one square orthogonally, with no King and no
  # check, are what the chess plugin already reads, so it plays these games
  # with the declarations in each game's page.
  plugin: chess
---

<div class="section">

## Square Grid & Counters

Games played on a board ruled into squares, with plain counters standing on the squares. Neither the size of the board nor the look of the pieces matters: a draughts or chess board, a sheet of squared paper, draughts men, Go stones or coins all serve, as long as the two sides can be told apart.

Games played on the points where lines cross (Go, Morris, Fox and Geese) have hubs of their own, as does chess, whose pieces each move differently.

| Property | Value |
|---|---|
| Board | Squares in rows and columns; the size depends on the game |
| Pieces | Counters in two colours, or two kinds of token |
| Chequered board | Useful, but needed only where a game says so |

## Games

| Game | Board | Pieces | Description |
|---|---|---|---|
| [Clobber](games/clobber/) | 5×6 or larger, chequered | One stone on every square | Every move captures an adjacent enemy stone; the last player able to move wins. |
| [Three Musketeers](games/three-musketeers/) | 5×5 | 3 musketeers against 22 enemies | The musketeers must capture on every move; the enemies win by forcing all three into one row or column. |
| [Fox and Hounds](games/fox-and-hounds/) | 8×8, dark squares | 1 fox against 4 hounds | The fox steps diagonally either way, the hounds only forward; the fox wins by breaking through, the hounds by trapping it. |

</div>
