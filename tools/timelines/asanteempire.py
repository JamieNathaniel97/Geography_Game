"""The Asante Empire, 1701–1902 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Ashanti Empire (state 81; its first shape, of 1702, stands for 1701) and, from 1874, the coast of today's Ghana south of it for
the British colony.

Facts: English Wikipedia, in my own words: "Asante Empire" (1701–1902), "Osei Tutu", "Anglo-Ashanti wars" (Sir Charles MacCarthy killed in 1824;
Kumasi burnt in 1874), "War of the Golden Stool" (Yaa Asantewaa, 1900). Also spelt Ashanti.
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Asante Empire, 1701–1902"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["ashanti"]
MIN, MAX = 1701, 1903
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "asante": {"n": "Asante Empire", "short": "Asante", "col": colour(81), "years": "1701–1902", "cap": "Kumasi",
        "note": "Ruled by the Asantehene, a king chosen by the queen mother and the chiefs. There still is one."},
    "north": {"n": "Lands that paid Asante", "short": "Paid Asante", "col": "#d9b45a", "soft": True, "years": "1745–1874",
        "note": "Dagomba, Gonja and others kept their own kings, but had to send people and goods every year. Drawn roughly."},
    "britain": {"n": "British Gold Coast", "short": "Britain", "col": "#c98aa8", "years": "1821–1957", "cap": "Cape Coast, then Accra"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    GHA = tlkit.country("GHA")
    NORTH = shapely.Polygon([(-2.7, 7.6), (-2.7, 9.0), (-2.0, 9.9), (-0.9, 10.3), (0.2, 10.0), (0.4, 8.9), (0.2, 7.8)])
    COAST = tlkit.polygonal(GHA.intersection(shapely.Polygon([(-3.4, 4.5), (-3.4, 5.9), (-2, 5.75), (-0.8, 6.0), (0, 6.3), (1.4, 6.3), (1.4, 4.5)])))
    GOLD = tlkit.union(COAST, tlkit.polygonal(s(1895, 81).intersection(GHA)))
    return cells([
        (1701, {"asante": s(1705, 81)}),
        (1745, {"asante": s(1746, 81), "north": cut(NORTH, s(1746, 81))}),
        (1807, {"asante": s(1807, 81), "north": cut(NORTH, s(1807, 81))}),
        (1824, {"asante": s(1824, 81), "north": cut(NORTH, s(1824, 81))}),
        (1874, {"asante": cut(s(1895, 81), COAST), "britain": COAST}),
        (1902, {"britain": GOLD}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-6, 4, 3, 12)
STOPS = [
    stop(1701, "King Osei Tutu joins the Asante towns together, and wins their freedom in 1701. A stool of gold, said to have come from the sky, holds their soul.", V_ALL,
         [("capital", -1.62, 6.69, "Kumasi")]),
    stop(1745, "Gold makes it rich, and it makes the kingdoms to the north pay it every year. Orders travel fast, along good roads.", V_ALL,
         [("capital", -1.62, 6.69, "Kumasi"), ("city", -0.98, 9.44, "Yendi")]),
    stop(1807, "It sells gold, and prisoners of war as slaves, to Europeans on the coast for guns. In 1807 Britain bans its own slave trade.", V_ALL,
         [("city", -1.24, 5.1, "Cape Coast"), ("city", -1.35, 5.08, "Elmina")]),
    stop(1824, "In 1824 the Asante beat a British force, and kill the governor. It's the first of five wars.", V_ALL,
         [("battle", -2.3, 5.6, "Nsamankow")]),
    stop(1874, "In 1874 a British army burns Kumasi, and blows up the palace. Its gold still lies in London museums. In 2024 some came back, on loan.", V_ALL,
         [("battle", -1.62, 6.69, "Kumasi")]),
    stop(1900, "Britain sends the king into exile. When its governor asks for the Golden Stool, in 1900, Queen Yaa Asantewaa leads a revolt.", V_ALL,
         [("battle", -1.62, 6.69, "Kumasi")]),
    stop(1902, "She loses, and in 1902 Asante is part of a British colony. But Britain never got the stool. Ghana is free in 1957.", V_ALL,
         [("star", -1.62, 6.69, "Kumasi")]),
]
