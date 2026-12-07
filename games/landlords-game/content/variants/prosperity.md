---
title: Prosperity
slug: prosperity
board: "Circular 36-space track (dual-game board)"
players: "4"
parent: landlords-game
order: 4
win: "Under the Landlord's Game Rules the first player to hold $2,000 is the Big Landlord, unless the other three establish Prosperity Rules. Under Prosperity Rules every player wins once the player with the least money has $7,000."
special: "The Landlord's Game and Prosperity on one board (Adgame Co., 1932): auctions, Improvements, No Trespassing Signs, Idle Land speculation, railroad rides and a wages scale set by the throw; the players may change rules mid-game, after which land rent buys the utilities for the public."
playable: true
approximations:
  - feature: "Auctions"
    source: "landlordsgame.info, \"The Landlord's Game and Prosperity\" rules (lgp-1932_rules.pdf), Adgame Co., 1932: Rule 1 (c), 'all players bid for it, the highest bidder paying to the Board (Public Treasury, General Fund) the amount of the bid'."
    engine: "The players bid in turn, starting with the player on the space (or, at a Real Estate Office, the player who asks to buy), each raising by $10, $25, $50 or $100 or dropping out, until one bid stands. There is no starting price."
  - feature: "Leaving Jail"
    source: "landlordsgame.info, \"The Landlord's Game and Prosperity\" rules (lgp-1932_rules.pdf), Adgame Co., 1932: Rule 9, 'throw six or more spots before he may move out'."
    engine: "The throw that makes six or more moves him out by its count."
  - feature: "Personal Property Tax"
    source: "landlordsgame.info, \"The Landlord's Game and Prosperity\" rules (lgp-1932_rules.pdf), Adgame Co., 1932: Rule 5, '$10 on each $100 he has in Money pieces over $100'."
    engine: "$10 for each whole $100 above the first $100: a player with $399 pays $20."
  - feature: "Bargains between players"
    source: "landlordsgame.info, \"The Landlord's Game and Prosperity\" rules (lgp-1932_rules.pdf), Adgame Co., 1932: Optional D ('Players may buy from, sell to, mortgage, or trade cards with each other'), Rule 4 (b) ('A player may offer any of his own cards for sale'), Rule 12 ('he must offer one or more of his cards for sale, making the best bargain he can ... with the consent of his creditor')."
    engine: "Not offered: each is an agreement between players. A player who cannot pay what he owes pays what he has, and the rest stands over. The optional Improvements (A) and No Trespassing Signs (C) are played."
  - feature: "Changing to Prosperity Rules"
    source: "landlordsgame.info, \"The Landlord's Game and Prosperity\" rules (lgp-1932_rules.pdf), Adgame Co., 1932: Rule 12 (a broke player 'may combine with any two other players to establish Prosperity Rules'), Rule 13 ('The three other players may, at their option, establish Prosperity Rules'), Rule 14 ('by agreement ... at any time')."
    engine: "On his turn, before throwing, a player may vote for Prosperity, and it is established once three players have voted, broke or not. When a player reaches $2,000 each of the other three is asked in turn; if all three establish Prosperity the game goes on, and if any one declines the Big Landlord has won."
  - feature: "Land rent under Prosperity"
    source: "landlordsgame.info, \"The Landlord's Game and Prosperity\" rules (lgp-1932_rules.pdf), Adgame Co., 1932: Prosperity Rule 1 (a), 'pay the specified Land Rents into the Prosperity Land Rent Fund'."
    engine: "The rent printed on the space; the doubling for four Improvements on a side is a Landlord's Game rule and does not apply."
  - feature: "Utilities nobody holds when Prosperity begins"
    source: "landlordsgame.info, \"The Landlord's Game and Prosperity\" rules (lgp-1932_rules.pdf), Adgame Co., 1932: Prosperity Rule 2 (c), 'Local Public Utilities are not sold by the Board ... players to these spaces pay the PROSPERITY rates of $25 to the General Fund'; Rule 3 (d) likewise at $50."
    engine: "They are public at once. The fund passes over them and buys the next held franchise in the order."
  - feature: "Turned away by a No Trespassing Sign"
    source: "landlordsgame.info, \"The Landlord's Game and Prosperity\" rules (lgp-1932_rules.pdf), Adgame Co., 1932: Prosperity Rule 1 (d), 'move forward to his own nearest Land In Use space or advance to the nearest Real Estate Office ... If the tenant player who was turned away is carried by his play into the Your Wages Corner he collects day-laborer's wages'."
    engine: "Nearest means the next one forward. If Your Wages Corner comes first, he stops there with day-laborers' wages."
  - feature: "The Public Treasury"
    source: "landlordsgame.info, \"The Landlord's Game and Prosperity\" rules (lgp-1932_rules.pdf), Adgame Co., 1932: 'When there is not enough money in the Public Treasury to meet the Board's obligation, I. O. U.'s may be used.'"
    engine: "The General Fund starts with every Money piece not given to the players and pays out whatever it owes, going into I.O.U.s when it runs short."
