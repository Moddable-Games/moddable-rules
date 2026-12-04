---
playable: true
title: "Mansindam (Pantheon Tale)"
slug: mansindam
board: "9×9"
players: "2"
parent: chess
win: "Checkmate, Campmate, or Stalemate loss"
special: "9×9 board with Shogi-style drops and compulsory promotion in the enemy camp, where each piece gains a King's step. Fourteen piece types. Campmate wins, stalemate loses, and no position may occur a third time: there are no draws."
disputed:
  - feature: "A position occurring a third time"
    readings:
      - source: "https://www.pychess.org/variants/mansindam, checked 2026-12-04"
        says: "The repeating player loses"
        describes: "Neither White nor Black can repeat the same situation three times. Even if it is not repeated in succession, if the same situation is repeated twice in one game, no one can repeat the situation again. (A player who can no longer block or avoid a perpetual check due to the prohibiion of threefold repetition rule also loses.)"
      - source: "pychess-variants variants.ini [mansindam], checked 2026-12-04"
        says: "The repeating player loses"
        describes: "nFoldValue = win: the result for the side to move once the position has occurred three times, so the player whose move repeated it has lost."
      - source: "Fairy-Stockfish variants.ini [mansindam], checked 2026-12-04"
        says: "The repeating player wins"
        describes: "nFoldValue = loss: the side to move at the third occurrence loses, which hands the game to the player who repeated."
    engine: "The repeating player loses"
    because: "pychess's rules page and its own variants.ini agree; Fairy-Stockfish's copy is the only reading where repeating wins, and the page calls repetition prohibited."
engine:
  topology:
    type: grid
    rows: 9
    cols: 9
  players: [white, black]
  render:
    cellSize: 38
  # pychess-variants variants.ini [mansindam], the same in Fairy-Stockfish's
  # variants.ini: startFen.
  setup: "rnbakqcnm/9/ppppppppp/9/9/9/PPPPPPPPP/9/MNCQKABNR"
  # The Guard "moves one square orthogonally or diagonally" and is not royal:
  # the Prince, under its own letter.
  vocabulary:
    prince: { symbols: { 0: G, 1: g } }
    centaur: { symbols: { 0: E, 1: e } }
    archer: { symbols: { 0: H, 1: h } }
    tiger: { symbols: { 0: T, 1: t } }
    cardinal: { symbols: { 0: C, 1: c } }
    rhino: { symbols: { 0: I, 1: i } }
    marshal: { symbols: { 0: M, 1: m } }
    ship: { symbols: { 0: S, 1: s } }
    angel: { symbols: { 0: A, 1: a } }
  pieces:
    set: mce-fairy-complete
    # Each drawn as what it moves like: the Cardinal is the Archbishop, the
    # Marshal the Chancellor, the Angel the Amazon, the Centaur a King and a
    # Knight; a promoted piece is its base piece marked with the King's steps
    # it gains.
    fenMap:
      G: wPrince
      g: bPrince
      E: wW
      e: bW
      C: wA
      c: bA
      M: wC
      m: bC
      A: wM
      a: bM
      H: wArcher
      h: bArcher
      T: wTiger
      t: bTiger
      I: wRhino
      i: bRhino
      S: wShip
      s: bShip
  plugins:
    chess:
      castling: false
      doubleStep: false
      enPassant: false
      # stalemateValue = loss: "The player who can no longer move or drop
      # pieces loses."
      stalemateMeaning: loss
      # nMoveRule = 0: "There is no 50-move rule."
      quietLimit: { plies: 0 }
      repetition: { times: 3, repeater: loses }
      # pieceDrops, capturesToHand: "Pieces must always be dropped in their
      # pre-promotion state", and "If a promoted piece is captured by an
      # opponent, the piece returns to the state it was in before promotion."
      drops: true
      demotionMap: { prince: pawn, centaur: knight, archer: bishop, tiger: rook, rhino: cardinal, ship: marshal }
      # dropNoDoubled = p: "Two or more of your own unpromoted Pawns cannot be
      # placed on the same file." "Pawns cannot be dropped to the last (9th)
      # rank."
      dropNoDoubled: [pawn]
      pawnDropRanks: [1, 8]
      regions:
        # promotionRegionWhite = *7 *8 *9: "The 7th, 8th, and 9th ranks are
        # called the Enemy camp."
        camp: { rows: [[0, 2], [6, 8]] }
        # flagPiece = k, flagRegionWhite = *9: "The player whose King reaches
        # last rank first wins."
        lastRank: { rows: [[0, 0], [8, 8]] }
      goal: { piece: king, in: lastRank }
      # promotedPieceType = p:g n:e b:h r:t c:i m:s, mandatoryPiecePromotion:
      # "A piece is promoted when it moves to, from, or within the enemy camp.
      # Promotion is mandatory."
      promotion:
        - { piece: pawn, in: camp, leaving: true, to: [prince] }
        - { piece: knight, in: camp, leaving: true, to: [centaur] }
        - { piece: bishop, in: camp, leaving: true, to: [archer] }
        - { piece: rook, in: camp, leaving: true, to: [tiger] }
        - { piece: cardinal, in: camp, leaving: true, to: [rhino] }
        - { piece: marshal, in: camp, leaving: true, to: [ship] }
      pieces:
        # shogiPawn: "Moves one square orthogonally forward."
        pawn: { type: leaper, offsets: [[-1, 0]], directional: true }
        prince: { type: rider, dirs: all, maxSteps: 1 }
        centaur: { betza: KN }
        archer: { betza: BW }
        tiger: { betza: RF }
        cardinal: { betza: BN }
        rhino: { betza: BNW }
        marshal: { betza: RN }
        ship: { betza: RNF }
        angel: { betza: QN }
