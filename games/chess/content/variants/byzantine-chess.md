---
title: "Byzantine Chess"
slug: byzantine-chess
board: "Circular (4 rings × 16 files)"
players: "2"
parent: chess
win: "Checkmate, stalemate the opponent, or bare the opponent's King"
special: "Played on a circular board of 4 concentric rings and 16 files (64 squares). Uses Shatranj piece movements: Bishops leap two diagonal squares, Queens move one diagonal square. Stalemate is a win. Baring the opponent's King wins unless the opponent can bare back immediately."
playable: true
disputed:
  - feature: "Two friendly pawns blocking each other"
    readings:
      - source: "Wikipedia, Circular chess (historical rules)"
        says: "the opponent may remove both"
        describes: "the opponent may remove both pieces, which does not use the opponent's turn"
      - source: "Khalfine and Troyan, Computer analysis of the two versions of Byzantine chess (arXiv:math/0701598)"
        says: "both are lost at once"
        describes: "the player would immediately loose both pawns, without counting a move"
    engine: "both are lost at once"
    because: "Both sources remove the pair without a move being spent; they differ on whether the opponent may decline. The engine has no free action outside a move to offer that choice, so it follows the later reading, and an opponent who would rather keep the blockade (it can shut the owner's pieces in) loses that option."
engine:
  topology:
    type: grid
    rows: 4
    cols: 16
    wrap: files
  players: [white, black]
  # Drawn as the rings its source draws: row 1 of the setup is the outer ring,
  # the last row the inner (engine#27). Turned half round so that White, whose
  # army straddles the seam between files p and a, sits at the bottom.
  render:
    mode: annular
    rotation: 180
  setup: "KP4oqkp4OQ/BP4obbp4OB/NP4onnp4ON/RP4orrp4OR"
  vocabulary:
    pawn_down:
      symbols:
        0: O
        1: o
  pieces:
    # pawn_down is drawn as a pawn.
    fenMap: { O: wP, o: bP }
    drawnAs: { pawn_down: pawn }
  # Capturing every piece but the King wins, unless the bared side can bare
  # the other King on its very next move, which draws.
  bareKing: win
  castling: false
  enPassant: false
  doubleStep: false
  # "A player who stalemates the opponent wins the game": the stalemated side loses.
  stalemateMeaning: loss
  plugins:
    chess:
      # "two pawns of a player going in different directions may meet on
      # opposing squares, thus blocking each other ... the player would
      # immediately loose both pawns, without counting a move" (Khalfine and
      # Troyan).
      facingPairsRemoved: { pawn: [0, 1], pawn_down: [0, -1] }
      pieces:
      # Each side's pawns run round the ring in two groups, one each way, and
      # never turn: "Pawns can move clockwise and counterclockwise" (Khalfine
      # and Troyan, Computer analysis of the two versions of Byzantine chess).
      # A pawn's direction is its type, so a written position keeps it: P/p
      # advance towards later files, O/o (pawn_down) towards earlier ones. One
      # step forward along the ring; a capture one step diagonally forward.
      pawn:
        divergent:
          move: { type: leaper, offsets: [[0, 1]] }
          capture: { type: leaper, offsets: [[-1, 1], [1, 1]] }
      pawn_down:
        divergent:
          move: { type: leaper, offsets: [[0, -1]] }
          capture: { type: leaper, offsets: [[-1, -1], [1, -1]] }
        queen:
          type: leaper
          offsets: [[-1,-1],[-1,1],[1,-1],[1,1]]
        bishop:
          type: leaper
          offsets: [[-2,-2],[-2,2],[2,-2],[2,2]]
---

# Byzantine Chess

**Historical variant, approximately 10th century CE. Also called Round Chess.**

## Overview

{{svg:byzantine-chess-board.svg "Byzantine Chess — starting position"}}

Byzantine Chess is a Shatranj variant popular in 10th-century Byzantium (present-day Istanbul). It is played on a circular board of four concentric rings, each containing 16 squares, for 64 squares in total. The circular topology means file 16 (p) connects directly back to file 1 (a) around the ring.

## Board

The board consists of 4 rings (ranks) and 16 files (columns) arranged in a circle:
- **Rank 1**: innermost ring
- **Rank 4**: outermost ring
- **Files a–p**: 16 columns around the circumference; file p is adjacent to file a

## Setup

White occupies one side of the circle (files a and p), Black occupies the opposite side (files h and i). Each side has 10 pieces and 8 pawns.

**White**
- King: a4
- Queen: p4
- Rooks: a1, p1
- Bishops: a3, p3
- Knights: a2, p2
- Pawns (right-moving): b1, b2, b3, b4
- Pawns (left-moving): o1, o2, o3, o4

**Black**
- King: i4
- Queen: h4
- Rooks: h1, i1
- Bishops: h3, i3
- Knights: h2, i2
- Pawns (right-moving): g1, g2, g3, g4
- Pawns (left-moving): j1, j2, j3, j4

White pawns march toward Black's position; each player's pawns advance in one of two directions around the ring.

The `engine.setup` FEN encodes this ring-by-ring, highest ring (4, outermost) first down to ring 1 (innermost) — the same convention used by Toroidal Byzantine Chess's FEN in this hub.

## Pieces

Pieces move as in Shatranj, not FIDE chess:

**King**: moves one square in any direction, as in standard chess.

**Rook**: slides any number of squares orthogonally, as in standard chess.

**Knight**: jumps in an L-shape (2+1 squares), as in standard chess.

**Bishop (Elephant)**: jumps exactly two squares diagonally (the Alfil leap). Does not slide; leaps over intervening pieces. Colour-bound.

**Queen (General/Firzan)**: moves exactly one square diagonally. Much weaker than the FIDE Queen.

**Pawn**: advances one square forward along the ring (no double push from the starting position). Captures one square diagonally forward. **Pawns cannot promote.**

### Special Pawn Rule

On a circular board, the two sets of pawns march in opposite directions. Each pawn keeps the direction it started with: the group on files b and g advances towards later files, the group on files o and j towards earlier ones. A pawn moves one square forward along its ring and captures one square diagonally forward; there is no double step, no en passant and no promotion.

If two friendly pawns moving in opposite directions end up on mutually opposing squares, so that each blocks the other, both are removed at once. This costs no move. Sources word it differently: Wikipedia says the opponent "may remove both pieces, which does not use the opponent's turn"; Khalfine and Troyan say the player "would immediately loose both pawns, without counting a move". Removal is played as automatic.

## Rules

**Check and checkmate** apply as in standard chess: a player in check must escape; if they cannot, they lose.

**Stalemate is a win**: a player who stalemates the opponent wins the game.

**Bare King (bareing)**: a player who captures all of the opponent's non-King pieces wins. However, if the opponent can bare the other King on their very next move, the game is drawn instead.

*Sources: chessvariants.com/historic.dir/byzantine.html; Wikipedia, Circular chess (historical rules); A. Khalfine and E. Troyan, "Computer analysis of the two versions of Byzantine chess", arXiv:math/0701598.*
