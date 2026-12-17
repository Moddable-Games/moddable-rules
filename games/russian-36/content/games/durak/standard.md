---
playable: true
title: Durak
slug: durak
board: none
players: "2–6"
parent: russian-36
win: "There is no winner, only a loser: the last player still holding cards is the durak (fool)"
special: "Attack and defence: the attacker plays a card, and the defender must beat it with a higher card of the same suit or with a trump. Other players may throw in cards of any rank already on the table, up to six. A defender who cannot beat every card picks them all up. Hands are refilled to six from the stock."
approximations:
  - feature: "Throwing in while cards are still to be beaten"
    source: "Once the defender has beaten the first card, the attack may continue."
    engine: "Cards are thrown in once the defender has beaten everything on the table, one card at a time, the first attacker first and then the others clockwise; the first attacker's permission is taken as given."
  - feature: "Partnerships"
    source: "Four players play as two teams of two, partners sitting opposite; six as two teams of three, sitting alternately."
    engine: "Everyone plays for themselves, as in the standard form this page gives."
  - feature: "Choosing the first dealer"
    source: "In the first deal, the player with the lowest trump attacks first."
    engine: "The last seat deals the first game. Where no trump has been dealt, the player on the dealer's left attacks first."
  - feature: "Several games"
    source: "When just one player is left holding cards, that player is the durak and deals the next game."
    engine: "One game is played; the first player out of cards is shown as the winner, and the result names the durak."
engine:
  components:
    deck:
      type: russian-36
  topology:
    type: tableau
    layout: radial
  players: [player1, player2, player3, player4]
  deal:
    minPlayers: 2
    maxPlayers: 6
    defaultPlayers: 4
    perPlayer: 6
    community: 0
  plugins:
    russian-36:
      game: bouts
      rankOrder: [6, 7, 8, 9, 10, J, Q, K, A]
      handSize: 6
      boutLimit: 6
      trumpExchange: true
      neighboursFrom: 5
published: true
---

## Durak

Durak ("fool") is the most popular card game in Russia. It has no winner, only a loser: players try to get rid of all their cards, and whoever is left holding cards at the end is the fool. This page gives *podkidnoy durak* ("throw-in fool"), the standard form, for 2 to 6 players each playing for themselves. It is best for four, playing in two partnerships.

Play goes **clockwise**: each player attacks the player on their left.

### Equipment

One 36-card pack (see the [hub page](../../)). In each suit the cards rank Ace (high), King, Queen, Jack, 10, 9, 8, 7, 6 (low).

### The Deal

The dealer deals **six cards** to each player, one at a time, clockwise, face down. The next card is turned face up: its suit is **trumps**. The rest of the pack, the **stock** (*talon*), is placed face down across the trump card, so that the trump card is the last card of the stock.

With six players all 36 cards are dealt, so there is no stock. The dealer's last card is shown to fix trumps and stays in the dealer's hand.

A trump beats any card of another suit, and a trump can be beaten only by a higher trump.

{{svg:durak-board.svg "Durak — table layout"}}

### Who Attacks First

In the first deal, the player with the lowest trump attacks first: whoever holds the 6 of trumps shows it, or failing that the 7, and so on. That player need not attack with it.

In every later deal, the loser of the previous deal deals, and the player on the dealer's left attacks first.

### A Bout

Each round of attack and defence is a **bout**. The attacker attacks the player on their left, the **defender**.

**The attack:** the attacker plays any card face up in front of the defender. They may play several cards at once if they are all of the same rank.

**The defence:** the defender must beat each attacking card by playing on it either a higher card of the same suit, or, if the attacking card is not a trump, any trump. The defender does not have to follow suit; a card of another non-trump suit cannot beat it.

**Throwing in:** once the defender has beaten the first card, the attack may continue. A further attacking card must be of a rank already on the table in this bout, whether it was played in attack or in defence. The first attacker has priority; the other players, except the defender (and the defender's partner in partnership play), may also throw in cards, with the first attacker's permission. With five or six players it is usual to let only the defender's two neighbours attack.

**The limit:** a bout may hold at most **six** attacking cards, beaten ones included, and never more attacking cards than the defender held at the start of the bout.

**A successful defence:** if the defender beats every attacking card and the attackers do not or cannot add any more, all the cards of the bout are put aside face down and not used again in the deal. The defender becomes the next attacker.

**Picking up:** if the defender cannot or will not beat an attacking card, they must take all the cards of the bout into their hand. Before they do, the attackers may give them further cards they could have played, within the limit; any extra cards go back to the attackers. The defender then loses their turn to attack: the next attacker is the player on the defender's left.

### Refilling Hands

After each bout, while the stock lasts, everyone with fewer than six cards draws back up to six: the first attacker first, then the other attackers in clockwise order, and the defender last. If the stock runs short, players draw in that order until it is gone. The face-up trump is the last card drawn.

**Exchanging the lowest trump:** a player who was dealt or drew the 6 of trumps may exchange it for the face-up trump at any time before the stock runs out. A 6 of trumps taken into hand by picking up may not be exchanged.

### The End of the Game

When the stock is exhausted there is no more drawing, and play continues. A player who has no cards left drops out of play; turns pass over them.

The game can end only at the end of a bout. When just one player is left holding cards, that player is the **durak** and deals the next game. If the last attack is beaten off and nobody has any cards left, the game is a draw.

### Partnerships

Four players play as two teams of two, partners sitting opposite; six as two teams of three, sitting alternately. Partners may not attack each other or help each other defend. When a player runs out of cards, their partner plays in their turn. The game ends when all the players of one team have run out of cards, and the team still holding cards loses.

### Variants

**Perevodnoy durak** ("passing" durak): a defender who holds a card of the same rank as the attacking card may add it to the attack instead of beating it, passing the whole attack on to the next player, who becomes the defender. The pass is not allowed if the new defender would hold too few cards to beat the whole attack, and once a card has been beaten the attack can no longer be passed.

**Five-card limit:** with more than three players playing individually, the first defender of the game often faces at most five attacking cards.

**First attack in later games:** some players have the player on the loser's right attack the loser first; Wikipedia gives this as the usual rule. Pagat follows the attack from the loser's left given above. An older rule lets the player on the dealer's left attack first even in the first game.

**No exchange:** some forbid exchanging the lowest trump, or allow only the Ace of trumps to be exchanged for it.

**Two players with 24 cards:** Ace to 9 only, the 9 of trumps being the card that may be exchanged.

### Attribution

Durak. Traditional Russian card game. Rules checked against two sources: Pagat.com, *Podkidnoy Durak* (John McLeod, © 1998–2019, with thanks to Alexey Lobashev) and *Perevodnoy Durak* (John McLeod, © 2018), whose game this page follows, and Wikipedia, *Durak*, which agrees on the pack, the deal and trump, the lowest trump leading the first game, beating by suit or trump, throwing in cards of ranks already on the table, the limit of six attacking cards, picking up, the order of refilling hands and the loser being the last player holding cards.
