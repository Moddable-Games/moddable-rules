---
title: Toroidal Byzantine Chess
slug: toroidal-byzantine
board: "4-ring torus (4×16 circular board with radial wrap)"
players: "2"
parent: chess
win: Checkmate
special: "Byzantine Chess (historical Shatranj on a 4×16 circular board) combined with toroidal topology: the innermost ring connects to the outermost ring radially, in addition to the standard circular wrap along each ring. A piece sliding inward past ring 4 emerges from ring 1; a piece sliding outward past ring 1 emerges from ring 4. Invented by Anatoly Khalfine and Ernst Saperow, circa 1999–2001."
engine:
  topology:
    type: grid
    rows: 4
    cols: 16
    wrap: torus
  players: [white, black]
  # Drawn as the rings of the Byzantine board it is built on: row 1 of the
  # setup is the outer ring, the last row the inner (engine#27). The radial
  # join between the inner and outer rings is a rule, not drawn. Turned a
  # quarter so that White, on files c-f, sits at the bottom.
  render:
    mode: annular
    rotation: 270
  setup: "2OKQP4okqp2/2OBBP4obbp2/2ONNP4onnp2/2ORRP4orrp2"
  vocabulary:
    pawn_down:
      symbols:
        0: O
        1: o
  pieces:
    # pawn_down is drawn as a pawn.
    fenMap: { O: wP, o: bP }
    drawnAs: { pawn_down: pawn }
  notation: ring-position
  castling: false
  enPassant: false
  # "the same as in Byzantine Chess": no double step, and the pawns run round
  # the ring as Byzantine's do.
  doubleStep: false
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
playable: true
---

## Toroidal Byzantine Chess

Toroidal Byzantine Chess combines the historical **Byzantine Chess** board (four concentric rings of 16 squares each, 64 squares total) with **toroidal topology**: the innermost ring connects to the outermost ring radially. This creates a fully closed surface with no edges — a donut-shaped (torus) board in ring form.

Byzantine Chess itself descends from Shatranj (the form of chess that reached Europe from the Arabic world, differing from modern chess mainly in piece movement) and was played in Byzantium around 1000 CE on a circular board instead of a standard 8×8. Khalfine and Saperow built the toroidal version explicitly by analogy to the "Shape of Space" torus family documented on the same site (Karl Fischer's Torus Chess on a Standard Board and Alberto Monteiro's Chess in a Toroidal Board): join the edges of the circular Byzantine board the same way those variants join the edges of a square board, and a torus results, with the Byzantine piece rules unchanged. The source hedges on whether this exact combination was ever historically played ("perhaps... has been experienced in Constantinople"), but is confident about the modern formalisation: considered by several mathematicians, including the authors themselves, circa 1999–2001.

### Starting Position

{{svg:toroidal-byzantine-board.svg "Toroidal Byzantine Chess — starting position"}}

The source states piece rules are "the same as in Byzantine Chess," but the **setup differs** from plain Byzantine Chess. In ordinary Byzantine Chess, each army straddles the seam where file p meets file a; on the toroidal board that arrangement would put both Kings in mutual check immediately (the radial wrap removes the inner/outer edges that normally shield them). Instead, each army is placed in a contiguous 4-file block, positioned so that **only pawns are attacked** from the starting position.

Using the rectangular "unrolled" development of the ring board (4 rings as ranks 1–4, 16 positions as files a–p — the same convention as plain Byzantine Chess), confirmed against the source's interactive diagram:

**White** (files c–f):
- Rank 1: Rook (d1), Rook (e1); Pawns (c1, f1)
- Rank 2: Knight (d2), Knight (e2); Pawns (c2, f2)
- Rank 3: Bishop (d3), Bishop (e3); Pawns (c3, f3)
- Rank 4: King (d4), Queen (e4); Pawns (c4, f4)

