---
title: "Chu Shogi"
slug: chu-shogi
board: "12×12"
players: "2"
parent: shogi
win: "Capture all opponent royal pieces (King and any Prince)"
special: "Historical Japanese chess, dominant for centuries before modern Shogi. 46 pieces of 21 types per side on a 12×12 board. No drops. Features the powerful Lion (double-move, can capture twice) with special trading restrictions. Optional promotion to predetermined promoted forms in the far 4 ranks."
playable: true
approximations:
  - feature: "Lion-trading immunity"
    source: "Wikipedia gives two rules restricting the capture of a Lion: a Lion may not capture a non-adjacent enemy Lion when it could then be recaptured, unless it takes something substantial alongside it; and a non-Lion may not capture a Lion when a Lion was captured by a non-Lion on another square in the immediately preceding move."
    engine: "Lions may be captured under the ordinary rules. All three of the Lion's own powers - the jump, the two-step double capture, and igui and jitto - are played."
    blocker: "Both rules ask whether a capture could be answered, which needs recapture analysis one ply beyond legality, and the second needs the previous move retained as game state. Neither exists yet."
disputed:
  - feature: "Which attacks make a side the attacker in a repetition"
    readings:
      - source: "The Chess Variant Pages, Chu Shogi (JCSA rule as reported); a chess.com forum account of the JCSA rule"
        says: "any move that attacks a piece"
        describes: "in case one side attacked pieces (no matter how futile) with any of his moves since the previous occurrence, and the other doesn't, the attacker must change his move or lose"
      - source: "This variant's prose, before 2026-12-03"
        says: "every move attacks"
        describes: "If only one side is attacking with all moves since the prior occurrence, the attacker must vary."
    engine: "any move that attacks a piece"
    because: "Two accounts of the JCSA rule say any move, and Wikipedia's 'if one side attacks pieces during the cycle and the other does not' reads the same way; the prose's 'all moves' has no source behind it."
  - feature: "A repetition in which both sides attacked"
    readings:
      - source: "The Chess Variant Pages, Chu Shogi; this variant's prose"
        says: "the side that repeats loses"
        describes: "In all other cases ... the side playing the move that brought it on the board will lose due to an illegal move."
      - source: "Wikipedia, Chu shogi (Repetition)"
        says: "draw"
        describes: "If none of these are applicable, repetition is a draw."
    engine: "the side that repeats loses"
    because: "Two of the three accounts; and all three agree a repetition in which neither side attacked is not a loss."
