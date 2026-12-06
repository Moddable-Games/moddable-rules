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