disputed:
  - feature: "Starting money"
    readings:
      - source: "landlordsgame.info, \"The Landlord's Game and Prosperity\" rules (lgp-1932_rules.pdf), Adgame Co., 1932, opening paragraph"
        says: "$300"
        describes: "every player is a landlord having certain properties and $300 in money pieces"
      - source: "landlordsgame.info, \"The Landlord's Game and Prosperity\" rules (lgp-1932_rules.pdf), Adgame Co., 1932, Preliminary to Playing"
        says: "$350"
        describes: "$350 in Money pieces, as follows: 2 green pieces ... 2 yellow pieces ... 4 blue pieces ... 2 red pieces"
    engine: "$350"
    because: "The setup instruction itemises the pieces handed out, and they add up to $350 (two $100, two $50, four $10, two $5; the line prints the two yellow $50 pieces as $200). The opening paragraph is a summary."
  - feature: "Chance cube, card count and end of the game"
    readings:
      - source: "This page before 2026-12-06, from US Patent 1,509,312 and board photographs at landlordsgame.info"
        says: "a Chance cube, $500 and eight cards each, and a win at $3,000"
        describes: "a Chance cube thrown after doubles, 42 cards, Idle Land sold at $200, Improvements at $300, the first to $3,000 wins"
      - source: "landlordsgame.info, \"The Landlord's Game and Prosperity\" rules (lgp-1932_rules.pdf), Adgame Co., 1932"
        says: "no Chance cube, $350 and seven cards each, the Big Landlord at $2,000"
        describes: "Implements of the Game: 34 Hand Cards ... 2 Dice; deal 7 cards ... to each of the four players; Idle Land sold at $300; Improvements at $250; the Big Landlord at $2,000"
    engine: "no Chance cube, $350 and seven cards each, the Big Landlord at $2,000"
    because: "The variant is the 1932 Adgame game on the 1932 board, and these are the rules printed for it."
