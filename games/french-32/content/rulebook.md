---
title: "French 32-Card Games"
short_title: "French 32"
version: "0.1.0"
slug: "french-32"
players: "4"
duration: "45–60 min"
age: "10+"
tagline: "Games for the 32-card piquet pack, seven to ace"
type: "component"
status: "live"
updated: "2026-12-17"
published: true
hub_type: component
how_to_play: "The French-suited 32-card piquet pack (seven to ace) supports Belote, France's most popular card game: four players in two partnerships, a trump suit chosen in two rounds of bidding, and points for sequences, squares and the King and Queen of trumps."
mechanics: [trick-taking, bidding, partnership, card-play]
complexity: moderate
related: [standard-52, bavarian-32, tarot-78]
theme:
  surface: light
  tint: neutral
  texture: none
  cover: minimal
  typography: classical
  accent: blue
engine:
  topology:
    type: none
  surface: felt-green
  pieces:
    set: letele-cards
  components:
    deck:
      type: standard-52
      subset: [7, 8, 9, 10, J, Q, K, A]
    layout:
      type: fan
  players: [south, east, north, west]
unsupported:
  _family: "The tableau plugin plays Belote from its frontmatter (`game: trump-points`: the turned card taken for trumps or another suit named, ranks and values that change in trumps, trumping and overtrumping, declarations and the contract), with the 7-to-Ace cards of a standard pack from the engine's piece gallery."
---

<div class="section">

## French 32-Card Deck

Games played with the French-suited 32-card pack, often called the piquet pack: a 52-card pack without the 2s, 3s, 4s, 5s and 6s.

| Property | Value |
|---|---|
| Cards | 32 |
| Suits | Spades, Hearts, Diamonds, Clubs |
| Ranks per suit | Ace, King, Queen, Jack, 10, 9, 8, 7 |
| Jokers | None |

The pack is the same size as the German-suited Skat pack (see [Bavarian 32](../bavarian-32/)), but its suits and court cards are French. This hub's cards are drawn from the same set as the 52-card deck, seven to ace only.

## Games

| Game | Players | Description |
|---|---|---|
| [Belote](games/belote/) | 4 | France's most popular card game. Partnerships, a trump suit taken from a turned-up card, the Jack and 9 promoted to top trumps, and declarations scored alongside card points. |

</div>
