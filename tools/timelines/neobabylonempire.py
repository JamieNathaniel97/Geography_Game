"""The Neo-Babylonian Empire, 626–539 BC (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Neo-Babylonian Empire (state 979), with its Babylonia of 615 BC for the start, Neo-Assyrian Empire, Median Kingdom, 26th Dynasty
of Egypt and Achaemenid Empire.

Facts: English Wikipedia, in my own words: "Neo-Babylonian Empire" (Nabopolassar crowned in 626 BC; Nineveh, 612 BC), "Nebuchadnezzar II" (Carchemish,
605 BC; the Ishtar Gate; the Hanging Gardens doubted), "Babylonian captivity" (Jerusalem, 597 and 587 or 586 BC), "Nabonidus" (ten years at Tayma),
"Fall of Babylon" (October 539 BC; the Greek historians describe a siege).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Neo-Babylonian Empire, 626–539 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["neo-babylon"]
MIN, MAX = -626, -538
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "babylon": {"n": "Neo-Babylonian Empire", "short": "Babylon", "col": colour(979), "years": "626–539 BC", "cap": "Babylon",
        "note": "Also called the Chaldean Empire, after its kings' people."},
    "assyria": {"n": "Neo-Assyrian Empire", "short": "Assyria", "col": colour(978), "years": "911–609 BC", "cap": "Nineveh"},
    "media": {"n": "Medes", "short": "Medes", "col": "#5f9e8f", "cap": "Ecbatana",
        "note": "An Iranian people. How much land they really ruled is debated."},
    "egypt": {"n": "Egypt", "short": "Egypt", "col": "#7fa8e8", "years": "664–525 BC", "cap": "Sais"},
    "persia": {"n": "Achaemenid Persian Empire", "short": "Persia", "col": colour(46), "years": "550–330 BC", "cap": "Pasargadae"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean", "own": {"lesbos": [(-546, -479, "persia")], "chios": [(-546, -479, "persia")]}}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (-626, {"babylon": s(-615, 97), "assyria": s(-615, 978), "egypt": s(-600, 1484)}),
        (-612, {"babylon": s(-615, 97), "media": s(-600, 927), "egypt": s(-600, 1484)}),
        (-605, {"babylon": s(-600, 979), "media": s(-600, 927), "egypt": s(-600, 1484)}),
        (-539, {"persia": s(-530, 46), "egypt": s(-539, 1484)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(30, 27.5, 50, 38.5)
V_L = V(32, 29, 47, 37.5)
STOPS = [
    stop(-626, "Assyria has ruled Babylon for about a century. In 626 BC Nabopolassar, a general or governor, rebels and is crowned king.", V_ALL,
         [("capital", 44.42, 32.54, "Babylon")]),
    stop(-612, "With the Medes, he destroys Nineveh, the Assyrian capital, in 612 BC. The empire that everyone feared is finished.", V_ALL,
         [("battle", 43.15, 36.36, "Nineveh")]),
    stop(-605, "His son Nebuchadnezzar beats the Egyptians at Carchemish in 605 BC, and takes Syria and the lands by the sea.", V_ALL,
         [("battle", 38.02, 36.83, "Carchemish")]),
    stop(-587, "Judah rebels. In about 587 BC his army burns Jerusalem and its Temple, and takes many of its people away to Babylon.", V_L,
         [("battle", 35.23, 31.78, "Jerusalem"), ("capital", 44.42, 32.54, "Babylon")]),
    stop(-575, "He rebuilds Babylon with the blue Ishtar Gate and a huge temple tower. The Hanging Gardens may never have existed.", V_ALL,
         [("capital", 44.42, 32.54, "Babylon")]),
    stop(-550, "King Nabonidus prefers the moon god to Marduk, Babylon's own. He lives for ten years in the Arabian desert. His son runs Babylon.", V_ALL,
         [("city", 38.54, 27.63, "Tayma")]),
    stop(-539, "In October 539 BC Cyrus of Persia takes Babylon: without a battle, say its own records. He lets the Jews go home.", V_ALL,
         [("battle", 44.42, 32.54, "Babylon")]),
]
