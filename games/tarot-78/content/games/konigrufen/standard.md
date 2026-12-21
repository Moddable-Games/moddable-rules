---
playable: true
title: Königrufen
slug: konigrufen
board: none
players: "4"
parent: tarot-78
win: "Positive contracts: the declarer's side takes at least 36 of the 70 card points. Negative contracts: the declarer takes exactly the tricks the contract names, or none."
special: "Austrian Tarock with a 54-card pack. An auction over fourteen contracts; in the commonest, the declarer calls a King and its holder becomes a secret partner. The six-card talon is shown in two halves of three, and the declarer takes one. Bonuses such as Pagat ultimo (winning the last trick with the lowest trump) are scored separately from the game."
approximations:
  - feature: "Length of a game"
    source: "Neither source sets a length for a game."
    engine: "A game is four deals, one for each dealer; the play page offers 4, 8, 12 or 16."
  - feature: "Choosing the first dealer"
    source: "The first dealer is chosen at random."
    engine: "The last seat deals the first hand; forehand is the seat after the dealer, and play, the deal and the bidding all go round in seat order."
  - feature: "Knocking"
    source: "Instead of cutting, the player on the dealer's left may knock, and the hand is dealt out in packets of twelve."
    engine: "Every hand is dealt in packets of six from a shuffled pack; there is no cut, so there is no knock."
  - feature: "Who leads in Trischaken"
    source: "Neither source says who leads to the first trick in Trischaken."
    engine: "Forehand leads, as in the positive contracts (trischakenLead: forehand)."
  - feature: "Ties in Trischaken"
    source: "The two players with the most card points each pay one point to the two with the fewest."
    engine: "Each of the two pays one to each of the two; players level on points are ranked in seat order from the first seat."
  - feature: "Giving up a Besserrufer"
    source: "In a Besserrufer the declarer may instead give up and pay 3."
    engine: "Giving up is offered when the called King is in the talon, and is settled as a lone game worth 3, paid to each of the three."
  - feature: "Valat"
    source: "Bonuses are scored on their own, separately from the game; Valat is worth four times the game, eight times announced."
    engine: "Valat is scored as a bonus beside the game and the other bonuses, as the page lists it."
  - feature: "The open contracts"
    source: "The declarer's cards are face up on the table."
    engine: "The declarer's hand is shown to every seat from the first lead."
engine:
  components:
    deck:
      type: tarot-78
      pips: { red: [1, 2, 3, 4], black: [7, 8, 9, 10] }
  topology:
    type: tableau
    layout: radial
  players: [player1, player2, player3, player4]
  deal:
    minPlayers: 4
    maxPlayers: 4
    defaultPlayers: 4
    perPlayer: 12
    community: 0
  plugins:
    tarot-78:
      game: calling
      packet: 6
      talon: 6
      excuseHigh: true
      rankOrder:
        red: [K, Q, C, J, A, 2, 3, 4]
        black: [K, Q, C, J, 10, 9, 8, 7]
      cardPoints: { trull: 5, K: 5, Q: 4, C: 3, J: 2, other: 1 }
      trull: [excuse, trumps_21, trumps_1]
      target: 36
      contracts:
        - { name: Rufer, value: 1, kind: positive, call: true, talon: halves, forehandOnly: true }
        - { name: Trischaken, value: 1, kind: trischaken, forehandOnly: true }
        - { name: Sechserdreier, value: 2, lost: 4, kind: positive, talon: all, forehandOnly: true }
        - { name: Piccolo, value: 2, kind: negative, tricks: 1 }
        - { name: Zwiccolo, value: 2, kind: negative, tricks: 2 }
        - { name: Solo, value: 2, kind: positive, call: true, talon: defence, bonusMultiplier: 2 }
        - { name: Bettel, value: 3, kind: negative, tricks: 0 }
        - { name: Besserrufer, value: 1, kind: positive, call: true, talon: halves, birdAnnouncement: true, concede: 3 }
        - { name: Farbendreier, value: 3, kind: positive, talon: halves, colour: true }
        - { name: Dreier, value: 4, kind: positive, talon: halves }
        - { name: Piccolo ouvert, value: 5, kind: negative, tricks: 1, open: true }
        - { name: Bettel ouvert, value: 6, kind: negative, tricks: 0, open: true }
        - { name: Farbensolo, value: 6, kind: positive, talon: defence, colour: true, bonuses: [Valat] }
        - { name: Solodreier, value: 8, kind: positive, talon: defence, bonusMultiplier: 2 }
      bonuses:
        - { name: Trull, kind: set, cards: [excuse, trumps_21, trumps_1], silent: 1, announced: 2 }
        - { name: Four Kings, kind: set, cards: [spades_K, hearts_K, diamonds_K, clubs_K], silent: 1, announced: 2 }
        - { name: King ultimo, kind: called-king-last, silent: 1, announced: 2 }
        - { name: Pagat ultimo, kind: bird, card: trumps_1, trick: 1, silent: 1, announced: 2 }
        - { name: Uhu, kind: bird, card: trumps_2, trick: 2, silent: 2, announced: 4 }
        - { name: Kakadu, kind: bird, card: trumps_3, trick: 3, silent: 3, announced: 6 }
        - { name: Quapil, kind: bird, card: trumps_4, trick: 4, silent: 4, announced: 8 }
        - { name: Valat, kind: valat, silent: 4, announced: 8 }
        - { name: Called King captured, kind: called-king-captured, silent: 1 }
        - { name: Mondfang, kind: capture, by: excuse, card: trumps_21, silent: 1 }
      trischaken: { talonTricks: 6, most: 1, noTricks: 2, mayor: 36, mayorPays: 2 }
      trischakenLead: forehand
      deals: 4
      options:
        deals: { label: Deals, values: [4, 8, 12, 16] }
