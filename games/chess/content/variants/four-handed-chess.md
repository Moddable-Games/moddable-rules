---
playable: true
title: Four-Handed Chess (Chaturaji)
slug: four-handed-chess
board: 8×8
players: 4
parent: chess
win: "Sinhasana (a King on an enemy King's throne) or Chaturaji (keep your King and take the other three)"
special: "Indian four-handed dice chess (al-Biruni c. 1030; Raghunandana c. 1500). No check: Kings are taken like any piece. One long die names the piece to move. Victory by Sinhasana or Chaturaji."
approximations:
  - feature: "A throw that names no piece able to move"
    source: "Murray, A History of Chess (1913), p. 73"
    says: "Neither source again has anything to say as to what was done in cases in which the dice gave impossible moves ... Did the player lose his turn, or could he throw again?"
    engine: "The turn passes to the next player."
    because: "Neither account answers the question; passing is the reading that adds no rule of its own."
  - feature: "Every King gone with no Sinhasana or Chaturaji"
    source: "Murray, A History of Chess (1913), pp. 70-2"
    says: "The poem only deals with the stakes realized by the capture of the Kings or the taking of their thrones."
    engine: "The game ends and the player with the most points, by al-Biruni's values, wins; equal points draw."
    because: "No form of victory remains possible, and al-Biruni says the division of the stakes was governed by the number and value of the pieces taken."
  - feature: "Nripakrishta and Naukakrishta (the exchanges of Kings and of Boats)"
    source: "Murray, A History of Chess (1913), pp. 70-1"
    says: "If you have two Kings in your hand, and your own King is still there, the King who is taken by the enemy is taken back again ... (There is a gap here.)"
    engine: "Not played."
    because: "The slokas on the King exchange do not say who may exchange which King, and the rules for the Boat exchange are lost."
disputed:
  - feature: "The dice"
    readings:
      - source: "Raghunandana, Tithitattva, in Murray (1913), pp. 68-73"
        says: "One long die, faces 2 to 5"
        describes: "the poem does not seem to contemplate the use of more than a single die ... The chaturaji die would presumably have had faces 2 + 5, 3 + 4."
      - source: "al-Biruni, India, in Murray (1913), p. 58"
        says: "Two dice, 1 counted as 5 and 6 as 4"
        describes: "They play chess, four persons at a time, with a pair of dice ... if the dice show 5 or 6, the player takes 1 instead of 5, and 4 instead of 6."
    engine: "One long die, faces 2 to 5"
    because: "Raghunandana's is the fuller account and the one played here; Murray calls al-Biruni's cubical die 'only a substitute for the oblong die'."
  - feature: "Which way the turn goes round"
    readings:
      - source: "Forbes, History of Chess (1860), as reported by Murray (1913), p. 72"
        says: "Clockwise"
        describes: "From the advice in sloka 38 to take the Elephant on the left in preference to that on the right, Forbes argued that the move went in the opposite direction, and prima facie his argument seems sound."
      - source: "Murray (1913), p. 72"
        says: "Counter-clockwise"
        describes: "The analogy of other four-handed Indian games, Pachisi, Chaupur, &c., would require the move to go round in a counter-clockwise direction."
    engine: "Clockwise"
    because: "The one argument drawn from the poem itself points clockwise, and Murray finds it sound."
