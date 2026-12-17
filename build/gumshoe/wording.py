"""Rewording that keeps the withheld trademarks out of the GUMSHOE hub.

The SRD's copyright notice: nine Pelgrane titles "are trademarks of Pelgrane Press
Ltd. This license does not grant permission to use these trademarks. You may not
include them in your derivative works." GUMSHOE itself may be used, short of
suggesting endorsement.

WORDING maps a block (its element index in GUMSHOESRDCC-3.docx) to the exact
replacements made in it. Each old text must occur in its block, so a change to the
source fails the run instead of letting a name through. Where a sentence only says
which game a rule came from, the credit goes and the rule stays; where the game
stands for its genre, the genre is named; where the setting's agency is meant,
"the agency".

DROP lists blocks left out whole: the licence and version history (the hub prints
the attribution the licence asks for), "[From ...]" credits that would be empty
without the name, and layout instructions to the book's designer.
"""

# Matched as whole words, case-insensitive, over every file written.
WITHHELD = [
    r"Esoterror\w*",
    r"Mutant City",
    r"Ashen Stars",
    r"Fear Itself",
    r"Time ?Watch",
    r"Trail of Cthulhu",
    r"Night.?s Black Agents",
    r"Cthulhu Confidential",
    r"Yellow King",
]

DROP = set(range(0, 24)) | {
    # "[From <title>]" credits
    45, 53, 61, 75, 648, 656, 667, 682, 883, 889, 892, 898, 904, 913, 1170, 1180, 1372, 1461,
    # printing instructions for the character card layout
    2581, 2585,
}

