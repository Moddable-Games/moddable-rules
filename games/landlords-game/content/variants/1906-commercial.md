---
title: "1906 Commercial Edition"
slug: "1906-commercial"
board: Circular 40-space track
players: "2–4"
parent: landlords-game
order: 2
win: "The game ends when one player has received his wages five times; the most in cash, cards and houses wins, every card and every house counting 100"
special: The first published edition. Adds houses, Chance cards, auctions, Speculation space, railroad monopoly pricing, and section rent doubling.
playable: true
approximations:
  - feature: "Auctions"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), transcribing the 1906 Economic Game Company rules: Rule 7, 'the player stopping upon it may purchase it at the original sale price, provided no other player bids more for it. If the player who has stopped upon it is willing to pay the highest price bid, he has the first option.'"
    engine: "The other players bid in turn from the lander's left, each raising by $5, $10, $25 or $50 or dropping out; then the lander buys at the highest bid (or the sale price), or the highest bidder must take it. Franchises, railroads and the Broker's License are sold the same way."
  - feature: "Building"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), transcribing the 1906 Economic Game Company rules: Rule 14, 'he may, in his turn, improve any of his lots by the erection of a house thereon.'"
    engine: "Before his throw, a player builds as many houses as he can afford, at most three on a lot."
  - feature: "Rules for advanced players"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), transcribing the 1906 Economic Game Company rules: 'FOR ADVANCED AND SCIENTIFIC PLAYERS ... it is suggested that ... the following rules be observed'."
    engine: "They are played: the Tax Table, section doubling of land rent, and three houses to a lot."
  - feature: "The Jail corner"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), transcribing the 1906 Economic Game Company rules: Rule 6, 'he must begin to count his move on the space immediately in front of the JAIL (Shelter).' The board draws SHELTER and JAIL in one corner."
    engine: "A throw that ends on the corner pays SHELTER's tax. A player leaving Jail counts SHELTER as his first space. A double that frees him moves him by that throw; one who pays the fine throws in the same turn. On his fourth turn in Jail he must pay the fine, or what he has of it."
  - feature: "The official pass"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), transcribing the 1906 Economic Game Company rules: Rule 17, the player 'may jump the nine spaces between the next two corners. If his count is exhausted, however, upon reaching or before reaching a corner, he cannot use his pass.'"
    engine: "The jump from one corner to the next counts as one space of the throw. It is not offered on the double that frees a player from Jail."
  - feature: "Speculation"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), transcribing the 1906 Economic Game Company rules: Rule 8."
    engine: "The Broker's License is offered first if it is in the pack; the speculator's second throw follows at once."
  - feature: "Chance cards that give another throw"
    source: "The red pack (see Chance cards): 'You have another throw and a move backward' and 'another throw and a move forward'."
    engine: "The throw is made at once. A move forward is offered the same choices as any throw (Speculation, Luxury, the pass)."
  - feature: "Bargains between players"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), transcribing the 1906 Economic Game Company rules: Rule 9 (the Trust), Rule 13 ('He may, however, sell the card'), Rule 16 (Borrowing), and 'All cards in use by the players may be bought, sold, mortgaged or traded at the pleasure of the players.'"
    engine: "Not offered: each is an agreement between players. A player who cannot pay what he owes pays what he has and goes to the Poor House (Rule 12), and leaves on a throw whose space he can afford."
  - feature: "The end"
    source: "landlordsgame.info, \"Landlord's Game - Electric Game Company Rules\" (lg-1906_egc-rules.html), transcribing the 1906 Economic Game Company rules: Rule 19, 'The game ends when one player has received his wages five times. Players may, however, prolong the game at their own pleasure'."
    engine: "The game ends after the turn in which a player receives his wages a fifth time; prolonging it is not offered."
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
      rules: 1906
      # "if there are two players, each provides himself with $600; if three players, each $500; if four players, each $400."
      startingCash: { 2: 600, 3: 500, 4: 400 }
      # Rule 1: "deal out one around, to the left, until 24 have been dealt, then place the remainder of the pack on the board."
      deal: 24
      # Rule 3: "This amount, his wages, is paid to him from MISCELLANEOUS pile."
      wages: 100
      # Rule 6: "a fine of $50 ... He cannot, however, miss more than three turns ... he must begin to count his move on the space immediately in front of the JAIL (Shelter)."
      jail: { fine: 50, maxTurns: 3, countFrom: 10 }
      # Rule 4 ($10), and the Tax Table: $20 once 10 houses are on the board, $40 at 25 or more.
      taxes: [[0, 10], [10, 20], [25, 40]]
      # Rule 14: "$100 ... collecting $10 for each house, in addition to the land rent"; for advanced players, three houses a lot, and land rent doubled in a section for each level of houses every lot in it has.
      houses: { cost: 100, rent: 10, max: 3, sectionDoubling: true }
      # Rule 9: "$5 to the owner"; the Municipal Cinch "collects $25 instead of $5"; railroad MONOPOLY "2 railroads, he charges $10 fare; if 3, he charges $20; 4, $50."
      franchises: { fee: 5, cinch: 25 }
      railroads: { 1: 5, 2: 10, 3: 20, 4: 50 }
      # Rule 2: "If a player is on any of the spaces between the Chances he may move in either direction."
      eitherWay: [22, 37]
      # Rule 17: a double "means getting an official pass on the railroad, and the player throwing it may jump the nine spaces between the next two corners."
      officialPass: true
      corners: [10, 20, 30, 40]
      # Rule 8: a $10 ante; "if he throws a double, he wins $100; an 11, $90; a 10, $80; 9, $70; 8, $60; 7, $50; 6, $40; 5, $30; and pays 10 percent of his winnings"; "If a 3 or 4 is thrown ... the Broker ... goes to JAIL and the card is returned to the pack."
      speculation: { ante: 10, payouts: { double: 100, 11: 90, 10: 80, 9: 70, 8: 60, 7: 50, 6: 40, 5: 30 }, skin: [3, 4], brokerShare: 0.1 }
      # Rule 13: "he pays $75 into the MISCELLANEOUS pile ... it counts him 100 at the end of the game."
      luxury: { cost: 75, counts: 100 }
      # "Every card and every house counts the holder or owner 100 at the end of the game."
      cardValue: 100
      houseValue: 100
      # Rule 19: "The game ends when one player has received his wages five times."
      endAfterWages: 5
      bidSteps: [5, 10, 25, 50]
      # The red pack, as transcribed below from the modern replica (see Attribution).
      chance:
        - { text: "$75. Dividends from the Gigantic Steal Combine.", take: 75 }
        - { text: "Caught robbing a hen-roost. Go to Jail!", jail: true }
        - { text: "$50. Your Aunt Jerusha died last month and left you $50.", take: 50 }
        - { text: "Caught robbing the public. Sentenced to the Senate. Put your checker on Wall Street (space free).", to: 38 }
        - { text: "They're on to you! Fly for your life! You have another throw and a move backward.", throw: back }
        - { text: "A little yellow dog. Bow wow! Pay your taxes on him, $5.", pay: 5 }
        - { text: "$25. Rebate on freight rates. Now will you vote right?", take: 25 }
        - { text: "$5. Birthday gift from Uncle John.", take: 5 }
        - { text: "A kiss. You have another throw and a move forward.", throw: forward }
        - { text: "A baby! Well! Well!" }
        - { text: "$10. Check for $10 with love from Uncle Andrew. This would buy you a nice library.", take: 10 }
        - { text: "A drink! Pay your taxes on your whiskey, $5.", pay: 5 }
        - { text: "$100. Salary as Deputy 7th Assistant Doorkeeper of the High Roller Life Insurance Company.", take: 100 }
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

