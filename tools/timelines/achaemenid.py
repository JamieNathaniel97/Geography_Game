"""The Achaemenid Persian Empire, 550–330 BC (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Achaemenid Empire (state 46). It gives Cyrus Central Asia at once: before 539 BC only today's Iran and the land west of it is shown.
Babylonia and the Levant come in 539 BC, Egypt in 525. Its shape for 400 BC still has Egypt, which broke away about 404: that of 342 BC is used.
Alexander's land in 331 BC is Cliopatria's too, as in Alexander's story.

Facts: English Wikipedia, in my own words: "Achaemenid Empire", "Cyrus the Great" (the Medes 550 BC, Lydia, Babylon 539; the exiled Jews), "Cambyses II"
(Egypt 525), "Darius the Great" (Persepolis, the Royal Road, the satrapies), "Ionian Revolt" (499–493), "Second Persian invasion of Greece", "Wars of
Alexander the Great".
"""
import functools

import isles
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Achaemenid Persian Empire, 550–330 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["achaemenid"]
MIN, MAX = -550, -329
CREDIT = _CREDIT
NOTE = "Borders are approximate, above all in the east."

HOLDERS = {
    "persia": {"n": "Achaemenid Persian Empire", "short": "Persian Empire", "col": colour(46), "years": "550–330 BC", "cap": "Persepolis, Susa, Babylon and Ecbatana",
               "note": "Ruled through governors called satraps. Its peoples kept their own languages, gods and customs, and paid tribute to the king."},
    "alexander": {"n": "Alexander's empire", "short": "Alexander", "col": colour(888), "years": "336–323 BC",
                  "note": "Alexander of Macedon conquered the whole Persian Empire between 334 and about 327 BC."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian", "own": {
    **isles.all_of("lesbos chios", (-546, -478.6, "persia"), (-332.4, None, "alexander")), "samos": [(-517, -478.6, "persia"), (-332.4, None, "alexander")],
    "limnos": [(-493, -478.6, "persia"), (-332.4, None, "alexander")], "thasos": [(-492, -478.6, "persia"), (-332.4, None, "alexander")],
    **isles.all_of("tinos cyclades", (-490, -478.6, "persia"), (-332.4, None, "alexander")), "euboea": [(-480.4, -478.6, "persia"), (-332.4, None, "alexander")],
    "rhodes": [(-490, -478, "persia"), (-340, -332.4, "persia"), (-332.4, None, "alexander")], **isles.all_of("sporades cephalonia zakynthos", (-332.4, None, "alexander"))}}


@functools.cache
def pieces():
    p = lambda y: {"persia": states((46, y))}
    east = tlkit.union(*map(tlkit.country, ("AFG", "PAK", "TKM", "UZB", "TJK", "KGZ", "KAZ"))).buffer(0.1)
    west = lambda y: {"persia": tlkit.polygonal(states((46, y)).difference(east))}
    egypt = tlkit.union(tlkit.country("EGY").buffer(0.1), tlkit.box(32, 27, 34.2, 31.2))
    mac = states((888, -337))
    from timelines.turkey import EUROPE  # (the far side of the Straits)
    asia = lambda y: {"persia": tlkit.polygonal(states((46, y)).difference(EUROPE))}
    cyprus = tlkit.country("CYP")  # (its kings joined Alexander in 332 BC)
    alex = tlkit.union(mac, states((888, -332)), states((1139, -330)), cyprus)
    return cells([
        (-550, west(-549)), (-546, west(-538)), (-539, {"persia": tlkit.polygonal(states((46, -524)).difference(egypt))}), (-525, p(-524)), (-515, p(-500)),
        (-490, p(-479)), (-478.5, p(-500)), (-404, asia(-342)), (-342, asia(-335)),
        (-331, {"alexander": alex, "persia": states((46, -331))}), (-329.5, {"alexander": tlkit.union(mac, states((1139, -325)), cyprus)}),
    ], HOLDERS, tol=0.04)


V = tlkit.view
V_ALL = V(22, 20, 76, 48)
V_W = V(24, 22, 62, 46)
V_GR = V(18, 33, 36, 44)
PERS = (52.89, 29.93)
STOPS = [
    stop(-549.5, "Cyrus, king of Persia, defeats his overlords, the Medes, in 550 BC. He is remembered as Cyrus the Great.", V_W,
         [("city", 48.52, 34.8, "Ecbatana"), ("capital", 53.17, 30.2, "Pasargadae")]),
    stop(-545.5, "King Croesus of Lydia, famous for his gold, attacks Cyrus. By about 546 BC Cyrus has taken his kingdom.", V_W,
         [("battle", 28.04, 38.49, "Sardis")]),
    stop(-538.5, "Cyrus takes Babylon in 539 BC. The Bible says he let the Jews who were held captive there go home.", V_W,
         [("city", 44.42, 32.54, "Babylon"), ("city", 35.23, 31.78, "Jerusalem")]),
    stop(-524.5, "His son Cambyses conquers Egypt in 525 BC.", V_W, [("battle", 32.57, 31.04, "Pelusium")]),
    stop(-514.5, "Darius the Great divides the empire into provinces under governors, builds Persepolis, and conquers the Indus valley.", V_ALL,
         [("capital", *PERS, "Persepolis"), ("city", 48.25, 32.19, "Susa")]),
    stop(-489.5, "Greek cities had rebelled in 499 BC, with help from Athens. Darius sends an army there: it loses at Marathon in 490.", V_GR,
         [battle("Battle of Marathon", "Marathon")]),
    stop(-479.5, "His son Xerxes invades Greece, and burns Athens in 480 BC. But his fleet is beaten at Salamis, and his army at Plataea in 479.", V_GR,
         [battle("Battle of Thermopylae", "Thermopylae"), battle("Battle of Salamis", "Salamis")]),
    stop(-403.5, "Egypt breaks away about 404 BC, and stays free for some 60 years. Governors and princes fight over the throne.", V_W,
         [("city", 31.25, 29.85, "Memphis")]),
    stop(-341.5, "Artaxerxes III wins Egypt back, about 343 BC. The empire looks strong again.", V_W, [("city", 31.25, 29.85, "Memphis")]),
    stop(-330.8, "Alexander of Macedon invades in 334 BC, and beats King Darius III at Issus and at Gaugamela (331 BC).", V_ALL,
         [battle("Battle of Issus", "Issus"), battle("Battle of Gaugamela", "Gaugamela")]),
    stop(-329.5, "Persepolis burns, and in 330 BC Darius is murdered by his own men. Alexander takes over the empire, and many of its ways.", V_ALL,
         [("battle", *PERS, "Persepolis")]),
]