engine:
  # Raghunandana's Tithitattva, in H. J. R. Murray, A History of Chess (1913),
  # pp. 68-75, the fullest account and the one played here. Al-Biruni's India
  # (c. 1030, Murray pp. 57-9) gives the piece values; where the two differ the
  # reading played is recorded under `disputed`. Positions checked against
  # Ludii's Chaturaji.lud (Murray 1913: 68-75).
  topology:
    type: grid
    rows: 8
    cols: 8
  # "place the red forces in front, the green to the right, the yellow at the
  # back, and the black to the left" (sloka 2). Seats in turn order, which runs
  # clockwise (Forbes, from sloka 38): red (south), black (west), yellow
  # (north), green (east).
  players: [red, black, yellow, green]
  pieces:
    set: mce-chaturaji
    drawnAs: { elephant: rook, horse: knight }
  vocabulary:
    king:
      symbols: { 0: rK, 1: bK, 2: yK, 3: gK }
    elephant:
      symbols: { 0: rE, 1: bE, 2: yE, 3: gE }
    horse:
      symbols: { 0: rH, 1: bH, 2: yH, 3: gH }
    boat:
      symbols: { 0: rB, 1: bB, 2: yB, 3: gB }
    pawn:
      symbols: { 0: rP, 1: bP, 2: yP, 3: gP }
  # "To the left of the King (raja) place the Elephant (gaja), then the Horse
  # (asva), then the Boat (nauka), and then four Pawns in front. Opposite place
  # the Boat in the corner, the Horse in the second square, the Elephant in the
  # third, and the King in the fourth. In front of each place a Pawn" (3-5).
  setup: "bB,bP,2,yK,yE,yH,yB/bH,bP,2,yP,yP,yP,yP/bE,bP,6/bK,bP,6/6,gP,gK/6,gP,gE/rP,rP,rP,rP,2,gP,gH/rB,rH,rE,rK,2,gP,gB"
  render:
    seatTurns: [0, "3/4", "1/2", "1/4"]
    cellSize: 40
  plugins:
    chess:
      playerCount: 4
      advancement:
        0: [-1, 0]
        1: [0, 1]
        2: [1, 0]
        3: [0, -1]
      doubleStep: false
      castling: false
      enPassant: false
      # "It is a peculiarity of the game that the King is not obliged to move
      # when attacked, and that the King is liable to capture precisely in the
      # same way that every other piece is" (Murray). A player who has lost his
      # King plays on: al-Biruni scores Kings taken "if the winner is no longer
      # in possession of his own King".
      noCheck: true
      # "In the poem red and yellow are allies, green and black."
      teams: [[0, 2], [1, 3]]
      pieces:
        # "the Elephant moves at pleasure in the four cardinal directions" (7).
        elephant: { type: rider, dirs: orthogonal }
        # "The Horse (turamga) moves aslant, crossing three squares at a time" (8).
        horse: { type: leaper, offsets: knight }
        # "the Boat moves aslant two squares at a time" (8); al-Biruni: "to the
        # third square in the diagonal direction, as the Elephant moves in our
        # chess", a leap.
        boat:
          type: leaper
          offsets: [[-2, -2], [-2, 2], [2, -2], [2, 2]]
      # "On throwing 5, play Pawn or King; if 4, the Elephant; if 3, the Horse;
      # if 2, then the Boat must move" (5-6), with the oblong die whose faces
      # are "2 + 5, 3 + 4" (Murray). One die: "the poem does not seem to
      # contemplate the use of more than a single die".
      throws:
        faces: [2, 3, 4, 5]
        moves:
          5: [pawn, king]
          4: [elephant]
          3: [horse]
          2: [boat]
      # Al-Biruni: "The value of the King is 5, that of the Elephant 4, of the
      # Horse 3, of the Rook 2, and of the Pawn 1."
      captureValues: { pawn: 1, boat: 2, horse: 3, elephant: 4, king: 5 }
      # I. Sinhasana: "If a King enters the square of another King ... he is
      # said to have gained a Sinhasana. If he takes the King when he gains
      # Sinhasana, he gains a double stake; otherwise it is a single one. If the
      # King mounts his ally's throne, he gains a Sinhasana, and takes over the
      # command of both armies" (14-16).
      # II. Chaturaji: "If you still keep your own King, and take the other
      # Kings, you obtain Chaturaji. If your own King slays the others ... a
      # double stake ... If the King slays the other Kings on their own squares,
      # his stakes are fourfold. If, at the same time, Sinhasana and Chaturaji
      # are both possible, the latter deserves the preference" (18-21).
      # V. Kakakashtha: "If there are no forces left upon the board ... It is a
      # drawn game" (31).
      victories:
        throne: { enemy: win, ally: command }
        sweep: win
      # IV. Shatpada, as Murray reads it: promotion only on the opposite edge,
      # "not allowed on the squares originally occupied by King or Elephant" (27)
      # nor "in the corner" (25); "to the rank of the master-piece of the file"
      # (25), "probably also ... until the master-piece of the file has been
      # lost. Probably in such a case it is debarred from moving to the 8th
      # rank"; "if the player has three Pawns left ... he cannot take Shatpada"
      # (29); with only "the Boat [and] one Pawn ... no square matters to him"
      # (30), and he may promote "to the rank of any piece, King included".
      fileMasterPromotion:
        barredOrigins: [king, elephant]
        corners: barred
        pawnsAtMost: 2
        lastStand: [boat, pawn]
      # VI. Vrihannauka: "If a square is occupied, and on the four squares behind
      # it the four Boats are collected, he who causes this to happen by his
      # Boat obtains all four ships" (35): a Boat completing a 2 x 2 square of
      # Boats takes the other three.
      squareCapture: boat