engine:
  topology:
    type: grid
    rows: 12
    cols: 12
  players: [sente, gote]
  setup: "lfcsgekgscfl/a1b1txot1b1a/mvrhdqndhrvm/pppppppppppp/3i4i3/12/12/3I4I3/PPPPPPPPPPPP/MVRHDNQDHRVM/A1B1TOXT1B1A/LFCSGKEGSCFL"
  pieces:
    set: mce-shogi-fairy
    fenMap:
      C: wxC
      c: bxC
      F: wxF
      f: bxF
      A: wxA
      a: bxA
      T: wxT
      t: bxT
      O: wxO
      o: bxO
      M: wxM
      m: bxM
      V: wxV
      v: bxV
      H: wxH
      h: bxH
      D: wxD
      d: bxD
      N: wxN
      n: bxN
      Q: wxQ
      q: bxQ
      I: wxI
      i: bxI
      X: wKI
      x: bKI
  render:
    # No hoshi: the board's squares are unmarked (Wikipedia, checked 2026-09-28).
    # The tints show the promotion zone, 4 ranks a side from its promotionZone.
    decorations:
      - type: tint
        region:
          rows: [0, 3]
        color: promotion-zone
      - type: tint
        region:
          rows: [8, 11]
        color: promotion-zone
    cellSize: 28
  vocabulary:
    king: { symbols: { "0": K, "1": k } }
    gold: { symbols: { "0": G, "1": g } }
    silver: { symbols: { "0": S, "1": s } }
    copper: { symbols: { "0": C, "1": c } }
    leopard: { symbols: { "0": F, "1": f } }
    lance: { symbols: { "0": L, "1": l } }
    reverse_chariot: { symbols: { "0": A, "1": a } }
    bishop: { symbols: { "0": B, "1": b } }
    blind_tiger: { symbols: { "0": T, "1": t } }
    kirin: { symbols: { "0": X, "1": x } }
    phoenix: { symbols: { "0": O, "1": o } }
    side_mover: { symbols: { "0": M, "1": m } }
    vertical_mover: { symbols: { "0": V, "1": v } }
    rook: { symbols: { "0": R, "1": r } }
    dragon_horse: { symbols: { "0": H, "1": h } }
    dragon_king: { symbols: { "0": D, "1": d } }
    lion: { symbols: { "0": N, "1": n } }
    queen: { symbols: { "0": Q, "1": q } }
    pawn: { symbols: { "0": P, "1": p } }
    go_between: { symbols: { "0": I, "1": i } }
    elephant: { symbols: { "0": E, "1": e } }
  plugins:
    shogi:
      # The Drunk Elephant "Promotes to Prince (a second King)"; the win is
      # "Capture all opponent royal pieces (King and any Prince)".
      alsoRoyal: [promoted_elephant]
      # Repetition, the Japanese Chu Shogi Association's rule (Wikipedia, Chu,
      # Dai and Tenjiku shogi; the Chess Variant Pages): the fourth occurrence
      # of a position. A side giving check with every move must deviate; else
      # a side that attacked a piece with any move since the last occurrence,
      # when the other did not, must deviate; must deviate is a loss for the
      # side that repeats anyway. Neither attacking draws.
      repetition: { count: 4, perpetualCheck: loss, attacker: loss, bothAttacked: loss, result: draw }
      drops: false
      promotionZone: 4
      pieceMoves:
        copper:
          type: leaper
          offsets: [[-1,-1],[-1,0],[-1,1],[1,0]]
          directional: true
        leopard:
          type: leaper
          offsets: [[-1,-1],[-1,1],[1,-1],[1,1],[-1,0],[1,0]]
        reverse_chariot:
          type: rider
          dirs: [[-1,0],[1,0]]
        blind_tiger:
          type: leaper
          offsets: [[-1,-1],[-1,1],[1,-1],[1,1],[0,-1],[0,1],[1,0]]
          directional: true
        kirin:
          type: compose
          parts:
            - type: leaper
              offsets: [[-1,-1],[-1,1],[1,-1],[1,1]]
            - type: leaper
              offsets: [[-2,0],[2,0],[0,-2],[0,2]]
        phoenix:
          type: compose
          parts:
            - type: leaper
              offsets: [[-1,0],[1,0],[0,-1],[0,1]]
            - type: leaper
              offsets: [[-2,-2],[-2,2],[2,-2],[2,2]]
        side_mover:
          type: compose
          parts:
            - type: rider
              dirs: [[0,-1],[0,1]]
            - type: leaper
              offsets: [[-1,0],[1,0]]
        vertical_mover:
          type: compose
          parts:
            - type: rider
              dirs: [[-1,0],[1,0]]
            - type: leaper
              offsets: [[0,-1],[0,1]]
        dragon_horse:
          type: compose
          parts:
            - type: rider
              dirs: diagonal
            - type: rider
              dirs: orthogonal
              maxSteps: 1
        dragon_king:
          type: compose
          parts:
            - type: rider
              dirs: orthogonal
            - type: rider
              dirs: diagonal
              maxSteps: 1
        # "NAD[aK]" - Wikipedia's own notation for it. The jump and the area
        # move are different powers, not two spellings of one: the Lion "can
        # jump anywhere that it could step to on an empty board", bypassing
        # whatever stands between, OR "take a step in any direction up to twice
        # per turn ... continue after a capture on the first step, potentially
        # capturing two pieces". Returning on the second step gives igui, a
        # capture without moving, and jitto, a pass.
        #
        # It was a flat 24-square leaper until 2026-09-09, which had the right
        # reach and none of the rest.
        lion:
          betza: NAD[aK]
        queen:
          type: rider
          dirs: all
        go_between:
          type: leaper
          offsets: [[-1,0],[1,0]]
        elephant:
          type: leaper
          offsets: [[-1,-1],[-1,0],[-1,1],[0,-1],[0,1],[1,-1],[1,1]]
          directional: true
        # promotes to the side mover: WrlR
        promoted_copper:
          betza: WrlR
        # promotes to the bishop: B
        promoted_leopard:
          betza: B
        promoted_lance:
          type: compose
          parts:
            - type: rider
              dirs: [[-1,0],[1,0]]
            - type: rider
              dirs: [[-1,-1],[-1,1]]
              directional: true
        promoted_reverse_chariot:
          type: compose
          parts:
            - type: rider
              dirs: [[-1,0],[1,0]]
            - type: rider
              dirs: [[1,-1],[1,1]]
              directional: true
        # promotes to the flying stag: fbRK
        promoted_blind_tiger:
          betza: fbRK
        # The soaring eagle and horned falcon were absent, so the dragon
        # king and dragon horse promoted to nothing. Both carry a limited
        # lion power forward, which is what the bracketed leg says: two
        # squares along one line, capturing on each.
        promoted_dragon_king:
          betza: RbBf[avF]fA
        promoted_dragon_horse:
          betza: BrlbRf[avW]fD
        # promotes to the lion: NAD[aK]
        promoted_kirin:
          betza: NAD[aK]
        promoted_phoenix:
          type: rider
          dirs: all
        # promotes to the free boar: BrlR
        promoted_side_mover:
          betza: BrlR
        # promotes to the flying ox: BfbR
        promoted_vertical_mover:
          betza: BfbR
        promoted_pawn:
          type: leaper
          offsets: [[-1,-1],[-1,0],[-1,1],[0,-1],[0,1],[1,0]]
          directional: true
        # promotes to the drunk elephant: FfrlW
        promoted_go_between:
          betza: FfrlW
        promoted_elephant:
          type: rider
          dirs: all
          maxSteps: 1
