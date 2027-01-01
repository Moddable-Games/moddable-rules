---
playable: true
title: Spades
slug: spades
board: "none"
players: "4"
parent: standard-52
win: "First partnership to 500 points (the higher score if both reach 500 on the same hand)"
special: "Partnership trick-taking. Spades are always trump. Players bid their predicted tricks; tricks below bid incur a penalty. Nil bid (zero tricks) earns a large bonus if made."
approximations:
  - feature: "Optional rules"
    source: "'Blind Nil (optional)', 'Joker Variant'"
    engine: "Not played. Nil is bid as 0, after the bidder has seen their cards."
  - feature: "Tricks taken by a nil bidder"
    source: "The page scores a nil bid on its own and does not say what the nil bidder's tricks count for."
    engine: "They do not count towards the partner's bid and are counted as bags, as Pagat gives it."
  - feature: "A score that only falls"
    source: "The page ends the game only at 500 points. Pagat's Spades (pagat.com/auctionwhist/spades.html) records a variation: 'Some play that if a side's cumulative score is minus 500 or worse, that side loses the game'."
    engine: "That variation is played: a partnership whose score falls to minus 500 or below loses, and the other wins. Without it, partnerships that kept going set drove their scores down for ever and the game never ended."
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
    perPlayer: 13
    community: 0
  partnerships: [[north, south], [east, west]]
  plugins:
    standard-52:
      game: trick-taking
      rankOrder: [2, 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K, A]
      trump: spades
      breaking: spades
      bidding:
        min: 0
        max: 13
        nil: true
      scoring:
        type: contract
        perTrick: 10
        bagLimit: 10
        bagPenalty: 100
        nil: 100
      target: 500
      # Pagat's variation: "if a side's cumulative score is minus 500 or
      # worse, that side loses the game".
      floor: -500
published: true
---

## Spades

Spades is a partnership trick-taking game for four players (two teams of two). Spades are permanently trump. Before each hand, each player bids how many tricks they expect to win, and the partnership must collectively make their bid to score positively. Bags (overtricks) accumulate toward a penalty.

{{svg:spades-board.svg "Spades — table layout"}}

### Setup

- 4 players in fixed partnerships (North–South and East–West).
- Standard 52-card deck. No jokers (jokers are added in some variants; see below).
- Partners sit opposite each other.
- The player to the left of the dealer leads.

### Deal

Shuffle and deal all 52 cards clockwise (13 per player). The dealer rotates clockwise each hand.

### Card Rankings

**Spades (trump):** High to low within Spades: A, K, Q, J, 10, 9, 8, 7, 6, 5, 4, 3, 2.

**Other suits:** A, K, Q, J, 10, 9, 8, 7, 6, 5, 4, 3, 2 within each suit.

Spades always beat non-Spades. Among Spades, higher rank wins.

### Bidding

Starting with the player left of the dealer, each player bids the number of tricks they personally expect to win (0–13). The partnership’s bid is the sum of the two partners’ bids.

**Nil bid:** A player may bid Nil (zero), declaring they will win no tricks. If successful, the partnership scores 100 points bonus. If the Nil bidder wins any trick, the bid fails and the partnership scores −100 instead. The partner’s bid is scored separately.

**Blind Nil (optional):** A player with a very weak hand may bid Blind Nil before looking at their cards. Success: +200; failure: −200. Typically restricted to teams that are at least 100 points behind.

### Play

The player left of the dealer leads first. Players must follow suit if able. If unable to follow suit, they may play any card (including a Spade).

**Leading Spades:** Spades may not be led until:
- Spades have been “broken” (a Spade has been played off-suit in a previous trick), OR
- A player has only Spades remaining in hand.

The highest card of the led suit wins the trick, unless one or more Spades have been played, in which case the highest Spade wins. The winner leads the next trick.

### Scoring

At the end of each hand (after all 13 tricks are played):

**Made bid:** If the partnership won tricks ≥ their combined bid:
- Score = bid × 10 (for each trick bid and made)
- Each trick won above the bid (overtrick / “bag”) = +1 point per bag.

**Failed bid:** If the partnership won tricks < their combined bid:
- Score = −(bid × 10)

**Bags penalty:** Every 10 bags accumulated over the course of the game costs the partnership −100 points. The bag counter resets after each penalty.

**Nil bid scoring** (separate from partnership’s trick score):
| Result | Nil score |
|---|---|
| Nil made | +100 |
| Nil failed | −100 |
| Blind Nil made | +200 |
| Blind Nil failed | −200 |

### End of Game

Play continues until one or both partnerships reach 500 points. The partnership with 500+ points wins. If both reach 500 on the same hand, the one with the higher score wins. If tied, play additional hands until the tie breaks. A partnership whose score falls to −500 or below loses the game at once (a variation Pagat records, played here so that the game always ends).

### Joker Variant

Some versions add 2 Jokers: Big Joker (highest Spade) and Little Joker (second-highest Spade). Rank order becomes: Big Joker > Little Joker > A♠ > K♠ … 2♠. One non-Spade card is removed from the deck to maintain 52 total (typically the 2 of Clubs).

### Attribution

Spades. Traditional American partnership card game, popularized in the 1930s–40s. Public domain. Standard rules confirmed from Pagat.com.
