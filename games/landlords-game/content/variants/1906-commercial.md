---
title: "1906 Commercial Edition"
slug: "1906-commercial"
board: Circular 40-space track
players: "2–4"
parent: landlords-game
order: 2
win: Most wealth at end of game — every Title Deed card and every house counts 100
special: The first published edition. Adds houses, Chance cards, auctions, Speculation space, railroad monopoly pricing, and section rent doubling.
unsupported: "Every component is now known: the red CHANCE pack is transcribed below from a modern replica (see Attribution). What remains is engine work: auctions with first refusal, $50 franchises at $5 a visit with the Municipal Cinch, railroad monopoly fares, houses with the rent table, tax escalation and section doubling, Speculation, $75 luxuries counting 100, the $50 jail fine or a double, and the end after five wage collections. The landlords-game plugin plays the 1904 patent only (moddable-engine#186)."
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
---

## 1906 Commercial Edition

Published by the Economic Game Company of New York in 1906, this edition introduced the rules that most subsequent versions of The Landlord's Game would follow: Title Deed cards purchased by auction, houses that multiply rent, Chance cards with quotations from political philosophers, a Speculation space, and railroad monopoly pricing. It is also the edition that first included the Single Tax variant rules (see the Single Tax variant).

{{svg:1906-commercial-board.svg "1906 Commercial Edition — board layout"}}

### Setup

- Starting cash: $600 per player (2 players), $500 per player (3 players), $400 per player (4 players).
- Shuffle the green Title Deed cards and deal 24 cards one at a time to the left. Each player may purchase any or all cards dealt to them at the original sale price, paid to the Public Treasury. Unpurchased cards are returned to the pack.
- All undealt money and implements are placed in the centre MISCELLANEOUS space.
- All checkers start on MOTHER EARTH.
- First player is determined by highest dice throw.

### Rules

**Movement:** On each turn, throw the dice and move forward that many spaces. Follow the rule for the space landed on.

**MOTHER EARTH:** Receive $100 wages from MISCELLANEOUS each time this space is reached or passed.

**Lot spaces:** If owned by another player, pay land rent to that player. If unowned, the player may purchase at the original sale price (paid to Public Treasury), or by auction: highest bidder takes the deed; the first player to land has the right of first refusal at the highest bid. If no player purchases, the landing player pays land rent to the Public Treasury.

**Absolute Necessities (Food, Fuel, Shelter, Clothing):** Pay $10 to the Public Treasury.

**D.F. Hogg's Game Preserves / Lord Blueblood's Estate (No Trespassing):** Player immediately goes to JAIL.

**JAIL:** Player remains until their next turn. To exit: pay a $50 fine to the Public Treasury, or throw a double (serves time, no fine). Maximum 3 turns in jail if the player has sufficient property.

**Franchise spaces (Soakum Lighting System / Slambang Trolley):** Pay $5 to the owner. If unowned, auction as per lot spaces. Municipal Cinch: a player owning both franchise spaces raises the rate for both to $25.

**Railroad spaces:** Pay $5 fare. Railroad monopoly pricing applies based on how many railroads one player owns: 2 owned = $10 fare, 3 = $20, 4 = $50. Trust: if two players together own all four railroads, they may pool them and charge $40.

**CENTRAL PARK:** Free. No payment required.

**Chance:** Draw a red card, follow its instructions, and return the card to the pack.

**Speculation:** The player may refuse to move and stay in place. If they choose to play: pay $10 ante to the Broker (the holder of the Speculation card) or to MISCELLANEOUS; then throw again. Payouts: double = win $100, 11 = $90, 10 = $80, 9 = $70, 8 = $60, 7 = $50, 6 = $40, 5 = $30. Pay 10% of winnings to the Broker. If the throw is 3 or 4: the Broker goes to Jail and the Speculation card is returned.

**Poor House:** A player with no money and no mortgageable property goes here. Throws to move out on the next turn.

### Chance cards

