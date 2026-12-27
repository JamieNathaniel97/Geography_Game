"""The Ayutthaya Kingdom, 1351–1767 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Ayutthaya Kingdom (state 93; its shape of 1375 stands for 1351), Khmer Empire, Sukhothai Kingdom, Toungoo and Konbaung Dynasties
of Burma and Thonburi Kingdom.

Facts: English Wikipedia, in my own words: "Ayutthaya Kingdom" (1351–1767; a vassal of Burma 1569–1584; an embassy to Louis XIV in 1686), "Naresuan"
(the elephant duel is told in Thai chronicles; Burmese ones differ), "Burmese–Siamese War (1765–1767)". Angkor was taken in about 1431.
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Ayutthaya Kingdom, 1351–1767"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["ayutthaya"]
MIN, MAX = 1351, 1771
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "siam": {"n": "Ayutthaya", "short": "Ayutthaya", "col": colour(93), "years": "1351–1767", "cap": "Ayutthaya",
        "note": "The kingdom that foreigners called Siam: today's Thailand grew out of it."},
    "khmer": {"n": "Khmer Empire", "short": "Khmer", "col": colour(674), "years": "802–1431", "cap": "Angkor"},
    "sukhothai": {"n": "Sukhothai", "short": "Sukhothai", "col": colour(1369), "years": "1238–1438", "cap": "Sukhothai",
        "note": "An older Thai kingdom."},
    "burma": {"n": "Burma", "short": "Burma", "col": "#d9c24a", "cap": "Bago, later Ava and others"},
    "thonburi": {"n": "Thonburi Kingdom", "short": "Thonburi", "col": colour(93), "light": True, "years": "1767–1782", "cap": "Thonburi",
        "note": "Taksin's kingdom, across the river from today's Bangkok."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    CHN = tlkit.country("CHN")
    # (the plain down to the sea was Ayutthaya's from the start; the peninsula had slipped from Sukhothai by about 1320)
    PLAIN = tlkit.polygonal(tlkit.country("THA").intersection(tlkit.box(99.6, 12.9, 101.2, 14.9)))
    return cells([
        (1351, {"siam": tlkit.union(s(1353, 93), PLAIN), "khmer": s(1353, 674), "sukhothai": cut(s(1353, 1369), tlkit.box(96, 4, 105, 14.9))}),
        (1378, {"siam": tlkit.union(s(1378, 93), PLAIN), "khmer": s(1378, 674), "sukhothai": s(1378, 1369)}),
        (1438, {"siam": s(1455, 93)}),
        (1569, {"burma": tlkit.union(cut(s(1583, 1471), CHN), s(1583, 1471).intersection(CHN).intersection(tlkit.box(99.5, 21, 102, 22.7)))}),  # (of today's China only Sipsongpanna, round Jinghong)
        (1593, {"siam": s(1600, 93), "burma": cut(s(1600, 1471), s(1600, 93))}),
        (1686, {"siam": s(1688, 93), "burma": cut(s(1688, 1471), s(1688, 93))}),
        (1767, {"burma": s(1767, 835)}),
        # (first the plain; Phimai in the north-east in 1768, the south in October 1769 and the north in August 1770: "Thonburi Kingdom")
        (1767.9, {"thonburi": tlkit.polygonal(s(1770, 1460).intersection(tlkit.box(98, 11.5, 103.0, 16.2))), "burma": cut(s(1767, 835), s(1770, 1460))}),
        (1770.65, {"thonburi": s(1770, 1460), "burma": cut(s(1767, 835), s(1770, 1460))}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(92, 5.5, 109.5, 25)
V_S = V(95, 5.5, 109, 21)
STOPS = [
    stop(1351, "King U Thong founds Ayutthaya in 1351, on an island where three rivers meet.", V_S,
         [("capital", 100.57, 14.35, "Ayutthaya")]),
    stop(1378, "It makes the older Thai kingdom, Sukhothai, obey in 1378, and later takes it over.", V_S,
         [("city", 99.79, 17.01, "Sukhothai")]),
    stop(1438, "Its army sacks Angkor in about 1431. The Khmer kings move away, and Ayutthaya copies much from their court.", V_S,
         [("battle", 103.87, 13.41, "Angkor")]),
    stop(1569, "Burma takes Ayutthaya in 1569. Prince Naresuan grows up partly as a hostage there, then declares freedom in 1584.", V_ALL,
         [("battle", 100.57, 14.35, "Ayutthaya"), ("city", 96.48, 17.34, "Bago")]),
    stop(1593, "In 1593 Naresuan kills Burma's crown prince in a duel on elephants, Thai chronicles say.", V_S,
         [("battle", 99.85, 14.6, "Nong Sarai")]),
    stop(1686, "Persians, Japanese, Dutch and French all trade here. In 1686 King Narai's envoys meet Louis XIV of France at Versailles.", V_ALL,
         [("capital", 100.57, 14.35, "Ayutthaya")]),
    stop(1767, "After a siege of 14 months, Burma burns the city in April 1767. Most of its books and records are lost.", V_ALL,
         [("battle", 100.57, 14.35, "Ayutthaya")]),
    stop(1770.7, "A general, Taksin, drives the Burmese out within a year, and has the country back by 1770. His capital, Thonburi, is now part of Bangkok.", V_S,
         [("capital", 100.49, 13.72, "Thonburi")]),
]
