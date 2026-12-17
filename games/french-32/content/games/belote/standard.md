---
playable: true
title: Belote
slug: belote
board: none
players: "4"
parent: french-32
win: "First team to 1,000 points"
special: "Four players in two partnerships. Trumps are chosen by taking a turned-up card or, in a second round, naming another suit. In trumps the Jack (20) and 9 (14) become the highest cards. Sequences, squares and the King and Queen of trumps (Belote-Rebelote) score as declarations. The taking side must score at least as much as the other, or lose everything to them."
approximations:
  - feature: "The pack between deals"
    source: "The pack is not shuffled between deals; the player on the dealer's left cuts."
    engine: "Each deal is shuffled from the game's seed."
  - feature: "Announcing declarations"
    source: "Each player announces their declaration as they play their card to the first trick."
    engine: "Every declaration in a hand is announced for its holder when play begins, and shown on the table until the first trick is played."
  - feature: "Choosing the first dealer"
    source: "Play, the deal and the bidding go counter-clockwise."
    engine: "The last seat deals the first hand; the deal then passes to the right."
  - feature: "Two squares of the same value"
    source: "A higher value beats a lower one, and a square beats a sequence of five. Between equal sequences, the one with the higher top card wins."
    engine: "Two squares of the same value (four Aces and four Kings) are compared like sequences: the higher rank wins."
engine:
  components:
    deck:
      type: standard-52
      subset: [7, 8, 9, 10, J, Q, K, A]
  topology:
    type: tableau
    layout: radial
  players: [player1, player2, player3, player4]
  deal:
    minPlayers: 4
    maxPlayers: 4
    defaultPlayers: 4
    perPlayer: 5
    community: 0
  plugins:
    french-32:
      game: trump-points
      rankOrder: [7, 8, 9, J, Q, K, 10, A]
      trumpOrder: [7, 8, Q, K, 10, A, 9, J]
      values: { A: 11, 10: 10, K: 4, Q: 3, J: 2 }
      trumpValues: { J: 20, 9: 14, A: 11, 10: 10, K: 4, Q: 3 }
      lastTrick: 10
      capot: 100
      dealBefore: [3, 2]
      dealAfter: { taker: 2, others: 3 }
      partnerships: [[0, 2], [1, 3]]
      declarations:
        sequenceOrder: [7, 8, 9, 10, J, Q, K, A]
        sequences: { 3: 20, 4: 50, 5: 100 }
        squares: { J: 200, 9: 150, A: 100, 10: 100, K: 100, Q: 100 }
        royal: 20
      target: 1000
published: true
---

## Belote

Belote is the most popular card game in France. Four players play in two partnerships, partners sitting opposite each other. In each deal one player takes the contract by choosing trumps, and their side must then score at least as many points as the other side.

Play, the deal and the bidding go **counter-clockwise**.

### Equipment

One 32-card pack (see the [hub page](../../)). The ranking and point values of the cards depend on whether their suit is trumps:

| Trumps (high to low) | Points | Other suits (high to low) | Points |
|---|---|---|---|
| Jack | 20 | Ace | 11 |
| 9 | 14 | 10 | 10 |
| Ace | 11 | King | 4 |
| 10 | 10 | Queen | 3 |
| King | 4 | Jack | 2 |
| Queen | 3 | 9 | 0 |
| 8 | 0 | 8 | 0 |
| 7 | 0 | 7 | 0 |

The last trick is worth 10 extra points (**dix de der**), so each deal is worth 162 card points.

### The Deal

The pack is not shuffled between deals; the player on the dealer's left cuts. The dealer deals three cards to each player, then two to each, and turns the next card face up on the table.

{{svg:belote-board.svg "Belote — table layout"}}

### Bidding

**First round:** starting with the player on the dealer's right, each player in turn either passes or **takes**, accepting the suit of the turned-up card as trumps.

**Second round:** if all four pass, there is a second round in the same order, in which each player may take by naming any other suit as trumps.

If all four pass again, the cards are gathered and the next player deals. The bidding ends as soon as someone takes; that player is the **taker**, and the taker's partner plays on the taker's side.