The red pack, as transcribed from a modern replica (see Attribution). Every card is returned to the pack after it is followed. The MISCELLANEOUS pile is the bank.

| Card | Instruction |
|---|---|
| $75. Dividends from the Gigantic Steal Combine. | Take $75 from Miscellaneous Pile. |
| Caught robbing a hen-roost. | Go to Jail! |
| $50. Your Aunt Jerusha died last month and left you $50. | Take $50 from Miscellaneous Pile. |
| Caught robbing the public. Sentenced to the Senate. | Put your checker on Wall Street (space free). |
| They're on to you! Fly for your life! | You have another throw and a move backward. |
| A little yellow dog. Bow wow! Pay your taxes on him, $5. | Put $5 into Public Treasury. |
| $25. Rebate on freight rates. Now will you vote right? | Take $25 from Miscellaneous Pile. |
| $5. Birthday gift from Uncle John. | Take $5 from Miscellaneous Pile. |
| A kiss. | You have another throw and a move forward. |
| A baby! Well! Well! | (No instruction.) |
| $10. Check for $10 with love from Uncle Andrew. This would buy you a nice library. | Take $10 from Miscellaneous Pile. |
| A drink! Pay your taxes on your whiskey, $5. | Put $5 into Public Treasury. |
| $100. Salary as Deputy 7th Assistant Doorkeeper of the High Roller Life Insurance Company. | Take $100 from Miscellaneous Pile. |

Each card also carries a quotation (Jefferson, Ruskin, Carnegie, Burns, Henry George, John Z. White and unattributed lines), which changes nothing in play.

**Luxuries** in the same replica, each "Keep this card. It counts 100 at end of game.": A Set of Diamonds, A Winter in the South, A Summer at the Seashore, A Pair of Fast Horses, An Automobile, A Gown from Paris, A Motor Yacht, A Castle on the Hudson, A Trip Abroad, An Airship.

### Houses

Players may erect up to 3 houses per lot. House rent of $10 per house is paid by any player stopping on that lot, in addition to land rent.

**Land rent table** (base / 1 house / 2 houses / 3 houses):

| Base rent | 1 house | 2 houses | 3 houses |
|---|---|---|---|
| $2 | $4 | $8 | $16 |
| $4 | $8 | $16 | $32 |
| $6 | $12 | $24 | $48 |
| $8 | $16 | $32 | $64 |
| $10 | $20 | $40 | $80 |
| $12 | $24 | $48 | $96 |
| $14 | $28 | $56 | $112 |
| $16 | $32 | $64 | $128 |
| $18 | $36 | $72 | $144 |
| $20 | $40 | $80 | $160 |
| $22 | $44 | $88 | $176 |

**Tax escalation:** When 10 houses are on the board, taxes on Absolute Necessities double to $20. When 25 or more houses are on the board, taxes rise to $40.

**Section doubling:** When all lots in any board section (between two railroad spaces) each have at least 1 house, land rent in that section doubles. When all lots in the section have 2 houses, it doubles again. At 3 houses each, it doubles again.

### Winning

The game ends by agreement or when play cannot continue. The player with the most total wealth wins.

Scoring: every Title Deed card counts 100; every house counts 100; add cash on hand.

### Attribution

1906 Commercial Edition. Rules from the Economic Game Company edition, New York, 1906. Designed by Elizabeth J. Magie. Public domain. Source: landlordsgame.info/rules/lg-1906_rulebook.html (transcription via hoelzl/L3 public repository). The Chance and Luxury cards are transcribed (text extracted from the PDF, not retyped) from Tessaria, "The Landlord's Game 1906 Print + Play" (Canva PDF, 31 pages), which describes itself as "a very close replica, but not exact", recreated from the Steam version of the game, itself based on the replica made by yourPlay, LLC (landlords-game.com); its board is "a copy of SG Pottery's with some minor fixes". They are a modern reconstruction, not an original pack: no original card list has been found (searched 2026-09-27).
