---
playable: true
title: Spartan Chess
slug: spartan
board: "8×8"
players: "2"
parent: chess
win: Checkmate
special: "Asymmetric: Persian (standard FIDE) vs. Spartan army with two Kings and unique pieces. Designed by Steven Streetman, 2010."
engine:
  topology:
    type: grid
    rows: 8
    cols: 8
  players: [white, black]
  # PyChess (pychess.org/variants/spartan) and Fairy-Stockfish's
  # spartan_variant(): "lgkcckwl/hhhhhhhh/8/8/8/8/PPPPPPPP/RNBQKBNR w KQ".
  setup: "lgkcckwl/hhhhhhhh/8/8/8/8/PPPPPPPP/RNBQKBNR"
  notation: algebraic
  vocabulary:
    lieutenant:
      symbols:
        0: L
        1: l
    warlord:
      symbols:
        0: W
        1: w
    general:
      symbols:
        0: G
        1: g
    captain:
      symbols:
        0: C
        1: c
    hoplite:
      symbols:
        0: H
        1: h
  # "There is no en passant" (PyChess); Fairy-Stockfish sets both sides'
  # en passant regions empty.
  enPassant: false
  plugins:
    chess:
      regions:
        # The Hoplites' own rank, where the two-square first move is allowed,
        # and the far rank, where they promote. Black's rows only.
        hopliteStart: { rows: [[1, 1], [1, 1]] }
        hopliteEnd: { rows: [[0, 0], [7, 7]] }
      # "upon reaching the 8th rank, a hoplite can promote to any Spartan
      # piece. For the Spartans, this also includes the king, but only if there
      # is only one remaining king in play" (PyChess); promotionLimit king 2
      # (Fairy-Stockfish).
      promotion:
        - piece: hoplite
          in: hopliteEnd
          to: [general, warlord, lieutenant, captain, king]
          limit: { king: 2 }
      # Black's pieces, written as Black sees them: forward is down the board.
      pieces:
        # "moves (but cannot capture) one step diagonally forwards and captures
        # forwards ... can move one OR two squares diagonally on its first move
        # ... it can hop over intervening pieces" (PyChess); fmFfcWimA
        # (Fairy-Stockfish).
        hoplite:
          type: positional
          cases:
            - in: hopliteStart
              move:
                divergent:
                  move: { type: leaper, offsets: [[1, -1], [1, 1], [2, -2], [2, 2]] }
                  capture: { type: leaper, offsets: [[1, 0]] }
            - move:
                divergent:
                  move: { type: leaper, offsets: [[1, -1], [1, 1]] }
                  capture: { type: leaper, offsets: [[1, 0]] }
        # "moves one or two squares in any direction diagonally" and "can move
        # (but not capture) one square sideways"; FAsmW.
        lieutenant:
          divergent:
            move: { type: leaper, offsets: [[-1, -1], [-1, 1], [1, -1], [1, 1], [-2, -2], [-2, 2], [2, -2], [2, 2], [0, -1], [0, 1]] }
            capture: { type: leaper, offsets: [[-1, -1], [-1, 1], [1, -1], [1, 1], [-2, -2], [-2, 2], [2, -2], [2, 2]] }
        # "moves one or two squares in any direction orthogonally"; WD.
        captain:
          type: leaper
          offsets: [[-1, 0], [1, 0], [0, -1], [0, 1], [-2, 0], [2, 0], [0, -2], [0, 2]]
        # "moves as a rook combined with a king"; DRAGON (Rook and Ferz).
        general:
          type: compose
          parts:
            - { type: rider, dirs: orthogonal }
            - { type: leaper, offsets: [[-1, -1], [-1, 1], [1, -1], [1, 1]] }
        # "moves as a bishop combined with a knight"; ARCHBISHOP.
        warlord:
          type: compose
          parts:
            - { type: rider, dirs: diagonal }
            - { type: leaper, offsets: knight }
published: true
---

## Spartan Chess

{{svg:spartan-board.svg "Spartan Chess — starting position"}}

Designed by Steven Streetman (2010). Spartan Chess is asymmetric: White commands a standard FIDE Persian army; Black commands a Spartan army with two Kings and a unique roster of pieces. The armies differ fundamentally in their check rules, pieces, and win conditions.

### The Two Armies

**Persian Army (White):** Standard FIDE. One King; standard checkmate and stalemate rules apply.

**Spartan Army (Black):** Two Kings; unique pieces; no standard Queen, Rook, Bishop, or Knight.

### Spartan Pieces

| Piece | Count | Movement |
|---|---|---|
| King | 2 | 1 square in any direction |
| General | 1 | Slides orthogonally as a Rook, or steps 1 square diagonally (Rook + King) |
| Warlord | 1 | Slides diagonally as a Bishop, or jumps as a Knight (Bishop + Knight) |
| Lieutenant | 2 | Moves 1 or 2 squares diagonally, jumping over a piece on the first; may also move (not capture) 1 square sideways |
| Captain | 2 | Moves 1 or 2 squares orthogonally, jumping over a piece on the first |
| Hoplite | 8 | Moves (not captures) 1 square diagonally forward; captures 1 square straight forward. On its first move it may instead move 2 squares diagonally forward, jumping over a piece between |

### Starting Positions

**White (Persian) — standard FIDE:**
```
1 ♖ ♘ ♗ ♕ ♔ ♗ ♘ ♖
2 ♙ ♙ ♙ ♙ ♙ ♙ ♙ ♙
```

**Black (Spartan):**
```
8 Lt Gn Kg Cp Cp Kg Wr Lt
7 Ho Ho Ho Ho Ho Ho Ho Ho
```
Rank 8 from a to h: Lieutenant, General, King, Captain, Captain, King, Warlord, Lieutenant.
Rank 7: 8 Hoplites. The Persians always move first.

### Check Rules — The Dual-King Mechanic

The Spartan check system differs from standard chess:

- **Both Spartan Kings must be attacked at once** ("duple check") before Black is in check. A single Spartan King under attack is not check, and that King may be captured.
- Black may not make a move that leaves both Kings attacked.
- Once one Spartan King has been captured, the other is under the standard check rules.

### Winning

White wins by capturing one Spartan King and checkmating the other, or by a duple check from which neither King can be removed. Black wins by checkmating the Persian King.

### Stalemate

As in orthodox chess: a stalemate is a draw, for either side.

### Promotion

A Persian Pawn reaching rank 8 promotes as in orthodox chess. A Hoplite reaching rank 1 promotes to any Spartan piece: General, Warlord, Lieutenant, Captain, or a King, but a King only while Black has a single King left.

### Castling and En Passant

White may castle under standard FIDE conditions. Black cannot castle. There is no en passant, for either side.

### Sources

PyChess, *Spartan* (pychess.org/variants/spartan); Fairy-Stockfish, `spartan_variant()` in src/variant.cpp, which cites chessvariants.com/rules/spartan-chess. Both agree on the setup and every piece. Designed by Steven Streetman, 2010.
