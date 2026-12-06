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