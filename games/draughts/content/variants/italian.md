---
title: Italian Draughts
playable: true
slug: italian
board: "8×8"
players: "2"
parent: draughts
order: 11
win: Capture or block all opponent pieces
special: "Men cannot capture kings. Strict capture priority: king captures first, then most pieces, then most kings."
engine:
  topology:
    type: grid
    rows: 8
    cols: 8
  players: [white, black]
  setup: "1b1b1b1b/b1b1b1b1/1b1b1b1b/8/8/w1w1w1w1/1w1w1w1w/w1w1w1w1"
  plugins:
    draughts:
      piecesPerPlayer: 12
      directions: "diagonal"
      manCapture: "forward"
      manMove: "forward"
      forcedCapture: true
      # Wikipedia (Italian draughts): the most pieces first; if tied, a king
      # must make the capture; then the most kings; then the earliest king.
      maximalCapture: true
      majorityPrefersKing: true
      captureTiebreaks: [mostKings, earliestKing]
      menCannotCaptureKings: true
      flyingKings: false
---

## Italian Draughts

Italy's national draughts variant with unique restrictions that protect kings and create a strict capture hierarchy. Men cannot capture kings at all, and when multiple captures are available, a complex priority system determines which must be taken. Governed by the Federazione Italiana Dama.

{{svg:italian-board.svg "Italian Draughts — starting position"}}

### Setup

**Board:** 8×8 checkered board, dark squares only. The board is oriented with a double corner (two dark squares) on each player's right side.

**Pieces:** 12 men per player on dark squares of the three nearest rows.

**First move:** White moves first.

### Rules

- **Men movement:** Men move diagonally forward only, one square at a time.
- **Men capture:** Men capture diagonally forward only by jumping. Men CANNOT capture backwards. Men CANNOT capture kings (only kings can capture kings).
- **Mandatory capture:** Captures are compulsory.
- **Capture priority (strict):** When multiple capture sequences are available, the player must follow this hierarchy:
  1. Choose the sequence capturing the most pieces.
  2. If tied, the capture must be made with a king rather than a man.
  3. If still tied, choose the sequence capturing the most kings.
  4. If still tied, choose the sequence that captures a king first.
- **Immediate removal:** Captured pieces are removed from the board immediately.

### King Promotion

- **Kings:** Kings move one square diagonally in any direction; they do not fly.
- **King capture:** Kings capture by jumping diagonally, forwards or backwards, over an adjacent opponent piece to the vacant square beyond.
- **Promotion rule:** A man reaching the back row is promoted. If it reaches the back row during a multi-jump, the sequence ends and it is promoted (no continued capture as king).

### Winning

A player wins when their opponent has no legal move: all pieces captured or all pieces blocked.

### Strategy

The "men cannot capture kings" rule makes kings enormously powerful in Italian Draughts. Promoting first is even more decisive here than in other variants. The strict capture priority can be exploited: sacrifice a king in a position where the opponent's king is forced to take it (by priority), opening up a decisive combination elsewhere.

### Attribution

Traditional variant. Public domain. Governed by the Federazione Italiana Dama (FID). Source: Wikipedia (CC-BY-SA).
