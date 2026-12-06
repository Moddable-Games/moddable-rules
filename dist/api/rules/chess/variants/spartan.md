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