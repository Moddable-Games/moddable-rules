---
playable: true
title: Vierschach
slug: vierschach
board: "cross-shaped, 160 squares (8×8 centre + four 3×8 extensions)"
players: "4"
parent: chess
win: Checkmate the last surviving enemy King
special: "Traditional German 4-player chess invented by Dr. G. Arthur Lutze (1813–1870). Cross-shaped 160-square board. Two teams of two, allied armies placed side by side. Standard FIDE movement. First enemy King may be captured normally; second enemy King must be checkmated."
engine:
  topology:
    type: grid
    rows: 14
    cols: 14
    voids: [[0,0],[0,1],[0,2],[0,11],[0,12],[0,13],[1,0],[1,1],[1,2],[1,11],[1,12],[1,13],[2,0],[2,1],[2,2],[2,11],[2,12],[2,13],[11,0],[11,1],[11,2],[11,11],[11,12],[11,13],[12,0],[12,1],[12,2],[12,11],[12,12],[12,13],[13,0],[13,1],[13,2],[13,11],[13,12],[13,13]]
  players: [red, yellow, green, blue]
  pieces:
    set: mce-4player
  vocabulary:
    king:
      symbols: { 0: rK, 1: yK, 2: gK, 3: bK }
    queen:
      symbols: { 0: rQ, 1: yQ, 2: gQ, 3: bQ }
    rook:
      symbols: { 0: rR, 1: yR, 2: gR, 3: bR }
    bishop:
      symbols: { 0: rB, 1: yB, 2: gB, 3: bB }
    knight:
      symbols: { 0: rN, 1: yN, 2: gN, 3: bN }
    pawn:
      symbols: { 0: rP, 1: yP, 2: gP, 3: bP }
  render:
    seatTurns: [0, "1/2", "1/4", "3/4"]
    cellSize: 24
    zones:
      voids: [[0,0],[0,1],[0,2],[0,11],[0,12],[0,13],[1,0],[1,1],[1,2],[1,11],[1,12],[1,13],[2,0],[2,1],[2,2],[2,11],[2,12],[2,13],[11,0],[11,1],[11,2],[11,11],[11,12],[11,13],[12,0],[12,1],[12,2],[12,11],[12,12],[12,13],[13,0],[13,1],[13,2],[13,11],[13,12],[13,13]]
  # Jörg Knappen, chessvariants.com/multiplayer.dir/vierschach.html, after
  # Müller-Alfeld, from a capture of the page 2026-12-04. South is White A
  # (red), North Black A (yellow), East Black B (green), West White B (blue).
  # "Black queens are on black fields, white queens on white fields": South's
  # back rank is R N B K Q B N R, West's (top to bottom) R N B Q K B N R.
  setup: "3,yR,yN,yB,yK,yQ,yB,yN,yR,3/3,yP,yP,yP,yP,yP,yP,yP,yP,3/14/bR,bP,10,gP,gR/bN,bP,10,gP,gN/bB,bP,10,gP,gB/bQ,bP,10,gP,gQ/bK,bP,10,gP,gK/bB,bP,10,gP,gB/bN,bP,10,gP,gN/bR,bP,10,gP,gR/14/3,rP,rP,rP,rP,rP,rP,rP,rP,3/3,rR,rN,rB,rK,rQ,rB,rN,rR,3"
  # "The Batting Order: White A -- Black A -- White B -- Black B"
  turnOrder:
    cycle: [0, 1, 3, 2]
  plugins:
    chess:
      playerCount: 4
      advancement:
        0: [-1, 0]
        1: [1, 0]
        2: [0, -1]
        3: [0, 1]
      # Allied armies side by side: White A and White B, Black A and Black B.
      teams: [[0, 3], [1, 2]]
      # "To checkmate the second King of the other team (the first King can
      # just be captured like any other piece). ... If one King of a team is
      # captured, the remaining forces keep on playing until the allied King
      # is also taken."
      teamRoyal: last
      # "White A pawn on l2, Black B pawn on m4. 1. l2-l4 ... m4xl3 ep": the
      # chance to take en passant lasts until the pushing army moves again.
      enPassantLasts: round
      # "Castling: Allowed in both directions." Each army's back rank as board
      # cells (row x 14 + column): South, North, East, West. The King goes two
      # squares toward the Rook and the Rook lands on the square it crossed.
      castlingRank:
        - [185, 186, 187, 188, 189, 190, 191, 192]
        - [3, 4, 5, 6, 7, 8, 9, 10]
        - [55, 69, 83, 97, 111, 125, 139, 153]
        - [42, 56, 70, 84, 98, 112, 126, 140]
      # "Pawns promote on the following fields (here for White A) a11, b11,
      # c11, m11, n11, o11; d14--h14": the far edge of each file. The page's
      # "d14--h14" is read as the whole far rank d14 to l14, or a pawn on the
      # i, k or l file would reach the edge and never promote.
      promotionRegion: farEdge
      regions:
        farEdge:
          cells:
            - [[3, 0], [3, 1], [3, 2], [3, 11], [3, 12], [3, 13], [0, 3], [0, 4], [0, 5], [0, 6], [0, 7], [0, 8], [0, 9], [0, 10]]
            - [[10, 0], [10, 1], [10, 2], [10, 11], [10, 12], [10, 13], [13, 3], [13, 4], [13, 5], [13, 6], [13, 7], [13, 8], [13, 9], [13, 10]]
            - [[0, 3], [1, 3], [2, 3], [11, 3], [12, 3], [13, 3], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0]]
            - [[0, 10], [1, 10], [2, 10], [11, 10], [12, 10], [13, 10], [3, 13], [4, 13], [5, 13], [6, 13], [7, 13], [8, 13], [9, 13], [10, 13]]
