---
playable: true
title: Pitch
slug: pitch
board: none
players: "4"
parent: standard-52
win: "First partnership to 21 or more points at the end of a hand in which it made its bid"
special: "All Fours with bidding: six cards each, one round of bids, and the winning bidder's first lead sets trumps. Four points are played for each hand (High, Low, Jack and Game), and a team that fails its bid is set back by the amount bid. Players may trump even when they can follow suit."
approximations:
  - feature: "A score that falls for ever"
    source: "Pagat gives no floor: 'A team's score can be negative' (https://www.pagat.com/allfours/pitch.html, checked 2026-12-17). A team that keeps bidding and going set can fall without end, and the target is never reached."
    engine: "An engine approximation, not a rule of the game: a team at −21 or below (the target, below zero) loses, as Pagat records Spades ending at −500. Without it a game whose bidders kept going set never ended."
engine:
  players: [north, east, south, west]
  components:
    deck:
      type: standard-52
      count: 1
      jokers: 0
  topology:
    type: tableau
    layout: radial
  deal:
    minPlayers: 4
    maxPlayers: 4
    defaultPlayers: 4
    perPlayer: 6
    community: 0
  partnerships: [[north, south], [east, west]]
  plugins:
    standard-52:
      game: trick-taking
      rankOrder: [2, 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K, A]
      auction: pitch
      trump: first-lead
      trumpAnytime: true
      scoring:
        type: all-fours
        smudge: 5
        gameValues: { 10: 10, A: 4, K: 3, Q: 2, J: 1 }
      target: 21
      # Engine approximation (see approximations): a team at -21 or below loses.
      floor: -21
published: true
disputed:
  - feature: "Minimum bid, and the dealer when everyone passes"
    readings:
      - source: "https://www.pagat.com/allfours/pitch.html, checked 2026-12-17"
        says: "Two, and the dealer must bid"
        describes: "Bids are two, three, four and smudge; if the first three pass the dealer must bid at least two (a force bid)."
      - source: "https://en.wikipedia.org/wiki/Pitch_(card_game), checked 2026-12-17"
        says: "One, and the hand is redealt"
        describes: "The minimum bid is 1; if no player bids, the same dealer deals again. Force bid and dealer stealing are listed as variations."
    engine: "Two, and the dealer must bid"
    because: "This page follows Pagat's partnership game throughout; Wikipedia's auction form is listed under Variants."
  - feature: "Who scores Low"
    readings:
      - source: "https://www.pagat.com/allfours/pitch.html, checked 2026-12-17"
        says: "The team that wins it"
        describes: "Low is awarded to the team which wins the trick containing the lowest trump in play."
      - source: "https://en.wikipedia.org/wiki/Pitch_(card_game), checked 2026-12-17"
        says: "The player dealt it"
        describes: "Its table gives Low to the original owner of the lowest trump out."
    engine: "The team that wins it"
    because: "Pagat's partnership game, which this page follows; Wikipedia also lists capturing Low as a variation of its own form."
  - feature: "Target score"
    readings:
      - source: "https://www.pagat.com/allfours/pitch.html, checked 2026-12-17"
        says: "21, won only on a hand the team bid and made"
        describes: "A team needs at least 21 points and can only win at the end of a hand in which it made its bid."
      - source: "https://en.wikipedia.org/wiki/Pitch_(card_game), checked 2026-12-17"
        says: "11, points counted in order"
        describes: "Played for a previously agreed target, usually 11 (partnerships often 21); the pitcher's points are counted first, then High, Low, Jack and Game."
    engine: "21, won only on a hand the team bid and made"
    because: "Pagat's partnership game; Wikipedia itself gives 21 as a typical partnership target."
---

## Pitch

Pitch, also known as Setback or High-Low-Jack, is All Fours with bidding added. Four players in two partnerships bid for the right to choose trumps, then play six tricks for four points. It is the partnership form described here; Pitch is also played by two or more players each for themselves (cutthroat).

