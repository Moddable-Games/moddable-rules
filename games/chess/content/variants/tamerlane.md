---
playable: true
title: "Tamerlane Chess"
slug: tamerlane
board: "11×10 + 2 citadels"
players: "2"
parent: chess
win: "Checkmate or stalemate; a King reaching the enemy citadel draws"
special: "Shatranj al-Kabir, the favourite chess of Timur (Murray 1913, pp. 344-5). Each Pawn promotes to its own piece; the Pawns' Pawn promotes three times; the King may once change places with another piece."
published: true
approximations:
  - feature: "Shah qam (a drawn ending)"
    source: "Murray, A History of Chess (1913), p. 345"
    says: "Shah qam could not happen so long as the confined King had any of his own pieces remaining in his vicinity"
    engine: "Not played: games end by mate, stalemate or the citadel."
    because: "Murray gives the rule in one sentence and no source says what counts as the King's vicinity."
  - feature: "Whether the Prince and the adventitious King are royal"
    source: "Murray, A History of Chess (1913), p. 345"
    says: "he became Shah masnu'a (adventitious King) with the King's move. The original KP became Shahzada (Prince)."
    engine: "Both move as the King and neither is royal: only the King is mated."
    because: "Murray gives them the King's move and says nothing more; Ludii's reading (Murray 1913: 344-345) mates the King alone."
  - feature: "The Pawns' Pawn reaching the end a second time while the King's Pawn's square is occupied"
    source: "Murray, A History of Chess (1913), p. 345"
    says: "He now became King's Pawn, and was placed upon that Pawn's original square."
    engine: "The Pawns' Pawn may not enter the last rank until that square is empty."
    because: "No source says what happens when the square is taken."
  - feature: "Removing a King to place the Pawns' Pawn"
    source: "Murray, A History of Chess (1913), p. 345"
    says: "if this square was occupied by any piece whatever of either colour he could remove it and substitute the Pawn"
    engine: "Any piece but a King may be removed."
    because: "Removing a King would end the game without mate, which no source describes."
disputed:
  - feature: "The arrangement of the pieces"
    readings:
      - source: "RAS (1), in Murray (1913), p. 345"
        says: "RAS (1)"
        describes: "Kf2, Qe2, Wg2, B al and kl, Jcl and il, Del and gl, Zd2 and h2, Tc2 and i2, Ktb2 and j2, Ra2 and k2, PPa3, DPb3, JPc3, BPd3, QPe3, KPf3, WPg3, ZPh3, TPi3, KtPj3; RPk3."
      - source: "RAS (2), in Murray (1913), p. 345"
        says: "RAS (2)"
        describes: "The same, except Kfl, Qel, Wgl, De2 and g2, KPf2."
      - source: "b. 'Arabshah, 5 MSS., in Murray (1913), p. 345"
        says: "b. 'Arabshah"
        describes: "Kfl, Qel, Wgl, Bal and kl, Jcl and il, Ze2 and g2, Td2 and h2, Dc2 and i2, Ktb2 and j2, R a2 and k2, PPa3, QPb3, WPc3, JPd3, BPe3, KPf2, ZPg3, TPh3, DPi3, KtPj3, RPk3."
    engine: "RAS (1)"
    because: "RAS gives the full description of the game, and RAS (1) is the arrangement Murray lists first; Ludii (citing Murray 1913: 344-345) plays it too."
  - feature: "When the King may change places with another piece"
    readings:
      - source: "Murray (1913), p. 345"
        says: "When checked or stalemated"
        describes: "he could (once only) change places with another of his pieces when so checked or staled."
      - source: "Ludii, Shatranj al-Kabir.lud (Murray 1913: 344-345), checked 2026-12-04"
        says: "When checked"
        describes: "(if (and (!= (value Player Mover) 1) (\"IsInCheck\" \"King_noCross\" Mover)) ... (move Swap Pieces ...))"
    engine: "When checked or stalemated"
    because: "Murray's text names both; Ludii's code covers only check."
