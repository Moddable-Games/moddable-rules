---
playable: true
title: Chicago (Four-Deal Bridge)
slug: chicago
board: "none"
players: "4"
parent: standard-52
win: "Higher total after four deals"
special: "Contract Bridge complete in four deals: each deal's vulnerability is fixed, games are scored as they are made, and the partnership with the higher total after the fourth deal wins."
approximations:
  - feature: "Honours"
    source: "Pagat's Chicago section gives no rule for honours; Rubber Bridge scores them optionally."
    engine: "Not scored, as in the engine's Rubber Bridge."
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
      partnerships: [[north, south], [east, west]]
      auction: contract
      # "Hand 1: Dealer North"; the deal passes clockwise.
      firstDealer: north
      scoring:
        type: chicago
        deals: 4
        # "Hand 1 ... neither side vulnerable", "Hand 2 ... North-South
        # vulnerable", "Hand 3 ... East-West vulnerable", "Hand 4 ... both
        # sides vulnerable"
        vulnerable: [[], [north, south], [east, west], [north, east, south, west]]
        # "The game bonus is 500 when vulnerable, 300 when not vulnerable."
        gameBonus: { vulnerable: 500, notVulnerable: 300 }
        # A part score in hand 4 that does not complete a game scores 100.
        lastPartScore: 100
        # "If all four players pass, the cards are shuffled again and the hand
        # redealt by the same dealer."
        passedOut: same-dealer
published: true
---

## Chicago (Four-Deal Bridge)

Chicago is Contract Bridge played as a match of exactly four deals. Rubber Bridge runs until one partnership has won two games, however long that takes. Chicago is over after the fourth deal, which is why it became the usual game in clubs where players come and go.

{{svg:bridge-chicago-board.svg "Chicago — table layout"}}

### Setup

Four players in two partnerships, North-South against East-West, partners sitting opposite. A standard 52-card pack, all thirteen cards dealt to each player.

### Bidding and play

The auction and the play are those of [Rubber Bridge](../standard/): the dealer calls first, the highest bid becomes the contract, either side may double and redouble, and the declarer plays the dummy's cards.

### The four deals

Each deal has a fixed dealer and a fixed vulnerability:

| Deal | Dealer | Vulnerable |
|---|---|---|
| 1 | North | Neither side |
| 2 | East | North-South |
| 3 | South | East-West |
| 4 | West | Both sides |

If all four players pass, the cards are shuffled again and the same dealer deals that hand again. A passed-out deal does not count as one of the four.

### Scoring

Trick points, overtricks, undertricks, doubling and slam bonuses are scored as in Rubber Bridge, using the vulnerability of the deal being played.

- **Game:** 100 or more trick points scores a game bonus at once: 500 when vulnerable, 300 when not.
- **Part scores:** a part score carries forward to later deals until one side makes a game. Then both sides start again from nothing towards the next game.
- **The last deal:** a part score made in the fourth deal that does not complete a game scores a bonus of 100. Part scores made in earlier deals earn no bonus.
- There is no rubber bonus.

### Winning

After the fourth deal, the partnership with the higher total wins.

### Attribution

Contract Bridge, formalised by Harold Vanderbilt, 1925–1926. Chicago rules from Pagat.com, *Contract Bridge*, the section "Chicago" (pagat.com/auctionwhist/bridge.html#chicago, © John McLeod, 1995–2015, checked 2027-01-02): the four-deal definition, the dealer and vulnerability of each hand, the redeal by the same dealer, the 500 and 300 game bonuses, part scores carried until a game, and the 100 bonus for a part score in hand 4.
