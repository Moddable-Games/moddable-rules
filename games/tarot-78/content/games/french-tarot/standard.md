---
playable: true
title: French Tarot
slug: french-tarot
board: none
players: "4"
parent: tarot-78
win: "Highest running score when the agreed number of deals has been played; scores always total zero"
special: "One player, the taker, plays alone against the other three. The taker's target in card points depends on how many oudlers (the 1 and 21 of trumps and the Excuse) they capture: 56 with none, 36 with all three. Four contracts with multipliers of 1, 2, 4 and 6 decide what happens to the six-card dog."
approximations:
  - feature: "Length of a game"
    source: "Neither source sets a length for a game. The players agree how many deals to play."
    engine: "A game is four deals, one for each dealer; the play page offers 4, 8, 12 or 16."
  - feature: "Forming the dog"
    source: "The dealer may put a card into the dog at any point, except that none of the first three or last three cards of the pack may go there."
    engine: "The six cards of the dog are set aside from the shuffled pack before the deal, which leaves the same chance of any card being there."
  - feature: "Choosing the first dealer"
    source: "The first dealer is chosen at random; after each deal the turn to deal passes to the right."
    engine: "The last seat deals the first hand; the deal then passes to the right."
  - feature: "Announcing a handful"
    source: "A player holding many trumps may show them before playing to the first trick, sorted, for a bonus."
    engine: "A handful is shown lowest trumps first, with the Excuse only when the trumps alone fall short."
engine:
  components:
    deck:
      type: tarot-78
  topology:
    type: tableau
    layout: radial
  players: [player1, player2, player3, player4]
  deal:
    minPlayers: 4
    maxPlayers: 4
    defaultPlayers: 4
    perPlayer: 18
    community: 0
  plugins:
    tarot-78:
      game: taker
      packet: 3
      dog: 6
      contracts:
        - { name: Petite, multiplier: 1, dog: exchange }
        - { name: Garde, multiplier: 2, dog: exchange }
        - { name: Garde sans le chien, multiplier: 4, dog: taker }
        - { name: Garde contre le chien, multiplier: 6, dog: defence }
      oudlers: [trumps_1, trumps_21, excuse]
      targets: { 3: 36, 2: 41, 1: 51, 0: 56 }
      cardPoints: { oudler: 4.5, K: 4.5, Q: 3.5, C: 2.5, J: 1.5, other: 0.5 }
      base: 25
      petitAuBout: 10
      handfuls: { 10: 20, 13: 30, 15: 40 }
      slam: { announced: 400, failed: -200, unannounced: 200 }
      petitSec: true
      deals: 4
      options:
        deals: { label: Deals, values: [4, 8, 12, 16] }
published: true
---

## French Tarot

French Tarot is the national tarot game of France, played under the rules of the Fédération Française de Tarot (FFT). In each deal one player, the **taker**, plays alone against the other three, who play as a team. The taker must capture enough card points in tricks, and how many are enough depends on how many of the three special cards, the **oudlers**, the taker captures. This page gives the four-player game; three and five players are covered under Variants.

Play, the deal and the bidding all go **counter-clockwise**.

### Equipment

One 78-card tarot pack (see the [hub page](../../)):

- four suits of fourteen cards, ranking King (high), Queen, Cavalier, Jack, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1 (low);
- twenty-one trumps, numbered 21 (high) down to 1 (low);
- the **Excuse**, which belongs to no suit.

The three **oudlers** (in French, *bouts*) are the 1 of trumps (the *petit*), the 21 of trumps and the Excuse.

### Card Points

| Card | Points |
|---|---|
| Each oudler | 4½ |
| Each King | 4½ |
| Each Queen | 3½ |
| Each Cavalier | 2½ |
| Each Jack | 1½ |
| Every other card | ½ |

The pack holds 91 points. Cards are usually counted in pairs: an oudler or King with a ½-point card counts 5, a Queen with a ½-point card 4, a Cavalier 3, a Jack 2, and two ½-point cards together 1.

The taker's target depends on the oudlers among the cards the taker captures (the discards of the dog included):

| Oudlers captured | Points needed |
|---|---|
| 3 | 36 |
| 2 | 41 |
| 1 | 51 |
| 0 | 56 |

### The Deal

The first dealer is chosen at random; after each deal the turn to deal passes to the right. The player opposite the dealer shuffles and the player on the dealer's left cuts.

The dealer deals counter-clockwise in packets of three, giving each player **18 cards**, and during the deal places six cards one at a time face down in the middle: this is the **dog** (*chien*). The dealer may put a card into the dog at any point, except that none of the first three or last three cards of the pack may go there.

**Petit sec:** a player whose only trump is the 1, and who does not hold the Excuse, must say so at once. The hand is abandoned and the next dealer deals.

{{svg:french-tarot-board.svg "French Tarot — table layout"}}

### Bidding

Starting with the player to the dealer's right, each player has one chance to bid or pass. Each bid must be higher than any before it. The four contracts, from lowest to highest:

| Contract | Multiplier | The dog |
|---|---|---|
| Petite (or Prise) | ×1 | The taker turns the six cards face up for everyone to see, takes them into hand and then discards six face down. |
| Garde | ×2 | As for Petite. |
| Garde sans le chien | ×4 | Nobody looks at the dog. It is added unseen to the taker's tricks. |
| Garde contre le chien | ×6 | Nobody looks at the dog. It is added unseen to the defenders' tricks. |