---

## Overview

{{svg:four-handed-chess-board.svg "Four-Handed Chess (Chaturaji) — starting position"}}

Chaturaji ("four kings") is the four-handed dice chess of medieval India. Al-Biruni described it around 1030 in his *India*; a fuller account survives in Raghunandana's *Tithitattva* (c. 1500), a dialogue in which the sage Vyasa explains the game to King Yudhisthira. H. J. R. Murray translated it in *A History of Chess* (1913), and found the two accounts "consistent with one another" on the names, positions and moves of the pieces and the throws of the dice.

This page plays Raghunandana's account, the fuller of the two, as Murray reads it. Al-Biruni supplies the value of each piece, which the poem does not give. Where the sources leave something open, the reading played here is stated.

## Board and Setup

An 8×8 board. "Place the red forces in front, the green to the right, the yellow at the back, and the black to the left":

- **Red**: south
- **Black**: west
- **Yellow**: north
- **Green**: east

Each army holds a corner. "To the left of the King, place the Elephant, then the Horse, then the Boat, and then four Pawns in front ... Opposite place the Boat in the corner, the Horse in the second square, the Elephant in the third, and the King in the fourth. In front of each place a Pawn."

| Army | Boat | Horse | Elephant | King | Pawns |
|---|---|---|---|---|---|
| Red | a1 | b1 | c1 | d1 | a2–d2 |
| Black | a8 | a7 | a6 | a5 | b8–b5 |
| Yellow | h8 | g8 | f8 | e8 | h7–e7 |
| Green | h1 | h2 | h3 | h4 | g1–g4 |

"In the poem red and yellow are allies, green and black" (Murray): partners sit opposite each other.

## Pieces

- **King** — "moves one square in every direction".
- **Elephant** — "moves at pleasure in the four cardinal directions", as a modern Rook.
- **Horse** — "moves aslant, crossing three squares at a time", as a Knight.
- **Boat** — "moves aslant two squares at a time": a leap to the second square diagonally, jumping the square between (al-Biruni: "as the Elephant moves in our chess").
- **Pawn** — "moves the same [one square], only forwards, and takes what happens to be in either angle in advance". There is no double step. Each army's Pawns advance away from its own edge.

## The Throw

"On throwing 5, play Pawn or King; if 4, the Elephant; if 3, the Horse; if 2, then the Boat must move." The die is the long die of four faces, 2, 3, 4 and 5 (Murray: "The chaturaji die would presumably have had faces 2 + 5, 3 + 4"). Each turn the player throws once and moves one piece of the kind thrown.

Neither source says what happens when the throw names a piece that cannot move. Murray asks: "Did the player lose his turn, or could he throw again?" Here the turn passes.

## Kings and Captures

