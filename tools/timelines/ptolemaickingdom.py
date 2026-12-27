"""Ptolemaic Egypt, 323–30 BC (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Ptolemaic Kingdom (state 1139; its shape of 307 BC stands for 323), Seleucid Empire, Roman Republic and Roman Empire.

Facts: English Wikipedia, in my own words: "Ptolemaic Kingdom", "Syrian Wars" (six), "Tomb of Alexander the Great" (first buried at Memphis, then in
Alexandria), "Library of Alexandria", "Rosetta Stone" (196 BC), "Antiochus IV Epiphanes" (Popillius Laenas draws a circle, 168 BC), "Cleopatra" (queen
51–30 BC; the first of her family known to have learnt Egyptian), "Battle of Actium" (2 September 31 BC).
"""
import functools

import isles
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "Ptolemaic Egypt, 323–30 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["ptolemaic"]
MIN, MAX = -323, -28
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "ptolemy": {"n": "Ptolemaic Egypt", "short": "Ptolemies", "col": colour(1139), "years": "305–30 BC", "cap": "Alexandria",
        "note": "Greek and Macedonian kings and queens, who ruled as pharaohs."},
    "seleucid": {"n": "Seleucid Empire", "short": "Seleucids", "col": colour(1305), "years": "312–64 BC", "cap": "Antioch"},
    "rome": {"n": "Rome", "short": "Rome", "col": colour(1254), "cap": "Rome"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian", "own": {**isles.all_of("aegean ionian", (-64, None, "rome")), "samos": [(-281, -197, "ptolemy"), (-64, None, "rome")],
                                          **isles.all_of("tinos cyclades", (-287, -245, "ptolemy"), (-64, None, "rome"))}}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (-323, {"ptolemy": s(-307, 1139)}),
        (-281, {"ptolemy": s(-285, 1139), "seleucid": s(-281, 1305)}),  # (in 281 the source gives Egypt's king Macedon too, which his half-brother took)
        (-246, {"ptolemy": s(-247, 1139), "seleucid": s(-247, 1305)}),
        (-196, {"ptolemy": s(-197, 1139), "seleucid": s(-197, 1305)}),
        (-168, {"ptolemy": s(-188, 1139), "seleucid": s(-188, 1305)}),
        (-50, {"ptolemy": s(-50, 1139), "rome": s(-50, 1256)}),
        (-30, {"rome": s(-10, 1254)}),  # (in the years before, the source counts the road of a Roman army that marched to Yemen and back)
    ], HOLDERS)


V = tlkit.view
V_ALL = V(18, 21, 42, 42)
V_E = V(23, 22, 38, 34)
STOPS = [
    stop(-323, "Ptolemy, one of Alexander's generals, takes Egypt in 323 BC. He even seizes Alexander's body, to bury it there.", V_E,
         [("capital", 29.92, 31.2, "Alexandria")]),
    stop(-281, "Alexandria becomes one of the world's great cities, with a huge library. A lighthouse there is one of the Seven Wonders.", V_ALL,
         [("capital", 29.92, 31.2, "Alexandria")]),
    stop(-246, "Ptolemaic fleets rule the eastern Mediterranean. The kings fight six wars with the Seleucids over Syria.", V_ALL,
         [("city", 36.16, 36.2, "Antioch")]),
    stop(-196, "It loses Syria. In 196 BC priests praise the young king on a stone, in three scripts. The Rosetta Stone will be the key to hieroglyphs.", V_ALL,
         [("city", 30.42, 31.4, "Rosetta")]),
    stop(-168, "A Seleucid army nears Alexandria. A Roman draws a circle round its king: decide before you step out. He goes home.", V_ALL,
         [("capital", 29.92, 31.2, "Alexandria")]),
    stop(-50, "Cleopatra is queen from 51 BC, first with her brother. Julius Caesar helps her win the throne back from him.", V_ALL,
         [("capital", 29.92, 31.2, "Alexandria")]),
    stop(-31, "She and Mark Antony fight Octavian for the Roman world. In 31 BC their fleet loses at Actium, in Greece.", V_ALL,
         [battle("Battle of Actium", "Actium")]),
    stop(-30, "Octavian takes Alexandria in 30 BC. Antony and Cleopatra kill themselves, and Egypt belongs to Rome.", V_ALL,
         [("battle", 29.92, 31.2, "Alexandria")]),
]
