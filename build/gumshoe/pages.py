"""How the SRD's body divides into pages: (first element, end element, folder, slug, title).

Ranges are element indexes in GUMSHOESRDCC-3.docx's body and must tile the document
from the Introduction to the end with no gap or overlap (transcribe.py checks).
The SRD is three rules sets in one file: standard GUMSHOE, QuickShock GUMSHOE (a
variant using Pushes, cards and dice tolls) and GUMSHOE One-2-One (one player, one
GM). Each gets its own folder.
"""

PAGES = [
    (24, 29, "rules", "introduction", "Introduction"),
    (29, 109, "rules", "your-character", "Your Character"),
    (109, 683, "rules", "investigative-abilities", "Investigative Abilities"),
    (683, 914, "rules", "general-abilities", "General Abilities"),
    (914, 1053, "rules", "the-gumshoe-rules-system", "The GUMSHOE Rules System"),
    (1053, 1275, "rules", "contests", "Contests"),
    (1275, 1340, "rules", "pools-and-improvement", "Regaining Pool Points and Improvement"),
    (1340, 1472, "rules", "opponents-and-hazards", "Opponents and Hazards"),
    (1472, 1524, "rules", "gear", "Gear"),
    (1524, 1614, "gm", "designing-scenarios", "Designing Scenarios"),
    (1614, 1651, "gm", "running-scenarios", "Running Scenarios"),
    (1651, 1704, "quickshock", "quickshock-gumshoe", "QuickShock GUMSHOE"),
    (1704, 2097, "quickshock", "fighting", "Fighting"),
    (2097, 2182, "quickshock", "hazards-and-advancement", "Hazards, Recovery and Advancement"),
    (2182, 2530, "quickshock", "foes", "Foes"),
    (2530, 2547, "quickshock", "injury-and-shock-cards", "Injury and Shock Cards"),
    (2547, 2659, "one-2-one", "one-2-one-rules", "GUMSHOE One-2-One"),
    (2659, 2801, "one-2-one", "general-abilities", "General Abilities"),
    (2801, 3064, "one-2-one", "tests", "Tests, Death and Improvements"),
    (3064, 3365, "one-2-one", "gming-one-2-one", "GMing One-2-One"),
    (3365, 10**6, "one-2-one", "sample-cards", "Sample Problem and Edge Cards"),
]

# The printed book's page numbers ("p. 102", and "p. XX" where its layout never
# filled them in), each replaced by a link to the heading meant. A reference to
# something the SRD does not contain (the book's appendix, a published scenario's
# scenes) loses the reference and keeps its rule.
PAGE_REFS = {
    "rules/investigative-abilities": [
        ("Pushes began with QuickShock, and are found on p. 102.",
         "Pushes began with QuickShock, and are found in [QuickShock GUMSHOE](../../quickshock/quickshock-gumshoe/#pushes)."),
    ],
    "quickshock/fighting": [
        ("see “Fighting at Less Than Full Strength,” p. XX.", "see [Fighting at Less Than Full Strength](#fighting-at-less-than-full-strength)."),
        ("(see p. XX for exceptions)", "(see [Fighting at Less Than Full Strength](#fighting-at-less-than-full-strength) for exceptions)"),
        ("using the guidelines on p. XX.", "using the guidelines in [Character Replacement](../hazards-and-advancement/#character-replacement)."),
        ("providing the explanation on p. XX.", "providing the explanation in [Imagining Combat](#imagining-combat)."),
    ],
    "one-2-one/one-2-one-rules": [
        ("from standard GUMSHOE (p. 9),", "from standard GUMSHOE ([Investigative Abilities](../../rules/investigative-abilities/)),"),
    ],
    "one-2-one/general-abilities": [
        ("The explanation of tests appears on p. XX.", "The explanation of tests appears in [Tests](../tests/)."),
        ("General Ability descriptions starting on p. 34.", "General Ability descriptions in [General Abilities](../../rules/general-abilities/)."),
        ("unaware of impending trouble: see p. XX.", "unaware of impending trouble: see [No Secret Tests](../tests/#no-secret-tests)."),
    ],
    "one-2-one/tests": [
        ("you gain a Push (p. XX).", "you gain a Push ([Pushes](../one-2-one-rules/#pushes))."),
        ("marked as a Continuity Card (p. XX).", "marked as a Continuity Card ([Continuity Cards](../gming-one-2-one/#continuity-cards))."),
        ("are described for GMs on p. XX.", "are described for GMs in [Designing Antagonist Reactions](../gming-one-2-one/#designing-antagonist-reactions)."),
    ],
    "one-2-one/gming-one-2-one": [
        ("In the appendix, on p. XX, you’ll find a handy player-nudging shortcut, a handout called “How to Solve a Case.”",
         "A handy player-nudging shortcut is a handout called “How to Solve a Case.”"),
        ("Ease off the Antagonist Reactions (p. XX),", "Ease off the Antagonist Reactions ([Designing Antagonist Reactions](#designing-antagonist-reactions)),"),
        ("Use the sample Challenges starting on p. XX and the sample Edges and Problems in the Appendix as baselines",
         "Use the sample Challenges in [Tests](../tests/) and the [sample Edges and Problems](../sample-cards/) as baselines"),
        ("Stick to the above-mentioned Cool/Stability limit (p. XX), though.",
         "Stick to the Cool/Stability limit ([Improvements](../tests/#improvements)), though."),
        (" For an example of this, see the scene “The Alegria”, p. XX.", ""),
        (", as discussed on p. 261,", ","),
        ("“Upper Hand at [[Location]]” (p. XX),", "“Upper Hand at [[Location]]” ([sample cards](../sample-cards/)),"),
        (" See “Escape the Shoggoth”, p. XX.", ""),
        ("use the Challenge Difficulty Table on p. XX.", "use the [Challenge Difficulty Table](#challenge-difficulty-table)."),
        (" Flip to page XX for an example.", ""),
    ],
}
