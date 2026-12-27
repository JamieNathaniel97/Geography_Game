"""The Vijayanagara Empire, 1336–1646 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Vijayanagara Empire (state 1519; its first shape, of 1344, stands for 1336; its last, of 1570, for the years after), Bahmani
Sultanate, the Deccan sultanates and the Nayaks of Madurai and Thanjavur.

Facts: English Wikipedia, in my own words: "Vijayanagara Empire" (founded by Harihara and Bukka in 1336; the last remains gone in 1646),
"Krishnadevaraya" (1509–1529), "Battle of Talikota" (23 January 1565).
"""
import functools

import shapely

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


# (Bombay: Gujarat's, and Portugal's from 1534)
ISLANDS = {(72.75, 18.85, 73.0, 19.3): None}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    A = lambda *n: tlkit.admin1("IND", list(n))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q).buffer(0.03)))
    # (Kerala's kings obeyed it only in the 1400s; Hyderabad's land was the Bahmani sultans' and Golconda's; and the kings of Odisha held the coast north of Nellore until 1514-1516)
    KERALA, TELANGANA = A("Kerala"), A("Telangana")
    COAST = tlkit.polygonal(A("Andhra Pradesh").intersection(shapely.Polygon([(79.0, 14.0), (79.0, 15.6), (78.9, 16.4), (79.2, 16.9), (85.5, 20.0), (85.5, 15.0), (80.6, 14.0)])))
    five = lambda y: tlkit.union(s(y, 128, 485, 54, 127, 114), TELANGANA)
    return cells([
        (1336, {"vijaya": shapely.Point(76.4, 15.3).buffer(1.1)}),  # (round its new city; the far south was a sultanate's until the 1370s)
        (1378, {"vijaya": cut(s(1378, 1519), KERALA), "sultans": s(1378, 100)}),
        (1450, {"vijaya": cut(s(1452, 1519), TELANGANA), "sultans": tlkit.union(s(1452, 100), TELANGANA)}),
        (1509, {"vijaya": cut(s(1519, 1519), KERALA, TELANGANA, COAST), "sultans": cut(five(1521), COAST)}),
        (1516, {"vijaya": cut(s(1519, 1519), KERALA, TELANGANA), "sultans": five(1521)}),
        (1565, {"vijaya": cut(s(1568, 1519), KERALA), "sultans": s(1568, 128, 485, 54, 127, 114), "nayaks": s(1568, 973, 974)}),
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