WORDING = {
    25: [("If you’re looking for a playable game, seek out such Pelgrane Press titles as *TimeWatch*, *The Esoterrorists*, *Trail of Cthulhu*, *Ashen Stars*, *Night’s Black Agents*, *Mutant City Blues*, or *Fear Itself*. Or watch for games the users of this license will build with it.",
          "If you’re looking for a playable game, seek out a published GUMSHOE game, or watch for games the users of this license will build with it.")],
    55: [("appears in Trail of Cthulhu.", "appears in some GUMSHOE games.")],
    63: [("Most unusual characters in TimeWatch don’t", "Most unusual characters in a time-travel game don’t")],
    73: [("Most standard issue TimeWatch gear", "Most standard issue agency gear"),
         ("gained from TimeWatch armor", "gained from agency armor")],
    90: [("special benefits in TimeWatch are generally more powerful than special benefits in Trail of Cthulhu.",
          "special benefits in a pulp time-travel game are generally more powerful than special benefits in a game of cosmic horror.")],
    97: [("TimeWatch players instead get 50 points.", "Some games instead give each player 50 points.")],
    115: [("for instance, TimeWatch’s Science! includes", "for instance, a time-travel game’s Science! ability includes")],
    379: [("For TimeWatch, History may be split", "For a time-travel game, History may be split")],
    480: [("*bona fide* Esoterrorists", "*bona fide* occult conspirators")],
    481: [("the work of Esoterrorists.", "the work of occult conspirators."),
          ("prevent an Esoterror ritual", "prevent a conspirators’ ritual")],
    482: [("As mentioned earlier, all characters built for the Esoterrorist setting get Occult Studies 1 for free.",
          "In some settings built around occult conspiracies, all characters get Occult Studies 1 for free.")],
    669: [("the official rules and procedures of TimeWatch,", "the official rules and procedures of your time agency,"),
          ("all official TimeWatch technology.", "all official agency technology."),
          ("opposed or allied with TimeWatch.", "opposed or allied with the agency.")],
    676: [("the Citadel, TimeWatch’s secret headquarters", "the Citadel, the agency’s secret headquarters")],
    686: [("Some GUMSHOE iterations, including Night’s Black Agents, permit", "Some GUMSHOE iterations permit")],
    688: [("Some GUMSHOE games, like Ashen Stars, maintain", "Some GUMSHOE games maintain")],
    785: [("In TimeWatch, this ability is named Tinkering.", "In one time-travel game, this ability is named Tinkering.")],
    818: [("the work of the Esoterrorists, or", "the work of occult conspirators, or")],
    900: [("*[TimeWatch refers to these as Boosters.", "*[One time-travel game refers to these as Boosters.")],
    1039: [("*[First seen in Ashen Stars, you might", "*[First seen in a space-opera GUMSHOE game, you might")],
    1042: [("*[Used in TimeWatch, travel tests", "*[Used in time-travel games, travel tests")],
    1073: [("*[This Initiative system is used in TimeWatch.]*", "*[This Initiative system comes from a time-travel GUMSHOE game.]*")],
    1082: [("Some systems such as TimeWatch adjust", "Some systems adjust")],
    1088: [("*[Stun Tests were introduced in TimeWatch.]*", "*[Stun Tests were introduced in a time-travel GUMSHOE game.]*")],
    1135: [("*The* *Esoterrorists* sets aside", "This game sets aside")],
    1161: [("Examples include* Night’s Black Agents *and the Special Suppression Forces series frame for* The Esoterrorists*.*",
           "Examples include GUMSHOE spy thrillers and action-focused campaign frames.*")],
    1185: [("In Mutant City Blues, it’s just a resistance to mental attacks. Ashen Stars doesn’t use it at all.",
           "In a game of superpowered police, it’s just a resistance to mental attacks. Some space-opera games don’t use it at all.")],
    1214: [("*[These rules are used in TimeWatch.]*", "*[These rules come from a time-travel GUMSHOE game.]*")],
    1215: [("In *TimeWatch*, the degree", "In a time-travel game, the degree")],
    1216: [("facing a TimeWatch agent.", "facing a time agent.")],
    1223: [("in *TimeWatch* when the GM", "in a time-travel game when the GM")],
    1227: [("in *TimeWatch* the acclimatization", "in a time-travel game the acclimatization")],
    1248: [("no knowledge of TimeWatch,", "no knowledge of the agency,")],
    1250: [("your closest friends in TimeWatch", "your closest friends in the agency"),
           ("TimeWatch agents hate it", "Time agents hate it"),
           ("by other TimeWatch agents.", "by other agents.")],
    1257: [("TimeWatch agents who have been subsumed multiple times are referred to in TimeWatch as", "Time agents who have been subsumed multiple times are referred to as"),
           ("rebel against TimeWatch.", "rebel against the agency."),
           ("than TimeWatch would like to admit.", "than the agency would like to admit.")],
    1278: [("a separate team of Esoterrorists enemies", "a separate team of occult conspirators")],
    1319: [("Stitches: TimeWatch’s Action Points", "Stitches: Action Points for Time Travelers")],
    1320: [("*TimeWatch* is no exception, so *TimeWatch*’s actual action points", "A time-travel game is no exception, so its actual action points")],
    1351: [("Opponents in some games, such as TimeWatch, have", "Opponents in some games have")],
    1353: [("just like Athletics for a TimeWatch Agent;", "just like Athletics for a time agent;")],
    1473: [("In TimeWatch, each agent has", "In a time-travel game, each agent has")],
    1474: [("Standard Issue TimeWatch Gear", "Standard Issue Time Agency Gear")],
    1475: [("Most *TimeWatch* campaigns feature", "Most time-travel campaigns feature")],
    1479: [("The autochron is TimeWatch’s standard issue", "The autochron is the agency’s standard issue")],
    1492: [("A TimeWatch medkit consists", "An agency medkit consists")],
    1496: [("TimeWatch agents turn to", "time agents turn to"),
           ("for TimeWatch technicians in the far future", "for agency technicians in the far future"),
           ("memories that TimeWatch technicians have installed", "memories that agency technicians have installed")],
    1497: [("Rumors that some TimeWatch agents", "Rumors that some time agents")],
    1498: [("as per TimeWatch regulations", "as per agency regulations")],
    1499: [("against TimeWatch policy", "against agency policy")],
    1501: [("elimination of TimeWatch through", "elimination of the agency through")],
    1504: [("designed for TimeWatch use.", "designed for agency use.")],
    1511: [("as TimeWatch knows it.", "as the agency knows it.")],
    1514: [("make *TimeWatch* games more fun.", "make time-travel games more fun.")],
    1516: [("TimeWatch Uniform", "Agency Uniform")],
    1518: [("for TimeWatch agents to change", "for time agents to change"),
           ("the TimeWatch uniform often remains", "the agency uniform often remains")],
    1519: [("what TimeWatch’s official uniform", "what the agency’s official uniform")],
    1522: [("that TimeWatch linguists have", "that agency linguists have")],
    1534: [("all of the suspected esoterror suspects", "all of the suspects")],
    1545: [("recognize an esoterror suspect", "recognize an occultist suspect")],
    1567: [("You can extend this scene if it’s your first session of the Esoterrorists. See the Introductory scene in Operation Prophet Bunco.",
           "You can extend this scene if it’s your group’s first session.")],
    1593: [("busting in on esoterrorists or ODEs.", "busting in on occult conspirators or ODEs."),
           ("In The Esoterrorists conclusions tend", "In occult horror, conclusions tend")],
    1608: [("an innocent dupe in an esoterror scheme", "an innocent dupe in an occult scheme")],
    1615: [("what you need to run The Esoterrorists;", "what you need to run a GUMSHOE game;")],
    1747: [("A page of Fight Trackers appears in this book’s Appendix, p. XX. Or find one formatted for your standard printer paper size at Pelgrane’s Yellow King resource page, which you can locate from pelgranepress.com.",
           "Find one formatted for your standard printer paper size among the resources at pelgranepress.com.")],
    1983: [("just as hard to pull off in *The Yellow King Roleplaying Game*.", "just as hard to pull off in a QuickShock horror game.")],
    2690: [("from standard *Trail of Cthulhu* we’ve omitted", "from standard multiplayer GUMSHOE that we’ve omitted")],
    2749: [("(Multiplayer *Trail of Cthulhu* treats these", "(Multiplayer GUMSHOE treats these")],
    2762: [("his version of *Cthulhu Confidential* allows", "his version of the game allows")],
    3084: [("Remind the player that *Cthulhu Confidential*, which is noir as well as horror, expects", "Remind the player that noir horror expects")],
}
