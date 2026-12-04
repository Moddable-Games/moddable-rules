---
playable: true
title: "Turkish Great Chess II (Atranj)"
slug: turkish-great-chess-ii
board: "10×10"
players: "2"
parent: chess
win: Checkmate
special: "Atranj or Qatranj, a variety of decimal chess from Lala Raja Babu's Moallim ul shatranj, described by H. J. R. Murray in A History of Chess (1913), III (13). Played on a 10×10 board with three extra pieces: the Shahzada (Queen + Knight), the Kotwal (Bishop + Knight), and two Urdabegini, which move one square towards the opposing King. The name Turkish Great Chess is Gollon's; the game is Indian. No castling and no double step."
disputed:
  - feature: "The royal row: where the Wazir, Shahzada, King and Kotwal stand"
    readings:
      - source: "Moallim ul shatranj, first diagram (p. 189), as reported by Murray, A History of Chess (1913), III (13)"
        says: "Bukhshi d1, Wazir e1, Shah f1, Shahzada g1"
        describes: "Shah, f1 (e10) ... Bukhshi, paymaster, d1 (g10) ... Wazir, e1 (f10) ... Shahzada, prince, g1"
      - source: "Moallim ul shatranj, corrected diagram (p. 340), as reported by Murray, A History of Chess (1913), III (13)"
        says: "Wazir d1, Shahzada e1, Padshah f1, Kotwal g1"
        describes: "The corrected diagram puts the Wazir on d1 (g10); Shahzada on e1 (f10); Padshah (K) on f1 (e10); Kotwal ... on g1"
    engine: "Wazir d1, Shahzada e1, Padshah f1, Kotwal g1"
    because: "The source corrected its own first diagram, and Murray reports the correction; Ayer's account on the Chess Variant Pages follows it too."
approximations:
  - feature: "Pawn promotion"
    source: "Murray, A History of Chess (1913), III (13), gives the arrangement and the pieces' moves and no rule for a Pawn that reaches the last rank."
    engine: "A Pawn promotes to a Wazir, the piece the Pawn promotes to in the shatranj family; the source says nothing either way."
  - feature: "Stalemate"
    source: "Murray, A History of Chess (1913), III (13), gives no rule for stalemate."
    engine: "Stalemate is a draw, as in the modern game whose moves the source's pieces take."
engine:
  topology:
    type: grid
    rows: 10
    cols: 10
  players: [white, black]
  render:
    cellSize: 30
  # Murray, A History of Chess (1913), III (13), the corrected diagram: "Rukh,
  # a1, j1; Ghora (Kt), b1, i1, e3, f3; Fil, c1, h1 ... the Wazir on d1 (g10);
  # Shahzada on e1 (f10); Padshah (K) on f1 (e10); Kotwal ... on g1 ...
  # Urdabegini, armed female attendants" on e2, f2; "Paidal (P), a2, b2, c2,
  # d2, g2, h2, i2, j2". Black's squares in brackets put its King opposite
  # White's Shahzada: the array is turned round, not reflected, so the Kotwal
  # is on d10.
  setup: "rnbakmqbnr/ppppuupppp/4nn4/10/10/10/10/4NN4/PPPPUUPPPP/RNBQMKABNR"
  vocabulary:
    amazon:
      symbols: { 0: M, 1: m }
    archbishop:
      symbols: { 0: A, 1: a }
    urdabegini:
      symbols: { 0: U, 1: u }
  pieces:
    fenMap: { U: wUrdabegini, u: bUrdabegini }
  # "The ordinary chessmen move as in the modern game, except that the Pawns
  # have no initial double step" (III (11), which III (13) "closely
  # resembles"). The prose: no castling.
  castling: false
  plugins:
    chess:
      doubleStep: false
      enPassant: false
      promotionChoices: [queen]
      pieces:
        # Shahzada, "with move of our Queen + Knight".
        amazon:
          type: compose
          parts:
            - { type: rider, dirs: all }
            - { type: leaper, offsets: knight }
        # Kotwal, "with the Bukhshi's move", "modern Bishop + Knight".
        archbishop:
          type: compose
          parts:
            - { type: rider, dirs: diagonal }
            - { type: leaper, offsets: knight }
        # Urdabegini, "with move 'one square towards the opponent's King'":
        # any one-square step that leaves it fewer King moves from the enemy
        # King. The source gives the phrase and no more.
        urdabegini:
          type: toward
          move: { type: rider, dirs: all, maxSteps: 1 }
          target: { type: king, side: enemy }
          measure: chebyshev
