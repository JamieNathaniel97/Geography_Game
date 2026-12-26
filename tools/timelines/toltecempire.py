"""The Toltecs, 700–1520 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Toltec state (1469), widened by hand to take in Tula itself, and a spot at Tula for the first and last years, and Aztec Triple
Alliance (state 96).

Facts: English Wikipedia, in my own words: "Toltec" (a state centred on Tula, at its height from 950 to 1150; how much of the Aztec stories is history
is debated), "Tula (Mesoamerican site)" (perhaps 60,000 people; obsidian; the stone warriors; it fell in about 1150), "Chichen Itza".
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Toltecs, 700–1520"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["toltec"]
MIN, MAX = 700, 1521
CREDIT = _CREDIT
NOTE = "Areas are approximate."

HOLDERS = {
    "toltec": {"n": "Toltec lands", "short": "Toltecs", "col": "#c9705a", "soft": True, "years": "about 900–1150", "cap": "Tula (Tollan)",
        "note": "How far the Toltecs ruled isn't known."},
    "aztec": {"n": "Aztec Empire", "short": "Aztecs", "col": colour(96), "years": "1428–1521", "cap": "Tenochtitlan"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    START = shapely.Point(-99.34, 20.06).buffer(0.3)
    BIG = tlkit.polygonal(tlkit.union(s(950, 1469), shapely.Point(-99.34, 20.06).buffer(0.6)).convex_hull)  # (the source's own shape leaves out Tula itself)
    return cells([
        (700, {"toltec": START}),
        (950, {"toltec": BIG}),
        (1050, {"toltec": BIG}),
        (1150, {"toltec": START}),
        (1500, {"aztec": s(1500, 96)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-104, 14.5, -86, 23.5)
V_C = V(-101, 18.4, -97, 21.4)
STOPS = [
    stop(700, "The great city of Teotihuacan has fallen. From about 700 a new town, Tula, grows up to the north, near rock for sharp glassy blades.", V_C,
         [("city", -98.84, 19.69, "Teotihuacan"), ("capital", -99.34, 20.06, "Tula")]),
    stop(950, "By about 950 Tula is the biggest city in Mexico. Four stone warriors, four and a half metres tall, once held up a temple roof.", V_C,
         [("capital", -99.34, 20.06, "Tula")]),
    stop(1050, "Perhaps 60,000 people live there. Far away in Chichén Itzá the buildings look much the same. Nobody knows quite why.", V_ALL,
         [("capital", -99.34, 20.06, "Tula"), ("city", -88.57, 20.68, "Chichén Itzá")]),
    stop(1150, "Hunger and quarrels drive people away. In about 1150 the palace burns, and the city is left.", V_C,
         [("battle", -99.34, 20.06, "Tula")]),
    stop(1500, "The Aztecs admire the Toltecs. Their kings say they descend from them, and their word for artist is \"Toltec\".", V_ALL,
         [("capital", -99.13, 19.43, "Tenochtitlan"), ("star", -99.34, 20.06, "Tula")]),
]
