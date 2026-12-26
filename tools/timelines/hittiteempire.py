"""The Hittite Empire, 1650–1180 BC (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Hittites (state 540; its first shape, of 1600 BC, stands for 1650), New Kingdom of Egypt, Mitanni, Assyria and Neo-Hittite
states.

Facts: English Wikipedia, in my own words: "Hittites" (Hattusa; the raid on Babylon, about 1595 BC; the ironworking monopoly now doubted),
"Suppiluliuma I", "Battle of Kadesh" (about 1274 BC), "Egyptian–Hittite peace treaty" (about 1259 BC), "Late Bronze Age collapse".
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Hittite Empire, 1650–1180 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["hittite"]
MIN, MAX = -1650, -1100
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "hittite": {"n": "Hittite Empire", "short": "Hittites", "col": colour(540), "years": "about 1650–1180 BC", "cap": "Hattusa",
        "note": "Their language is the oldest known of the Indo-European family, which includes English and Hindi."},
    "mitanni": {"n": "Mitanni", "short": "Mitanni", "col": "#c78a3a", "years": "about 1550–1260 BC", "cap": "Washukanni",
        "note": "A kingdom of northern Syria and Iraq, famous for its chariots and horses."},
    "egypt": {"n": "New Kingdom of Egypt", "short": "Egypt", "col": "#d9c24a", "years": "about 1550–1070 BC", "cap": "Thebes, then Pi-Ramesses"},
    "assyria": {"n": "Assyria", "short": "Assyria", "col": "#b0506a", "cap": "Assur"},
    "neo": {"n": "Neo-Hittite kingdoms", "short": "Neo-Hittite kingdoms", "col": colour(540), "light": True, "years": "about 1180–700 BC",
        "note": "Small kingdoms, such as Carchemish, that kept Hittite ways until Assyria took them."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (-1650, {"hittite": s(-1600, 540)}),
        (-1400, {"hittite": s(-1400, 540), "mitanni": s(-1400, 940), "egypt": s(-1322, 988)}),
        (-1340, {"hittite": s(-1300, 540), "egypt": s(-1322, 988), "assyria": s(-1322, 83)}),
        (-1230, {"hittite": s(-1230, 540), "egypt": s(-1230, 988), "assyria": s(-1230, 83)}),
        (-1180, {"neo": s(-1150, 980), "assyria": s(-1230, 83), "egypt": s(-1230, 988)}),
    ], HOLDERS)


V = tlkit.view
V_A = V(26, 35.5, 42, 42)
V_ALL = V(26, 29, 48, 42)
STOPS = [
    stop(-1650, "In about 1650 BC King Hattusili makes Hattusa, in the hills of today's Turkey, his capital.", V_A,
         [("capital", 34.62, 40.02, "Hattusa")]),
    stop(-1595, "His grandson Mursili marches all the way to Babylon in about 1595 BC, sacks it and goes home. Soon after, he's murdered.", V_ALL,
         [("battle", 44.42, 32.54, "Babylon")]),
    stop(-1400, "The kingdom shrinks and grows. Its rivals are Mitanni, a land of chariots, and Egypt.", V_ALL,
         [("capital", 34.62, 40.02, "Hattusa")]),
    stop(-1340, "King Suppiluliuma breaks Mitanni and takes northern Syria. The Hittites are now one of the great powers.", V_ALL,
         [("city", 38.02, 36.83, "Carchemish")]),
    stop(-1274, "In about 1274 BC thousands of chariots clash at Kadesh. Pharaoh Ramesses II says he won, but the Hittites keep the city.", V_ALL,
         [battle("Battle of Kadesh", "Kadesh")]),
    stop(-1259, "Some 15 years later the two sides make peace, and swear to help each other. The treaty is one of the oldest that survives.", V_ALL,
         [("treaty", 34.62, 40.02, "Hattusa")]),
    stop(-1230, "Assyria grows strong and takes land in the east. At home there are famines, and quarrels over the throne.", V_ALL,
         [("city", 43.26, 35.46, "Assur")]),
    stop(-1180, "In about 1180 BC Hattusa is burnt and left empty, as kingdoms fall all round the eastern Mediterranean. Why is still debated.", V_ALL,
         [("battle", 34.62, 40.02, "Hattusa")]),
    stop(-1100, "Small Neo-Hittite kingdoms live on in the south-east for centuries, until Assyria conquers them.", V_ALL,
         [("city", 38.02, 36.83, "Carchemish")]),
]