**The rest of the deal:** the taker picks up the turned-up card, whatever trumps are. The dealer then deals the rest of the pack, starting with the player on the dealer's right and ending with the dealer: two cards to the taker and three to everyone else. Everyone now holds eight cards.

### The Play

The player on the dealer's right leads to the first trick; the winner of each trick leads to the next.

- You must follow the suit led if you can.
- When trumps are led, you must play a higher trump than any already in the trick if you can.
- If you cannot follow suit and an opponent is winning the trick, you must play a trump if you can. If the opponent has already trumped, you must beat their trump if you can, and if you cannot, you must still play a lower trump.
- If you cannot follow suit and your partner is winning the trick, you may play any card.

A trick is won by the highest trump in it, or if it holds no trump, by the highest card of the suit led.

### Declarations

Cards held at the start of play may score as declarations.

**Sequences** of consecutive cards in one suit, in the order Ace, King, Queen, Jack, 10, 9, 8, 7:

| Declaration | Points |
|---|---|
| Three in sequence (*tierce*) | 20 |
| Four in sequence (*cinquante*) | 50 |
| Five in sequence (*cent*) | 100 |

A longer sequence counts as a sequence of five.

**Squares** (*carrés*), all four cards of one rank:

| Square | Points |
|---|---|
| Four Jacks | 200 |
| Four 9s | 150 |
| Four Aces, Tens, Kings or Queens | 100 |

Four 8s or four 7s score nothing. No card may be used in two declarations.

**Announcing:** each player announces their declaration as they play their card to the first trick, saying for example "a sequence of four". Once the first trick has been played, the declarations are compared, and the other side may ask to see the cards.

**Only one side scores declarations:** the side holding the best declaration scores all of its own declarations, and the other side scores none. A higher value beats a lower one, and a square beats a sequence of five. Between equal sequences, the one with the higher top card wins; if they are still equal, one in trumps wins, and otherwise the one belonging to the player who comes first counting from the dealer's right.

**Belote-Rebelote:** a player holding the King and Queen of trumps scores 20 for their side, whatever the other declarations. They say "Belote" when playing the first of the two and "Rebelote" when playing the second.

### Scoring

At the end of the deal each side adds up the card points in its tricks, including the 10 for the last trick, and its declarations.

- **Contract made:** if the taker's side has at least as many points as the other side, each side scores its own points.
- **Contract failed** (*dedans*, "inside"): the other side scores 162 plus every declaration made by either side, and the taker's side scores nothing.
- **Capot:** a side that wins every trick scores 100 instead of 10 for the last trick, 252 in all, plus its declarations. The side that took no tricks loses its declarations except Belote-Rebelote.

### Winning

Deals continue until a team reaches **1,000 points**; that team wins. If both teams reach 1,000 in the same deal, the game is a draw.

### Variants

**Who bids first:** Wikipedia starts the bidding with the player on the dealer's left; Pagat, followed here, with the player on the dealer's right, so that the bidding goes the same way as the play.

**The dealer's second bid:** Wikipedia lets the dealer choose any suit in the second round, including that of the turned-up card.

**Clockwise play:** common in some places.

**No declarations:** tournaments and many players count only Belote-Rebelote.

**Ties:** some players hold a tied deal's points over (*litige*) for the side that wins the next deal, or require the taker to beat the other side outright.

**Belote coinchée** (or *contrée*): players bid the number of points they will make, from 80 up, with a named trump suit, and may double (*coinche*) and redouble an opponent's bid.

### Attribution

Belote. Traditional French card game. Rules checked against two sources: Pagat.com, *Belote* (based on a contribution from Jean-Pierre Coulon, edited by Nick Wedd and John McLeod, © John McLeod 1995–2010), whose game this page follows, and Wikipedia, *Belote*, which agrees on the pack, card ranks and values in and out of trumps, the 162 points with dix de der, the 3 + 2 deal and the turned-up card, the two rounds of bidding, the duty to follow suit, trump and overtrump except when a partner is winning, the values of sequences, squares and Belote-Rebelote, the rule that only the side with the best declaration scores, capot at 252 and the 1,000-point game. Where they differ, the difference is listed under Variants.