---

# Chu Shogi

**Chu Shogi (中将棋, Middle Shogi). First documented ~1350 AD. The dominant form of chess in Japan for centuries until modern Shogi replaced it.**

## Overview

{{svg:chu-shogi-board.svg "Chu Shogi — starting position"}}

Chu Shogi is played on a 12×12 board with 46 pieces of 21 different types per side. Unlike modern Shogi, there are no drops. The defining piece is the **Lion**, a double-move piece so powerful that special rules govern its capture to prevent quick trades.

**Win condition**: Capture all of the opponent’s royal pieces. There is no check or checkmate — the game continues until the last royal is captured. Stalemate is assumed to be a win for the side delivering it.

## Starting Setup

Pieces are listed by file (a–l = left to right from White’s perspective) and rank. White occupies ranks 1–5, Black mirrors on ranks 8–12.

### Rank 1 (back rank)
| Square | Piece | Movement (Betza) |
|--------|-------|-------------------|
| a1, l1 | Lance | fR (forward slide only) |
| b1, k1 | Ferocious Leopard | FvW (diagonal step + vert. step) |
| c1, j1 | Copper General | fFvW (fwd diagonal + vert. step) |
| d1, i1 | Silver General | FfW (diagonal + fwd step) |
| e1, h1 | Gold General | WfF (orthogonal + fwd diagonal) |
| f1 | King | K (one step any direction) |
| g1 | Drunk Elephant | FfsW (diagonal + fwd/side step) |

### Rank 2
| Square | Piece | Movement (Betza) |
|--------|-------|-------------------|
| a2, l2 | Reverse Chariot | vR (vertical slide only) |
| c2, j2 | Bishop | B (diagonal slider) |
| e2, h2 | Blind Tiger | FbsW (diagonal + back/side step) |
| f2 | Kirin | FD (diagonal step + Dabbaba leap) |
| g2 | Phoenix | WA (orthogonal step + Alfil leap) |

### Rank 3
| Square | Piece | Movement (Betza) |
|--------|-------|-------------------|
| a3, l3 | Side Mover | sRvW (sideways slide + vert. step) |
| b3, k3 | Vertical Mover | vRsW (vert. slide + side step) |
| c3, j3 | Rook | R (orthogonal slider) |
| d3, i3 | Dragon Horse | BW (Bishop + ortho. step) |
| e3, h3 | Dragon King | RF (Rook + diagonal step) |
| f3 | **Lion** | KNAD (see below) |
| g3 | Queen | Q (Rook + Bishop) |