---

## Mansindam (Pantheon Tale)

{{svg:mansindam-board.svg "Mansindam — starting position"}}

A variant that combines Shogi's drops with strong chess pieces, and has no draws. Every piece but the Queen, the Angel and the King promotes, and a promoted piece gains the ability to move as a non-royal King.

### Pieces

| Piece | Letter | Moves | Promotes to |
|---|---|---|---|
| **Pawn** (Bo) | P | One square straight forward (fW) | Guard |
| **Guard** (Cho) | G | One square in any direction (WF) | — |
| **Knight** (Gi) | N | As the chess Knight, leaping (N) | Centaur |
| **Centaur** (Wi) | E | As a Knight or a Guard (WFN) | — |
| **Bishop** (Gak) | B | Any distance diagonally (B) | Archer |
| **Archer** (Ma) | H | As a Bishop or a Guard (BW) | — |
| **Rook** (Bang) | R | Any distance orthogonally (R) | Tiger |
| **Tiger** (Yong) | T | As a Rook or a Guard (RF) | — |
| **Cardinal** (Ye) | C | As a Bishop or a Knight (BN) | Rhino |
| **Rhino** (Seong) | I | As a Bishop, Knight or Guard (BNW) | — |
| **Marshal** (Su) | M | As a Rook or a Knight (RN) | Ship |
| **Ship** (Myeong) | S | As a Rook, Knight or Guard (RNF) | — |
| **Queen** (Bun) | Q | As a Bishop or a Rook (RB) | does not promote |
| **Angel** (Cheon) | A | As a Bishop, Rook or Knight (RBN) | does not promote |
| **King** (Ok) | K | One square in any direction (K) | does not promote |

Only the Knight jumps. There is no castling, no two-square Pawn advance and no en passant.

### Starting Position

```
9  r n b a k q c n m
8  . . . . . . . . .
7  p p p p p p p p p
6  . . . . . . . . .
5  . . . . . . . . .
4  . . . . . . . . .
3  P P P P P P P P P
2  . . . . . . . . .
1  M N C Q K A B N R
   a b c d e f g h i
```

White moves first.

### Promotion

Ranks 7–9 are White's **enemy camp**, and ranks 1–3 Black's. A piece is promoted when it moves **to, from or within** the enemy camp, and promotion is compulsory. A promoted piece stays promoted until it is captured.

### Drops

A captured piece goes into the capturer's hand, unpromoted. On a turn, instead of moving, a player may drop one piece from hand onto any empty square. It is always dropped unpromoted, even in the enemy camp, and promotes only when it next moves. A drop may give check or checkmate, including a Pawn drop.

- No player may have two unpromoted Pawns of their own on one file.
- A Pawn may not be dropped on the last (9th) rank.

### Winning

- **Checkmate.**
- **Campmate:** a King that reaches the last rank, on a square not attacked, wins.
- **Stalemate:** a player who cannot move or drop loses.
- **Repetition:** no player may make the same position occur a third time. A player who does, including by being unable to escape a perpetual check any other way, loses. (Fairy-Stockfish's definition reads the other way; see the dispute recorded above.)

There is no 50-move rule and no draw.

### Attribution

Rules from pychess.org/variants/mansindam and the variant's definition in pychess-variants' and Fairy-Stockfish's variants.ini, checked 2026-12-04.