{{svg:pitch-board.svg "Pitch — table layout"}}

### Equipment

One standard 52-card deck, no jokers. Cards rank A (high), K, Q, J, 10, 9, 8, 7, 6, 5, 4, 3, 2 (low) in every suit.

### Teams

Four players in two partnerships, partners sitting opposite each other. Dealing, bidding and play go clockwise.

### The Deal

Each player receives **six cards, dealt three at a time**. The rest of the pack is not used in the hand. The deal passes clockwise after each hand.

### Bidding

There is one round of bidding, beginning with the player to the dealer's left. Each player in turn either passes or bids higher than the bid before:

- **Two**, **three** or **four** points, or
- **Smudge**, a bid of five: the bidder undertakes to win all four points and all six tricks.

The dealer bids last and may **steal the bid** by bidding the same as the highest bid so far. If the other three players all pass, the dealer must bid at least two (a **force bid**).

The player who wins the bidding is the **pitcher**.

### The Play

The pitcher leads to the first trick. The suit of that card becomes **trumps** for the hand.

The winner of each trick leads to the next, and may lead any card.

- If you hold a card of the suit led, you must either follow suit or play a trump. You may trump on any trick, even when you could follow suit.
- If you hold no card of the suit led, you may play any card.

A trick is won by the highest trump in it or, if it holds no trump, by the highest card of the suit led.

### The Four Points

After the six tricks, one point is awarded for each of:

- **High:** to the team that held the highest trump in play.
- **Low:** to the team that won the trick containing the lowest trump in play.
- **Jack:** to the team that won the trick containing the jack of trumps. If the jack of trumps was not dealt, nobody scores this point.
- **Game:** to the team whose tricks hold the higher total of card values, counted as follows. If both teams have the same total, nobody scores this point.

| Card | Value for Game |
|---|---|
| Ten | 10 |
| Ace | 4 |
| King | 3 |
| Queen | 2 |
| Jack | 1 |
| 9 to 2 | 0 |

"In play" means among the 24 cards dealt, not the whole pack.

### Scoring

- If the pitcher's team takes at least as many points as it bid, it scores all the points it took.
- If it takes fewer, it is **set back**: the amount of the bid is subtracted from its score. A team's score can go below zero.
- The other team always scores whatever points it took.

A smudge is made only by taking all four points and winning all six tricks. A team that wins all six tricks without bidding smudge scores four, not five. A smudge bidder who loses a trick is set back five points; play continues to settle the other team's points.

### Winning

A team needs **21 or more points** to win, and can win only at the end of a hand in which it was the pitcher's team and **made its bid**. A team that reaches 21 when it was not the bidder, or that reaches 21 on the same hand as a team that made its bid, does not win on that hand.

### Variants

**Minimum bid of one, and no force bid:** Wikipedia's auction pitch has a minimum bid of one, makes four the highest bid (shoot the moon), and has the same dealer deal again if everyone passes. It lists the dealer's steal and the force bid as variations.

**Target of 11:** Wikipedia's auction pitch is usually played to 11 points. When more than one player could reach the target on the same hand, the pitcher's points are counted first, then High, Low, Jack and Game in that order.

**Low to the holder:** in Wikipedia's version, Low goes to the player who was dealt the lowest trump rather than the one who wins it.

**Draw:** after the bidding, players discard and draw replacements (trumps may not be discarded).

**Jokers:** some players add one or two jokers as extra trumps.

**Six players:** deal eight cards each, and each player discards two before play.

### Attribution

Pitch. Traditional American trick-taking game descended from the English game All Fours; also called Setback and High-Low-Jack. Rules checked against two sources: Pagat.com, *Pitch* (John McLeod, © 1996–2004), whose partnership game this page follows, and Wikipedia, *Pitch (card game)*, the source for bidding beginning to the dealer's left, which Pagat does not state. Where the two disagree (minimum bid, the force bid, the target, and who scores Low) this page plays Pagat's rule and lists Wikipedia's under Variants.