**Black** (files k–n — the same pattern shifted 8 files around the ring):
- Rank 1: Rook (l1), Rook (m1); Pawns (k1, n1)
- Rank 2: Knight (l2), Knight (m2); Pawns (k2, n2)
- Rank 3: Bishop (l3), Bishop (m3); Pawns (k3, n3)
- Rank 4: King (l4), Queen (m4); Pawns (k4, n4)

Files a, b, g, h, i, j, o, p are empty at setup. The `engine.setup` FEN encodes this ring-by-ring, highest ring (4, outermost) first down to ring 1 (innermost) — the same rank-descending convention used by every other FEN in this hub (e.g. rank 8 first on a standard board) — run-length style: digits are empty-square counts, uppercase is White, lowercase is Black.

### Byzantine Chess Foundation

Piece movement follows Byzantine Chess (Shatranj-era rules), per the source's direct link to that page:

| Piece | Shatranj Name | Movement |
|---|---|---|
| King | Shah | 1 step in any direction |
| Queen | Fers | 1 step diagonally |
| Bishop | Fil | Leaps exactly 2 diagonally |
| Rook | Rukh | Slides orthogonally |
| Knight | Faras | Leaps as in modern chess |
| Pawn | Baidak | Moves 1 step along the ring toward opponent |

In standard Byzantine Chess, pieces travel around the rings continuously: ring position 16 connects to position 1 on the same ring.

Note: the source's own overview text loosely refers to a modern circular-board reconstruction of Byzantine Chess as "Circular Chess." This is almost certainly generic phrasing, not a claim that it is the same product as the separately-documented, unrelated "Circular Chess" already in this hub (David Reynolds, 1983, FIDE pieces, no ring-radial structure) — the two should not be conflated, but it's worth knowing the name collision exists in source material.

### Toroidal Addition

In Toroidal Byzantine Chess, the **radial edges** also wrap:

- A piece sliding inward past ring 1 (the innermost ring) emerges from ring 4 (the outermost ring) at the same angular position
- A piece sliding outward past ring 4 emerges from ring 1 at the same angular position
- Diagonal movement that crosses the radial boundary does so with the corresponding offset

This means there are truly no edges on the board — every ring is adjacent to two rings on both radial sides (ring 1 is adjacent to rings 2 and 4; ring 4 is adjacent to rings 3 and 1).

### Consequences for Pieces

**Rooks:** the source confirms a Rook on the toroidal board can travel either the long 16-cell circle (around a ring) or the short 4-cell circle (radially, in and out through the wrap) — it "feels itself quite well everywhere," unlike on the plain circular Byzantine board where radial movement is restricted at the inner and outer edges.

**Bishops (Fil):** the 2-step diagonal leap behaves normally within the ring structure; at the radial seam, the leap continues to the appropriate ring.

**Queen (Fers):** one step diagonally, as in Byzantine Chess — the toroidal wrap does not extend the Fers's range since it only ever moves one square.

**King:** has up to 8 neighbours in all positions (no corner or edge restrictions).

### Pawns

Pawns (Baidak) move "toward the opponent," one step at a time, along the ring: the armies face each other round the circle, not across it. As in Byzantine Chess, each side's pawns form two groups (files c and f for White, k and n for Black), each group advancing away from its own pieces towards the enemy, and never turning. A pawn captures one step diagonally forward, which may cross the radial wrap. There is no double step and no promotion. Two friendly pawns that meet head on are removed together, as in Byzantine Chess.

### Win Condition

Checkmate the opponent's Shah (King). Shatranj rules may also apply: stalemate = win; bare King = win (unless opponent can bare King on the next move, in which case it is a draw).

### Attribution

Toroidal Byzantine Chess invented by Anatoly Khalfine and Ernst Saperow, circa 1999–2001. Source: chessvariants.org/shape.dir/toroidalbyzantinechess.html, including its overview text and interactive setup diagram. Byzantine Chess foundation: chessvariants.com/historic.dir/byzantine.html.
