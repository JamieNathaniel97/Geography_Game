"""The Kushan Empire, about AD 30–350 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Kushan Empire (state 840) and its later Kushans (360), the Indo-Sasanians (584) and the Gupta Empire (519).

Facts: English Wikipedia, in my own words: "Kushan Empire" (the Yuezhi; Kujula Kadphises; the gods on the coins), "Kanishka" (from about 127), "Gupta Empire".
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Kushan Empire, about AD 30–350"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["kushan"]
MIN, MAX = 30, 351
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "kushan": {"n": "Kushan Empire", "short": "Kushans", "col": colour(840), "years": "about 30–350", "cap": "Purushapura (Peshawar), Mathura and Bagram",
               "note": "Founded by a branch of the Yuezhi, nomads who had come from the borders of China."},
    "sasanian": {"n": "Under the Sasanians of Persia", "short": "Sasanians", "col": colour(1286), "years": "from about 230", "note": "Persian princes ruled the old Kushan west with the title 'King of the Kushans'."},
    "gupta": {"n": "Gupta Empire", "short": "Guptas", "col": "#3e6fb0", "years": "about 319–550", "cap": "Pataliputra", "note": "The new great power of northern India."},
}


@functools.cache
def pieces():
    k = lambda no, y: {"kushan": states((no, y))}
    return cells([(30, k(840, 40)), (80, k(840, 100)), (127, k(840, 130)), (180, k(840, 200)), (240, {"kushan": states((360, 250)), "sasanian": states((584, 270))}),
                  (300, {"kushan": states((360, 300)), "sasanian": states((584, 300))}), (350, {"gupta": states((519, 365)), "sasanian": states((584, 350))})], HOLDERS, tol=0.05)


V = tlkit.view
V_ALL = V(58, 18, 90, 46)
V_SILK = V(58, 18, 116, 48)
PESH = (71.57, 34.01)
STOPS = [
    stop(30.5, "The Yuezhi, nomads driven from the borders of China, had settled in Bactria. In about AD 30 one clan, the Kushans, unites them.", V_SILK,
         [("city", 66.9, 36.76, "Balkh"), ("city", 100.45, 38.93, "Old homeland")]),
    stop(80, "The Kushans cross the mountains into northern India. They strike gold coins, many made by melting down Roman ones.", V_ALL, [("capital", *PESH, "Purushapura")]),
    stop(127, "King Kanishka comes to power in about 127. His empire reaches from Central Asia to the Ganges.", V_ALL,
         [("capital", *PESH, "Purushapura"), ("capital", 77.67, 27.49, "Mathura")]),
    stop(140, "Kanishka supports Buddhism. Along the Silk Road, protected by the Kushans, it spreads to China.", V_SILK,
         [("capital", *PESH, "Purushapura"), ("city", 112.45, 34.62, "Luoyang")]),
    stop(180, "Its artists mix Greek, Persian and Indian styles, and make some of the first statues of the Buddha. Its coins show gods of many peoples.", V_ALL,
         [("city", 72.0, 34.33, "Gandhara")]),
    stop(240, "The Sasanians of Persia take the west of the empire in the 200s.", V_ALL, [("city", 66.9, 36.76, "Balkh"), ("capital", *PESH, "Purushapura")]),
    stop(300, "Only a small kingdom is left in the Punjab.", V_ALL, [("city", 72.8, 33.75, "Taxila")]),
    stop(350, "By about 350 it is gone, between the Guptas of India and new peoples from Central Asia.", V_ALL, [("city", 72.8, 33.75, "Taxila")]),
]
