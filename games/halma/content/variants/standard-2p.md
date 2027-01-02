---
playable: true
title: Standard 2-Player Halma
slug: standard-2p
board: "16×16"
players: "2"
parent: halma
order: 1
win: "Move all your pieces into the opponent's corner camp"
special: "Pieces may step or chain-hop in any direction. No capture. Once in the opponent's camp, pieces cannot leave."
approximations:
  - feature: "A player who never leaves their camp"
    source: "The page says the game 'continues until the entire camp is filled by the winner's pieces', so a player who never moves out holds the other's goal for ever. Wikipedia's Halma article records a variation 'some sites implement': 'a player automatically loses if they still have a piece in their start region after a certain number of moves (typically 30 for the 8×8 game, 50 for the 10×10 game)'. It gives no number for this board."
    engine: "An engine approximation, not a rule of the game: a player with a piece still in their starting camp after 100 of their own moves has lost. Wikipedia's figures come to about three moves per piece; 100 is about five for this game's 19 pieces: the engine's AI empties its camp in about 50."
engine:
  topology:
    type: grid
    rows: 16
    cols: 16
  players: [white, black]
  setup: "bbbbb11/bbbbb11/bbbbb11/bbb13/b15/16/16/16/16/16/16/15w/13www/11wwwww/11wwwww/11wwwww"
  plugins:
    halma:
      # Engine approximation (see approximations): a piece still in the starting camp after 100 moves loses.
      leaveCampBy: 100
      # White starts in the bottom-right camp, Black in the top-left, and each
      # races to the other's.
      start:
        - [[15,15],[15,14],[15,13],[15,12],[15,11],[14,15],[14,14],[14,13],[14,12],[14,11],[13,15],[13,14],[13,13],[13,12],[13,11],[12,15],[12,14],[12,13],[11,15]]
        - [[0,0],[0,1],[0,2],[0,3],[0,4],[1,0],[1,1],[1,2],[1,3],[1,4],[2,0],[2,1],[2,2],[2,3],[2,4],[3,0],[3,1],[3,2],[4,0]]
      goals:
        - [[0,0],[0,1],[0,2],[0,3],[0,4],[1,0],[1,1],[1,2],[1,3],[1,4],[2,0],[2,1],[2,2],[2,3],[2,4],[3,0],[3,1],[3,2],[4,0]]
        - [[15,15],[15,14],[15,13],[15,12],[15,11],[14,15],[14,14],[14,13],[14,12],[14,11],[13,15],[13,14],[13,13],[13,12],[13,11],[12,15],[12,14],[12,13],[11,15]]
---

## Standard 2-Player Halma

Halma was invented in 1883 by George Howard Monks in Boston, and inspired other games such as Chinese Checkers.

{{svg:standard-2p-board.svg "Halma — 2-player starting position"}}

### Setup

**Board:** 16&times;16 checkered board, columns A&ndash;P (left to right), rows 1&ndash;16 (bottom to top).

**Pieces:** 19 pieces per player in two distinct colours.

**Camps:** Each player begins with all pieces filling their corner camp &mdash; a staircase-shaped triangular region in one corner of the board. The camps are in diagonally opposite corners.

Player 1 camp (bottom-right corner):

| Column | Rows occupied |
|---|---|
| P (16) | 1&ndash;5 |
| O (15) | 1&ndash;4 |
| N (14) | 1&ndash;4 |
| M (13) | 1&ndash;3 |
| L (12) | 1&ndash;3 |

Player 2 camp is the mirror image in the top-left corner (columns A&ndash;E, rows 12&ndash;16).

**First move:** Decide by mutual agreement or lot.

### Movement

On each turn a player moves one piece. A piece may:

- **Step:** Move to any adjacent square in any of the eight directions (orthogonal or diagonal), provided the destination is unoccupied.
- **Hop:** Jump over any adjacent piece &mdash; your own or your opponent's &mdash; to the vacant square immediately beyond it in the same direction. The hopped piece is not removed.
- **Chain hop:** After a hop, the same piece may continue hopping over further adjacent pieces in any direction, as many times as the player wishes. A player may stop a chain at any point.

A player must move on every turn. A piece may step or hop but not both in the same turn.

### Camp rule

Once a piece has entered the opponent's camp, it may not leave. A piece that would move out of the opponent's camp is not permitted to do so.

### Winning

The first player to fill the opponent's corner camp entirely with their own pieces wins.

If the opponent's camp is partially occupied by the opponent's own pieces that have not moved, those squares are still available targets; the game continues until the entire camp is filled by the winner's pieces.

### Attribution

Halma. Invented 1883, George Howard Monks, Boston. Public domain. Rules confirmed from Ludeme/Ludii (Maastricht University game research library) and Atvriders/cards-and-such halma-quiz (independent rules confirmation). Piece count independently confirmed by jeromydarling/heritage-parlor.
