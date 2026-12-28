"""Which printed pages of Masks become which hub page.

(first printed page, last printed page, folder, slug, title). Chapter 1, The City
(pages 13-22), is the setting Magpie Games reserves and is not transcribed. Page
numbers are the book's own (PDF page minus two).
"""

PAGES = [
    (7, 11, "rules", "introduction", "Introduction"),
    (23, 34, "rules", "the-basics", "The Basics"),
    (35, 48, "rules", "the-heroes", "The Heroes"),
    (49, 50, "rules", "using-moves", "Using Moves in Play"),
    (51, 72, "rules", "basic-moves", "Basic Moves"),
    (73, 77, "rules", "influence", "Influence"),
    (78, 82, "rules", "team-moves", "Team Moves"),
    (83, 85, "rules", "conditions", "Conditions"),
    (86, 88, "rules", "potential-and-session-moves", "Potential and Session Moves"),
    (151, 155, "rules", "advancement", "Advancement"),
    (156, 160, "rules", "adult-moves", "Adult Moves"),
    (89, 89, "playbooks", "the-roster", "The Roster"),
    (90, 95, "playbooks", "the-beacon", "The Beacon"),
    (96, 101, "playbooks", "the-bull", "The Bull"),
    (102, 107, "playbooks", "the-delinquent", "The Delinquent"),
    (108, 113, "playbooks", "the-doomed", "The Doomed"),
    (114, 119, "playbooks", "the-janus", "The Janus"),
    (120, 125, "playbooks", "the-legacy", "The Legacy"),
    (126, 131, "playbooks", "the-nova", "The Nova"),
    (132, 137, "playbooks", "the-outsider", "The Outsider"),
    (138, 143, "playbooks", "the-protege", "The Protégé"),
    (144, 149, "playbooks", "the-transformed", "The Transformed"),
    (161, 170, "gm", "the-gm", "The GM"),
    (171, 178, "gm", "gm-moves", "Your Moves"),
    (179, 186, "gm", "chain-reactions", "Chain Reactions"),
    (187, 192, "gm", "npcs-and-villains", "NPCs and Villains"),
    (193, 197, "gm", "behind-the-masks", "Behind the Masks"),
    (198, 200, "gm", "when-youre-not-busy", "When You’re Not Busy"),
    (201, 212, "gm", "the-first-session", "The First Session"),
    (213, 228, "gm", "hooks-and-arcs", "Hooks and Arcs"),
    (229, 236, "gm", "custom-moves", "Custom Moves"),
    (237, 239, "gm", "spin-offs", "Spin-Offs and Imaginary Stories"),
]

SETTING_PAGES = range(13, 23)

# A playbook's first four pages are its sheet; the two after are its notes.
# The hub page prints the notes first, then the sheet under its own heading.
SHEET_PAGES = 4


def page_for(printed):
    """The hub page holding a printed page, or None if it is not transcribed."""
    for first, last, folder, slug, title in PAGES:
        if first <= printed <= last:
            return folder, slug, title
    return None
