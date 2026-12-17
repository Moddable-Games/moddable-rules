---
playable: true
title: Casino
slug: casino
board: none
players: "2–4"
parent: standard-52
win: "First player or partnership to 21 or more points"
special: "Fishing game: play a card from hand to capture table cards of the same rank or adding up to its value, to build combinations to capture later, or to trail. Points for most cards, most spades, each ace, Big Casino (10 of diamonds) and Little Casino (2 of spades): 11 in each deal."
approximations:
  - feature: "Partnerships"
    source: "It is played by 2 to 4 players; four may play in two partnerships, partners sitting opposite."
    engine: "Four players always play as two partnerships, partners opposite; two or three play each for themselves."
  - feature: "Choosing the first dealer"
    source: "The page does not say who deals first."
    engine: "The last seat deals the first hand; the deal then passes to the left."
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
    minPlayers: 2
    maxPlayers: 4
    defaultPlayers: 2
    perPlayer: 4
    community: 4
  plugins:
    standard-52:
      game: building
      cardsEach: 4
      field: 4
      partnerships: [[0, 2], [1, 3]]
      scoring:
        mostCards: 3
        mostSpades: 1
        cards: { A-spades: 1, A-hearts: 1, A-diamonds: 1, A-clubs: 1, 10-diamonds: 2, 2-spades: 1 }
      target: 21
published: true
disputed:
  - feature: "Sweeps"
    readings:
      - source: "https://www.pagat.com/fishing/casino.html, checked 2026-12-17"
        says: "Not scored"
        describes: "The main scoring list has no sweep; under Variations, many people play that a sweep is worth one point."
      - source: "https://en.wikipedia.org/wiki/Casino_(card_game), checked 2026-12-17"
        says: "1 point each"
        describes: "Clearing the table scores 1 point, in both its English and American rules."
    engine: "Not scored"
    because: "This page follows Pagat's standard game, and lists the sweep point under Variants."
  - feature: "Target score"
    readings:
      - source: "https://www.pagat.com/fishing/casino.html, checked 2026-12-17"
        says: "21, each side scoring its own points"
        describes: "Whoever first reaches 21 or more points wins; 11 with the difference scored is a variation."
      - source: "https://en.wikipedia.org/wiki/Casino_(card_game), checked 2026-12-17"
        says: "11, the winner scoring the difference"
        describes: "English Cassino: game is 11 points, the lower score deducted from the higher, a loser under 6 lurched; American Cassino: each deal is a complete game."
    engine: "21, each side scoring its own points"
    because: "Pagat's standard game; Wikipedia's Twenty-one Point Cassino variant also plays to 21 with points scored as made."
  - feature: "Cards left on the table at the end"
    readings:
      - source: "https://www.pagat.com/fishing/casino.html, checked 2026-12-17"
        says: "To the last capturer"
        describes: "The last player who made a capture also wins any cards left on the table."
      - source: "https://en.wikipedia.org/wiki/Casino_(card_game), checked 2026-12-17"
        says: "To the last capturer, unless a court card was played last"
        describes: "Remaining cards go to the last player to take a trick, unless the last card played is a court card, whose holder claims them."
    engine: "To the last capturer"
    because: "Pagat's standard game; the court-card rule belongs to Wikipedia's classic English game without building."
---

## Casino

Casino (later also spelled Cassino) is a fishing game: players capture cards from a layout on the table by matching them with cards from their hand. A card can capture other cards of the same rank, or a group of cards that add up to its value, and players can prepare captures in advance by building combinations on the table. It is played by 2 to 4 players; four may play in two partnerships, partners sitting opposite.

{{svg:casino-board.svg "Casino — table layout"}}

### Equipment

One standard 52-card deck, no jokers.

### Card Values

- **Ace:** 1.
- **2 to 10:** their face value.
- **Jack, queen and king** have no number. A picture card can capture only one picture card of the same rank, and cannot be used in sums or builds.

### The Deal

The dealer gives **four cards to each player** and lays **four cards face up** in the middle of the table, traditionally dealing in twos. The rest of the pack is put aside.