---

## Vierschach

{{svg:vierschach-board.svg "Vierschach — starting position"}}

Vierschach (German: "Four Chess", also Viererschach) is a traditional German 4-player chess variant invented by Dr. G. Arthur Lutze (1813–1870) and documented by Theodor Müller-Alfeld. It was widely played in the 19th century and is one of the most historically established 4-player chess forms.

### The Board

A standard 8×8 chessboard is extended on each side by a 3×8 strip, creating a cross-shaped (+) board with **160 playable squares**. The overall bounding box is 14×14, with the four 3×3 corner sections off the board.

### Players and Teams

Four players:
- **South — White A** (back rank at bottom)
- **West — White B** (back rank at left)
- **North — Black A** (back rank at top)
- **East — Black B** (back rank at right)

**Teams:** White A + White B vs Black A + Black B. Crucially, allied armies are placed **side by side** (adjacent sides of the board), not opposite each other.

**Turn order:** White A → Black A → White B → Black B (alternating teams).

### Starting Position

Each player commands a complete FIDE chess army (King, Queen, 2 Rooks, 2 Bishops, 2 Knights, 8 Pawns).

**South (White A) — back rank left to right:** Rook · Knight · Bishop · King · Queen · Bishop · Knight · Rook, then Pawns on rank above.

**North (Black A) — back rank left to right:** rook · knight · bishop · king · queen · bishop · knight · rook, then Pawns on rank below.

**West (White B) — back rank top to bottom (leftmost column):** Rook · Knight · Bishop · Queen · King · Bishop · Knight · Rook, then Pawns in the next column.

**East (Black B) —** mirror of West in the right extension.

Queens start on their own color (black queens on black squares, white queens on white squares).

### Rules

All standard FIDE piece movement applies.

**En passant from the side:** En passant captures work in all directions, and the chance lasts until the army that pushed moves again. Example: if White A has a Pawn on l2 and Black B has a Pawn on m4, after 1. l2–l4 Black B may play m4×l3 e.p.

**Castling:** Allowed in both directions. Players generally prefer to castle toward their allied side.

**Pawn promotion (White A):** Pawns promote when they reach squares a11, b11, c11, m11, n11, o11 (the side-wing ranks of North's territory) or d14–h14 (North's back rank). The page writes d14–h14; this site reads it as the whole of North's back rank, d14 to l14, since a Pawn on the i, k or l file would otherwise reach the far edge and never promote.

**Elimination:** If one King of a team is captured (which can happen normally, like any piece), the surviving forces of the captured King's team continue playing to support their remaining allied King. While both Kings of a team stand, neither is in check. An army with no King and no legal move sits out its turns.

### Win Condition

**Checkmate the last surviving enemy King.** The first enemy King may be captured at any point like a normal piece. The second (surviving) enemy King must be **checkmated** — not just captured — to win the game.

### Attribution

Invented by Dr. G. Arthur Lutze (1813–1870). Documented by Theodor Müller-Alfeld and Heinz Machatscheck. Rules documented from chessvariants.com/multiplayer.dir/vierschach.html (Jörg Knappen, 2002), checked from a capture of the page 2026-12-04.