published: true
---

## Königrufen

Königrufen ("calling a king") is the most widely played tarock game in Austria. Four players each play for themselves, but in many contracts the declarer calls a King, and the player holding it becomes the declarer's partner without saying so. Who is on which side often stays uncertain until well into the hand.

Play, the deal and the bidding all go **counter-clockwise**. **Forehand** is the player on the dealer's right.

### Equipment

A 54-card pack, taken from the [78-card tarot pack](../../) by setting 24 cards aside:

- **22 tarocks** (trumps): the **Sküs** (the Excuse, here the highest trump), then 21 (the **Mond**) down to 1 (the **Pagat**). The Sküs, the Mond and the Pagat together are the **Trull**. Trumps 1 to 4 are the **birds**.
- **Red suits** (Hearts, Diamonds), eight cards each, ranking King (high), Queen, Cavalier, Jack, 1, 2, 3, 4 (low).
- **Black suits** (Spades, Clubs), eight cards each, ranking King (high), Queen, Cavalier, Jack, 10, 9, 8, 7 (low).

### Card Points

| Card | Value |
|---|---|
| Sküs, Mond, Pagat | 5 each |
| Kings | 5 |
| Queens | 4 |
| Cavaliers | 3 |
| Jacks | 2 |
| Every other card | 1 |

Cards are counted in groups of three: add the values of the three cards and subtract 2. If one or two cards are left over at the end, they count one less than their total. The pack holds **70** points, and a side playing a positive contract needs **36** to win.

### The Deal

The first dealer is chosen at random. The dealer shuffles, and the player on the dealer's left cuts. The dealer deals six cards to each player, starting with forehand, then six cards face down to the middle as the **talon**, then another six to each player. Everyone holds twelve.

**Knocking:** instead of cutting, the player on the dealer's left may knock. The dealer then puts the top six cards out as the talon and lays the rest out in four packets of twelve. Starting with forehand, each player picks up a packet.

{{svg:konigrufen-board.svg "Königrufen — table layout"}}

### Bidding

Forehand speaks first and may say **"Mein Spiel"** ("my game"), which keeps the right to choose a contract later. Then, in turn, each player bids a contract or passes. A player who has passed may not come back into the bidding. The bidding ends after three passes in a row, and the last player to bid becomes the declarer.

Players have priority in seat order: forehand highest, the dealer lowest. A player must bid a higher contract than the one standing, unless they have priority over the player who bid it, in which case they may bid the same contract.