**Movement:** On each turn, throw the dice and move forward that many spaces. Follow the rule for the space landed on. A player on any space between the two Chances may move either way. Checkers may share a space, each paying what it calls for.

**MOTHER EARTH:** Receive $100 wages from MISCELLANEOUS each time this space is reached or passed.

**Lot spaces:** If owned by another player, pay land rent to that player. If unowned, the player may purchase at the original sale price (paid to Public Treasury), or by auction: highest bidder takes the deed; the first player to land has the right of first refusal at the highest bid. If no player purchases, the landing player pays land rent to the Public Treasury.

**Absolute Necessities (Food, Fuel, Shelter, Clothing):** Pay $10 to the Public Treasury.

**D.F. Hogg's Game Preserves / Lord Blueblood's Estate (No Trespassing):** Player immediately goes to JAIL.

**JAIL:** Player remains until their next turn. To exit: pay a $50 fine to the Public Treasury, or throw a double (serves time, no fine). Maximum 3 turns in jail if the player has sufficient property. A player coming out of Jail begins to count his move on SHELTER, the space in front of the Jail.

**Franchise spaces (Soakum Lighting System / Slambang Trolley):** Pay $5 to the owner. If unowned, auction as per lot spaces. Municipal Cinch: a player owning both franchise spaces raises the rate for both to $25.

