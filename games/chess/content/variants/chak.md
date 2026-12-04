---
playable: true
title: Chak
slug: chak
board: "9×9"
players: "2"
parent: chess
win: "Checkmate, stalemate, or the Divine King on the enemy altar"
special: "Maya-themed chess on a 9×9 board. The King and Pawns promote on reaching the river, the middle rank, and may not go back behind it. The Divine King wins by reaching the enemy altar. Designed by Couch Tomato, 2021."
engine:
  topology:
    type: grid
    rows: 9
    cols: 9
  players: [white, black]
  render:
    cellSize: 38
    zones:
      cells:
        # The river is rank 5; pychess draws it, and each side's altar (e2,
        # e8). Two river types keep the board's checkering.
        - type: river-light
          at: [[4,0],[4,2],[4,4],[4,6],[4,8]]
        - type: river-dark
          at: [[4,1],[4,3],[4,5],[4,7]]
        - type: altar
          at: [[1,4],[7,4]]
  surface:
    colors:
      river-light: "#7ab4dd"
      river-light-stroke: "#5590b8"
      river-dark: "#4a90c8"
      river-dark-stroke: "#2a6a9a"
      altar: "#c8a050"
      altar-stroke: "#9a7a30"
  # pychess-variants variants.ini [chak], identical in Fairy-Stockfish's
  # variants.ini (both checked 2026-12-04): startFen.
  setup: "rvsqkjsvr/4o4/p1p1p1p1p/9/9/9/P1P1P1P1P/4O4/RVSJKQSVR"
  # The Serpent is "identical to the Chess Rook" and the Vulture "identical to
  # the Chess Knight", so they are those types here, under their own letters.
  vocabulary:
    knight: { symbols: { 0: V, 1: v } }
    shaman: { symbols: { 0: S, 1: s } }
    quetzal: { symbols: { 0: Q, 1: q } }
    jaguar: { symbols: { 0: J, 1: j } }
    offering: { symbols: { 0: O, 1: o } }
    warrior: { symbols: { 0: W, 1: w } }
    divineKing: { symbols: { 0: D, 1: d } }
  pieces:
    set: mce-fairy-complete
    # Each drawn as what it moves like: the Jaguar is a King and a Knight.
    fenMap:
      V: wN
      v: bN
      J: wW
      j: bW
      S: wShaman
      s: bShaman
      W: wWarrior
      w: bWarrior
      Q: wQuetzal
      q: bQuetzal
      O: wOffering
      o: bOffering
      D: wDivineKing
      d: bDivineKing
  plugins:
    chess:
      castling: false
      doubleStep: false
      enPassant: false
      # extinctionPieceTypes = kd, extinctionPseudoRoyal = true: the King, and
      # the Divine King it becomes, are what the game is lost by.
      alsoRoyal: [divineKing]
      # stalemateValue = loss: "A player with no legal moves loses".
      stalemateMeaning: loss
      # nMoveRule = 50: "A draw can be claimed if no capture has been made in
      # the last 50 moves."
      quietLimit: { plies: 100, resets: capture }
      regions:
        # promotionRegionWhite = *5 *6 *7 *8 *9, and Black's *5 to *1: the river
        # (rank 5) and everything beyond it. The same ranks are the
        # mobilityRegion of the Warrior and the Divine King.
        beyondRiver: { rows: [[0, 4], [4, 8]] }
        # flagRegionWhite = e8, flagRegionBlack = e2: the enemy altar.
        enemyAltar: { cells: [[[1, 4]], [[7, 4]]] }
      # flagPiece = d: the Divine King on the enemy altar wins. It is royal, so
      # it cannot arrive there in check.
      goal: { piece: divineKing, in: enemyAltar }
      # promotedPieceType = p:w k:d, mandatoryPiecePromotion = true.
      promotion:
        - piece: pawn
          in: beyondRiver
          to: [warrior]
        - piece: king
          in: beyondRiver
          to: [divineKing]
      pieces:
        # centaur: "a leaping movement going two spaces in one direction and
        # then one perpendicular ... or moving one step ... in any direction".
        jaguar: { betza: KN }
        # s:FvW - "one space diagonally or one space orthogonally forward or
        # backwards".
        shaman: { betza: FvW }
        # w:FvW, confined to its mobilityRegion.
        warrior: { betza: FvW, confine: beyondRiver }
        # q:pQ - "it can move any number of squares in any direction ...
        # However, it needs to hop over an intervening piece first to do so."
        quetzal: { type: hopper, dirs: all, moveSlide: true }
        # d:mQ2cQ2 - "moves up to two squares in any direction", and may not
        # go back behind the river.
        divineKing: { type: rider, dirs: all, maxSteps: 2, confine: beyondRiver }
        # immobile: "The Offering does not move or capture".
        offering: { type: leaper, offsets: [] }
        # p:fsmWfceF - "one square forward or one square sideways without
        # capturing. To capture, it attacks one of the two forward diagonal
        # squares."
        pawn:
          directional: true
          divergent:
            move: { type: leaper, offsets: [[-1, 0], [0, -1], [0, 1]] }
            capture: { type: leaper, offsets: [[-1, -1], [-1, 1]] }
