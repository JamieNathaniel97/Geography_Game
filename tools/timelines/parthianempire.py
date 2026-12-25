"""The Parthian Empire, 247 BC – AD 224 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Parthian Empire (state 1048), without its thin strip along Arabia's Gulf coast; the Roman Empire (1254) and the Sasanians (1286).

Facts: English Wikipedia, in my own words: "Parthian Empire" (Arsaces 247 BC; the Chinese envoy of 121 BC; the standards given back 20 BC), "Battle of
Carrhae" (53 BC), "Trajan's Parthian campaign" (116), "Ardashir I" (224).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Parthian Empire, 247 BC – AD 224"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["parthia"]
MIN, MAX = -247, 225
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "parthia": {"n": "Parthian Empire", "short": "Parthians", "col": colour(1048), "years": "247 BC – AD 224", "cap": "Nisa, Hecatompylos, then Ctesiphon",
                "note": "Horsemen from the steppe who ruled Persia. Many local kings kept their lands under a Parthian 'king of kings'."},
    "rome": {"n": "Roman Empire", "short": "Romans", "col": colour(1254), "years": "27 BC – AD 395", "cap": "Rome", "note": "Rome and Parthia fought for nearly 300 years, mostly over Armenia."},
    "sasanian": {"n": "Sasanian Empire", "short": "Sasanians", "col": colour(1286), "years": "224–651", "cap": "Ctesiphon", "note": "The next Persian empire."},
}


@functools.cache
def pieces():
    arabia = tlkit.union(*map(tlkit.country, ("SAU", "KWT", "QAT", "ARE", "BHR", "OMN"))).buffer(0.1)
    p = lambda y: tlkit.polygonal(states((1048, y)).difference(arabia))
    r = lambda y: tlkit.polygonal(states((1254, y)).intersection(tlkit.box(25, 20, 60, 48)))
    return cells([
        (-247, {"parthia": p(-200)}), (-141, {"parthia": p(-130)}), (-100, {"parthia": p(-100)}), (-53, {"parthia": p(-50)}), (-39, {"parthia": tlkit.union(p(-39), tlkit.polygonal(r(-20).intersection(tlkit.box(34.4, 31, 41, 37.2))))}),
        (-20, {"parthia": p(-20), "rome": r(-20)}), (116, {"rome": r(117), "parthia": p(115)}), (118, {"parthia": p(130), "rome": r(130)}),
        (224.5, {"sasanian": tlkit.polygonal(states((1286, 250)).difference(arabia)), "rome": r(222)}),
    ], HOLDERS, tol=0.05)


V = tlkit.view
V_ALL = V(34, 22, 72, 44)
CTES = (44.58, 33.09)
STOPS = [
    stop(-246.5, "Arsaces, chief of the Parni nomads, takes the land of Parthia from Alexander's heirs, the Seleucids. His dynasty counts its years from 247 BC.", V_ALL,
         [("capital", 58.2, 37.95, "Nisa")]),
    stop(-140.5, "King Mithridates I conquers Persia and, in 141 BC, Babylonia.", V_ALL, [("city", 44.52, 33.1, "Seleucia")]),
    stop(-100, "Parthia lies on the Silk Road between China and Rome. A Chinese envoy comes in 121 BC, and the kings grow rich by taxing the trade.", V_ALL,
         [("capital", *CTES, "Ctesiphon"), ("city", 61.8, 37.66, "Merv")]),
    stop(-52.5, "Crassus, the richest man in Rome, invades in 53 BC. Parthian archers on horseback destroy his army at Carrhae, and he is killed.", V_ALL,
         [battle("Battle of Carrhae", "Carrhae")]),
    stop(-39.5, "In 40 BC the Parthians sweep through Syria, and put a king of their choice in Jerusalem. The Romans soon push them back.", V_ALL,
         [("city", 35.23, 31.78, "Jerusalem"), ("city", 36.16, 36.2, "Antioch")]),
    stop(-19.5, "Peace with Emperor Augustus: in 20 BC Parthia gives back the standards that its army took at Carrhae.", V_ALL, [("treaty", 38.0, 36.9, "The Euphrates"), ("capital", *CTES, "Ctesiphon")]),
    stop(116.5, "Emperor Trajan takes Ctesiphon in 116 and reaches the Gulf. His conquests are given up a year later.", V_ALL, [("battle", *CTES, "Ctesiphon")]),
    stop(165.5, "Roman armies loot Ctesiphon again in 165 and in about 198. The soldiers of 165 carry a deadly plague home.", V_ALL, [("battle", *CTES, "Ctesiphon")]),
    stop(224.5, "Weakened by wars and quarrels, the last great Parthian king is killed in 224 by a rebel from Persia: Ardashir, the first Sasanian king.", V_ALL,
         [("battle", 49.8, 31.3, "Hormozdgan")]),
]
