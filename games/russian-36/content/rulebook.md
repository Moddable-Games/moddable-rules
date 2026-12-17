---
title: "Russian 36-Card Games"
short_title: "Russian 36"
version: "0.1.0"
slug: "russian-36"
players: "2–6"
duration: "10–20 min"
age: "8+"
tagline: "Games for the 36-card pack, six to ace"
type: "component"
status: "live"
updated: "2026-12-17"
published: true
hub_type: component
how_to_play: "The 36-card pack (six to ace in four French suits) is the everyday pack in Russia. It supports Durak, the game of attack and defence in which the last player left holding cards is the fool."
mechanics: [card-play, hand-management, take-that]
complexity: simple
related: [standard-52, french-32, italian-40]
theme:
  surface: light
  tint: neutral
  texture: none
  cover: minimal
  typography: classical
  accent: red
engine:
  topology:
    type: none
  surface: felt-green
  pieces:
    set: fomin-atlas
    art:
      card-back: mce-card-backs/russian
  components:
    deck:
      type: russian-36
    layout:
      type: fan
  players: [south, west, north, east]
unsupported:
  _family: "The tableau plugin plays Durak from its frontmatter (`game: bouts`: attack and defence, throwing in, picking up, refilling from the stock, the lowest trump exchanged), with the Atlas cards from the engine's piece gallery."
---

<div class="section">

## Russian 36-Card Deck

Games played with the French-suited pack of 36 cards, the standard pack in Russia and much of Eastern Europe. It is a 52-card pack without the 2s, 3s, 4s and 5s.

| Property | Value |
|---|---|
| Cards | 36 |
| Suits | Spades, Hearts, Diamonds, Clubs |
| Ranks per suit | Ace (high), King, Queen, Jack, 10, 9, 8, 7, 6 (low) |
| Jokers | None |

Russian packs mark their court cards with Russian letters: В for the Jack (*valet*), Д for the Queen (*dama*), К for the King (*korol*) and Т for the Ace (*tuz*). This hub's cards are of the Atlas pattern.

## Games

| Game | Players | Description |
|---|---|---|
| [Durak](games/durak/) | 2–6 | Russia's most popular card game. Beat off every attack or pick the cards up; whoever is left holding cards at the end is the *durak*, the fool. |

## The Cards

The card images are the Atlas-pattern set by Dmitry Fomin (with one card by Jonatan Svensson Glad) on Wikimedia Commons, released into the public domain (CC0).

</div>