If nobody bids after "Mein Spiel", forehand names any contract, and only in this case may forehand choose **Rufer**, **Trischaken** or **Sechserdreier**.

### Contracts

In order of rank, from lowest to highest:

| Contract | Value | What the declarer does |
|---|---|---|
| Rufer | 1 | Calls a King; takes three talon cards; the side needs 36. Forehand only, as above. |
| Trischaken | 1 | Everyone plays for themselves, trying to take as few points as possible. Forehand only. |
| Sechserdreier | +2 / −4 | Plays alone; takes all six talon cards unseen and discards six; needs 36. Forehand only. |
| Piccolo | 2 | Plays alone; must take exactly one trick. |
| Zwiccolo | 2 | Plays alone; must take exactly two tricks. Some groups do not allow it. |
| Solo | 2 | Calls a King; does not use the talon; the side needs 36. |
| Bettel | 3 | Plays alone; must lose every trick. |
| Besserrufer | 1 + bonus | As Rufer, but the declarer must announce a bird bonus (below). Any player may bid it. |
| Farbendreier | 3 | Plays alone; takes three talon cards; trumps do not win tricks; needs 36. |
| Dreier | 4 | Plays alone; takes three talon cards; needs 36. |
| Piccolo ouvert | 5 | As Piccolo, with the declarer's cards face up on the table. |
| Bettel ouvert | 6 | As Bettel, with the declarer's cards face up on the table. |
| Farbensolo | 6 | Plays alone; does not use the talon; trumps do not win tricks; needs 36. |
| Solodreier | 8 | Plays alone; does not use the talon; needs 36. |

Piccolo, Zwiccolo, Bettel and the two ouvert contracts are **negative** contracts; all others except Trischaken are **positive**.

### Calling a King

In Rufer, Besserrufer and Solo the declarer names a suit, and whoever holds that suit's King is the declarer's partner. The partner does not say so; their play will show it in time. A declarer holding three Kings may call "the fourth King" without naming its suit. A declarer may call a King they hold themselves, and then plays alone against three players who do not know that they are all on one side. A declarer holding all four Kings must call one of their own.

If the called King turns out to be in the talon, the declarer plays alone against the other three. In a Solo the whole talon then counts among the declarer's tricks. In a Besserrufer the declarer may instead give up and pay 3.

### The Talon

- **Rufer, Besserrufer, Dreier, Farbendreier:** the talon is turned face up in two halves of three. The declarer takes one half into hand, and the other half goes to the opponents' tricks. The declarer then lays three cards face down among their own tricks. Kings and Trull cards may never be laid away. Other tarocks may be laid away only when there is no other choice, and they are shown.
- **Sechserdreier:** the declarer takes all six cards without showing them and lays six among their own tricks.
- **Solo, Solodreier, Farbensolo:** the talon goes unseen to the opponents' tricks.
- **Negative contracts:** the talon is not used, and no one may look at it until play ends.
- **Trischaken:** see below.

### Announcements

After the talon, starting with the declarer, each player may pass or announce bonuses for their side, or double (**Kontra**) an announcement or the game. A player may announce bonuses only as the declarer's partner, or once it is known which side they are on. The round ends after three passes in a row.

Only the defending side may say Kontra. Kontra doubles the game or the bonus it was said to. The other side may then double again (Rekontra), and the first side again (Subkontra), and so on. Each doubles the score once more.

### The Play

In positive contracts **forehand leads** to the first trick, whoever the declarer is. In negative contracts **the declarer leads**. The winner of each trick leads to the next.

- You must follow the suit led if you can.
- If you cannot follow suit you must play a tarock.
- If you have neither, you may play any card.

A trick is won by the highest tarock in it, or if it holds none, by the highest card of the suit led. In positive contracts there is no obligation to beat the cards already played.

**Negative contracts:** you must beat the highest card in the trick if you can, and the Pagat may be played only when it is your last tarock.

**Farbendreier and Farbensolo:** tarocks do not win tricks. A trick is won by the highest card of the suit led, and tarocks played to it are ignored. Tarocks may not be led until a player has nothing else; when tarocks are led, everyone must follow with tarocks if they can, and the highest tarock wins.