engine:
  topology:
    type: track
    positions: 36
  players: [player1, player2, player3, player4]
  render:
    seatTurns: [0, "3/4", "1/2", "1/4"]
  setup: ""
  surface:
    base: parchment
    colors:
      board: "#f8f4ec"
      border: "#2a4a7a"
      inner-bg: "#f8f4ec"
      space-stroke: "#2a4a7a"
      corner-stroke: "#2a4a7a"
      text: "#1a2a40"
      title-text: "#6b2020"
      lot: "#ffffff"
      taxes: "#ffffff"
      franchise: "#ffffff"
      railroad: "#ffffff"
      luxury: "#ffffff"
      broker: "#ffffff"
      jail: "#ffffff"
      corner: "#ffffff"
      go-to-jail: "#ffffff"
      lot-stripe: "#3a8a3a"
      taxes-stripe: "#2a5a9a"
      franchise-stripe: "#d4a030"
      railroad-stripe: "#3a8a3a"
      broker-stripe: "#c8b020"
      luxury-stripe: "#d4708a"
      jail-stripe: "#808080"
      go-to-jail-stripe: "#808080"
      corner-arc: "#8c2020"
  content:
    source: landlords-game-boards.json
    board: 1932-prosperity
  plugins:
    landlords-game:
      rules: 1932
      # "Shuffle and deal 7 cards, one at a time, to each of the four players".
      playerCount: 4
      deal: 7
      # "$350 in Money pieces, as follows: 2 green pieces ... 2 yellow pieces ... 4 blue pieces ... 2 red pieces" (the opening paragraph says $300; see disputed)
      startingCash: 350
      # "In all, 79 Money pieces, making $8,215". The balance is the General Fund.
      money: 8215
      # "8 Yellow Cards--title deeds to Idle Land"; Rule 4 (a): "$100 each for those he buys and receiving $300 for each he sells (except the Gold Mine, for which he receives $500)".
      idleLand: { cards: 8, buy: 100, sell: 300, goldMineSells: 500 }
      # Optional A: "Improvements at the rate of $250 each ... he receives $100 rent"; Rule 1 (a): "If there are four or more Improvements on this side of the Board, the land rent is doubled".
      improvements: { cost: 250, rent: 100, doubleAt: 4 }
      # Rule 2: "$50"; (d) Monopoly: "$100 instead of $50".
      franchises: { fare: 50, monopoly: 100 }
      # Rule 3: "$100"; (e) Monopoly "$200 instead of $100"; (d) "eight or less number of spaces either forward or backward".
      railroads: { fare: 100, monopoly: 200, ride: 8 }
      # The three blue Tax Offices: Personal Property (Rule 5), Land Taxes (Rule 6), Improvement Taxes (Rule 7).
      taxOffices: { 7: personal, 15: land, 24: improvements }
      # Rule 5: "$10 on each $100 he has in Money pieces over $100"; Rule 6: "$5 on every Idle Land card and $10 on every Land In Use card"; Rule 7: "$25 on every Improvement ... and $25 on every Public Utility franchise".
      taxes: { personal: [10, 100], land: [5, 10], improvements: [25, 25] }
      # Rule 9: "pay a fine of $50 ... and throw six or more spots before he may move out".
      jail: { fine: 50, leaveOn: 6 }
      # Rule 10: "pays $25 ... if he has in his possession $1,000 or more in Money pieces".
      hotel: { charge: 25, unless: 1000 }
      # Rule 11: double 6 "$800", double 5 "$700", "double 4, 3 or 2 ... $600", "any other throw ... $500"; not exact count, day-laborers' wages, printed "$400" in the corner.
      wages: { notExact: 400, exact: 500, doubles: { 6: 800, 5: 700, 4: 600, 3: 600, 2: 600 } }
      # Rule 13: "When a player has accumulated $2,000 in Money pieces he is the Big Landlord."
      bigLandlord: 2000
      bidSteps: [10, 25, 50, 100]
      prosperity:
        # Rule 12: a broke player "may combine with any two other players to establish Prosperity Rules".
        vote: 3
        # Rule 2 (a): Soakem, Slambang, Ting-A-Ling at $200 each; Rule 3 (a): Lickety Cut, Gee Whiz, P. D. Q. at "$300 each".
        condemn: [[22, 200], [13, 200], [32, 200], [10, 300], [19, 300], [28, 300]]
        # Rule 2 (c): "$25"; Rule 3: "reducing the fare to $50".
        localRate: 25
        railroadRate: 50
        # Rules 5, 6, 7: "$5 rent on each Idle Land card ... and $25 rent on each Public Utility Card".
        idleRent: 5
        franchiseRent: 25
        # Rule 11: "When the player with the least money has $7000 ... Prosperity is achieved."
        target: 7000
---

## Prosperity

The Landlord's Game and Prosperity, published by the Adgame Company of Washington, D.C. in 1932, is Elizabeth Magie Phillips' last version of her game. One board carries two sets of rules. Under the Landlord's Game every player is a landlord and the aim is to become the Big Landlord. Under Prosperity, land rent is paid to the public, which buys up the utilities, and the game is won by everyone together. "The two games were played on one board and players could switch mid game between rule sets."

{{svg:prosperity-board.svg "Prosperity — 36-space board layout"}}

### Implements of the game

- 1 board, 2 dice and a dice cup, 4 checkers.
- 34 hand cards: 20 green title deeds to Land In Use (one for each green space), 8 yellow title deeds to Idle Land (no board space; one is the Gold Mine), 3 orange franchises for the Local Public Utilities (Slambang Trolley, Soakum Lighting System, Ting-A-Ling Telephone Co.), and 3 red franchises for the Interstate Public Utilities (Lickety Cut R.R., Gee Whiz R.R., P.D.Q. R.R.).
- 48 Improvement Signs and 10 No Trespassing Signs.
- 79 Money pieces making $8,215: one $1,000, nine $500, eighteen $100, twelve $50, twenty-four $10 and fifteen $5.

### Setup