---

## Chak

{{svg:chak-board.svg "Chak — starting position"}}

Designed by Couch Tomato, 2021, as an answer to what chess would have looked like had the Maya played it. It is played on a 9×9 board along a river. Its two wins are named for Maya words of war: checkmate (*Ch'ak*, decapitation) and altar mate (*Chuc-ah*, capture).

### Board

The board is 9×9, files a–i and ranks 1–9. White moves first. There are three special regions:

- **River:** the middle rank, rank 5. The King and Pawns promote on moving into it, and a promoted piece may never go back behind it: it is committed to the river and the enemy half for the rest of the game.
- **Temple:** the 3×3 region round each King's starting square (d1–f3 for White, d7–f9 for Black). It has no rule of its own.
- **Altar:** the centre of the temple, e2 for White and e8 for Black. Each side's Offering starts there.

### Pieces

| Piece | Letter | Movement |
|---|---|---|
| **King** (*Ajaw*) | K | One square in any direction. Promotes to the Divine King on reaching the river. |
| **Divine King** | D | Up to two squares in any direction, and may pass over attacked squares. May not go back behind the river. Royal, like the King. |
| **Jaguar** | J | A Knight's leap, or one square in any direction. |
| **Quetzal** | Q | Any distance in any of the eight directions, but only after hopping over one piece on the way, to move or to capture (a Janggi Cannon that also moves diagonally, and may hop a Quetzal). |
| **Serpent** | R | As the Rook. |
| **Vulture** | V | As the Knight. |
| **Shaman** | S | One square diagonally, or one square straight forward or back. |
| **Pawn** | P | One square forward or sideways, without capturing. Captures one square diagonally forward. Promotes to a Warrior on reaching the river. |
| **Warrior** | W | As the Shaman, and may not go back behind the river. |
| **Offering** | O | Never moves and never captures. It stays on its altar until captured. |

Promotion is compulsory.

### Starting Position

```
9  r v s q k j s v r
8  . . . . o . . . .
7  p . p . p . p . p
6  . . . . . . . . .
5  . . . . . . . . .     ← river
4  . . . . . . . . .
3  P . P . P . P . P
2  . . . . O . . . .
1  R V S J K Q S V R
   a b c d e f g h i
```

### Winning

- **Checkmate:** the King, or the Divine King, is in check and cannot escape.
- **Stalemate:** a player with no legal move loses.
- **Altar mate:** a Divine King that moves onto the opponent's altar, not into check, wins.

The game is drawn when the same position occurs three times, or when either player claims it after 50 moves with no capture.

### Attribution

Designed by Couch Tomato, 2021. Rules from pychess.org/variants/chak and the variant's definition in pychess-variants' and Fairy-Stockfish's variants.ini (identical), checked 2026-12-04.