**Birds:** a player who has announced a bird bonus must keep that bird for its trick and play it there if the rules allow.

### Bonuses

Bonuses are scored on their own, separately from the game and from each other. Each can be made without announcing it (silent) or announced in advance, which doubles it. An announced bonus that is not made scores the same amount against its side, and so does a bird played silently to its trick that fails to win it.

| Bonus | How it is made | Silent | Announced |
|---|---|---|---|
| Trull | The side takes the Sküs, the Mond and the Pagat (talon cards included) | 1 | 2 |
| Four Kings | The side takes all four Kings (talon cards included) | 1 | 2 |
| King ultimo | The called King is played to the last trick and its side wins that trick | 1 | 2 |
| Pagat ultimo | The Pagat (1) wins the last trick | 1 | 2 |
| Uhu | The 2 wins the second-last trick | 2 | 4 |
| Kakadu | The 3 wins the third-last trick | 3 | 6 |
| Quapil | The 4 wins the fourth-last trick | 4 | 8 |
| Valat | The side wins every trick | 4× game | 8× game |
| Called King captured | The declarer's opponents take the called King | 1 | — |
| Mondfang | The Sküs captures an opponent's Mond | 1 | — |

A bird must itself win its trick: if the partner wins the trick instead, the bonus is lost. In a Valat, talon cards go to the side that made it, so Trull and Four Kings are made even with a card in the half the declarer did not take.

In Solo and Solodreier all bonuses count double. In Farbensolo the only bonus is Valat. In Besserrufer, the declarer must announce at least one of Pagat ultimo, Uhu, Kakadu or Quapil.

### Trischaken

Everyone plays for themselves and tries to take as few card points as possible. At the end of each of the first six tricks, the top card of the talon is turned up and added to that trick, without changing who wins it. Play follows the rules of the negative contracts. Neither source says who leads to the first trick in Trischaken.

At the end, the two players with the most card points each pay one point to the two with the fewest. A player who took no tricks is also paid 2 by each of the other three. A player who took 36 points or more (the **Bürgermeister**) also pays 2 to each of the other three.

### Scoring

A side wins a positive contract with 36 card points or more, and a negative contract by taking exactly the tricks it calls for. The game's value is then paid:

- **Two against two:** each player on the losing side pays one player on the winning side the value.
- **One against three:** the lone player is paid the value by each of the three, or pays it to each of them, so the contract is worth three times its value to the lone player.

Partners always win or lose the same, for the game and for every bonus. Sechserdreier is worth 2 if made and costs 4 if lost.

### Variants

**Emperor's trick:** if the Sküs, the Mond and the Pagat are all played to one trick, the Pagat wins it. With this rule, capturing the opponents' Sküs this way is a bonus worth 2 (**Sküsfang**).

**Farbensolo lead:** Pagat's section on play has the declarer lead to the first trick in Farbensolo, while its Farbensolo section and Wikipedia have forehand lead as usual. This page follows the latter.

**Five players:** the dealer deals to the other four and sits out.

**Sechserdreier** may be allowed only as forehand's first bid, before anyone else has spoken.

**Wikipedia's tournament values** (the Austrian Final) differ for some contracts: Bettel 2, Piccolo ouvert 6, Bettel ouvert 7, Farbensolo 5, Sechserdreier 4 (8 if lost). Wikipedia also counts in thirds of a point and has the declarer need 35⅔ points rather than 36, and in its Trischaken the player with most points pays each other player.

### Attribution

Königrufen. Traditional Austrian tarock game. Rules checked against two sources: Pagat.com, *Königrufen* (written by Matthew Macfadyen and Kirsty Healey, revised by John McLeod, © John McLeod 1995, 2006, 2021), whose game, contract values, bonuses and settlement this page follows, and Wikipedia, *Königrufen*, which agrees on the pack and its ranking, card values, the deal and the talon, calling a King, the contracts and their order, following suit and the duty to trump, the rules of the negative contracts, and the bird, Trull, Four Kings and Valat bonuses. Where they differ, the differences are listed under Variants.
