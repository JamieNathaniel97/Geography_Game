"""The Seleucid Empire, 312–64 BC (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Seleucid Empire (state 1305; its first shape, of 318 BC, stands for 312), Ptolemaic Kingdom, Parthian Empire and Roman Republic.

Facts: English Wikipedia, in my own words: "Seleucid Empire" (founded 312 BC; 500 war elephants from Chandragupta; Magnesia; ended by Pompey),
"Antiochus III the Great", "Maccabean Revolt" (from 167 BC; the Temple rededicated in 164).
"""
import functools

import isles
import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Seleucid Empire, 312–64 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["seleucid"]
MIN, MAX = -312, -62
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "seleucid": {"n": "Seleucid Empire", "short": "Seleucids", "col": colour(1305), "years": "312–64 BC", "cap": "Seleucia on the Tigris, then Antioch",
        "note": "Greek and Macedonian kings who ruled Persians, Babylonians, Syrians, Jews and many others."},
    "ptolemy": {"n": "Ptolemaic Egypt", "short": "Ptolemies", "col": colour(1139), "years": "305–30 BC", "cap": "Alexandria"},
    "parthia": {"n": "Parthian Empire", "short": "Parthia", "col": colour(1048), "years": "247 BC to AD 224", "cap": "Nisa, then Ctesiphon"},
    "rome": {"n": "Roman Republic", "short": "Rome", "col": colour(1256), "cap": "Rome"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian", "own": {**isles.all_of("aegean ionian", (-64, None, "rome")), "samos": [(-281, -197, "ptolemy"), (-64, None, "rome")],
                                          **isles.all_of("tinos cyclades", (-287, -245, "ptolemy"), (-64, None, "rome"))}}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (-312, {"seleucid": s(-318, 1305), "ptolemy": s(-307, 1139)}),
        (-303, {"seleucid": s(-301, 1305), "ptolemy": s(-301, 1139)}),
        (-281, {"seleucid": s(-281, 1305), "ptolemy": s(-285, 1139)}),  # (in 281 the source gives Egypt's king Macedon too, which his half-brother took)
        (-240, {"seleucid": s(-239, 1305), "ptolemy": s(-239, 1139), "parthia": s(-230, 1048)}),
        (-198, {"seleucid": s(-197, 1305), "ptolemy": s(-197, 1139), "parthia": s(-190, 1048)}),
        (-188, {"seleucid": s(-188, 1305), "ptolemy": s(-188, 1139), "parthia": s(-190, 1048)}),
        (-141, {"seleucid": s(-144, 1305), "ptolemy": s(-140, 1139), "parthia": s(-135, 1048)}),
        (-64, {"rome": s(-60, 1256), "parthia": s(-60, 1048), "ptolemy": s(-60, 1139)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(25, 22, 72, 44)
V_W = V(24, 27, 50, 42)
STOPS = [
    stop(-312, "After Alexander dies, his generals fight over his empire. In 312 BC one of them, Seleucus, takes Babylon.", V_W,
         [("capital", 44.42, 32.54, "Babylon")]),
    stop(-303, "He takes the east as far as India. There he gives up land to Chandragupta, in return for 500 war elephants.", V_ALL,
         [("capital", 44.52, 33.1, "Seleucia")]),
    stop(-281, "He wins almost all of Alexander's lands in Asia, and founds Antioch. Then, in 281 BC, he's murdered.", V_ALL,
         [("capital", 36.16, 36.2, "Antioch")]),
    stop(-240, "The empire is too big to hold. In the east, Bactria and then Parthia break away. In the west there are wars with Egypt.", V_ALL,
         [("city", 58.2, 37.95, "Nisa")]),
    stop(-198, "Antiochus III marches to India and back. In about 200 BC he takes Judea and its neighbours from Egypt.", V_ALL,
         [("capital", 36.16, 36.2, "Antioch")]),
    stop(-188, "He invades Greece, and Rome beats him. He has to give up most of today's Turkey and pay a huge sum.", V_W,
         [("battle", 27.43, 38.61, "Magnesia")]),
    stop(-164, "Antiochus IV bans the Jewish religion in Judea. The Maccabees rebel and win back the Temple, which Hanukkah celebrates.", V_W,
         [("battle", 35.23, 31.78, "Jerusalem")]),
    stop(-141, "The Parthians take Babylonia in 141 BC. Only Syria is left, where rival kings fight each other.", V_ALL,
         [("battle", 44.52, 33.1, "Seleucia")]),
    stop(-64, "In 64 or 63 BC the Roman general Pompey makes what's left a province of Rome.", V_W,
         [("capital", 36.16, 36.2, "Antioch")]),
]