engine:
  # Shatranj al-Kabir as H. J. R. Murray gives it in A History of Chess
  # (1913), pp. 344-5, from RAS's full description; the arrangement is RAS
  # (1). Checked against Ludii's Shatranj al-Kabir.lud (Murray 1913: 344-345).
  # "a board of 11 x 10 squares which had two additional citadels, one at the
  # right-hand extremity of the 2nd row of 11 squares, the other at the
  # left-hand extremity of the 9th row": files a-k are columns 1-11, White's
  # citadel is [8, 12] and Black's [1, 0].
  topology:
    type: grid
    rows: 10
    cols: 13
    # Murray's files a-k between the citadel columns: Black's citadel is x9,
    # White's y2. Murray names neither; the letters are this board's own.
    files: xabcdefghijky
    voids: [[0,0],[2,0],[3,0],[4,0],[5,0],[6,0],[7,0],[8,0],[9,0],[0,12],[1,12],[2,12],[3,12],[4,12],[5,12],[6,12],[7,12],[9,12]]
  players: [white, black]
  render:
    cellSize: 28
    cellColor: checkered
    zones:
      voids: [[0,0],[2,0],[3,0],[4,0],[5,0],[6,0],[7,0],[8,0],[9,0],[0,12],[1,12],[2,12],[3,12],[4,12],[5,12],[6,12],[7,12],[9,12]]
  # RAS (1): "Kf2, Qe2, Wg2, B a1 and k1, J c1 and i1, D e1 and g1, Z d2 and
  # h2, T c2 and i2, Kt b2 and j2, R a2 and k2, PPa3, DPb3, JPc3, BPd3, QPe3,
  # KPf3, WPg3, ZPh3, TPi3, KtPj3, RPk3". "The opponent's men are arranged
  # precisely similarly from his point of view, e.g. PPk8, DPj8": Black's
  # army is White's turned round, not reflected.
  setup: "1,e,1,j,1,d,1,d,1,j,1,e,1/1,r,n,t,z,w,k,f,z,t,n,r,1/1,rp,np,tp,zp,wp,kp,fp,ep,jp,dp,pp,1/13/13/13/13/1,PP,DP,JP,EP,FP,KP,WP,ZP,TP,NP,RP,1/1,R,N,T,Z,F,K,W,Z,T,N,R,1/1,E,1,J,1,D,1,D,1,J,1,E,1"
  pieces:
    # Each Pawn "made to resemble" its piece; drawn here as a Pawn, named on
    # hover. The Prince and the adventitious King have glyphs of their own.
    fenMap: { PP: wP, DP: wP, JP: wP, EP: wP, FP: wP, KP: wP, WP: wP, ZP: wP, TP: wP, NP: wP, RP: wP, pp: bP, dp: bP, jp: bP, ep: bP, fp: bP, kp: bP, wp: bP, zp: bP, tp: bP, np: bP, rp: bP, S: wPrince, s: bPrince, A: wDivineKing, a: bDivineKing, T: wTaliah, t: bTaliah }
    drawnAs:
      pawn_pawns: pawn
      pawn_dabbaba: pawn
      pawn_camel: pawn
      pawn_elephant: pawn
      pawn_fers: pawn
      pawn_king: pawn
      pawn_wazir: pawn
      pawn_zurafa: pawn
      pawn_taliah: pawn
      pawn_knight: pawn
      pawn_rook: pawn
      adventitious: divineKing
      prince: prince
  plugins:
    chess:
      doubleStep: false
      castling: false
      enPassant: false
      # Shatranj: "The player who found himself in this predicament was held
      # to have lost the game" (Murray, p. 229).
      stalemateMeaning: loss
      vocabulary:
        fers: { symbols: { 0: F, 1: f } }
        wazir: { symbols: { 0: W, 1: w } }
        elephant: { symbols: { 0: E, 1: e } }
        camel: { symbols: { 0: J, 1: j } }
        dabbaba: { symbols: { 0: D, 1: d } }
        zurafa: { symbols: { 0: Z, 1: z } }
        taliah: { symbols: { 0: T, 1: t } }
        prince: { symbols: { 0: S, 1: s } }
        adventitious: { symbols: { 0: A, 1: a } }
        pawn_pawns: { symbols: { 0: PP, 1: pp } }
        pawn_dabbaba: { symbols: { 0: DP, 1: dp } }
        pawn_camel: { symbols: { 0: JP, 1: jp } }
        pawn_elephant: { symbols: { 0: EP, 1: ep } }
        pawn_fers: { symbols: { 0: FP, 1: fp } }
        pawn_king: { symbols: { 0: KP, 1: kp } }
        pawn_wazir: { symbols: { 0: WP, 1: wp } }
        pawn_zurafa: { symbols: { 0: ZP, 1: zp } }
        pawn_taliah: { symbols: { 0: TP, 1: tp } }
        pawn_knight: { symbols: { 0: NP, 1: np } }
        pawn_rook: { symbols: { 0: RP, 1: rp } }
      pieces:
        # "made like the Firzan, and moving one square in the four recti-
        # lineal directions"
        wazir: { type: rider, dirs: orthogonal, maxSteps: 1 }
        fers: { type: rider, dirs: diagonal, maxSteps: 1 }
        elephant: { type: leaper, offsets: elephant }
        # "a slant leap to the opposite corner of a rectangle 2x4"
        camel: { type: leaper, offsets: camel }
        # "a leap into the 3rd square in the four rectilineal directions"
        dabbaba: { type: leaper, offsets: dabbaba }
        # "a diagonal move of one square, followed by a straight move of three
        # or more squares ... he had no power of leaping"
        zurafa:
          type: bent
          first: diagonal
          firstSteps: 1
          minSecondLeg: 3
        # "like the modern European Bishop except that they could not move one
        # step only"
        taliah:
          type: rider
          dirs: diagonal
          minSteps: 2
        # Shahzada and Shah masnu'a, "with the King's move".
        prince: { type: rider, dirs: all, maxSteps: 1 }
        adventitious: { type: rider, dirs: all, maxSteps: 1 }
        pawn_pawns: { movement: pawn }
        pawn_dabbaba: { movement: pawn }
        pawn_camel: { movement: pawn }
        pawn_elephant: { movement: pawn }
        pawn_fers: { movement: pawn }
        pawn_king: { movement: pawn }
        pawn_wazir: { movement: pawn }
        pawn_zurafa: { movement: pawn }
        pawn_taliah: { movement: pawn }
        pawn_knight: { movement: pawn }
        pawn_rook: { movement: pawn }
      # "Ten of the eleven Pawns were allotted, one to each of the ten types of
      # piece ... their promotion was restricted to the rank with which they
      # were associated by name." The King's Pawn becomes the Shahzada.
      promotion:
        - { piece: pawn_dabbaba, to: [dabbaba] }
        - { piece: pawn_camel, to: [camel] }
        - { piece: pawn_elephant, to: [elephant] }
        - { piece: pawn_fers, to: [fers] }
        - { piece: pawn_king, to: [prince] }
        - { piece: pawn_wazir, to: [wazir] }
        - { piece: pawn_zurafa, to: [zurafa] }
        - { piece: pawn_taliah, to: [taliah] }
        - { piece: pawn_knight, to: [knight] }
        - { piece: pawn_rook, to: [rook] }
      # "On reaching the end of the board he remained there as a 'dummy
      # Pawn', immune from capture, until his owner chose to employ him to
      # 'fork' two of the opponent's pieces, or to attack a piece which had no
      # retreat open ... if this square was occupied by any piece whatever of
      # either colour he could remove it and substitute the Pawn. After this
      # the Pawns' Pawn continued to advance normally as a Pawn until he
      # reached the end of the board again. He now became King's Pawn, and was
      # placed upon that Pawn's original square. Finally, on reaching the end
      # of the board for the third time, he became Shah masnu'a (adventitious
      # King) with the King's move. The original KP became Shahzada (Prince)."
      pawnOfPawns:
        piece: pawn_pawns
        becomes: pawn_king
        finally: adventitious
        others: prince
      # "he could (once only) change places with another of his pieces when so
      # checked or staled"
      kingSwap: once
      # "if a player could reach the citadel in his opponent's half of the
      # board the game was drawn, unless that square were occupied by the shah
      # masnu'a"
      citadels:
        cells: [[8, 12], [1, 0]]
        owners: [0, 1]
        heldBy: adventitious
