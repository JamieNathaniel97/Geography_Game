"""The Maurya Empire, about 321–185 BC (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Maurya Empire (state 924) and Shunga Empire (1321, its first shape, of 170 BC, for 185).

Facts: English Wikipedia, in my own words: "Maurya Empire", "Chandragupta Maurya" (the treaty with Seleucus, about 303 BC: 500 war elephants), "Kalinga War"
(about 261 BC; Ashoka's own words give 100,000 killed and 150,000 deported), "Edicts of Ashoka", "Ashoka" (about 268–232 BC).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Maurya Empire, about 321–185 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["maurya"]
MIN, MAX = -321, -184
CREDIT = _CREDIT
NOTE = "Borders are approximate. The empire probably held cities and roads more firmly than the land between them."

HOLDERS = {
    "maurya": {"n": "Maurya Empire", "short": "Maurya Empire", "col": colour(924), "years": "about 321–185 BC", "cap": "Pataliputra (today's Patna)",
               "note": "The first state to rule most of South Asia. Many historians think it held the cities and roads firmly, and the land between them loosely."},
    "shunga": {"n": "Shunga Empire", "short": "Shunga", "col": "#3e6fb0", "years": "about 185–73 BC", "cap": "Pataliputra, Vidisha", "note": "Founded by Pushyamitra, a Maurya general."},
}


@functools.cache
def pieces():
    m = lambda y: {"maurya": states((924, y))}
    return cells([(-321, m(-317)), (-303, m(-298)), (-280, m(-260)), (-261, m(-240)), (-220, m(-200)), (-185, {"shunga": states((1321, -170))})], HOLDERS, tol=0.05)


V = tlkit.view
V_ALL = V(60, 5, 94, 38)
PAT = (85.14, 25.61)
STOPS = [
    stop(-320.5, "Chandragupta Maurya overthrows the Nanda kings in about 321 BC, and rules from Pataliputra on the Ganges.", V_ALL, [("capital", *PAT, "Pataliputra")]),
    stop(-302.5, "Seleucus, one of Alexander's generals, gives him land west of the Indus in about 303 BC. In return he gets 500 war elephants.", V_ALL,
         [("treaty", 71.5, 33.9, "Peace with Seleucus"), ("capital", *PAT, "Pataliputra")]),
    stop(-280, "Chandragupta's son Bindusara takes the empire far to the south.", V_ALL, [("capital", *PAT, "Pataliputra")]),
    stop(-260.5, "His son Ashoka conquers Kalinga in about 261 BC. By his own account 100,000 people were killed, and he was filled with regret.", V_ALL,
         [("battle", 85.8, 20.2, "Kalinga")]),
    stop(-250, "Ashoka turns to Buddhism. He has messages carved on rocks and pillars, asking for kindness to people and animals.", V_ALL,
         [("city", 83.02, 25.38, "Sarnath"), ("city", 70.48, 21.52, "Girnar"), ("city", 72.86, 34.32, "Shahbazgarhi")]),
    stop(-240, "He sends teachers of Buddhism abroad, among them, by tradition, his own children, to Sri Lanka.", V_ALL, [("city", 80.4, 8.35, "Anuradhapura")]),
    stop(-220, "Ashoka dies in about 232 BC. The empire quickly shrinks under weaker kings.", V_ALL, [("capital", *PAT, "Pataliputra")]),
    stop(-184.5, "In about 185 BC a general, Pushyamitra Shunga, kills the last Maurya king and takes the throne. India's flag still carries Ashoka's wheel.", V_ALL,
         [("capital", *PAT, "Pataliputra")]),
]
