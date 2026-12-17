---
playable: true
title: Briscola
slug: briscola
board: none
players: "2 or 4"
parent: italian-40
win: "61 or more of the 120 card points in the tricks taken; 60 each is a draw"
special: "Trick-taking with a trump suit set by a card turned up from the stock. There is no obligation to follow suit or to trump. After each trick both players draw from the stock. Aces (11) and threes (10) carry most of the points."
approximations:
  - feature: "A match"
    source: "A match is usually played as the best of three or five games."
    engine: "One game is played; a match is the players' own count."
  - feature: "Signals between partners"
    source: "Most groups let partners pass a little information about their cards, by agreed signs or by permitted questions."
    engine: "Partners pass no information: each seat sees only its own hand."
engine:
  components:
    deck:
      type: italian-40
  topology:
    type: tableau
    layout: radial
  players: [player1, player2]
  deal:
    playerCounts: [2, 4]
    defaultPlayers: 2
    perPlayer: 3
    community: 0
  plugins:
    italian-40:
      game: trick-taking
      rankOrder: [2, 4, 5, 6, 7, F, C, R, 3, 1]
      follow: free
      trump: turned-under
      refill: true
      partnerships: [[0, 2], [1, 3]]
      scoring:
        type: card-points
        values: { 1: 11, 3: 10, R: 4, C: 3, F: 2 }
published: true
---

## Briscola

Briscola is one of Italy's most popular card games: a trick-taking game in which you may play any card at any time, because there is no obligation to follow suit. The aim is to take card points rather than tricks. It is played by two players, or by four in two partnerships.

With four players the deal and the play go **counter-clockwise**.

### Equipment

One 40-card Italian pack (see the [hub page](../../)). The cards rank, and score, as follows:

| Rank (high to low) | Points |
|---|---|
| Asso (Ace) | 11 |
| 3 | 10 |
| Re (King) | 4 |
| Cavallo (Horse) | 3 |
| Fante (Jack) | 2 |
| 7, 6, 5, 4, 2 | 0 |

The pack holds 120 points. Note the three, which ranks second in every suit.

### The Deal

One player shuffles and deals **three cards** to each player. The next card is turned face up: its suit is **trumps** (the *briscola*) for the hand. The rest of the pack is placed face down as the stock, beside the turned card, sometimes covering half of it.

{{svg:briscola-board.svg "Briscola — table layout"}}

### The Play

The player on the dealer's right leads to the first trick; with two players, this is the non-dealer. Each player in turn plays one card. You may play **any card**: there is no obligation to follow suit or to trump.

A trick is won by the highest trump in it, or if it holds no trump, by the highest card of the suit led. A card of another suit that is not a trump cannot win.

The winner of the trick takes it face down, then draws the top card of the stock, and the other player draws the next (with four players, each player draws in turn after the winner). The winner leads to the next trick. When the stock runs out, the last card drawn is the turned-up trump. The remaining cards are then played out without drawing.

### Winning

When all the cards have been played, each side counts the card points in its tricks. A side with **61 or more** wins. If each side has 60, the game is a draw.

A match is usually played as the best of three or five games.

### Four Players

Two teams of two, partners sitting opposite each other. Each player is dealt three cards and plays and draws as above, in counter-clockwise order. Partners combine the points of their tricks. Most groups let partners pass a little information about their cards, by agreed signs or by permitted questions.

### Variants

**Tie at 60:** Pagat counts it as a draw; Wikipedia has another game played to decide it.

**Three players:** one 2 is removed so 39 cards remain, and each plays for themselves for the most points.

**Six players:** all four 2s are removed so 36 cards remain, and two teams of three play.

**To 120:** the first side to take 120 points over several deals wins.

**Briscola chiamata:** a five-player game in which all the cards are dealt, players bid, and the winner of the bidding names trumps and calls a card whose holder becomes a secret partner.

**Briscolone:** a version with no trumps, which some play with an obligation to follow suit.

### Attribution

Briscola. Traditional Italian card game. Rules checked against two sources: Pagat.com, *Briscola* (John McLeod, © 1995–2022, with contributions from Paolo Marino and Paolo Ronzoni), whose game this page follows, and Wikipedia, *Briscola*, which agrees on the pack, rank order and card points, the deal and the turned trump, play without following suit, drawing with the winner first, the 61-point target and play to the best of three or five. Where they differ, the difference is listed under Variants.