---

<div class="section">

## History

Great chess (Arabic *shatranj al-kabir*) is the enlarged shatranj that H. J. R. Murray describes in *A History of Chess* (1913, pp. 344–5). The manuscript RAS gives "a full description of it under the name of *shatranj kamil*, perfect or complete chess", and most manuscripts of Ibn 'Arabshah's life of Timur "give diagrams of it as being the favourite chess of Timur himself". That association gave it the name Tamerlane Chess.

This page plays the game as Murray gives it, with RAS's first arrangement of the pieces. Where the sources differ or say nothing, the reading played is stated.

</div>

<div class="section">

## The Board

{{svg:tamerlane-board.svg "Tamerlane Chess — RAS (1) arrangement, with White's citadel right of k2 and Black's left of a9"}}

"A board of 11 x 10 squares which had two additional citadels, one at the right-hand extremity of the 2nd row of 11 squares, the other at the left-hand extremity of the 9th row." Murray names the files a–k and the ranks 1–10. White's citadel adjoins k2 and Black's adjoins a9, so each player's citadel stands at his own right hand.

The board's files are Murray's a–k. He gives the two citadels no names, so this board calls Black's citadel x9 and White's y2.

</div>

<div class="section">

## Pieces

| Piece | Symbol | Move |
|---|---|---|
| **Shah (King)** | K | One square in any direction |
| **Firzan (General)** | F | One square diagonally |
| **Wazir (Vizier)** | W | "One square in the four rectilineal directions" |
| **Pil (Elephant)** | E | A leap to the second square diagonally |
| **Asp (Horse)** | N | The Knight's leap |
| **Rukh (Rook)** | R | Any distance orthogonally |
| **Dabbaba (War engine)** | D | "A leap into the 3rd square in the four rectilineal directions" |
| **Tali'a (Scout)** | T | "Like the modern European Bishop except that they could not move one step only" |
| **Jamal (Camel)** | J | "A slant leap to the opposite corner of a rectangle 2x4" |
| **Zurafa (Giraffe)** | Z | "A diagonal move of one square, followed by a straight move of three or more squares". Every square crossed must be empty: "he had no power of leaping" |