"It is a peculiarity of the game that the King is not obliged to move when attacked, and that the King is liable to capture precisely in the same way that every other piece is liable in the ordinary game" (Murray). There is no check. A player who has lost his King plays on with the rest of his army.

Any piece may be taken, an ally's included: "it was equally profitable to capture the ally's King or an enemy's King".

Captures are counted with al-Biruni's values:

| Piece | Value |
|---|---|
| Pawn | 1 |
| Boat | 2 |
| Horse | 3 |
| Elephant | 4 |
| King | 5 |

## Winning

The poem names the ways of winning and their stakes.

**Sinhasana (the throne).** "If a King enters the square of another King ... he is said to have gained a Sinhasana. If he takes the King when he gains Sinhasana, he gains a double stake; otherwise it is a single one." Entering an enemy King's starting square wins the game.

"If the King mounts his ally's throne, he gains a Sinhasana, and takes over the command of both armies." The ally leaves the game, and his army is moved by the player who took the throne. Armies under one command do not take each other.

**Chaturaji (the four Kings).** "If you still keep your own King, and take the other Kings, you obtain Chaturaji. If your own King slays the others in obtaining Chaturaji, you gain a double stake ... If the King slays the other Kings on their own squares, his stakes are fourfold." Where a move gains both, "the latter deserves the preference".

**Kakakashtha (a draw).** "If there are no forces left upon the board it is called Kakakashtha ... It is a drawn game."

If every King has gone without either victory, the sources say nothing more. Here the game ends there, and the player with the most points wins.

## Special Rules

**Shatpada (Pawn promotion).** "If a Pawn reaches the edge excepting in the corner and the King's square, he assumes the power of the square." Murray reads the slokas this way, and it is played so:

- A Pawn promotes only on the edge opposite its start.
- "Promotion is not allowed on the squares originally occupied by King or Elephant", nor in a corner.
- "Promotion is to the rank of the master-piece of the file": the piece of the Pawn's own army that started on the line it advances along. For Red, the a- to d-files give Boat, Horse, Elephant and King.
- "probably also ... until the master-piece of the file has been lost. Probably in such a case it is debarred from moving to the 8th rank." A Pawn that cannot promote may not step onto the edge.
- "If the player has three Pawns left ... he cannot take Shatpada": a player promotes only with two Pawns or fewer.
- "When a player has lost all his superior men save his Boat and one Pawn he may promote this Pawn on any square of the opposite edge to the rank of any piece, King included."

**Vrihannauka (the Boat's triumph).** "If a square is occupied, and on the four squares behind it the four Boats are collected, he who causes this to happen by his Boat obtains all four ships." A Boat that completes a 2×2 square of the four Boats takes the other three.

## Turn Order

Murray: "We do not know for certain how the move circulated." Forbes argued from the poem's advice to take the left-hand Elephant that it went clockwise, and Murray found that argument "prima facie ... sound". Play here goes clockwise: Red, Black, Yellow, Green.

## Not Played Here

- **Nripakrishta** (the exchange of Kings, slokas 22–24). "If you have two Kings in your hand, and your own King is still there, the King who is taken by the enemy is taken back again." The slokas do not say clearly who may exchange which King, and Murray offers no reading.
- **Naukakrishta** (the exchange of Boats). The text has a gap where this rule should be: "the rules that define the circumstances under which the exchange of Boats was permitted are wanting" (Murray).
- **Al-Biruni's pair of dice.** Al-Biruni has two dice thrown, with 1 counted as 5 and 6 as 4. The poem has one die, and that is what is played here.

## Attribution

Raghunandana, *Tithitattva* (c. 1500), and al-Biruni, *India* (c. 1030), as translated and discussed in H. J. R. Murray, *A History of Chess* (Oxford, 1913), pp. 57–9 and 68–75 (public domain). The starting position was checked against Ludii's Chaturaji (Apache 2.0, citing Murray 1913: 68–75) and Wikipedia, *Chaturaji* (CC BY-SA).
