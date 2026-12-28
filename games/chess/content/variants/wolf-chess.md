---
playable: true
title: "Wolf Chess"
slug: wolf-chess
board: "8×10"
players: "2"
parent: chess
win: "Checkmate"
special: "Arno von Wilpert, 1943. Eight files and ten ranks, no knights at the start, and four new pieces: the Wolf (Rook + Knight), the Fox (Bishop + Knight), the Nightrider, and the Sergeant, a pawn that moves and captures one step straight or diagonally forward. A pawn may also promote to the Elephant (Queen + Nightrider). No castling."
engine:
  pieces:
    # The Wolf moves as the set's Chancellor and the Fox as its Archbishop;
    # the Nightrider, Sergeant and Elephant are lettered discs (mce-lettered).
    drawnAs: { wolf: chancellor, fox: archbishop }
    fenMap:
      W: wC
      w: bC
      F: wA
      f: bA
      H: wNightrider
      h: bNightrider
      S: wSergeant
      s: bSergeant
      E: wQueenNightrider
      e: bQueenNightrider
  topology:
    type: grid
    rows: 10
    cols: 8
  players: [white, black]
  render:
    cellSize: 40
  # Bodlaender's opening setup, from von Wilpert's 1943 booklet.
  setup: "khbbrfwq/pssppssp/1pp2pp1/8/8/8/8/1PP2PP1/PSSPPSSP/KHBBRFWQ"
  vocabulary:
    wolf:
      symbols:
        0: W
        1: w
    fox:
      symbols:
        0: F
        1: f
    nightrider:
      symbols:
        0: H
        1: h
    sergeant:
      symbols:
        0: S
        1: s
    elephant:
      symbols:
        0: E
        1: e
  plugins:
    chess:
      castling: false
      # "All pawns, also those starting on the third rank has the possibility
      # to make a double move when it has not been moved yet."
      pawnStartCells: setup
      promotionChoices: [queen, rook, bishop, knight, wolf, fox, nightrider, elephant]
      regions:
        # The sergeants' starting rank, which a sergeant leaves on its first
        # move and can never return to, as it only moves forward.
        sergeantStart: { rows: [[8, 8], [1, 1]] }
        lastRank: { rows: [[0, 0], [9, 9]] }
      promotion:
        - piece: sergeant
          in: lastRank
          to: [queen, rook, bishop, knight, wolf, fox, nightrider]
      pieces:
        wolf:
          type: compose
          parts: [rook, knight]
        fox:
          type: compose
          parts: [bishop, knight]
        nightrider:
          type: rider
          dirs: [[-2, -1], [-2, 1], [-1, -2], [-1, 2], [1, -2], [1, 2], [2, -1], [2, 1]]
        elephant:
          type: compose
          parts:
            - queen
            - { type: rider, dirs: [[-2, -1], [-2, 1], [-1, -2], [-1, 2], [1, -2], [1, 2], [2, -1], [2, 1]] }
        # One step straight or diagonally forward, moving or capturing; from its
        # starting rank it may instead go two steps straight or diagonally
        # forward through an empty square, without capturing.
        sergeant:
          directional: true
          type: positional
          cases:
            - in: sergeantStart
              move:
                divergent:
                  move: { type: rider, dirs: [[-1, 0], [-1, -1], [-1, 1]], maxSteps: 2 }
                  capture: { type: leaper, offsets: [[-1, 0], [-1, -1], [-1, 1]] }
            - move: { type: leaper, offsets: [[-1, 0], [-1, -1], [-1, 1]] }
approximations:
  - feature: "Taking a sergeant en passant"
    source: "Hans Bodlaender, Wolf chess (chessvariants.com), from von Wilpert's 1943 booklet"
    says: "Sergeants never take en-passant, but may be taken en-passant by pawns."
    engine: "A sergeant's double move cannot be taken en passant; pawns take pawns en passant as in chess."
    because: "The engine records en passant only for a pawn's double step."
  - feature: "A pawn's double move after a capture onto a starting square"
    source: "Hans Bodlaender, Wolf chess (chessvariants.com)"
    says: "All pawns, also those starting on the third rank has the possibility to make a double move when it has not been moved yet."
    engine: "A pawn may double-step from any square a pawn starts on, so one that captures onto another pawn's empty starting square could double-step from there."
    because: "The engine tracks starting squares, not whether a particular pawn has moved; the case needs a capture onto a vacated starting square of one's own pawns."