---

## Turkish Great Chess II — Atranj / Qatranj

{{svg:turkish-great-chess-ii-board.svg "Turkish Great Chess II (Atranj) — starting position"}}

**Atranj** or **Qatranj** is a variety of decimal chess described in Lala Raja Babu's *Moallim ul shatranj* and reported by H. J. R. Murray in *A History of Chess* (1913), among his games from Indian sources (III (13)). The name Turkish Great Chess is John Gollon's: "all the variations of 'Turkish Great Chess' described by Gollon are different games, and not Turkish" (Markov and Härtel, *Board Game Studies* 14, 2020). The game is played on a 10×10 board with three pieces not found in standard chess.

*Note: John Gollon, in mining Murray's book for his Chess Variations, inadvertently omitted each player's two central knights. The version described here is the correct full game.*

### The Board

10×10 (100 squares). Presumed uncoloured in the original; shown checkered on chessvariants.com for clarity.

### Starting Position

**Rank 1 (White):**

| Square | Piece |
|---|---|
| a1 | Rook |
| b1 | Ghora (Knight) |
| c1 | Fil (Elephant/Bishop) |
| d1 | Wazir |
| e1 | Shahzadeh |
| f1 | Padshah (King) |
| g1 | Kotwal |
| h1 | Fil (Elephant/Bishop) |
| i1 | Ghora (Knight) |
| j1 | Rook |
| e2, f2 | Urdabegini (2 pieces) |
| e3, f3 | Ghora (Knight) — 2 more |
| a2–d2, g2–j2 | Pawns (8 pieces) |

**Black** on ranks 10, 9 and 8, the array turned round rather than reflected, as Murray's bracketed squares give it: Wazir g10, Shahzadeh f10, Padshah e10, Kotwal d10. Each King stands opposite the other side's Shahzadeh.

This is the source's corrected diagram. Its first diagram (p. 189) had a Bukhshi (paymaster, the Kotwal's move) on d1, the Wazir on e1, the King on f1 and the Shahzadeh on g1.

### Pieces

| Piece | Name(s) | Movement | Count |
|---|---|---|---|
| Padshah | King | As King in chess | 1 per side |
| Shahzadeh | Prince | As Rook, Bishop, OR Knight | 1 per side |
| Wazir | Vizir / Minister | As Bishop or Rook | 1 per side |
| Kotwal | Police Chief / Paymaster | As Bishop or Knight | 1 per side |
| Fil | Elephant | As Bishop | 2 per side |
| Ghora | Horse | As Knight | 4 per side (b1,i1,e3,f3) |
| Rook | Chariot | As Rook | 2 per side |
| Urdabegini | Armed female attendant | 1 square toward opposing Padshah | 2 per side (e2,f2) |
| Pawn | — | As Pawn (no double first move) | 8 per side |

### Key Piece Notes

**Shahzadeh (Prince):** Moves as Rook, Bishop, or Knight combined — effectively an Amazon (the strongest compound piece in many chess variants). The most powerful attacking piece on the board.

**Urdabegini:** Murray's whole description is "one square towards the opponent's King". The engine reads it as any one-square step, straight or diagonal, that leaves the Urdabegini fewer King moves from the enemy Padshah, so it has up to three choices and none that turn away. It can capture on such a step, and it gives check when it stands next to the enemy King.

**Wazir:** Moves as Bishop or Rook (equivalent to the modern Queen).

**Kotwal:** Moves as Bishop or Knight (a compound piece not found in standard chess).

### Rules

- No castling
- Pawns have no double first move
- Stalemate: no rule is given in the source; the engine plays it as a draw
- Pawn promotion: no rule is given in the source; the engine promotes to Wazir
- Win: Checkmate the opponent's Padshah

### Attribution

Atranj / Qatranj: Lala Raja Babu, *Moallim ul shatranj* (diagrams pp. 189 and 340), as described by H. J. R. Murray, *A History of Chess* (1913), III (13), p. 347. Called Turkish Great Chess, Variation II, by John Gollon, *Chess Variations* (1968), and documented by John Ayer on chessvariants.com/large.dir/greatchessii.html.
