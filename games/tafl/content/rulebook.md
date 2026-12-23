---
title: "Tafl"
version: "1.0.1"
slug: "tafl"
players: "2"
duration: "10–45 min"
age: "8+"
tagline: "King against the horde: asymmetric Norse strategy games of the Viking Age"
type: "classic"
status: "live"
updated: "2026-09-27"
published: true
variants: true
theme:
  tint: warm
  texture: grain
  cover: solid
  typography: classical
  accent: amber
engine:
  topology:
    type: grid
    rows: 9
    cols: 9
  render:
    cellSize: 40
    cellColor: checkered
    labels: false
    zones:
      fill: floor
      cells:
        - type: throne
          at: [[4,4]]
        - type: corner
          at: [[0,0],[0,8],[8,0],[8,8]]
  surface:
    colors:
      floor: "#d9c5a0"
      floor-stroke: "#8b7355"
      throne: "#8b4513"
      throne-stroke: "#5c2d0e"
      corner: "#4a6741"
      corner-stroke: "#2d4028"
  pieces:
    set: mce-tafl
    # Attackers dark, defenders light, and the king a king.
    vocabulary:
      b: bS
      w: wS
      K: wK
  players: [attackers, defenders]
  # Played by the chess plugin: every piece moves as a rook and captures by
  # enclosing, never by landing on a piece. The two sides want different
  # things - the defenders' king escapes, the attackers take him - so each
  # variant names the squares, the capture rules and the escape.
  plugin: chess
  # The defenders lose when their king is taken.
  rules:
    - win.no-pieces: { piece: king, seats: [1] }
  plugins:
    tafl:
      castling: false
      enPassant: false
      noCheck: true
      vocabulary:
        bishop: { symbols: {} }
        attacker: { symbols: { 0: b } }
        defender: { symbols: { 1: w } }
        king: { symbols: { 1: K } }
how_to_play: "Asymmetric Norse board game family. Defenders protect a King trying to reach safety. Attackers control a larger force trying to capture the King. Capture by surrounding enemy pieces on two opposite sides. Variants differ in board size, escape goals, and special rules."
mechanics:
  - asymmetric
  - capture
  - king-escape
  - grid-movement
complexity: moderate
related:
  - agon
  - fanorona
  - morris
---

<div class="section variant-hub">

## Variant Library

Tafl (Old Norse: "table") is a family of asymmetric board games played across Norse and Celtic Northern Europe from around 400 AD until chess displaced them in the 11th and 12th century. One player commands a king and a small defending force trying to reach safety; the other controls a larger attacking force trying to capture the king. Tablut (9×9) is the only variant recorded from living practice, documented by Swedish naturalist Carl Linnaeus during his 1732 Lapland expedition. All other variants in this hub are historical reconstructions from medieval texts and archaeological finds. Every variant is pre-1800 in origin and in the public domain.

This library includes {{variant_count}} playable variants.

<div class="variant-grid">

- [Tablut](variants/standard/) — 9×9; the only form observed from living practice (Linnaeus 1732); King escapes to any board edge
- [Brandubh](variants/brandubh/) — 7×7 Irish form; 4 defenders and 8 attackers; King escapes to corner squares
- [Hnefatafl](variants/hnefatafl/) — 11×11; the primary Norse form, reconstructed from Tablut and archaeological evidence; King escapes to corner squares
- [Tawlbwrdd](variants/tawlbwrdd/) — 11×11 Welsh form documented in a 1587 manuscript; King escapes to any edge square

</div>

</div>

### Attribution

Tafl. The Norse hnefatafl family is documented in Murray, *A History of Board Games Other Than Chess* (1952), and at cyningstan.com, which publishes reconstructions of the historical rule sets. The surviving evidence is fragmentary and all modern tafl rule sets are reconstructions to some degree; individual variant files note where this applies. Public domain.
