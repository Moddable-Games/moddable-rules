---
playable: true
title: Oh Hell
slug: oh-hell
board: none
players: "3–7"
parent: standard-52
win: "Highest cumulative score after the last hand"
special: "Exact-bid trick-taking: every player bids the number of tricks they will take, and only an exact bid earns the bonus. Hand size falls by one card each deal to a single card, then climbs back. The dealer bids last and may not make the bids add up to the tricks available (the hook)."
approximations:
  - feature: "Choosing the first dealer"
    source: "Players draw cards and the highest card deals first."
    engine: "The last seat deals the first hand; the deal then passes clockwise as the page says."
  - feature: "Changing a bid"
    source: "A bid may be changed only until the next player to the left has bid."
    engine: "A bid is final once made."
engine:
  components:
    deck:
      type: standard-52
      count: 1
      jokers: 0
  topology:
    type: tableau
    layout: radial
  deal:
    minPlayers: 3
    maxPlayers: 7
    defaultPlayers: 4
    perPlayer: 10
    community: 0
  plugins:
    standard-52:
      game: trick-taking
      rankOrder: [2, 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K, A]
      handSizes:
        start: { 3: 10, 4: 10, 5: 10, 6: 8, 7: 7 }
        then: down-up
      trump: next-card
      bidding:
        min: 0
        hook: true
      scoring:
        type: exact
        perTrick: 1
        bonus: 10
published: true
---

## Oh Hell

Oh Hell is a trick-taking game for 3 to 7 players in which the aim is not to take as many tricks as possible but to take exactly as many as you bid. The hand size changes every deal, so each hand asks a different question: with ten cards you must judge how many will win, and with one card you must judge whether yours will. It is best with 4 to 6 players.

{{svg:oh-hell-board.svg "Oh Hell — table layout"}}

### Equipment

One standard 52-card deck, no jokers. Cards rank A (high), K, Q, J, 10, 9, 8, 7, 6, 5, 4, 3, 2 (low) in every suit.

### The Deal

Players draw cards and the highest card deals first. The deal passes clockwise after every hand.

The number of cards dealt to each player in the first hand depends on the number of players:

| Players | Cards in the first hand |
|---|---|
| 3, 4 or 5 | 10 |
| 6 | 8 |
| 7 | 7 |

Each following hand has one card fewer, down to a hand of one card each. After the one-card hand, each hand has one card more, back up to the starting size. With 7 players the hands are 7, 6, 5, 4, 3, 2, 1, 2, 3, 4, 5, 6, 7: thirteen hands in all.

After dealing, the dealer turns the next card of the pack face up. Its suit is **trumps** for the hand. The rest of the pack is put aside face down with the turned card on top, and is not used in the hand.

### Bidding

Starting with the player to the dealer's left and going clockwise, each player says how many tricks they will take. The dealer bids last.

- Everyone must bid. There is no pass, but a bid of zero is allowed.
- A bid may be changed only until the next player to the left has bid.
- **The hook:** the dealer may not bid the number that would make the total of all bids equal to the number of tricks in the hand. At least one player is therefore bound to miss.

The scorer writes the bids down.

### The Play

The player to the dealer's left leads to the first trick and may lead any card, trumps included. Play goes clockwise.

- You must follow the suit led if you can.
- If you cannot follow suit you may play any card, including a trump.

A trick is won by the highest trump in it or, if it holds no trump, by the highest card of the suit led. The winner of each trick leads to the next.

### Scoring

At the end of each hand every player scores **1 point for each trick they took**, and a player who took **exactly** the number of tricks they bid scores a **bonus of 10 points** as well. A player who missed their bid, over or under, scores only their tricks.

| Result | Score |
|---|---|
| Bid made exactly | 10 + 1 per trick taken |
| Bid missed | 1 per trick taken |

A bid of zero made exactly scores 10.

### Winning

When the last hand has been played, the player with the highest cumulative score wins.

### Variants

**Exact bids only (Blackout or Blob):** only a player who makes their bid exactly scores, getting 10 plus the number of tricks bid. Pagat gives this as the simplest scoring and Wikipedia as its "simple scoring".

**Bids of zero:** some players score a zero bid made as 5 points, or 5 plus the number of cards dealt (Pagat); Wikipedia gives 5 plus the number of tricks available.

**Order of hands:** start at one card and rise to the maximum, or go only down, or only up. Some play two one-card hands in the middle, or deal up to 13 cards each with four players.

**No trumps when every card is dealt:** if the deck runs out so no card can be turned, the hand is played without trumps (Pagat's variations; Wikipedia's Oh Pshaw).

**Trumps:** spades may always be trumps, or the trump suit may rotate in a fixed order each hand.

**No hook:** the dealer may bid any number, or all players bid together by showing fingers.

### Attribution

Oh Hell. Traditional trick-taking game, also called Oh Well, Blackout, Blob and Up and Down the River, and closely related to Contract Whist. Rules checked against two sources: Pagat.com, *Oh Hell!* (John McLeod, © 1996–2018, originally based on a contribution from Carter Hoerr), whose standard game this page follows, and Wikipedia, *Oh hell*, which agrees on the players, deal sequence, trumps, bidding, the hook, play and the common scoring of 1 per trick plus a 10-point bonus for an exact bid.
