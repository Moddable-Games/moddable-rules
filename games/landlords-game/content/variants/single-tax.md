---
title: Single Tax
slug: single-tax
board: Circular 40-space track
players: "2–4"
parent: landlords-game
order: 3
win: "The game ends when one player has received wages five times; the most in cash, cards and houses wins"
special: "Magie's intended lesson: play mid-game by vote. Land rents fund public acquisition of utilities, railroads, and colleges. Wages rise progressively."
playable: true
approximations:
  - feature: "Voting the Single Tax in"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), \"THE SINGLE TAX\": 'they may at any time during the game put the single tax into operation by a vote of at least two of the players.'"
    engine: "The game starts under the 1906 rules. On his turn, before throwing, a player may vote for the Single Tax; it is in operation once two players have voted."
  - feature: "The last two railroads"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), \"THE SINGLE TAX\": Rule 6 (b), 'SLAMBANG TROLLEY; then P.D.Q.R.R.; then GEE WIZZ R. R., and so on around the board until all the railroads are free.'"
    engine: "P.D.Q. R.R. then Gee Whiz R.R. runs backward round the board, so the public goes on that way: Shooting Star R.R., then Royal Rusher R.R."
  - feature: "What counts towards the public purchases"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), \"THE SINGLE TAX\": Rule 6 (a), 'When the cash in the PUBLIC TREASURY from land rents and fines amounts to $50'; Rule 4, 'The bid money (or rent) is paid into the PUBLIC TREASURY.'"
    engine: "Land rents, fines, Natural Opportunity rents and bids for the right to build count; other money paid into the Treasury (a card's sale price, a Chance card's tax) does not."
  - feature: "Building"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), \"THE SINGLE TAX\": Rule 4, a player 'may erect a house on any unimproved lot he chooses ... provided no other player bids against him for the privilege of building there.'"
    engine: "One house to a lot, on a lot with none. A player landing on an unimproved lot may build there at once. A player building elsewhere names the lot before his throw; the others may bid for the privilege from $5, and the builder may build at the highest bid, or the highest bidder builds. Building on one's own lots under Rule 14 is not offered once the Single Tax is in operation."
  - feature: "Natural Opportunity spaces"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), \"THE SINGLE TAX\": Rule 8, 'he puts his checker upon any NATURAL OPPORTUNITY space (inner corners) he may choose, back of the space to which his throw would bring him.'"
    engine: "Any of the four may be chosen. Moving out, the player counts from the board corner the space stands beside. The wages collected there do not count towards the five that end the game."
  - feature: "What counts at the end"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), \"THE SINGLE TAX\": 'with the exception that the Title Deeds are of no value'; Rule 7, the Professor card 'counts him 100 at the end of the game.'"
    engine: "Once the Single Tax is in operation Title Deeds count nothing; charters, the Broker's License, luxuries, Professor cards and houses count 100 each."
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
      singleTax:
        # "they may at any time during the game put the single tax into operation by a vote of at least two of the players."
        vote: 2
        # Rule 6: each $50 in the PUBLIC TREASURY buys, in turn, "SOAKUM LIGHTING SYSTEM", "SLAMBANG TROLLEY; then P.D.Q.R.R.; then GEE WIZZ R. R., and so on around the board until all the railroads are free"; then a Free College on LORD BLUEBLOOD'S ESTATE, then one on HOGG'S GAME PRESERVES; then "WAGES ARE RAISED TO $110 ... raising wages $10 for every $50".
        fund: 50
        purchases: [13, 27, 35, 25, 15, 5]
        colleges: [30, 4]
        wagesFrom: 110
        wageStep: 10
        # Rule 7: "when he gets four of these cards he exchanges them for a card marked Professor"
        education: 4
        # Rule 8, the four inner corners, read from the replica board (see Attribution). corner: the board corner each stands beside, which a player counts his move out from.
        naturalOpportunities:
          - { name: Timberland, corner: 40, wages: 40, rent: 0 }
          - { name: Farmlands, corner: 10, wages: 60, rent: 25 }
          - { name: Coal Mines, corner: 20, wages: 80, rent: 50 }
          - { name: Oil Fields, corner: 30, wages: 100, rent: 75 }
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

**Rule 4:** When stopping at an unimproved lot, pay full land rent to the Public Treasury; the player may then improve the lot with a house. When stopping at a lot with another player's house, pay full land rent to the Public Treasury AND full house rent to the house owner. A player may erect a house on any unimproved lot on their turn (not only where their checker currently stands), subject to competitive bidding.

**Rule 5:** D.F. Hogg's Game Preserves and Lord Blueblood's Estate are reserved as sites for Free Colleges. The Jail penalty for landing on these spaces remains in effect until the Free Colleges are built.

**Rule 6:** Public acquisition sequence. The Public Treasury's cash from land rents and fines buys, at each $50:

1. First $50: buy out Soakum Lighting System; that space becomes free to all players.
2. Next $50: buy out Slambang Trolley, which also becomes free.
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
