---
playable: true
title: Congkak
slug: congkak
board: "2×7 pits + 2 houses"
players: "2"
parent: mancala
order: 4
win: "Play rounds until the opponent cannot fill even one hole"
special: "Sow into your own house but skip the opponent's house. Played in rounds: holes a player cannot refill with seven are burnt."
approximations:
  - feature: "Simultaneous opening"
    source: "variant prose (Simultaneous start)"
    says: "Both players start sowing simultaneously ... until one player's hand meets the other's"
    engine: "Players alternate from the first turn."
    because: "The engine is turn-based; engine#219."
engine:
  topology:
    type: pit
    cols: 7
  players: [south, north]
  render:
    cellSize: 18
    boardShape: ellipse
    storeSize: [20, 38]
    pitCurve: 4
  plugins:
    mancala:
      # Congkak plays as Sungka does: relay sowing, capture the facing pit when
      # the last seed lands in an empty pit of your own.
      #
      # Not modelled: the simultaneous opening, where both players sow at once
      # until their hands meet. It has no turn structure to express here.
      sowIntoOwnStore: true
      relay: nonEmpty
      bonusTurnOnStore: true
      captureRule: oppositeOnEmptyOwn
      # Wikipedia (Southeast Asian mancala): "Play resumes in the second round
      # with players redistributing seeds from their own store to their own
      # holes ... seven seeds are placed in each hole. If a player does not have
      # sufficient seeds to fill their own holes, the remaining holes are left
      # empty and are considered 'burnt'." Mancala World (Sungka): "This
      # continues until a player is unable to fill even one hole."
      rounds: { fill: 7 }
  setup: "7,7,7,7,7,7,7;0;7,7,7,7,7,7,7;0"
---

## Congkak

The traditional Mancala game of the Malay Archipelago, widely played in Malaysia, Indonesia, Singapore, and Brunei. The word comes from the Malay *congkak* (to count). Congkak uses a boat-shaped wooden board with seven playing pits per side and one large *rumah* (house) at each end. The game is played by women and children during festive seasons and is recognised as a traditional Malay cultural game.


{{svg:congkak-board.svg "Congkak — starting position"}}
### Components

| Item | Qty | Notes |
|------|-----|-------|
| **Board** | 1 | 2 rows of 7 playing pits + 1 house at each end |
| **Seeds** | 98 | 7 seeds per pit (98 total); cowrie shells or marbles traditionally |

### Setup

7 seeds in each of the 14 playing pits. Both houses start empty. Each player owns the 7 pits on their side and the house to their right.

### Rules

**Simultaneous start:** Both players start sowing simultaneously from any pit of their choice. The first player whose hand meets the other's hand (they collide in sowing) must stop and wait for the other player to finish their turn.

**Sowing direction:** Counter-clockwise. Sow one seed per pit along your own row, into your house, then continue along the opponent's row. Skip the opponent's house.

**House:** Drop one seed into your own house each pass. Do not drop seeds into the opponent's house.

**Landing in your house:** If the last seed lands in your house, pick up any pit of your choosing on your side and continue sowing (effectively a bonus turn from a new pit).

**Capture:** If the last seed lands in an empty pit on your side, and the opposite pit on the opponent's side is non-empty, capture all seeds from the opposite pit. Your sowing seed stays in your pit. Captured seeds go to your house.

**Landing in opponent's pit:** If the last seed lands in an opponent's pit, your turn ends.

**Landing in empty own pit with no opposite seeds:** Your turn ends (the sowing is *mati*, "dead").

### Rounds and Burnt Holes

A round ends when one player has no seeds left in their holes. The seeds still on the board go to the player whose side they are on, into their house.

For the next round each player takes seeds from their own house and refills their holes, seven to a hole, starting with the hole beside their house. A hole they cannot fill with a full seven is **burnt**: it stays empty for the whole round, and every sowing passes it by without dropping a seed. Seeds left over stay in the house.

The loser of the round (the player with fewer seeds) starts the next one.

### Winning

The game ends when a player cannot fill even one hole. That player loses.

Sources: Wikipedia, *Southeast Asian mancala* (rounds and burnt holes); Mancala World, *Sungka* ("This continues until a player is unable to fill even one hole"). Mancala World gives each player the house to their left, so "left to right" in Wikipedia's refill starts beside the house.

### Attribution

Congkak. Traditional game, Malay Archipelago. Public domain. Source: Wikipedia (CC-BY-SA); Russ, Laurence — *The Complete Mancala Games Book* (1984).
