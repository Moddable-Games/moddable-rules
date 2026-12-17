---
playable: true
title: Scopa
slug: scopa
board: none
players: "2 or 4"
parent: italian-40
win: "First player or team to 11 points or more, with the highest score if more than one reaches it"
special: "Fishing game: play a card from hand to capture a table card of the same value, or several table cards that add up to it. A capture that clears the table is a scopa and scores a point. At the end of the hand, points go for most cards, most coins, the seven of coins and the best primiera."
approximations:
  - feature: "Choosing the first dealer"
    source: "The first dealer is chosen by any convenient method."
    engine: "The last seat deals the first hand; the deal then passes to the right as the page says."
  - feature: "The cut"
    source: "The player on the dealer's left (the opponent, with two players) cuts."
    engine: "The pack is shuffled from the game's seed; there is no cut."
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
    community: 4
  plugins:
    italian-40:
      game: building
      cardsEach: 3
      field: 4
      values: { 1: 1, F: 8, C: 9, R: 10 }
      builds: false
      capture: one-set
      mustCapture: true
      sweep: 1
      redeal: { rank: R, count: 3 }
      partnerships: [[0, 2], [1, 3]]
      scoring:
        mostCards: 1
        mostOf: { coins: 1 }
        cards: { 7-coins: 1 }
        primiera:
          points: 1
          values: { 7: 21, 6: 18, 1: 16, 5: 15, 4: 14, 3: 13, 2: 12, F: 10, C: 10, R: 10 }
      target: 11
published: true
---

## Scopa

Scopa ("broom", or "sweep") is the most popular fishing game in Italy. Players take turns playing a card from hand to the table, capturing table cards whose value matches it. The game is usually played by two players, or by four in two partnerships.

With more than two players, the deal and the play go **counter-clockwise**. Partners sit opposite each other, so each player sits between two opponents, and a team keeps its captured cards in one pile.

### Equipment

One 40-card Italian pack (see the [hub page](../../)). For capturing, each card has a value:

| Card | Value |
|---|---|
| Re (King) | 10 |
| Cavallo (Horse) | 9 |
| Fante (Jack) | 8 |
| 7 to 2 | their number |
| Asso (Ace) | 1 |

### The Deal

The first dealer is chosen by any convenient method; after each hand the deal passes to the next player on the right. The dealer shuffles and the player on the dealer's left (the opponent, with two players) cuts.

The dealer deals **three cards to each player**, one at a time, and then **four cards face up** to the table. The rest of the pack is put aside face down.

If the four table cards include three or four Kings, no sweep would be possible, so the cards are gathered and the same dealer deals again.

When every player has played their three cards, the dealer deals three more to each player, but none to the table. This goes on until the pack is used up.

{{svg:scopa-board.svg "Scopa — table layout"}}

### The Play

The player on the dealer's right plays first. On your turn you play one card from your hand face up to the table.

- If the card matches the value of a table card, you capture that card. If several table cards match, you choose one.
- If no single card matches, but two or more table cards add up to the card's value, you capture them. If there is more than one such set, you choose which.
- If the card can capture a single matching card, you must take that card, not a set that adds up to it.
- If the card can capture, you must capture. You may still choose to play a different card from your hand that captures nothing.
- A card that captures nothing stays on the table with the others.

You put the captured cards, with the card you played, face down in front of you.

**Example (Pagat):** the table holds Ace, 3, 4, 5 and 7. A 3 captures the 3. A Cavallo (9) captures 4 + 5. A 6 captures Ace + 5. A 5 may only capture the 5. A Fante (8) may capture 5 + 3, 4 + 3 + Ace, or 7 + Ace.

**Scopa:** a capture that takes every card on the table is a **scopa** and scores 1 point. Mark it by placing the capturing card face up, sideways, in your pile. The next player then has to play to an empty table.

A capture with the very last card of the hand that clears the table is not a scopa.

When the last card has been played, any cards left on the table go to the player or team that made the last capture.

### Scoring

Each player or team counts their captured cards:

| Point | For |
|---|---|
| Cards | Most cards captured |
| Coins | Most cards of the Coins suit |
| Settebello | Capturing the 7 of Coins |
| Primiera | The best primiera (below) |
| Scopa | 1 for each scopa |

If the cards or the coins are tied, nobody scores that point.

**Primiera:** each side takes its best card in each suit and adds up their primiera values:

| Card | Primiera value |
|---|---|
| 7 | 21 |
| 6 | 18 |
| Ace | 16 |
| 5 | 15 |
| 4 | 14 |
| 3 | 13 |
| 2 | 12 |
| Re, Cavallo, Fante | 10 |

The higher total scores the point. A side that has not captured at least one card of every suit cannot score the primiera, and if the totals are equal nobody scores it.

### Winning

Hands are played until a player or team has **11 points** or more at the end of a hand. If more than one reaches 11 in the same hand, the higher score wins; if they are equal, another hand is played.

### Variants

**Longer games:** play to 16 or 21 points.

**Three or six players:** three play for themselves; six play as two teams of three, each player between two opponents.

**Primiera without every suit:** Wikipedia's example lets a side missing a suit still compare its total. This page follows Pagat, under which such a side cannot score the point.

**Re bello:** an extra point for capturing the King of Coins.

**Scopa d'Assi** (Asso piglia tutto): an Ace takes every card on the table.

**Scopa a quindici:** captures are made by sums of 15 rather than by the value of the card played; Pagat gives three versions.

**Scopone:** a four-player partnership game in which all the cards are dealt at the start.

### Attribution

Scopa. Traditional Italian card game. Rules checked against two sources: Pagat.com, *Scopa* (John McLeod, © 2020–2022), whose game this page follows, and Wikipedia, *Scopa*, which agrees on the pack, card values, the deal and redeal for three or more Kings, capturing by value and by sum with the single card first, compulsory capture, the scopa and the last-card rule, the cards left at the end, the five scoring points, the primiera values and the target of 11.