**Railroad spaces:** Railroads are franchises too, sold and paid for in the same way. Pay $5 fare. Railroad monopoly pricing applies based on how many railroads one player owns: 2 owned = $10 fare, 3 = $20, 4 = $50. Trust: if two players together own all four railroads, they may pool them and charge $40.

**CENTRAL PARK:** Free. No payment required.

**Chance:** Draw a red card, follow its instructions, and return the card to the pack.

**Speculation:** The player may refuse to move and stay in place. If they choose to play: pay $10 ante to the Broker (the holder of the Speculation card) or to MISCELLANEOUS; then throw again. Payouts: double = win $100, 11 = $90, 10 = $80, 9 = $70, 8 = $60, 7 = $50, 6 = $40, 5 = $30. Pay 10% of winnings to the Broker. If the throw is 3 or 4: the Broker goes to Jail and the Speculation card is returned.

**Poor House:** A player with no money and no mortgageable property goes here. Throws to move out on the next turn, if he can afford the move.

**Luxury:** Pay $75 into the MISCELLANEOUS pile and take a purple card, which counts 100 at the end of the game. A player who does not buy it moves backward from the space he last occupied, by the same throw, and pays what that space calls for.

**Doubles:** A double frees a player from Jail, and is an "official pass" on the railroad: the player may jump the nine spaces between the next two corners, unless his count is used up on or before reaching a corner. He may move straight on instead.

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

In his turn a player may build on any of his lots, paying $100 into the MISCELLANEOUS pile for each house, up to 3 houses per lot. House rent of $10 per house is paid by any player stopping on that lot, in addition to land rent.

**Land rent table**, by the houses on every lot of the section (see Section doubling, below the table):

| No houses | 1 house each | 2 houses each | 3 houses each |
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

The game ends when one player has received his wages five times. The players may agree to play on and stop later, say at the next double thrown. The player with the most in cash, cards and houses wins.

Scoring: every card (Title Deeds, Charters, the Broker's License, Luxuries) counts 100; every house counts 100; add cash on hand.

### Attribution

1906 Commercial Edition. Rules from the Economic Game Company edition, New York, 1906. Designed by Elizabeth J. Magie. Public domain. Source: landlordsgame.info/rules/lg-1906_rulebook.html (transcription via hoelzl/L3 public repository). The rules were re-read against landlordsgame.info/games/lg-1906/lg-1906_egc-rules.html on 2026-12-05, which settles the end of the game, the Luxury rule, house prices and the section rents. The Chance and Luxury cards are transcribed (text extracted from the PDF, not retyped) from Tessaria, "The Landlord's Game 1906 Print + Play" (Canva PDF, 31 pages), which describes itself as "a very close replica, but not exact", recreated from the Steam version of the game, itself based on the replica made by yourPlay, LLC (landlords-game.com); its board is "a copy of SG Pottery's with some minor fixes". They are a modern reconstruction, not an original pack: no original card list has been found (searched 2026-09-27).