When everyone has played their four cards, the same dealer deals four more to each player, but none to the table. This repeats until the whole pack has been dealt: six deals with 2 players, four with 3, and three with 4. When dealing the final cards the dealer must announce **"last"**.

When the hand is scored the deal passes to the left.

### The Play

The player to the dealer's left plays first, and play goes clockwise. On your turn you play one card from your hand face up, and use it to do one of the following.

#### Capturing

A numeral card (ace to 10) captures any table cards of the **same rank**, and any **sets of table cards that add up to its value**, all at once. Each table card can count in only one set. With A, 2, 3, 5, 6 and 8 on the table, an 8 can take 8, 6 and 2, and 5 and 3; or 8, 5, 2 and A; but not all six cards.

A picture card captures one picture card of the same rank.

Put the capturing card and the captured cards face down in a pile in front of you.

#### Building

You may play a card onto one or more table cards to form a **build**, announcing its capture value (for example "building nine"). You may build only if you hold a numeral card of that value to capture it later.

- **Single build:** cards whose values add up to the build value, such as a 4 played on a 5 to build nine.
- **Multiple build:** two or more cards or sets of cards, each equal to the build value, such as a 4 played on a 5 with a loose 9 placed beside it, building nine.

The card you play must be part of the build: a build cannot be made from table cards alone. Once made, a build can be captured only as a whole, and only by a card of its announced value. When you capture a build you may take at the same time any loose table cards that add up to the same value.

#### Increasing a Build

You may add a card from your hand to a **single build** to raise its value, if you hold a card that can capture the new value. A 2 played on a single build of seven makes it nine. You may add loose table cards at the same moment only if they equal the new value, which makes the build a multiple one. Table cards can never change a single build's value, and the value of a multiple build can never change.

You may also add to any build a card from your hand that, alone or with loose table cards, equals its value, so long as you hold a card to capture the result. This turns it into a multiple build of the same value.

Any player may increase or add to a build, not only the player who made it.

#### Trailing

If you do not capture or build, you **trail**: you put your card face up on the table, where it becomes a loose card. You may trail even a card that could have captured something.

#### Your Own Builds

If a build that you made or last added to is still on the table, and no one else has added to it since your last turn, you **may not trail**. You must capture, make another build, or add to a build. You may never play so that you are left with no card that can capture a build you were the last to add to.

### End of the Hand

When the last cards have been played, the player who made the **last capture** takes any cards left on the table.

### Scoring

Each player or partnership then counts its captured cards:

| Item | Points |
|---|---|
| Most cards | 3 |
| Most spades | 1 |
| Each ace | 1 |
| Big Casino (10♦) | 2 |
| Little Casino (2♠) | 1 |

That is 11 points in each deal. If two players or partnerships tie for most cards or most spades, nobody scores that point.

### Winning

The first player or partnership to reach **21 or more points** wins. If more than one reaches 21 in the same deal, the higher score wins; if they tie, another deal is played.

### Variants

**Sweeps:** many players score 1 point for a **sweep**, a capture that takes every card on the table. Keep the capturing card face up in your pile so sweeps can be counted. Clearing the table with the last card of the hand counts as a sweep; taking the leftover cards after the last capture does not. Wikipedia's rules count sweeps as standard.

**Game to 11:** Wikipedia's classic two-player game is played to 11 points, the winner of each deal scoring the difference between the two scores; a loser with fewer than 6 is "lurched" and loses double.

**Court card last:** in Wikipedia's classic rules, if the last card played is a picture card, its player takes the leftover table cards.

**Royal Casino:** jacks count 11, queens 12 and kings 13, so picture cards can be used in sums and builds.

**Building for partner:** in partnership games, some allow a player to build a value that their partner can capture.

### Attribution

Casino. Traditional fishing game, first described in England in the late 18th century. Rules checked against two sources: Pagat.com, *Casino* (John McLeod, © 1996–2026, with contributions from Kim Scarborough, Janet Levy, Scott Grengs and Rachel Hooley), whose standard game this page follows, and Wikipedia, *Casino (card game)*, which describes the earlier English game without building and Dick's American rules of 1867. Where they disagree (sweeps, the target, the court-card rule for leftover cards) this page plays Pagat's rule and lists Wikipedia's under Variants.