disputed:
  - feature: "Where the black Wolf and Fox start"
    readings:
      - source: "Hans Bodlaender, Wolf chess, chessvariants.com (Mark's capture 2026-12-28), from von Wilpert's 1943 booklet"
        says: "Black: ... Bishop: c10,d10; Rook: e10; Nightrider: b10; Fox: f10; Wolf: g10; Queen: h10; King: a10"
        describes: "Black's back rank mirrors White's file for file: Wolf g10, Fox f10."
      - source: "https://en.wikipedia.org/wiki/Wolf_chess, read 2026-12-28"
        says: "Wolves start on squares g1/b10; foxes start on f1/c10."
        describes: "Black's Wolf on b10 and Fox on c10, the position turned about the centre."
    engine: "Black: ... Bishop: c10,d10; Rook: e10; Nightrider: b10; Fox: f10; Wolf: g10; Queen: h10; King: a10"
    because: "Bodlaender works from a copy of the 1943 booklet and lists every square, and his diagram matches his list; Wikipedia's caption describes a diagram."
  - feature: "What a pawn and a sergeant may promote to"
    readings:
      - source: "Hans Bodlaender, Wolf chess, chessvariants.com (Mark's capture 2026-12-28)"
        says: "A pawn that reaches the last rank promotes to any of the pieces the sergeant can promote to (queen, rook, bishop, knight, wolf, fox, nightrider) or to an elephant."
        describes: "Pawns: queen, rook, bishop, knight, wolf, fox, nightrider or elephant. Sergeants: the same without the elephant."
      - source: "https://en.wikipedia.org/wiki/Wolf_chess, read 2026-12-28"
        says: "Pawns and sergeants promote on the last rank to: queen, wolf, fox, rook, bishop, or nightrider."
        describes: "Both the same six pieces: no knight and no elephant."
    engine: "A pawn that reaches the last rank promotes to any of the pieces the sergeant can promote to (queen, rook, bishop, knight, wolf, fox, nightrider) or to an elephant."
    because: "Bodlaender transcribes the booklet and names the elephant as the inventor's own 'monster'; Wikipedia gives no source for leaving it out."
---

## Wolf Chess

Wolf Chess (*Wolf-Schach*) was invented by Dr Arno von Wilpert in 1943. He described it in a sixteen-page booklet in German, French, Russian and English, and correspondence tournaments were organised by Joseph Boyer. It is played on a board of eight files and ten ranks. There are no knights in the opening position; instead each side has a Wolf, a Fox, a Nightrider and four Sergeants, and a pawn may promote to a fifth new piece, the Elephant.

{{svg:wolf-chess-board.svg "Wolf Chess — starting position"}}

### Setup

**Board:** 8 files (a–h) by 10 ranks.

**White:** King a1, Nightrider b1, Bishops c1 and d1, Rook e1, Fox f1, Wolf g1, Queen h1; Sergeants b2, c2, f2, g2; Pawns a2, d2, e2, h2, b3, c3, f3, g3.

**Black:** King a10, Nightrider b10, Bishops c10 and d10, Rook e10, Fox f10, Wolf g10, Queen h10; Sergeants b9, c9, f9, g9; Pawns a9, d9, e9, h9, b8, c8, f8, g8.

**FEN:** `khbbrfwq/pssppssp/1pp2pp1/8/8/8/8/1PP2PP1/PSSPPSSP/KHBBRFWQ w - - 0 1`

### Pieces

- **King, Queen, Rook, Bishop:** as in chess.
- **Wolf:** moves as a Rook or as a Knight.
- **Fox:** moves as a Bishop or as a Knight.
- **Nightrider:** makes one or more Knight moves in a straight line in the same direction. Every square it lands on along the way must be empty; it may capture only on its last step.
- **Sergeant:** moves and captures one square straight or diagonally forward. On its first move it may instead go two squares straight or diagonally forward, through an empty square, without capturing. It promotes on the last rank to a Queen, Rook, Bishop, Knight, Wolf, Fox or Nightrider.
- **Pawn:** as in chess, except that every pawn that has not yet moved may make a double step, including those that start on the third rank. A pawn promotes on the last rank to any piece a Sergeant may become, or to an **Elephant**.
- **Elephant:** moves as a Queen or as a Nightrider. It appears only by promotion.

### Rules

- White moves first. The aim is checkmate.
- There is no castling.
- Other rules are as in chess.

Von Wilpert suggested playing with two chess sets of different sizes, using the larger Rook, Bishop, Knight, Queen and pawns for the Wolf, Fox, Nightrider, Elephant and Sergeants.

### Attribution

Arno von Wilpert, 1943; the booklet is *Wolf-Schach* (later edition Bad Nauheim, 1959). Rules and setup from Hans Bodlaender's *Wolf chess* on the Chess Variant Pages (captured 2026-12-28), written from a copy of the 1943 booklet, and Wikipedia's *Wolf chess* (read 2026-12-28). Where they differ, both readings are recorded in this page's frontmatter.
