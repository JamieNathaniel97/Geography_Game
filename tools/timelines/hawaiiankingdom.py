"""The Hawaiian Kingdom, 1795–1898 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: the islands from the world map (Cliopatria has no shape for the kingdom).

Facts: English Wikipedia, in my own words: "Hawaiian Kingdom" (1795–1893; missionaries from 1820; the constitution forced on the king in 1887),
"Kamehameha I" (Kaua‘i joined by agreement in 1810), "Overthrow of the Hawaiian Kingdom" (17 January 1893; the US Congress's apology of 1993). Native
Hawaiians fell from perhaps 300,000 or more in 1778 to about 40,000 in 1896.
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, states, stop

TITLE = "The Hawaiian Kingdom, 1795–1898"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["hawaii"]
MIN, MAX = 1795, 1899
CREDIT = "Islands: the app's world map."
NOTE = ""

HOLDERS = {
    "hawaii": {"n": "Hawaiian Kingdom", "short": "Hawaiian Kingdom", "col": "#d9985a", "years": "1795–1893", "cap": "Lahaina, then Honolulu"},
    "kauai": {"n": "Kaua‘i and Ni‘ihau", "short": "Kaua‘i", "col": "#6f9fd8", "years": "to 1810",
        "note": "Under a king of their own, Kaumuali‘i."},
    "britain": {"n": "Held by a British captain", "short": "Britain", "col": "#c98aa8", "years": "February to July 1843"},
    "republic": {"n": "Republic of Hawaii", "short": "Republic", "col": "#b9a27a", "years": "1894–1898", "cap": "Honolulu",
        "note": "Run by the sugar planters and businessmen who had overthrown the queen."},
    "usa": {"n": "United States", "short": "United States", "col": "#6fa37a", "years": "from 1898", "cap": "Washington, D.C.",
        "note": "A state from 1959."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    within = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    ALL = within(tlkit.country("USA"), -161, 18, -154, 23)
    KAUAI = within(ALL, -161, 21.7, -159, 23)
    EAST = cut(ALL, tlkit.box(-161, 21.7, -159, 23))
    return cells([
        (1795, {"hawaii": EAST, "kauai": KAUAI}),
        (1810, {"hawaii": ALL}),
        (1843, {"britain": ALL}),
        (1844, {"hawaii": ALL}),
        (1893, {"republic": ALL}),
        (1898, {"usa": ALL}),
    ], HOLDERS, tol=0.01, tiny=0.001, clip="50")


V = tlkit.view
V_ALL = V(-160.8, 18.6, -154.5, 22.6)
STOPS = [
    stop(1795, "Kamehameha, a chief of the largest island, has cannon and two British advisers. In 1795 he wins O‘ahu, at the cliffs of Nu‘uanu.", V_ALL,
         [("battle", -157.8, 21.37, "Nu‘uanu")]),
    stop(1810, "Kaua‘i joins by agreement in 1810. For the first time the islands have one king.", V_ALL,
         [("capital", -157.86, 21.31, "Honolulu"), ("city", -159.5, 22.0, "Kaua‘i")]),
    stop(1820, "Missionaries from America arrive in 1820. Soon most Hawaiians can read. But diseases from the ships kill most of the people.", V_ALL,
         [("city", -156.68, 20.87, "Lahaina")]),
    stop(1843, "In 1843 a British captain takes the islands without orders. Britain gives them back in five months, and accepts them as a free country.", V_ALL,
         [("capital", -157.86, 21.31, "Honolulu")]),
    stop(1887, "Sugar makes American planters rich. In 1887 armed men force the king to sign away most of his power, and many voters' rights.", V_ALL,
         [("star", -157.86, 21.31, "Honolulu")]),
    stop(1893, "Queen Lili‘uokalani wants to win the power back. In January 1893 businessmen overthrow her, with US marines on shore.", V_ALL,
         [("star", -157.86, 21.31, "‘Iolani Palace")]),
    stop(1898, "The United States takes the islands in 1898, though over half of the Native Hawaiian adults had signed against it. In 1993 Congress said sorry.", V_ALL,
         [("star", -157.86, 21.31, "Honolulu")]),
]
