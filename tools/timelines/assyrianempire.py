"""The Assyrian Empire, 911–609 BC (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Assyria (state 83), Neo-Assyrian Empire (978), Babylonia (97), Neo-Babylonian Empire (979), Medes (927), Israel (745) and Judah (751).
Changed: Babylonia and Damascus are added for 729 BC; Judah, which paid tribute but kept its king, stays its own; Egypt is left out again by 645 BC
(Psamtik I ruled it for himself; Cliopatria has it Assyrian to 616); the last kingdom at Harran is drawn by hand.

Facts: English Wikipedia, in my own words: "Neo-Assyrian Empire", "Tiglath-Pileser III", "Siege of Lachish", "Esarhaddon", "Ashurbanipal", "Battle of Nineveh (612 BC)",
"Fall of Harran".
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Assyrian Empire, 911–609 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["assyria"]
MIN, MAX = -911, -609
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "assyria": {"n": "Assyrian Empire", "short": "Assyria", "col": colour(978), "years": "911–609 BC", "cap": "Assur, Kalhu, Dur-Sharrukin, then Nineveh",
                "note": "Historians call it the Neo-Assyrian Empire: Assyria itself was over 1,000 years older."},
    "babylon": {"n": "Babylonia", "short": "Babylon", "col": "#b5562f", "years": "from about 1894 BC", "cap": "Babylon"},
    "israel": {"n": "Kingdom of Israel", "short": "Israel", "col": "#4d6fb5", "years": "until about 722 BC", "cap": "Samaria"},
    "judah": {"n": "Kingdom of Judah", "short": "Judah", "col": "#3f9a93", "years": "until 587 BC", "cap": "Jerusalem", "note": "It paid tribute to Assyria, and kept its own kings."},
    "medes": {"n": "Medes", "short": "Medes", "col": "#8a5fa8", "years": "until about 550 BC", "cap": "Ecbatana"},
}


# (the coast of the Gaza Strip with the land beside it: the coarse land leaves the strip out)
ISLANDS = {(34.2, 31.2, 34.6, 31.6): (34.72, 31.65)}


@functools.cache
def pieces():
    A, B = lambda y: states((978, y)), lambda y: states((97, y))
    isr, jud = states((745, -750)), states((751, -750))
    dam = shapely.Point(36.9, 33.7).buffer(1.2)
    egypt = tlkit.country("EGY").buffer(0.3)
    m729 = tlkit.union(A(-720), B(-850), dam)
    late = tlkit.polygonal(A(-660).difference(egypt))
    harran = tlkit.polygonal(A(-660).intersection(shapely.Point(39.0, 36.9).buffer(1.8)))
    nb = states((979, -590))
    return cells([(-911, {"assyria": states((83, -1000)), "babylon": B(-900)}),
                  (-879, {"israel": isr, "judah": jud, "assyria": A(-880), "babylon": B(-850)}),
                  (-745, {"israel": isr, "judah": jud, "assyria": A(-780), "babylon": B(-850)}),
                  (-729, {"israel": isr, "judah": jud, "assyria": m729}), (-722, {"judah": jud, "assyria": tlkit.union(m729, isr)}),
                  (-701, {"judah": jud, "assyria": tlkit.union(A(-690), dam, isr)}), (-671, {"judah": jud, "assyria": tlkit.union(A(-660), dam, isr)}),
                  (-645, {"judah": jud, "assyria": tlkit.union(late, dam, isr)}),
                  (-612, {"judah": jud, "assyria": harran, "medes": states((927, -610)), "babylon": tlkit.polygonal(nb.intersection(shapely.LineString([(48.0, 30.5), (44.5, 33.0), (43.0, 36.0)]).buffer(2.0)))}),
                  (-609, {"judah": jud, "medes": states((927, -610)), "babylon": nb})], HOLDERS, tol=0.04)


V = tlkit.view
V_NEAR = V(34, 29, 49, 39.5)
V_ALL = V(27, 23, 51, 41)
KAL, NIN, BAB = (43.33, 36.1), (43.15, 36.36), (44.42, 32.54)
STOPS = [
    stop(-911, "Assyria is a small, old kingdom on the Tigris. From 911 BC, its kings start to win back lands that it had lost.", V_NEAR,
         [("capital", 43.26, 35.46, "Assur"), ("capital", *BAB, "Babylon")]),
    stop(-879, "Ashurnasirpal II builds a grand new capital, Kalhu. His inscriptions boast of cruel punishments, to frighten anyone who might rebel.", V_NEAR,
         [("capital", *KAL, "Kalhu (Nimrud)")]),
    stop(-745, "Tiglath-Pileser III takes the throne in 745 BC. He builds up a full-time army, with iron weapons and horsemen.", V_NEAR,
         [("crown", *KAL, "Kalhu")]),
    stop(-729, "He conquers Damascus in 732 BC and Babylon in 729. Huge numbers of people are forced to move to other parts of the empire.", V_NEAR,
         [("battle", 36.3, 33.51, "Damascus"), ("battle", *BAB, "Babylon"), ("capital", *KAL, "Kalhu")]),
    stop(-722, "The kingdom of Israel falls in about 722 BC, and many of its people are taken away.", V_NEAR,
         [("battle", 35.19, 32.28, "Samaria"), ("capital", *KAL, "Kalhu")]),
    stop(-701, "King Sennacherib makes Nineveh his capital. In 701 BC he takes Lachish, in Judah, but not Jerusalem.", V_NEAR,
         [("battle", 34.85, 31.56, "Lachish"), ("capital", *NIN, "Nineveh")]),
    stop(-671, "Esarhaddon conquers Egypt in 671 BC. The empire is now the largest the world has seen.", V_ALL,
         [("battle", 31.25, 29.85, "Memphis"), ("capital", *NIN, "Nineveh")]),
    stop(-645, "Egypt slips away. In Nineveh, Ashurbanipal fills a library: over 30,000 of its clay texts survive, with the story of Gilgamesh.", V_ALL,
         [("star", *NIN, "Nineveh")]),
    stop(-612, "After he dies, Assyrians fight each other, and Babylon breaks free. In 612 BC the Babylonians and the Medes destroy Nineveh.", V_ALL,
         [("battle", *NIN, "Nineveh"), ("capital", *BAB, "Babylon")]),
    stop(-609, "Assyria's last king loses Harran in 609 BC. Babylon takes most of the empire. Its common language, Aramaic, lasts for many centuries.", V_ALL,
         [("battle", 39.03, 36.86, "Harran"), ("capital", *BAB, "Babylon")]),
]
