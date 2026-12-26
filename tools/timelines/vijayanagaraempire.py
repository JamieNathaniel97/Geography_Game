"""The Vijayanagara Empire, 1336–1646 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Vijayanagara Empire (state 1519; its first shape, of 1344, stands for 1336; its last, of 1570, for the years after), Bahmani
Sultanate, the Deccan sultanates and the Nayaks of Madurai and Thanjavur.

Facts: English Wikipedia, in my own words: "Vijayanagara Empire" (founded by Harihara and Bukka in 1336; the last remains gone in 1646),
"Krishnadevaraya" (1509–1529), "Battle of Talikota" (23 January 1565).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Vijayanagara Empire, 1336–1646"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["vijayanagara"]
MIN, MAX = 1336, 1647
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "vijaya": {"n": "Vijayanagara Empire", "short": "Vijayanagara", "col": colour(1519), "years": "1336–1646", "cap": "Vijayanagara (Hampi), then Penukonda, Vellore",
        "note": "The name means \"city of victory\". Most of its people spoke Kannada, Telugu or Tamil."},
    "sultans": {"n": "Bahmani Sultanate, then the Deccan sultanates", "short": "Deccan sultans", "col": "#5b8def", "years": "1347–1687", "cap": "Gulbarga, Bidar, Bijapur, Golconda"},
    "nayaks": {"n": "Nayaks of Madurai and Thanjavur", "short": "Nayaks", "col": "#d978b0", "years": "from 1529", "cap": "Madurai, Thanjavur",
        "note": "Governors who became kings of their own."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (1336, {"vijaya": s(1346, 1519)}),
        (1378, {"vijaya": s(1378, 1519), "sultans": s(1378, 100)}),
        (1450, {"vijaya": s(1452, 1519), "sultans": s(1452, 100)}),
        (1509, {"vijaya": s(1519, 1519), "sultans": s(1521, 128, 485, 54, 127, 114)}),
        (1565, {"vijaya": s(1568, 1519), "sultans": s(1568, 128, 485, 54, 127, 114), "nayaks": s(1568, 973, 974)}),
        (1646, {"sultans": s(1660, 128, 485), "nayaks": s(1660, 973, 974)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(71.5, 7, 85, 21.5)
STOPS = [
    stop(1336, "Two brothers, Harihara and Bukka, found a Hindu kingdom in 1336. Raids by Delhi's sultans have shattered the older ones.", V_ALL,
         [("capital", 76.46, 15.33, "Vijayanagara")]),
    stop(1378, "By about 1378 it has all of the far south. It fights the Bahmani sultans for the rich land between two rivers.", V_ALL,
         [("capital", 76.46, 15.33, "Vijayanagara"), ("battle", 77.35, 16.2, "Raichur")]),
    stop(1450, "A Persian envoy who came in 1443 says that no eye has seen a city like it. Jewels are sold in the open street.", V_ALL,
         [("star", 76.46, 15.33, "Vijayanagara")]),
    stop(1509, "Krishnadevaraya is king from 1509. He wins war after war, writes a great Telugu poem, and buys horses from the Portuguese.", V_ALL,
         [("capital", 76.46, 15.33, "Vijayanagara"), ("city", 73.83, 15.5, "Goa")]),
    stop(1565, "In 1565 the Deccan sultans join forces, and win at Talikota. They sack the great city, and it has been a ruin ever since.", V_ALL,
         [("battle", 76.31, 16.47, "Talikota"), ("battle", 76.46, 15.33, "Vijayanagara")]),
    stop(1646, "Later kings rule less and less, from other towns. In 1639 one of their governors lets the English build a fort: today's Chennai. By 1646 it's over.", V_ALL,
         [("city", 80.28, 13.08, "Madras")]),
]
