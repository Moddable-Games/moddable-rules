---
playable: true
title: Nackgammon
slug: nackgammon
board: "24-point board"
players: "2"
parent: backgammon
order: 7
win: Bear off all 15 pieces before your opponent
special: "2 checkers placed on the 23-point, taken from the 6-point and midpoint, create a slower, more complex opening than standard Backgammon."
engine:
  topology:
    type: track
    positions: 24
  players: [white, black]
  plugins:
    backgammon:
      doublingCube: true
  # bkgm.com/variants/Nackgammon.html: "two checkers on the opponent's one-point,
  # two on the opponent's two-point, four on the opponent's twelve point, three
  # on the eight-point, and four on the six point."
  setup: "0:2W,1:2W,5:4B,7:3B,11:4W,12:4B,16:3W,18:4W,22:2B,23:2B"
---

## Nackgammon

A standard Backgammon variant designed by Nick Ballard in the 1990s. Two checkers, one each from the 6-point and the midpoint, are moved to each player's 23-point (2-point from the opponent's perspective), creating a starting position with more contact and a longer middlegame. The opening is significantly slower than standard Backgammon, producing richer strategic positions. Popular among experienced players who find the standard opening too tactical and too dependent on early dice.


{{svg:nackgammon-board.svg "Nackgammon — starting position"}}
### Components

| Item | Qty | Notes |
|------|-----|-------|
| **Board** | 1 | 24-point board |
| **Checkers** | 30 | 15 per player |
| **Dice** | 4 | 2 per player |
| **Doubling cube** | 1 | Standard use |

### Setup

**Modified starting position:**

- 2 checkers on each player's 24-point (same as standard)
- 2 checkers on each player's **23-point** (new)
- 4 checkers on each player's 13-point (one fewer than standard)
- 3 checkers on each player's 8-point (same as standard)
- 4 checkers on each player's 6-point (one fewer than standard)

The net effect: one checker each from the 6-point and the midpoint moves to the 23-point, so each player starts with four back checkers rather than two. Source: bkgm.com/variants/Nackgammon.html.

### Rules

All standard Backgammon rules apply. The only difference is the starting position. Hitting, the bar, re-entry, bearing off, and the doubling cube all function identically.

### Differences in Play

The 23-point blots are immediately vulnerable to being hit by any opponent 1-die roll from the 24-point. Protecting these checkers or sacrificing them for tempo is the first strategic decision of the game.

The reduced midpoint (3 checkers instead of 5) makes building a strong prime more difficult in the early game.

### Winning

First player to bear off all 15 checkers wins. Gammon and backgammon scoring apply.

### Attribution

Nackgammon. Designed by Nick Ballard, USA, 1990s. Public domain rules. Source: Wikipedia (CC-BY-SA).
