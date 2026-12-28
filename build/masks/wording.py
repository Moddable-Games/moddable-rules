"""Masks' Creative Commons grant covers "the entire text" except "Halcyon City,
the Exemplars, and other setting or fictional elements unique to Masks". These
lists keep those out of the hub.

Characters are reserved if they appear in the setting chapter or in the book's
example text (the blue type); the rules sometimes borrow them for a passing
illustration. Where the sentence carries a rule, the name gives way to "a
villain" or "the city"; where it is only an illustration, it goes.
"""

# Sections left out whole (heading text as printed, in capitals).
DROP_SECTIONS = {
    "HALCYON CITY",            # the introduction's and Starting the Game's tour of the setting
    "THE LONG EXAMPLE",        # a first session played with named characters
    "SAMPLE ARC",
    "SAMPLE HOOK PAIRING",
    "EXAMPLE VILLAIN",
    "PLAYER VS PLAYER EXAMPLE",
    "LOVE LETTER EXAMPLE",
}

# Paragraphs left out, by how they begin: commentary on example play.
DROP_PARAGRAPHS = [
    "In the example, we adhere to the fiction on two sides.",
    "I’m trying to keep true to the fiction—no one had established that Technatrix",
    "On the other side, Hornet took action",
    "Example: Blood Opal",
    "Example: Ilijah Intrepid",
    # Custom Moves: notes on example moves, which are left out
    "Here’s a move with",
    "The trigger is so non-specific",
    "Now, it’s about a specific instance",
    "None of its possible outcomes",
    "In this move, none of the options",
    "**directly engage**",
    "Here’s an example to show how these principles come together.",
]

# Pages that keep their example text (none: every page leaves it out).
KEEP_EXAMPLES = set()

