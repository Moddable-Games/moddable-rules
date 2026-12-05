---
title: Monarch of the World
slug: monarch-of-the-world
board: Circular 40-space track
players: "2–6"
parent: landlords-game
order: 5
win: "Played to the 1906 end; the demonstration is that the landlord wins"
special: "One player gets all land, others get all other advantages and $100 each. The landlord receives no wages. Proves Magie's thesis: the land monopolist is monarch of the world."
playable: true
approximations:
  - feature: "Who is the landlord, and how the other advantages are shared"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), \"THE MONARCH OF THE WORLD\": 'giving to one player all of the land and giving to the other players all other advantages of the game.'"
    engine: "The first seat is the landlord and holds all 22 Title Deeds. The other green cards (the six franchises and the Broker's License) are dealt round the other players. There is no buying round at the start."
  - feature: "The end"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), \"THE MONARCH OF THE WORLD\": 'let the game proceed under the rules with the exception that the landlord gets no wages.'"
    engine: "The 1906 end stands (see 1906 Commercial): the landlord never draws wages, so the game ends when another player has received his wages five times."
engine:
  topology:
    type: track
    positions: 40
  players: [player1, player2]
  setup: ""
  surface:
    base: parchment
    colors:
      board: "#f5edd5"
      border: "#6b2020"
      inner-bg: "#f8f4e8"
      space-stroke: "#3a3020"
      corner-stroke: "#3a3020"
      text: "#2a2015"
      title-text: "#2a2015"
      lot: "#6a9a50"
      necessity: "#7aaac0"
      railroad: "#d4889a"
      franchise: "#d4c060"
      chance: "#cc3030"
      luxury: "#d4889a"
      special: "#7aaac0"
      go-to-jail: "#d4883a"
      corner: "#d4c898"
      broker: "#d4c060"
  content:
    source: landlords-game-boards.json
    board: 1906-egc
  plugins:
    landlords-game:
      extends: 1906-commercial
      # "let him do so by giving to one player all of the land and giving to the other players all other advantages of the game. Provide each player with $100 at the start and let the game proceed under the rules with the exception that the landlord gets no wages."
      monarch: { landlord: 0, cash: 100 }
---

## Monarch of the World

{{svg:monarch-of-the-world-board.svg "Monarch of the World — starting position"}}

Monarch of the World is a pedagogical demonstration from the 1906 Economic Game Company edition, not a competitive game. One player takes the role of the Landlord and holds all land from the start; the other players hold every other advantage. The demonstration is designed to prove Magie's central thesis through play: whoever owns all the land is the Monarch of the World, regardless of who controls every other resource.

### Setup

The rules give the whole of it in a paragraph: "If a person wishes to prove this assertion ... let him do so by giving to one player all of the land and giving to the other players all other advantages of the game. Provide each player with $100 at the start and let the game proceed under the rules with the exception that the landlord gets no wages."

- One player, the Landlord, holds all 22 Title Deeds.
- The other players hold every other card: the franchises, the railroads and the Broker's License.
- Every player, the Landlord included, starts with $100.

### Rules

Play proceeds under the 1906 Commercial Edition rules, except that the Landlord receives no wages.

### Winning

The game ends, as under the 1906 rules, when one player has received his wages five times, and the most in cash, cards and houses wins. The Landlord draws no wages, so it is always another player who brings the end. "By this simple method one can satisfy himself of the truth of the assertion that the land monopolist is monarch of the world. The remedy is the Single Tax."

### Attribution

Monarch of the World. Rules from the Economic Game Company edition, New York, 1906. Designed by Elizabeth J. Magie. Public domain. Source: landlordsgame.info/rules/lg-1906_rulebook.html (transcription via hoelzl/L3 public repository), re-read against landlordsgame.info/games/lg-1906/lg-1906_egc-rules.html on 2026-12-05: every player, the Landlord included, starts with $100.
