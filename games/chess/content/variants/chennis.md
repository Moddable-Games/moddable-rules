---
playable: true
title: Chennis
slug: chennis
board: "7×7"
players: "2"
parent: chess
win: "Checkmate, or stalemate the opponent"
special: "Tennis-themed chess on a 7×7 board. Every piece but the King turns into its partner after each move, captured pieces drop back as either face, and each King keeps to its own court and the net. Designed by Couch Tomato, 2021."
engine:
  topology:
    type: grid
    rows: 7
    cols: 7
  players: [white, black]
  render:
    zones:
      cells:
        # The net, shared by both courts, and the sidelines no King may enter.
        - type: net
          at: [[3,1],[3,2],[3,3],[3,4],[3,5]]
        - type: sideline
          at: [[0,0],[1,0],[2,0],[3,0],[4,0],[5,0],[6,0],[0,6],[1,6],[2,6],[3,6],[4,6],[5,6],[6,6]]
  surface:
    colors:
      net: "#d8d0b0"
      net-stroke: "#a89f80"
      sideline: "#b8c8a8"
      sideline-stroke: "#8a9a7a"
  # pychess-variants variants.ini [chennis], identical in Fairy-Stockfish's
  # variants.ini (both checked 2026-12-04): startFen, with empty hands.
  setup: "1fkm3/1p1s3/7/7/7/3S1P1/3MKF1"
  # The Mayor "moves exactly like the king" and is not royal: the Prince.
  vocabulary:
    soldier: { symbols: { 0: S, 1: s } }
    prince: { symbols: { 0: M, 1: m } }
    ferz: { symbols: { 0: F, 1: f } }
    cannon: { symbols: { 0: C, 1: c } }
  pieces:
    set: mce-fairy-complete
    fenMap:
      S: wSoldier
      s: bSoldier
      M: wPrince
      m: bPrince
      C: wCannon
      c: bCannon
  plugins:
    chess:
      castling: false
      doubleStep: false
      enPassant: false
      # promotionPieceTypes = -: a Pawn on the far rank has already turned
      # into a Rook.
      promotionChoices: []
      # stalemateValue = loss.
      stalemateMeaning: loss
      # pieceDrops, capturesToHand, dropPromoted: "you can drop that piece onto
      # the board on any open square as either side of the piece".
      drops: true
      # promotedPieceType = p:r f:c s:b m:n with the whole board the promotion
      # region, mandatoryPiecePromotion and pieceDemotion: "after each move,
      # the piece changes to its counterpart piece".
      flip:
        pairs: [[rook, pawn], [bishop, soldier], [knight, prince], [cannon, ferz]]
        always: true
        drop: either
      regions:
        # mobilityRegionWhiteKing = b1-f4, mobilityRegionBlackKing = b4-f7:
        # each court with the net (rank 4), never the sidelines.
        court: { rows: [[3, 6], [0, 3]], cols: [1, 5] }
      pieces:
        king: { type: rider, dirs: all, maxSteps: 1, confine: court }
        # p:fmWfceF - "exactly as in chess ... the pawn does not have the two
        # step move".
        pawn:
          directional: true
          divergent:
            move: { type: leaper, offsets: [[-1, 0]] }
            capture: { type: leaper, offsets: [[-1, -1], [-1, 1]] }
        # "The Soldier moves one space forwards or one space sideways."
        soldier: { type: leaper, offsets: [[-1, 0], [0, -1], [0, 1]], directional: true }
        prince: { type: rider, dirs: all, maxSteps: 1 }
        ferz: { type: leaper, offsets: [[-1, -1], [-1, 1], [1, -1], [1, 1]] }
        # "moves like a rook ... but to capture, it needs to hop over an
        # intervening piece. This is the same as the cannon in Xiangqi."
        cannon:
          divergent:
            move: { type: rider, dirs: orthogonal }
            capture: { type: hopper, dirs: orthogonal, captureSlide: true }
---

## Chennis

{{svg:chennis-board.svg "Chennis — starting position"}}

Designed by Couch Tomato in 2021 as a variant of Kyoto Shogi for chess players: longer-range pieces on a larger board, and Kings held to their own side so that they can still be mated. The restrictions happened to make the board look like a tennis court, which gave the game its name.

### Flipping and Drops

Every piece other than the King has two sides. **After each move, the piece turns into its counterpart.** The four pairs are:

| Pair | One side | Other side |
|---|---|---|
| Rook – Pawn | Rook: any distance orthogonally | Pawn: one square forward, capturing one square diagonally forward; no two-step move |
| Bishop – Soldier | Bishop: any distance diagonally | Soldier: one square forward or one square sideways |
| Knight – Mayor | Knight: as in chess | Mayor: one square in any direction (a King that is not royal) |
| Cannon – Ferz | Cannon: as a Rook, but captures only by hopping over one piece (the Xiangqi Cannon) | Ferz: one square diagonally |

Each pair trades a diagonal attack for an orthogonal one. A captured piece goes into the capturer's hand. On a later turn it may be dropped onto any empty square **as either side** of its pair, in place of a move.

### The Court

The board is 7×7. Any piece but a King may go anywhere on it. The Kings are restricted:

- **White's court** (b1–f4) and **Black's court** (b4–f7) belong to one King each.
- **The net** is the five squares b4–f4, shared by both courts. Both Kings may stand there, and a King can be mated at the net.
- **The sidelines**, the a- and g-files, are closed to both Kings. A piece dropped there can attack a King that cannot answer it.

### Starting Position

```
7  . f k m . . .
6  . p . s . . .
5  . . . . . . .
4  . . . . . . .
3  . . . . . . .
2  . . . S . P .
1  . . . M K F .
   a b c d e f g
```

White moves first. Both hands start empty.

### Winning

- **Checkmate:** the King is in check and has no legal move.
- **Stalemate:** a player with no legal move loses.

### Attribution

Designed by Couch Tomato, 2021. Rules from pychess.org/variants/chennis and the variant's definition in pychess-variants' and Fairy-Stockfish's variants.ini (identical), checked 2026-12-04.