- Shuffle and deal 7 cards, one at a time, to each of the four players. The remaining 6 go to the General Land Office on the board.
- Each player takes a checker, an Improvement Sign of its colour, a No Trespassing Sign and $350. The rest of the money is the General Fund of the Public Treasury.
- All checkers start in Your Wages Corner.
- Each player places his Improvement Sign on a green space whose card he holds.
- Red throws first, then play passes to the left.

### The Landlord's Game

On his turn a player throws two dice and moves that many spaces, counting the Jail as one. Before throwing he may buy Improvements at $250 each, one to a green space of his own, and may put up or take down No Trespassing Signs on his own green spaces. Two players on one space do not affect each other.

- **Land In Use (green):** pay the land rent printed on the space to the holder of its card, and $100 more if it is improved. Four or more Improvements on one side of the board double the land rent of every green space on that side. If the card is still in the General Land Office, all players bid for it; the buyer pays the General Fund and collects the rent (unless he is the player on the space). If nobody buys, the rent goes to the General Fund. A player must not stop on another player's space that carries a No Trespassing Sign: he goes to Jail.
- **Local Public Utilities (orange):** pay $50 to the holder, or collect $50 dividends from the General Fund if it is your own. A player holding all three has a monopoly, and the rate is $100. Unsold franchises are auctioned as land is.
- **Interstate Public Utilities (red corners):** the same at $100, or $200 for a monopoly. After paying or collecting, the player may ride up to eight spaces either way, and follows the rule of the space he rides to.
- **Real Estate Offices (yellow):** buy Idle Land cards from the Board at $100 each, drawn blind, or sell them at $300 each (the Gold Mine $500), but not both in one turn. A player may also bid for a Land In Use card still in the General Land Office.
- **Tax Offices (blue):** Personal Property Tax, $10 on each $100 over $100 in hand; Land Taxes, $5 on every Idle Land card and $10 on every Land In Use card; Improvement Taxes, $25 on every Improvement placed and on every franchise held.
- **Lord Blueblood's Estate:** a trespasser goes back to Jail.
- **Jail:** pay the $50 fine on arrival, and throw six or more before moving out.
- **La Swelle Hotel:** $25 a day for a player with $1,000 or more. A poorer player throws again and moves backward.
- **Your Wages Corner:** every player stops here on each trip round, whatever his throw, and the surplus is not used. Arriving by exact count with double 6 pays $800, double 5 $700, double 4, 3 or 2 $600, any other throw $500. Arriving short of exact count pays day-laborers' wages, $400.

A player with $2,000 in Money pieces is the Big Landlord and wins, unless the other three players choose to establish Prosperity Rules. The players may also change to Prosperity Rules by agreement at any time.

### Prosperity Rules

- All taxes are abolished. Land rent is paid into the Prosperity Land Rent Fund by every player on a green space, the landlord included, and by anyone on a space whose card is unsold. The landlord keeps only the $100 rent for an Improvement.
- A player turned away by a No Trespassing Sign moves on to his own nearest green space or to the nearest Real Estate Office, and the owner of the posted space pays its land rent to the fund.
- As the fund fills, the utilities are condemned and bought from their holders, who must sell: the Soakum Lighting System, Slambang Trolley and Ting-A-Ling Telephone at $200 each, then the Lickety Cut, Gee Whiz and P.D.Q. railroads at $300 each. A public utility charges $25 (a railroad $50), paid to the General Fund, and there are no monopoly rates.
- At a Real Estate Office a player may return Idle Land or unprofitable Land In Use cards to the General Land Office, or take up an unsold Land In Use card by paying its land rent to the fund. The Board no longer buys or sells land.
- At any Tax Office a player pays the fund $5 for each Idle Land card and $25 for each franchise he holds.
- Lord Blueblood's Estate is a public park, and the Jail is no longer used.
- Wages are paid as before. Once every utility is public, land rent is paid into the General Fund.

### Winning

"When the player with the least money has $7000 (double his original capital), Prosperity is achieved", and every player has won. (The rules call $7,000 double the original capital, though each player starts with $350.)

### Attribution

The Landlord's Game and Prosperity. Adgame Company (Inc.), Washington, D.C., 1932. Designed by Elizabeth Magie Phillips, US Patent 1,509,312. Public domain. Rules transcribed from landlordsgame.info/games/lgp-1932/lgp-1932_rules.pdf (rules contributed to landlordsgame.info by David Sadowski), read on 2026-12-06. Board read from the photograph at landlordsgame.info/games/lgp-1932/images/lgp_board1.jpg (image contributed by Ralph Anspach).
