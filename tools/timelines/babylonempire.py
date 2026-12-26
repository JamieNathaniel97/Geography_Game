"""Hammurabi's Babylon, 1792–1595 BC (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Babylonia (state 97): its shape of 1800 BC stands for 1792, 1760 for the conquest of the south, 1750 for the empire at its
height, 1700 for the losses after Hammurabi and 1400 for the Kassite kings.

Facts: English Wikipedia, in my own words: "First Babylonian dynasty" (Hammurabi, 1792–1750 BC; the Hittite sack, about 1595 BC; middle chronology),
"Hammurabi" (Larsa, Mari), "Code of Hammurabi" (282 laws; found at Susa in 1901, now in the Louvre). Dates this early could be decades out.
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "Hammurabi's Babylon, 1792–1595 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["babylon"]
MIN, MAX = -1792, -1400
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "babylon": {"n": "Babylon", "short": "Babylon", "col": colour(97), "years": "1894–1595 BC", "cap": "Babylon",
        "note": "The first of several empires ruled from the city. Its first kings were Amorites, from the west."},
    "kassite": {"n": "Babylonia under the Kassites", "short": "Kassite kings", "col": "#c08a4a", "years": "about 1595–1155 BC", "cap": "Babylon",
        "note": "Kings from the east, who ruled Babylon longer than any other dynasty."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (-1792, {"babylon": s(-1800, 97)}),
        (-1763, {"babylon": s(-1760, 97)}),
        (-1755, {"babylon": s(-1750, 97)}),
        (-1700, {"babylon": s(-1700, 97)}),
        (-1595, {}),
        (-1500, {"kassite": s(-1400, 97)}),
    ], HOLDERS)


V = tlkit.view
V_S = V(40.5, 29.5, 49.5, 36)
V_ALL = V(38, 29, 50, 38)
V_W = V(32, 29, 50, 41)
STOPS = [
    stop(-1792, "In 1792 BC Hammurabi becomes king of Babylon. It's one small city-state among many, by the river Euphrates.", V_S,
         [("capital", 44.42, 32.54, "Babylon")]),
    stop(-1763, "He plays his rivals off against each other for 30 years. Then in about 1763 BC he beats Larsa, and rules the whole south.", V_S,
         [("battle", 45.85, 31.29, "Larsa")]),
    stop(-1761, "He turns on his old ally Mari, up the river, and has its walls pulled down.", V_ALL,
         [("battle", 40.89, 34.55, "Mari")]),
    stop(-1755, "He has 282 laws carved on a tall black stone. Some say \"an eye for an eye\", but the poor and slaves count for less than the free and rich.", V_ALL,
         [("capital", 44.42, 32.54, "Babylon")]),
    stop(-1700, "Hammurabi dies in 1750 BC. Under his son the south rebels, and the empire shrinks back round Babylon.", V_ALL,
         [("capital", 44.42, 32.54, "Babylon")]),
    stop(-1595, "In about 1595 BC a Hittite army from today's Turkey sacks Babylon, and goes home. The dynasty is over.", V_W,
         [("battle", 44.42, 32.54, "Babylon")]),
    stop(-1500, "Kassite kings, from the east, take the city and rule it for about 400 years. The laws' stone is in Paris now, in the Louvre.", V_ALL,
         [("capital", 44.42, 32.54, "Babylon")]),
]
