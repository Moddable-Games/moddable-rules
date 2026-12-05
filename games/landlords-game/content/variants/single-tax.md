---
title: Single Tax
slug: single-tax
board: Circular 40-space track
players: "2–4"
parent: landlords-game
order: 3
win: "The game ends when one player has received wages five times; the most in cash, cards and houses wins"
special: "Magie's intended lesson: play mid-game by vote. Land rents fund public acquisition of utilities, railroads, and colleges. Wages rise progressively."
unsupported: "Single Tax keeps the 1906 rules beneath it. Its two missing components are now transcribed from a modern replica: the red CHANCE pack (on 1906 Commercial) and the four Natural Opportunity spaces with their wages and rents (Rule 8 below). It waits on the 1906 engine work (see 1906 Commercial) and on the public purchase sequence, Free Colleges, rising wages and Education cards, all tracked on moddable-engine#186."
engine:
  topology:
    type: track
    positions: 40
  players: [player1, player2]
  setup: ""
  surface:
    base: parchment
    colors:
      board: "#f0e4c8"
      border: "#5a4a30"
      inner-bg: "#f0e4c8"
      space-stroke: "#5a4a30"
      corner-stroke: "#5a4a30"
      text: "#3a2a15"
      title-text: "#3a2a15"
      lot: "#f0e4c8"
      necessity: "#f0e4c8"
      railroad: "#f0e4c8"
      franchise: "#f0e4c8"
      luxury: "#f0e4c8"
      legacy: "#f0e4c8"
      go-to-jail: "#e8d8b8"
      corner: "#e8d8b8"
  render:
    overflow: visible
  content:
    source: landlords-game-boards.json
    board: 1904-patent
---

## Single Tax

{{svg:single-tax-board.svg "Single Tax — starting position"}}

The Single Tax rules appear in the 1906 Economic Game Company edition as a variant that can be entered mid-game by majority vote. They enact Henry George's single-tax philosophy through play: land rents flow to the Public Treasury rather than individual owners, financing the progressive public acquisition of utilities, railroads, and eventually colleges, while wages rise with each increment of public wealth. The 1932 Adgame Company edition later named this process "Prosperity" and gave it a discrete win trigger; see the Prosperity variant for that version.

### Setup

As per the 1906 Commercial Edition.

Single Tax mode may be entered at any point during a 1906 Commercial Edition game when at least 2 players vote to switch. Players keep all current holdings when switching; Title Deeds become worthless once Single Tax takes effect.

### Rules

**Rule 1:** No taxes on Absolute Necessities. Blue spaces (Food, Fuel, Shelter, Clothing) are free under Single Tax.

**Rule 2:** All land rent is paid into the Public Treasury for public improvements, not to individual lot owners.

**Rule 3:** Railroad fares and franchise rates continue to be paid to individual owners until the Public Treasury acquires them (see Rule 6). Thereafter they are free.

**Rule 4:** When stopping at an unimproved lot — pay full land rent to the Public Treasury; the player may then improve the lot with a house. When stopping at a lot with another player's house — pay full land rent to the Public Treasury AND full house rent to the house owner. A player may erect a house on any unimproved lot on their turn (not only where their checker currently stands), subject to competitive bidding.

**Rule 5:** D.F. Hogg's Game Preserves and Lord Blueblood's Estate are reserved as sites for Free Colleges. The Jail penalty for landing on these spaces remains in effect until the Free Colleges are built.

**Rule 6 — Public acquisition sequence.** The Public Treasury's cash from land rents and fines buys, at each $50:

1. First $50: buy out Soakum Lighting System — that space becomes free to all players.
2. Next $50: buy out Slambang Trolley — free.
3. Each further $50: the next railroad, P.D.Q. R.R. first, then Gee Whiz R.R., "and so on around the board until all the railroads are free."
4. Then: Free College built on Lord Blueblood's Estate (Jail penalty annulled for that space).
5. Then: Free College built on D.F. Hogg's Game Preserves (Jail penalty annulled for that space).
6. Then: "WAGES ARE RAISED TO $110." Wages rise a further $10 for every further $50 in the Public Treasury, "until the end of the game."

**Rule 7:** After the first Free College is built, a player stopping there "takes a blue card marked Education and when he gets four of these cards he exchanges them for a card marked Professor". The Professor card "counts him 100 at the end of the game." The rules give the Education card no other text or effect.

**Rule 8:** The Poor House is eliminated. A player who cannot afford to make a move places their checker on any Natural Opportunity space (inner corners of the board); they collect wages from that space on their next turn, pay rent to the Public Treasury, and then move out normally.

The four Natural Opportunity spaces, as the replica board draws them (see Attribution):

| Space | Inner corner beside | Wages | Rent |
|---|---|---|---|
| Timberland ("Margin of Cultivation, No Man's Land") | Mother Earth and Wall Street | $40 | 0 |
| Farmlands (Graball & Holdup Improvement Co.) | Jail | $60 | $25 |
| Coal Mines (Wylie Bear, Special Agent, No Trespassing) | Poor House and Central Park | $80 | $50 |
| Oil Fields (John D. Squeezum, General Manager) | Lord Blueblood's Estate | $100 | $75 |

### Winning

The Single Tax rules give no end of their own, so the 1906 rule stands: "The game ends when one player has received his wages five times," and "the player who has the most in cash, cards and houses at the end of the game is the winner." Title Deeds are of no value under Single Tax, so the cards that count are Professor cards and luxuries. Magie's point is made by the play rather than by the result: as the Public Treasury fills, the franchises and railroads become free, the colleges are built and wages rise for everyone.

### Attribution

Single Tax. Rules from the Economic Game Company edition, New York, 1906. Designed by Elizabeth J. Magie. Public domain. Sources: landlordsgame.info/rules/lg-1906_rulebook.html (transcription via hoelzl/L3 public repository); Wikipedia: The Landlord's Game (CC-BY-SA). The rules were re-read against landlordsgame.info/games/lg-1906/lg-1906_egc-rules.html ("THE SINGLE TAX", Rules 1–8) on 2026-12-05: the order of the railroads, the end of the game and the Education cards follow that page. The Natural Opportunity spaces are read, at 200 dpi, from the board in Tessaria's "The Landlord's Game 1906 Print + Play" (Canva PDF, 31 pages), whose board is "a copy of SG Pottery's with some minor fixes" and which calls itself "a very close replica, but not exact"; the 1906 rules name the spaces only as "(inner corners)".
