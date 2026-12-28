## Embassy Chess

Created by Kevin Hill in 2005 as an alternative to the then-patented Gothic Chess, for the BrainKing game server. Its official name is Modern Bird's Chess, after the similar Bird's Chess of 1874, and the name Embassy comes from saying the initials M.B.C. The setup is Christian Freeling's Grand Chess compressed into two ranks, and the extra pieces are named as they are in Grand Chess.

### Setup

**Board:** 10×8 (ten files, a to j; eight ranks).

{{svg:embassy-board.svg "Embassy Chess — starting position (10×8)"}}

**FEN:** `rnbqkmcbnr/pppppppppp/10/10/10/10/PPPPPPPPPP/RNBQKMCBNR w KQkq - 0 1`

**White, first rank (from the a-file):** Rook, Knight, Bishop, Queen, King, Marshall, Cardinal, Bishop, Knight, Rook. Ten Pawns on the second rank.

**Black** mirrors White on the eighth and seventh ranks, with each piece on the same file.

The usual chess setup is widened to ten files by putting the two new pieces between the King and the King's Bishop, and by adding two Pawns.

### Pieces

All the pieces of chess, plus two more for each player:
- **Marshall** (♖+♞): moves as a Rook or a Knight. Starts on the f-file.
- **Cardinal** (♗+♞): moves as a Bishop or a Knight. Starts on the g-file.

### Rules

Embassy Chess is played exactly like chess except as follows:
- **Promotion:** besides the pieces of chess, a Pawn may promote to a Marshall or a Cardinal.
- **Castling:** the usual conditions apply (neither King nor Rook has moved, the squares between them are empty, the King is not in check and does not pass through or land on an attacked square). The King moves to a square one or two squares away from one of the Rooks, and that Rook moves to the square beside the King on its other side. This gives four ways to castle:
  - King to **b1**, Rook a1 to c1
  - King to **c1**, Rook a1 to d1
  - King to **h1**, Rook j1 to g1
  - King to **i1**, Rook j1 to h1

  Black castles the same way on the eighth rank.

All other rules are those of chess: Pawns may advance two squares on their first move and capture en passant, and stalemate is a draw.

### Win Condition

Checkmate.

### Playing on the Engine

The engine offers castling to the b-file and the i-file only. Castling to the c-file or the h-file is legal over the board but cannot be played there yet.

### Attribution

Kevin Hill, 2005. Rules from "Embassy Chess" by Fergus Duniho on The Chess Variant Pages (chessvariants.com/large.dir/embassy.html, page created 11 April 2016).