The highest bidder becomes the taker. If all four pass, the cards are thrown in and the next dealer deals.

**Discarding after taking the dog:** the six cards discarded count as part of the taker's tricks. They may not include a King, the Excuse or a trump. If the taker cannot make the discard otherwise, trumps may be discarded, but never an oudler, and any trump discarded must be shown.

### The Play

The player to the dealer's right leads to the first trick; after that the winner of each trick leads to the next.

- You must follow the suit led if you can.
- If you cannot follow suit you must play a trump.
- When trumps are led, everyone must play a trump if they can.
- Whenever you play a trump, you must play a higher trump than any already in the trick if you can. If you cannot, you must still play a lower trump.
- If you have neither the suit led nor any trump, you may play any card.

A trick is won by the highest trump in it, or if it holds no trump, by the highest card of the suit led.

#### The Excuse

The Excuse may be played to any trick instead of following suit or trumping. It does not win the trick, and its owner keeps it among their own side's tricks. In exchange they give the side that won the trick a ½-point card from their tricks; if they have not yet taken one, they hand it over as soon as they do.

If the Excuse is led, the next card played sets the suit that must be followed.

Played to the last trick, the Excuse changes sides: it goes to the side that did not play it, even if that side did not win the trick. There is one exception. If a side has won every earlier trick and leads the Excuse to the last trick, the Excuse wins it.

### Bonuses Declared During Play

**Handful (*poignée*):** a player holding many trumps may show them before playing to the first trick, sorted, for a bonus. The Excuse counts as a trump, and showing it means no other trumps are being kept back. Showing a handful is optional.

| Handful | Trumps shown | Bonus |
|---|---|---|
| Single | 10 | 20 |
| Double | 13 | 30 |
| Triple | 15 | 40 |

The bonus goes to the side that wins the hand, whichever side showed it.

**Slam (*chelem*):** taking every trick. The taker may announce a slam before the first lead.

| Slam | Bonus |
|---|---|
| Announced and made | 400 |
| Announced and not made | −200 |
| Made without being announced | 200 |

### Scoring

After the hand, the taker counts the points in their tricks and the defenders pool theirs. The taker wins if they reach the target for the oudlers they captured. The difference between the points taken and the target, whichever way, gives the score for the hand:

**Score = (25 + difference + petit au bout) × multiplier + handful + slam**

- **Difference:** points over the target if the taker won, points short of it if the taker lost.
- **Petit au bout:** 10 to the side that wins the last trick with the 1 of trumps in it (added for the taker's side, subtracted if the defenders take it).
- **Multiplier:** 1, 2, 4 or 6 by contract.
- **Handful** and **slam** are added after the multiplier and are not multiplied.

If the taker wins, each defender loses the score and the taker gains three times the score. If the taker loses, each defender gains the score and the taker loses three times it. The four running scores therefore always total zero.

**Example from Pagat:** A takes a Garde, captures 2 oudlers and 56 points against a target of 41. The score is (25 + 15) × 2 = 80. Each defender loses 80 and A gains 240.

### Winning

Neither source sets a length for a game. The players agree how many deals to play, and the player with the highest running score at the end wins.

### Variants

**Three players:** each player gets 24 cards, dealt in packets of four, and the dog has six cards. A handful needs 13, 15 or 18 trumps. A half point left over in the count goes in the taker's favour if the taker wins and to the defenders if the taker loses.

**Five players:** each player gets 15 cards and the dog has three. Before the dog is shown, the taker calls a King, and whoever holds it becomes the taker's secret partner. A taker holding all four Kings may call a Queen. If the called card is in the dog or the taker's own hand, the taker plays alone. A handful needs 8, 10 or 13 trumps.

**No Petite:** some players drop the lowest contract, so the lowest bid is Garde.

**Excuse in the last trick:** Pagat's main text gives the Excuse in the last trick to whichever side wins that trick; its notes give the FFT rule followed above, which Wikipedia also gives.

**Petit imprenable:** a player with a petit sec may choose to play instead of abandoning the hand. The 1 of trumps is then played like the Excuse.

**Misère:** some players allow a bonus for a hand with no trumps or no court cards. Pagat values it at 10 points; Wikipedia, as a house rule, at 30 to the holder and −10 from each other player.

### Attribution

French Tarot. Traditional game, played in France under the rules of the Fédération Française de Tarot. Rules checked against two sources: Pagat.com, *French Tarot* (John McLeod, © 1995–2009, with contributions credited to Craig Kaplan, Michel Braunwarth and Eric Betito), whose four-player game and scoring this page follows, and Wikipedia, *French Tarot*, which agrees on the cards, card points, oudler targets, contracts and multipliers, the dog, the obligation to trump and overtrump, the Excuse, the scoring formula and the settlement. Where the two differ, this page follows Pagat: on the Excuse in the last trick it follows Pagat's statement of the FFT rule, which Wikipedia also gives. Wikipedia keeps only the first and last cards of the pack out of the dog where Pagat keeps the first three and last three, and has the first dealer chosen by drawing cards.
