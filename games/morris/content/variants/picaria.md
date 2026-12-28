---
playable: true
title: "Picaria"
slug: picaria
board: "3×3 points with diagonals (9 points)"
players: "2"
parent: morris
order: 8
win: Form a three-in-a-row in any direction
special: "Pueblo three-in-a-row game. Place three pieces each, then move them one step along the lines; no jumping. The diagonals that join the midpoints of the sides set its board apart from Three Men's Morris."
engine:
  topology:
    type: graph
    structure: concentric-rings
    params:
      rings: 1
      midpoints: true
      # The two long diagonals through the centre, and the four short ones
      # joining the midpoints of the sides.
      diagonals: true
      midpointDiagonals: true
  render:
    canvasSize: 200
  players: [white, black]
  plugins:
    morris:
      # Three pieces each, placed and then stepped along the lines; a row of
      # three wins at once, while placing or moving.
      piecesPerPlayer: 3
      movement: adjacent
      winOnMill: true
      flying: false
      # The centre point is closed until each player has placed a piece.
      barred: { points: [n9], untilPlaced: 1 }
approximations:
  - feature: "A player who cannot move"
    source: "This page, Variations and house rules (from Wikipedia's Picaria)"
    says: "By agreement, a player who cannot move may be held to draw or to lose, and a position repeated three times may be a draw. Wikipedia lists these as house rules, not standard."
    engine: "A player with no move on their turn loses, as in every morris game the engine plays."
    because: "Neither source gives a standard rule, and the morris plugin has one ending for a blocked player."
disputed:
  - feature: "Whether the centre point is barred at the start"
    readings:
      - source: "https://en.wikipedia.org/wiki/Picaria, read 2026-12-23 (cites Simonds Mohr, The Games Treasury, 1993, p. 28)"
        says: "The center space (central intersection point) cannot be used until after each player drops their first piece"
        describes: "Neither player may place on the centre point with their first piece."
      - source: "mathcentral.uregina.ca/RR/database/RR.09.00/treptau1/game11.html, \"Games of Strategy: Picaria\", read 2026-12-23 (cites Zaslavsky, Math Games & Activities from around the World, 1998)"
        says: "The two players take turns placing one counter at a time on an empty space on the board"
        describes: "Any empty point may be used from the first placement; no restriction is stated."
    engine: "The center space (central intersection point) cannot be used until after each player drops their first piece"
    because: "Wikipedia gives the rule outright and cites a printed source for it; the mathcentral page is silent rather than contrary. This is the reading the engine plays."
---

## Picaria

Picaria is a two-player alignment game of the Zuni or Pueblo peoples of the American Southwest (the mathcentral page names the Pueblo Nation of New Mexico). Its name sounds like a Spanish word for "little stone", and it may have been adapted from a similar game played in Spain. It is related to tic-tac-toe, and more closely to Three Men's Morris and Nine Holes, because the pieces can move to make the line.

### Board

A square of 3×3 points. Three horizontal lines form the rows and three vertical lines the columns. Two diagonal lines join the opposite corners, and four more diagonal lines join the midpoints of the sides. Those four extra diagonals are what make a Picaria board different from the boards of Tapatan or Achi. Pieces are played on the points where the lines cross.

{{svg:picaria-board.svg "Picaria — the 9-point board"}}

A larger version adds four more points, where the four short diagonals cross the two long ones, for 13 points in all. The rules are the same.

### Pieces

Three pieces each, in two colours. Any two distinguishable sets of counters will do.

### Play

The board starts empty. The players decide who plays which colour and who starts.

1. **Placing:** the players take turns placing one of their pieces on an empty point. The centre point may not be used until each player has placed their first piece. No piece moves until all six have been placed.
2. **Moving:** the players then take turns moving one of their pieces along a line to the next empty point, in any direction. Pieces may not jump, and nothing is captured.

### Winning

The first player to make a row of three of their own pieces, horizontally, vertically or diagonally, wins. A row made while placing counts as well as one made while moving.

### Variations and house rules

- The centre point may instead stay barred until all six pieces have been placed (Wikipedia).
- The mathcentral page states no restriction on the centre point at all.
- By agreement, a player who cannot move may be held to draw or to lose, and a position repeated three times may be a draw. Wikipedia lists these as house rules, not standard.

### Attribution

Traditional, Zuni or Pueblo. Public domain. Rules from Wikipedia's *Picaria* (citing Merilyn Simonds Mohr, *The Games Treasury*, 1993, p. 28) and "Games of Strategy: Picaria" on Math Central, University of Regina (citing Claudia Zaslavsky, *Math Games & Activities from around the World*, 1998).
