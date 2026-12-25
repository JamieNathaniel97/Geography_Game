"""The Khmer Empire, 802–1431 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Khmer Empire (state 674; a single dot in 802, here a circle round Angkor) and Ayutthaya (93).

Facts: English Wikipedia, in my own words: "Khmer Empire", "Jayavarman II" (802), "Angkor" (the canals; perhaps 700,000 to 900,000 people), "Suryavarman
II", "Angkor Wat", "Jayavarman VII" (1181–about 1218; the Bayon; 102 hospitals). Zhou Daguan was in Angkor in 1296–1297.
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Khmer Empire, 802–1431"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["khmer"]
MIN, MAX = 802, 1432
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "khmer": {"n": "Khmer Empire", "short": "Khmer Empire", "col": colour(674), "years": "802–1431", "cap": "Angkor (mostly)",
              "note": "The empire of the Khmer, the largest people of today's Cambodia, first Hindu and later Buddhist."},
    "ayutthaya": {"n": "Ayutthaya", "short": "Ayutthaya", "col": "#3e6fb0", "years": "1351–1767", "cap": "Ayutthaya", "note": "The kingdom that grew into Thailand (Siam)."},
}


@functools.cache
def pieces():
    k = lambda y: {"khmer": states((674, y))}
    ay = lambda y: {"ayutthaya": states((93, y))}
    return cells([(802, {"khmer": shapely.Point(104, 13.4).buffer(1.1)}), (900, k(850)), (1030, k(1040)), (1150, k(1150)), (1190, k(1210)), (1296, k(1300)), (1365, {**k(1365), **ay(1365)}), (1431.5, {**k(1420), **ay(1432)})],
                 HOLDERS, tol=0.04)


V = tlkit.view
V_ALL = V(96, 7, 111, 22)
ANG = (103.87, 13.41)
STOPS = [
    stop(802, "On a mountain near Angkor in 802, Jayavarman II is declared king of kings, free of all others.", V_ALL, [("crown", 104.1, 13.57, "Phnom Kulen")]),
    stop(900, "The capital moves to Angkor by about 900. Huge reservoirs and canals store the monsoon rain, and help to grow rice.", V_ALL, [("capital", *ANG, "Angkor")]),
    stop(1030, "The empire spreads west into today's Thailand.", V_ALL, [("capital", *ANG, "Angkor"), ("city", 100.61, 14.8, "Lopburi")]),
    stop(1150, "King Suryavarman II has built Angkor Wat, still the largest religious monument in the world. It is made for the Hindu god Vishnu.", V_ALL,
         [("star", *ANG, "Angkor Wat")]),
    stop(1190, "Jayavarman VII drives out Cham invaders from the east, and takes the empire to its largest. A Buddhist, he builds 102 hospitals.", V_ALL,
         [("capital", *ANG, "Angkor Thom"), ("city", 109.05, 13.9, "Vijaya")]),
    stop(1240, "Angkor may have 700,000 people or more. It covers more ground than any other city before modern times.", V_ALL, [("capital", *ANG, "Angkor")]),
    stop(1296.6, "Zhou Daguan, an envoy from China, spends a year in Angkor. He writes of golden towers, busy markets, and enslaved workers.", V_ALL,
         [("capital", *ANG, "Angkor")]),
    stop(1365, "Thai kingdoms grow strong in the west. Long droughts, then great floods, damage Angkor's canals.", V_ALL,
         [("capital", 100.56, 14.35, "Ayutthaya"), ("capital", *ANG, "Angkor")]),
    stop(1431.5, "Ayutthaya's army takes Angkor in 1431. Later kings rule from the south, near Phnom Penh. Angkor Wat is on Cambodia's flag today.", V_ALL,
         [("battle", *ANG, "Angkor"), ("capital", 104.92, 11.56, "Phnom Penh")]),
]