### Ranks 4–5
| Square | Piece | Movement |
|--------|-------|----------|
| a4–l4 | Pawn | fW (forward single step) |
| d5, i5 | Go Between | vW (vertical step, either direction) |

## Key Pieces

### Lion
The Lion makes up to **two moves per turn**, independently in any direction (even changing direction after the first). It may:
- Move or capture to any square within a 5×5 area around it
- Capture a piece, then move or capture again as a King
- Move to an adjacent empty square and return (passing the turn)
- Hop over a square (if moving to the same destination in one leap, with the middle square occupied)

### Kirin
Leaps diagonally one square (Ferz) OR leaps exactly two squares orthogonally (Dabbaba). Promotes to **Lion**.

### Phoenix
Moves one square orthogonally (Wazir) OR leaps exactly two squares diagonally (Alfil). Promotes to **Queen**.

### Drunk Elephant
Moves one step diagonally in any direction, or one step forward/sideways orthogonally (cannot step backward). Promotes to **Prince** (a second King).

## Promotion

Promotion is **optional** and occurs when a piece **enters** the promotion zone (the four ranks farthest from the player: ranks 9–12 for White). A piece can also promote when it **captures** inside the zone. Each piece may promote **at most once** regardless of its position.

Pawns may promote even without a capture upon reaching the last rank.

King, Lion, and Queen do not promote.

| Piece | Promotes To | Promoted Move |
|-------|-------------|---------------|
| Pawn | Gold General | WfF |
| Gold General | Rook | R |
| Rook | Dragon King | RF |
| Dragon King | Soaring Eagle | RbBf[avF]fA |
| Silver General | Vertical Mover | vRsW |
| Vertical Mover | Flying Ox | BvR |
| Copper General | Side Mover | sRvW |
| Side Mover | Free Boar | BsR |
| Ferocious Leopard | Bishop | B |
| Bishop | Dragon Horse | BW |
| Dragon Horse | Horned Falcon | BrlbRf[avW]fD |
| Lance | White Horse | vRfB |
| Reverse Chariot | Whale | vRbB |
| Blind Tiger | Flying Stag | fbRK |
| Drunk Elephant | **Prince** (royal) | K |
| Go Between | Elephant (= Drunk Elephant) | FfsW |
| Phoenix | Queen | Q |
| Kirin | **Lion** | KNAD |

**Horned Falcon** and **Soaring Eagle** have limited Lion power in one/two directions respectively: they may make two consecutive steps along the same ray, continuing after a capture.

## Prince (Two Royal Pieces)

A Drunk Elephant that promotes becomes a **Prince** — a second royal King. When a player has two royals, losing one is non-fatal; only losing the **last** royal loses the game.

## Lion Capture Restrictions

To prevent quick Lion trades, two rules apply:

1. **No protected trade**: A Lion may not capture a protected enemy Lion if doing so exposes it to recapture (as if it were an absolute royal for one move).
 - Exception: A Lion may always capture an adjacent enemy Lion (which could take it “in passing” regardless).
 - Exception: A Lion capturing the enemy Lion together with at least one other non-trivial piece (not a Pawn or Go Between) may do so even if exposed to recapture.

2. **Counter-strike rule**: A non-Lion may not capture the enemy Lion if on the immediately preceding turn the enemy captured a friendly Lion using a non-Lion.
 - Exception: Promotion to Lion during such a capture allows the fresh Lion to be recaptured.

## Repetition Rules

Repeating a position (same side to move) is forbidden. Per the Japanese Chu Shogi Association:
- Perpetual check: the checking side must vary.
- If only one side attacked a piece with any of its moves since the prior occurrence, the attacker must vary.
- If both sides are only passing, the side that began passing must vary.
- If neither side attacks anything, a draw may be claimed.
- Otherwise, the side whose move caused the repetition loses.

(Rules trigger on the 4th repetition, as in modern Shogi. A side that must vary and repeats anyway loses. Sources: Wikipedia, *Chu shogi*; the Chess Variant Pages, *Chu Shogi*.)

## Baring Rule

King + any piece vs. lone King is a win, by convention, for the stronger side. Some interpretations extend this to a full bare-king rule (any pieces remaining = win), but this is disputed.

*Source: chessvariants.com/rules/chu-shogi (H.G. Muller)*
