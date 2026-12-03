---
playable: true
title: Shatar
slug: shatar
board: "8×8"
players: "2"
parent: chess
win: Checkmate (with restrictions)
special: Mongolian chess. Check exists (shak/dug/tsod). Mate must include a shak. Knight cannot deliver mate. Bare king is a draw. Obligatory opening 1.d4 d5.
disputed:
  - feature: "A mate given by a Knight alone"
    readings:
      - source: "This file's prose (Valid mate and Niol)"
        says: "draw"
        describes: "A position where only the Knight gives check and there is no legal escape is a draw (niol), not checkmate."
      - source: "Fairy-Stockfish, checkmate_value() under shatarMateRule"
        says: "the mated side wins"
        describes: "Mate by knight is illegal: the score returned is a win for the side to move."
      - source: "Wikipedia, Shatar"
        says: "the knight may mate"
        describes: "The mori (knight) cannot deliver mate; in modern shatar rules, the mori can give mate."
    engine: "draw"
    because: "The three readings disagree and none is shared by two sources; a draw is what the prose, the only one stating a result for traditional play, gives."
  - feature: "The Bers"
    readings:
      - source: "This file's prose; Wikipedia's piece table pairs Bers with Queen"
        says: "Queen"
        describes: "the modern tournament form uses full Queen movement"
      - source: "Fairy-Stockfish (BERS) and PyChess (RF)"
        says: "Rook and Ferz"
        describes: "moves as a Rook or one square diagonally"
    engine: "Queen"
    because: "Wikipedia's table and the prose both name the Queen; Fairy-Stockfish and PyChess are one implementation."
engine:
  topology:
    type: grid
    rows: 8
    cols: 8
  players: [white, black]
  # "The game always starts by White playing 1.d4 and Black responding with
  # 1...d5. This is the only time in the game a pawn may advance two squares"
  # (Wikipedia); Fairy-Stockfish starts from the position after them, with no
  # double step. White to move.
  setup: "rnbqkbnr/ppp1pppp/8/3p4/3P4/8/PPP1PPPP/RNBQKBNR"
  doubleStep: false
  # "The noyan ... does not castle" (Wikipedia); castling = false (Fairy-Stockfish).
  castling: false
  enPassant: false
  # Robado: "baremate (one player having only a King remaining) is draw"
  # (Wikipedia); extinctionValue VALUE_DRAW (Fairy-Stockfish).
  bareKing: draw
  plugins:
    chess:
      # A mate counts only after a run of checks that included a shak, a check
      # by Bers, Rook or Knight; otherwise it is niol, a draw (Fairy-Stockfish's
      # shatarMateRule; this file's prose). A mate by a Knight alone: see
      # disputed.
      mateRequires:
        by: [queen, rook, knight]
        otherwise: draw
        byOnly: { knight: draw }
---

## Shatar (Mongolian Chess)

The traditional chess of Mongolia. Distinguished from Western chess by its mate restrictions, obligatory opening, and the rule that bare king is a draw.


{{svg:shatar-board.svg "Shatar — starting position"}}

### Setup

**Board:** Standard 8×8.

**Starting position:** Standard chess arrangement. Pieces use Mongolian names: Noyon (King), Bers (Queen), Teme (Rook), Mori (Knight), Teme-tse (Bishop), Khuu (Pawn).

**FEN:** `rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w - - 0 1`. Because the first two moves are obligatory, play begins from the position after 1.d4 d5: `rnbqkbnr/ppp1pppp/8/3p4/3P4/8/PPP1PPPP/RNBQKBNR w - - 0 2`.

### Pieces

All pieces move as in standard chess. The Bers (Queen) is sometimes described as a combined Rook-Fers in older sources, but the modern tournament form uses full Queen movement.

### Rules

- **Check exists** and is named by the checking piece: *shak* (Queen or Rook), *dug* (Bishop), *tsod* (Pawn). Announcing check is customary.
- **The Knight's check also counts as shak.** Sources disagree on this point (traditional rules may have excluded it), but modern tournament practice and Fairy-Stockfish's implementation include knight checks as valid shak. This implementation follows the modern rule.
- **The opening two moves are obligatory**: 1. d2-d4 d7-d5. They are the only time a pawn may advance two squares.
- The King may not castle.
- No en passant.
- Promotion works as in standard chess.

### Win Condition

Checkmate, called *mat*, subject to the restrictions below.

**Valid mate.** A mate counts only if it is delivered by a *shak*, or if it concludes a series of checks that included at least one *shak*.

**Niol (invalid mate).** A mate delivered without satisfying that condition, for example by a Bishop or Pawn alone, or at the end of a sequence containing only *dug* and *tsod* checks, does not win. The game is a **draw**.

**The Knight may not deliver mate.** A position where only the Knight gives check and there is no legal escape is a draw (niol), not checkmate.

**Robado (bare king).** A player reduced to a bare King does not lose. The game is a **draw**.

### Strategy

The mate restrictions make Shatar deeply strategic. You cannot simply checkmate with minor pieces; the final blow must involve the Queen or Rook (or follow a sequence that did). This makes heavy pieces more valuable than in standard chess and creates unique endgame theory where bare king is drawn despite material advantage.

### Attribution

Traditional Mongolian chess. Sources: Wikipedia (Shatar); chessvariants.org (Shatar — Mongolian Chess); history.chess.free.fr (Mongolian Chess). Public domain.
