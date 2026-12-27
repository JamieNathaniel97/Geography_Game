"""Cnut's North Sea Empire, 1013–1042 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Kingdom of Denmark, Kingdom of England, North Sea Empire and Denmark-England (states 715, 721, 1006, 276), and Old Kingdom of
Norway (1024). For 1013 all of England is added to its Denmark of 1015.

Facts: English Wikipedia, in my own words: "North Sea Empire" (England 1016, Denmark 1018, Norway 1028; broken up in 1035; Harthacnut died in 1042),
"Cnut" (the story of the tide; the journey to Rome in 1027).
"""
import functools

import isles
import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "Cnut's North Sea Empire, 1013–1042"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["north-sea"]
MIN, MAX = 1013, 1043
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "cnut": {"n": "Denmark, and Cnut's empire", "short": "Cnut's lands", "col": colour(1006), "years": "1016–1035", "cap": "Winchester, Roskilde"},
    "england": {"n": "England", "short": "England", "col": colour(721), "cap": "Winchester"},
    "norway": {"n": "Norway", "short": "Norway", "col": colour(1024), "cap": "Nidaros (Trondheim)"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "northern", "own": isles.all_of("orkney shetland", (1013, 1028.9, "norway"), (1028.9, 1035.9, "cnut"), (1035.9, None, "norway"))}  # (their earls answered to Norway's king)


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (1013, {"cnut": tlkit.union(s(1015, 715), s(1050, 721)), "norway": s(1015, 1024)}),
        (1016, {"cnut": s(1022, 1006), "norway": s(1022, 1024)}),
        (1028, {"cnut": s(1032, 1006)}),
        (1035, {"cnut": s(1060, 715), "england": s(1050, 721), "norway": s(1042, 1024)}),
        (1040, {"cnut": s(1042, 276), "norway": s(1042, 1024)}),
        (1042, {"cnut": s(1060, 715), "england": s(1050, 721), "norway": s(1042, 1024)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-11, 49, 25, 69)
V_S = V(-9, 49, 17, 61)
STOPS = [
    stop(1013, "After years of raids King Sweyn of Denmark conquers England in 1013. Five weeks later he's dead.", V_S,
         [("city", -0.77, 53.4, "Gainsborough")]),
    stop(1016, "His son Cnut, about 20, wins England in 1016. He pays off his army, and marries Emma, the widow of an earlier king.", V_S,
         [("battle", 0.7, 51.6, "Assandun")]),
    stop(1028, "He is king of Denmark from 1018, and takes Norway in 1028. The North Sea joins his kingdoms like a road.", V_ALL,
         [("city", 10.4, 63.43, "Nidaros"), ("capital", -1.31, 51.06, "Winchester")]),
    stop(1031, "A tale says that he orders the tide to stop, and gets wet feet. He's showing his flatterers that a king's power is small.", V_S,
         [("star", -0.87, 50.83, "Bosham")]),
    stop(1035, "Norway has already rebelled when he dies in 1035, aged about 40. His sons take a kingdom each.", V_ALL,
         [("capital", -1.31, 51.06, "Winchester")]),
    stop(1040, "One son, Harthacnut, joins Denmark and England again for two years.", V_S,
         [("capital", -1.31, 51.06, "Winchester")]),
    stop(1042, "He dies at a wedding feast in 1042. England goes back to its old family. A king of Norway tries to win it in 1066, and is killed.", V_ALL,
         [("star", -0.12, 51.49, "Lambeth")]),
]
