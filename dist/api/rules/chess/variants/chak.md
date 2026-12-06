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