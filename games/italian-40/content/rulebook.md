---
title: "Italian 40-Card Games"
short_title: "Italian 40"
version: "0.1.0"
slug: "italian-40"
players: "2–4"
duration: "15–30 min"
age: "8+"
tagline: "Fishing and trick-taking games for the 40-card Italian pack"
type: "component"
status: "live"
updated: "2026-12-17"
published: true
hub_type: component
how_to_play: "The 40-card Italian pack supports 2 games: Scopa, a fishing game in which cards from hand capture cards on the table, and Briscola, a trick-taking game with no duty to follow suit."
mechanics: [card-play, set-collection, trick-taking, hand-management]
complexity: moderate
related: [standard-52, bavarian-32, tarot-78]
theme:
  surface: light
  tint: neutral
  texture: none
  cover: minimal
  typography: classical
  accent: gold
unsupported:
  _family: "No tableau plugin plays a game with the Italian pack yet, and the card set is not yet in the engine's piece gallery (moddable-engine#238)."
  scopa: "A fishing game: a card from hand captures a table card of equal value or a set of table cards that add up to it, a sweep of the table scores a point, and the hand is scored for cards, coins, the seven of coins and the primiera. No plugin plays a shared layout captured by sums with these scores."
  briscola: "Trick-taking with no obligation to follow suit or to trump, a trump card turned up from the stock, drawing from the stock after every trick, and card points counted to 61 of 120. The trick-taking plugin always requires following suit."
---

<div class="section">

## Italian 40-Card Deck

Games played with the Italian-suited pack of 40 cards. Italian packs come in many regional patterns; this hub's cards are of the Brescia pattern.

| Property | Value |
|---|---|
| Cards | 40 |
| Suits | Coins (*denari*), Cups (*coppe*), Swords (*spade*), Batons (*bastoni*) |
| Cards per suit | Re (King), Cavallo (Horse), Fante (Jack), 7, 6, 5, 4, 3, 2, Asso (Ace) |
| Jokers | None |

Each game ranks and values the cards in its own way. A 52-card pack with the 8s, 9s and 10s removed can stand in, with Diamonds for Coins and the Queen in place of the Cavallo.

## Games

| Game | Players | Description |
|---|---|---|
| [Briscola](games/briscola/) | 2 or 4 | Trick-taking with a turned-up trump and no obligation to follow suit. Aces and threes carry most of the 120 card points; 61 wins. |
| [Scopa](games/scopa/) | 2 or 4 | Italy's favourite fishing game. Capture table cards by matching or adding up to the card you play, and score a point for sweeping the table. |

## The Cards

The card images are the Brescia-pattern set by ZZandro on Wikimedia Commons, used under the Creative Commons Attribution-ShareAlike 4.0 licence.

</div>