Two pieces enter only by promotion: the **Shahzada (Prince)** and the **Shah masnu'a (adventitious King)**, both "with the King's move".

</div>

<div class="section">

## Setup

RAS (1): "Kf2, Qe2, Wg2, B a1 and k1, J c1 and i1, D e1 and g1, Z d2 and h2, T c2 and i2, Kt b2 and j2, R a2 and k2, PPa3, DPb3, JPc3, BPd3, QPe3, KPf3, WPg3, ZPh3, TPi3, KtPj3; RPk3." (Murray's Q is the Firzan and his B the Pil.)

| Rank | a | b | c | d | e | f | g | h | i | j | k |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Pil | | Jamal | | Dabbaba | | Dabbaba | | Jamal | | Pil |
| 2 | Rukh | Asp | Tali'a | Zurafa | Firzan | Shah | Wazir | Zurafa | Tali'a | Asp | Rukh |
| 3 | Pawns' Pawn | Dabbaba's | Jamal's | Pil's | Firzan's | Shah's | Wazir's | Zurafa's | Tali'a's | Asp's | Rukh's |

"The opponent's men are arranged precisely similarly from his point of view, e.g. PPk8, DPj8": Black's army is White's turned round, so Black's Firzan stands on g9 and his Wazir on e9.

The manuscripts disagree on the arrangement. RAS (2) moves the King, Firzan and Wazir to the first rank and the Dabbabas to the second. Ibn 'Arabshah's five manuscripts give a third order. These are recorded in the page's `disputed` readings.

</div>

<div class="section">

## Pawns

"Ten of the eleven Pawns were allotted, one to each of the ten types of piece ... All the Pawns moved and captured as in the ordinary game, but their promotion was restricted to the rank with which they were associated by name." A Pawn steps one square forward and takes one square diagonally forward. It has no double step. Each Pawn promotes on the far rank to its own piece. The Shah's Pawn becomes the Shahzada (Prince).

### The Pawns' Pawn

The eleventh Pawn is the Pawns' Pawn, which promotes three times.

1. "On reaching the end of the board he remained there as a 'dummy Pawn', immune from capture, until his owner chose to employ him to 'fork' two of the opponent's pieces, or to attack a piece which had no retreat open, when he could place the Pawns' Pawn in the necessary position to make the capture on the following move, and if this square was occupied by any piece whatever of either colour he could remove it and substitute the Pawn." Placing him is a move. A King is never removed to make room.
2. "After this the Pawns' Pawn continued to advance normally as a Pawn until he reached the end of the board again. He now became King's Pawn, and was placed upon that Pawn's original square" (f3 for White). While that square is occupied he may not enter the last rank.
3. "Finally, on reaching the end of the board for the third time, he became Shah masnu'a (adventitious King) with the King's move. The original KP became Shahzada (Prince)."

</div>

<div class="section">

## Winning

**Checkmate** wins. **Stalemate** loses for the player stalemated, as in shatranj: "the player who found himself in this predicament was held to have lost the game" (Murray, p. 229).

Only the Shah is mated. Murray says nothing to make the Prince or the adventitious King royal, and here they are not.

</div>

<div class="section">

## Special Rules

### The King's change of place

"Shah mat could not easily be given so long as other pieces were remaining in the army of the attacked King, for he could (once only) change places with another of his pieces when so checked or staled." Once in the game, a player whose King is in check or who has no move may exchange the King with any other piece of his own. The exchange must leave the King out of check. The piece given up was called the *fida* (victim).

### The citadels

"If a player could reach the citadel in his opponent's half of the board the game was drawn, unless that square were occupied by the shah masnu'a." A King that enters the enemy's citadel draws the game. He cannot enter it while the enemy's adventitious King stands there.

</div>

<div class="section">

## Not Played Here

- **Shah qam.** Murray: "Shah qam could not happen so long as the confined King had any of his own pieces remaining in his vicinity." *Shah qam* is the drawn game, but no source says what counts as the King's vicinity.

</div>

<div class="section">

## Attribution

H. J. R. Murray, *A History of Chess* (Oxford, 1913), pp. 229 and 344–5 (public domain), from the manuscript RAS and Ibn 'Arabshah's *'Aja'ib al-maqdur fi nawa'ib Timur*. Checked against Maastricht University and the Ludii Project, *Shatranj al-Kabir.lud* (Apache 2.0, citing Murray 1913: 344–345).

</div>