# (text as transcribed, replacement). Each must occur, or the run fails.
WORDING = [
    # rules/the-basics
    (" You don’t just say, “Oh yeah, Nano’s got nanite powers, so he can make weapons out of the nanites in his body!” You put Nano into the Exemplars’ Headquarters and describe him sending his nanites into the nearby machines and taking over the security system.", ""),
    (" If Joe had said, “I dash through the portal,” I might have asked, “You just charge in stun batons blazing?” And Joe could’ve replied, “No, I want to stay low and hidden.” That kind of clarification", " That kind of clarification"),
    (" See New Examplar on page 231 for an example of a move that doesn’t need dice.", ""),
    ("makes Vanquish turn away from the Cosmic Battery", "makes a villain turn away from the Cosmic Battery"),
    # rules/basic-moves
    ("smashing through the sorcerous energy field Gehenna cast", "smashing through the sorcerous energy field a villain cast"),
    ("Want to trap Vanquish? Ask “What here can I use to trap Vanquish?”", "Want to trap a villain? Ask “What here can I use to trap the villain?”"),
    ("for example, Rampage, a dangerous and powerful monster,", "for example, a dangerous and powerful monster"),
    # rules/team-moves
    ("“Beat the bad guys” and “Beat Vortex” is negligible. But the difference between “Beat Vortex” and", "“Beat the bad guys” and “Beat the villain” is negligible. But the difference between “Beat the villain” and"),
    # gm/gm-moves
    ("charging at Dominus, the time-traveling god-being,", "charging at a time-traveling god-being"),
    ("When Rampage throws a car", "When a villain throws a car"),
    # gm/hooks-and-arcs
    ("a trap set in motion by the Dread Queen,", "a trap set in motion by a villain,"),
    ("When Vanquish’s alien invasion fleet", "When an alien invasion fleet"),
    ("When the Teacher is assembling", "When a villain is assembling"),
    # gm/the-first-session
    ("—”Toro, you’re super strong, right? When Rampage is pushing this bus at you, do you think you’d want to just tear through it—maybe **unleash your powers**? Or maybe you want to slow her to a stop by **defending** the people in the bus?”", "."),
    # gm/the-gm
    (" Instead of “Hey, Joe, what does Hornet do?”, say “Hornet, what do you do?”", ""),
    (" “Source Code is way closer to the computer terminal than you are; it’s obvious she’ll get there before you do, unless you do something. What do you do, Hornet?”", ""),
    ("you chuck that car at Rampage, but she", "you chuck that car at the villain, but she"),
    ("Say, “Nano taunts you,", "Say, “The villain taunts you,"),
    ("Don’t say, “Nano inflicts", "Don’t say, “The villain inflicts"),
    ("“How did Vortex defeat you", "“How did that villain defeat you"),
    ("take down the Magus", "take down a villain"),
    ("that the Dread Queen would’ve worked", "that a villain would’ve worked"),
    (" *Would the August agree to Hornet’s plan to take down Satin? Would Cuckoo possess Grasshopper’s sister before Grasshopper gets home?*", ""),
    (" *“Would the August agree to Hornet’s plan to take down Satin?” “Yes, so long as Hornet agrees to stop training with Mantis and come train with him instead.* He’s supporting Hornet conditionally.*”*", ""),
    (" *“Would the August agree to Hornet’s plan to take down Satin?”* *“Somebody should provoke him or pierce his mask to find out!”*", ""),
    (" *“Would the August agree to Hornet’s plan to take down Satin?” “The August has the drive ‘To serve and protect the whole of Halcyon City at any cost.’ So, yes—he’d go with the plan to save Halcyon from Satin.”*", ""),
    (" *“Would the August agree to Hornet’s plan to take down Satin?” “The August is a hook for Hornet, pulling her to be a Savior. He’ll agree if Hornet puts the emphasis of the plan on saving people, and not on beating Satin.”*", ""),
    # gm/custom-moves: the example move itself is example text; the note on it goes too
    (" Here’s an example:", ""),
    ("This move fleshes out the Exemplars and their base. It could be tied to an arc that involves them—a restoration arc, or maybe a destruction arc aimed at them—but it doesn’t need to be! You can just add moves like this to spice up your game, to add flavor and definition and depth to your version of Halcyon City. It’s a way to ensure that something interesting happens when the players interact with particular pieces of the setting.\n\n", ""),
    ("the superhuman prison known as the Spike", "a superhuman prison"),
    # passing illustrations that name a hero or villain
    ("fight the Blue Hydra instead of rescuing your sister from the Centipede", "fight one villain instead of rescuing your sister from another"),
    ("punch the Spider in the face", "punch a villain in the face"),
    ("fly faster than Lightning Streak to make sure", "fly faster than your rival to make sure"),
    ("knock down the Stone Titan with your fists, to stop the towering fifteen foot behemoth of stone", "knock down the towering fifteen foot behemoth of stone with your fists"),
    ("flying faster than the villainous Speed Demon", "flying faster than a villainous speedster"),
    ("you might play a regular kid named Maria Moreno, who puts on a costume to become Darkwolf.", "you might play a regular kid who puts on a costume to become a hero."),
    ("running from the Blue Hydra", "running from the villain"),
    ("“Summon the hordes of Deathdream through the Infinite Portal.”", "“Summon the hordes through the Infinite Portal.”"),
    # gm/spin-offs: other titles in the line, named for their setting
    ("And keep your eyes peeled for the other books in the *Masks* line, like the HALCYON CITY HERALD COLLECTION, MASKS: UNBOUND, and THE SECRETS OF A.E.G.I.S., all of which will come with plenty of custom moves to give you tools and examples for your own table. And if", "If"),
    # the city's name, wherever a rule mentions it
    ("The Medley of Halcyon City", "The Medley of the City"),
    ("the basics on Halcyon City (page 8)", "the basics of the game"),
    ("Make Halcyon City Feel Like a Comic Book", "Make the City Feel Like a Comic Book"),
    ("Halcyon City’s", "the city’s"),
    ("Halcyon City", "the city"),
]

# Names that may not appear anywhere in the hub (also games/masks/product-identity.json).
RESERVED = [
    "Halcyon", "Exemplars", "A.E.G.I.S", "AEGIS", "Gold Generation", "Silver Generation",
    "Bronze Generation", "Hornet", "Dominus", "Satin", "Ilijah", "Doctor Infinity", "Mantis",
    "Grasshopper", "Vortex", "Technatrix", "Dread Queen", "Fission", "Skysong", "Cuckoo",
    "Gehenna", "Blood Opal", "Vanquish", "Everard", "the August", "Source Code", "Rampage",
    "Nano", "Magus", "Huma", "Toro", "Blue Hydra", "Centipede", "Lightning Streak", "Stone Titan",
    "Speed Demon", "Darkwolf", "Deathdream",
]
