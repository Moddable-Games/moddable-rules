---
title: "Tarot 78-Card Games"
short_title: "Tarot 78"
version: "0.1.0"
slug: "tarot-78"
players: "4"
duration: "45–90 min"
age: "12+"
tagline: "Trick-taking games for the 78-card tarot pack"
type: "component"
status: "live"
updated: "2026-12-17"
published: true
hub_type: component
how_to_play: "The 78-card tarot pack supports 2 games: French Tarot and Königrufen. Both are trick-taking games in which a fifth suit of trumps outranks the four ordinary suits and card points decide the hand."
mechanics: [trick-taking, bidding, hand-management, card-play]
complexity: complex
related: [bavarian-32, standard-52, french-32]
theme:
  surface: light
  tint: neutral
  texture: none
  cover: minimal
  typography: classical
  accent: purple
engine:
  topology:
    type: none
  surface: felt-green
  pieces:
    set: mce-tarot
  components:
    deck:
      type: tarot-78
    layout:
      type: fan
  players: [south, east, north, west]
unsupported:
  _family: "The tableau plugin plays French Tarot from its frontmatter (`game: taker`: the four contracts and the dog, the discard, trumping and overtrumping, the Excuse, oudler targets, petit au bout, handfuls and slams), with the engine's own tarot cards from its piece gallery. Königrufen is not yet played."
  konigrufen: "Austrian Tarock: an auction over fourteen contracts with priority by seat, a called king whose holder is a secret partner, a talon split into halves, negative contracts with a duty to beat the card on the table, suit-only contracts in which trumps do not win, announced bonuses and the Kontra ladder. No plugin plays any of these."
---

<div class="section">

## Tarot 78-Card Deck

Games played with the French-suited tarot pack of 78 cards. The pack has four ordinary suits of fourteen cards and a fifth suit of twenty-one trumps, together with one special card, the Excuse.

| Property | Value |
|---|---|
| Cards | 78 |
| Ordinary suits | Spades, Hearts, Diamonds, Clubs |
| Cards per suit | King, Queen, Cavalier, Jack, 10 down to 1 |
| Trumps | 21 (high) down to 1 (low) |
| Special card | The Excuse |

The **Cavalier** (knight) is the court card the 52-card pack lacks: it ranks between the Queen and the Jack. The trumps carry numbers 1 to 21 and outrank every card of the ordinary suits.

Königrufen does not use the whole pack. It is played with 54 cards: the 21 trumps and the Excuse, which in Königrufen is the highest trump (the Sküs), making 22 tarocks, and eight cards of each suit. The red suits keep King, Queen, Cavalier, Jack and 1 to 4; the black suits keep King, Queen, Cavalier, Jack and 10 to 7. A 78-card pack plays it with the other 24 cards set aside.

## Games

| Game | Players | Description |
|---|---|---|
| [French Tarot](games/french-tarot/) | 4 (3 or 5) | France's national tarot game. One player takes the dog and plays alone against three, needing between 36 and 56 card points depending on the oudlers held. |
| [Königrufen](games/konigrufen/) | 4 | Austria's most popular tarock game, with the 54-card pack. The declarer calls a king, and its holder becomes a secret partner. |

## The Cards

This hub's card art is our own: all 78 cards are drawn in one style, so the Cavaliers match the rest of their suits.

</div>
