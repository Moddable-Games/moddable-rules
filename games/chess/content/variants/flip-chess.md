---
title: Flip Chess
slug: flip-chess
board: "38 squares (7×6 without corners)"
players: "2"
parent: chess
win: "Checkmate; a bare King loses"
special: "Chess variant on a 38-square board (7x6 without its corners), created by John William Brown, author of Meta-Chess, as an entry in Hans Bodlaender's 38-challenge (chessvariants.com/38.dir/flip.html, page created 1998-01-05). Every piece but the King is a two-sided counter: Bishop/Rook, Fers/Knight, Pawn/Berlin Pawn. A piece may flip over at the end of its move, or as a move in itself. Pawns promote to Princes (a non-royal King) on the last rank. A bare King loses. A companion Flip Shogi adds drops of captured pieces."
playable: true
engine:
  # The board array on the Chess Variant Pages (38.dir/flip.html, read from a
  # capture of the page 2026-12-04): seven files by six ranks, the four corners
  # missing, 42 - 4 = 38 squares. Each side's King on the middle file, "B/R F/N
  # K F/N B/R" behind "P/XP" on files b to f; "The initials to the left of each
  # slash specify the piece that will be turned up at the start of the game."
  topology:
    type: grid
    rows: 6
    cols: 7
    voids: [[0, 0], [0, 6], [5, 0], [5, 6]]
  players: [white, black]
  render:
    zones:
      voids: [[0, 0], [0, 6], [5, 0], [5, 6]]
  setup: "1bfkfb1/1ppppp1/7/7/1PPPPP1/1BFKFB1"
  notation: algebraic
  vocabulary:
    ferz:
      symbols: { 0: F, 1: f }
    berolina:
      symbols: { 0: X, 1: x }
    prince:
      symbols: { 0: S, 1: s }
  pieces:
    fenMap: { X: wBerolinaPawn, x: bBerolinaPawn, S: wPrince, s: bPrince }
  # "A bare King loses."
  bareKing: win
  # The page names no castling, and the array starts with no Rook face up.
  castling: false
  plugins:
    chess:
      # "Non-King pieces may flip over at the close of their moves (or as a move
      # in itself) and become their alternate-side piece." The pairs are the
      # board array's: B/R, F/N, P/XP. The Prince's counter is blank on its
      # back (the page's piece patterns), so it never flips.
      flip:
        pairs: [[bishop, rook], [ferz, knight], [pawn, berolina]]
        inPlace: true
      # "Pawns promote to Princes on the last rank", both kinds of pawn.
      regions:
        lastRank: { rows: [[0, 0], [5, 5]] }
      promotionChoices: [prince]
      promotion:
        - piece: berolina
          in: lastRank
          to: [prince]
      pieces:
        # "The Fers (F) moves one square diagonaly."
        ferz:
          type: leaper
          offsets: [[-1, -1], [-1, 1], [1, -1], [1, 1]]
        # "The Berlin Pawn (XP) moves to either forward-diagonal square, without
        # capturing, or to the forward-most square, only to capture." Written
        # for White; Black's is the mirror.
        berolina:
          directional: true
          divergent:
            move: { type: leaper, offsets: [[-1, -1], [-1, 1]] }
            capture: { type: leaper, offsets: [[-1, 0]] }
        # "The Prince (Pc) moves as the King but is not royal."
        prince:
          type: rider
          dirs: all
          maxSteps: 1
published: true
---

## Flip Chess

{{svg:flip-chess-board.svg "Flip Chess — starting position"}}

Flip Chess was created by John William Brown, author of *Meta-Chess*, with Thomas E. Havel as chess partner and collaborator, as an entry in Hans Bodlaender's contest for a chess variant on a board of 38 squares. Every piece except the King is a flat counter with a different piece on each face, and a piece may turn over. A companion game, Flip Shogi, uses the same board and pieces and adds drops.

### The Board

Seven files by six ranks with the four corner squares removed: 42 less 4 is 38 squares. Each side's back rank runs from b to f, and the King starts on the middle file, d.

### The Pieces

| Piece | Letter | Moves |
|---|---|---|
| Pawn | P | As in usual chess |
| Berlin Pawn | XP | To either forward-diagonal square, without capturing, or to the square straight ahead, only to capture |
| Fers | F | One square diagonally |
| Knight | N | As in usual chess |
| Bishop | B | As in usual chess |
| Rook | R | As in usual chess |
| King | K | As in usual chess |
| Prince | Pc | As the King, but not royal. Used only as a promotion piece |

The counters pair the pieces face to face: **Bishop/Rook**, **Fers/Knight** and **Pawn/Berlin Pawn**. The King and the Prince have nothing on their backs.

### Starting Position

| Rank | b | c | d | e | f |
|---|---|---|---|---|---|
| 6 | B/R | F/N | K | F/N | B/R |
| 5 | P/XP | P/XP | P/XP | P/XP | P/XP |
| 2 | P/XP | P/XP | P/XP | P/XP | P/XP |
| 1 | B/R | F/N | K | F/N | B/R |

Files a and g exist only on ranks 2 to 5. The piece named first is the face turned up at the start: Bishops, Fersen and Pawns.

### Rules

1. A piece other than the King may flip over at the end of its move, or flip as a move in itself, and becomes the piece on its other face.
2. Pawns promote to Princes on the last rank.
3. A bare King loses.

Otherwise the game is played as chess: a King is checkmated as usual.

### Flip Shogi

Rules 1 to 3 apply, and in addition: captured pieces may be dropped onto the board as one's own, a drop counts as a move, pieces may be dropped either side up, a piece may be dropped only to attack another piece, and pawn drops are limited to the first two ranks.

### Attribution

Flip Chess / Flip Shogi by John William Brown; Thomas E. Havel served as chess partner and collaborator. Text and images by John William Brown, converted to HTML by Hans Bodlaender. Source: chessvariants.com/38.dir/flip.html (created 1998-01-05, last modified 1999-01-15).
