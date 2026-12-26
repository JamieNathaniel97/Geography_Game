"""Tiwanaku, 500–1100 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: drawn by hand, roughly, from the sites named in the articles; Cliopatria has no shape for it.

Facts: English Wikipedia, in my own words: "Tiwanaku" (10,000 to 20,000 people in about 800), "Tiwanaku Empire" (from about 600 to 1000; raised
fields; colonies such as Moquegua; drought is one explanation of its end), "Pumapunku". Whether it was an empire, or a holy city with allies, is
debated.
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, states, stop

TITLE = "Tiwanaku, 500–1100"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["tiwanaku"]
MIN, MAX = 500, 1101
CREDIT = "Areas: drawn roughly for this story, on the app's world map; the ruins are exact."
NOTE = "Areas are drawn roughly."

HOLDERS = {
    "tiwanaku": {"n": "Tiwanaku", "short": "Tiwanaku", "col": "#d08a4a", "soft": True, "years": "about 600–1000", "cap": "Tiwanaku",
        "note": "Perhaps more a holy city with colonies and friends than an empire."},
    "colony": {"n": "Tiwanaku's colonies and partners", "short": "Colonies", "col": "#e0b98a", "soft": True,
        "note": "Places far away where its people lived, or its things and beliefs were shared."},
    "wari": {"n": "Wari", "short": "Wari", "col": "#5f9fb8", "soft": True, "years": "about 600–1100", "cap": "Wari"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    P = shapely.Polygon
    CORE0 = P([(-69.6, -15.6), (-68.7, -15.7), (-68.0, -16.3), (-68.1, -17.1), (-68.9, -17.2), (-69.5, -16.6)])
    CORE = P([(-70.5, -15.0), (-69.4, -14.8), (-68.3, -15.5), (-67.3, -16.5), (-67.0, -17.8), (-67.8, -18.6), (-69.2, -18.0), (-70.2, -17.0), (-70.8, -16.0)])
    COL = cut(tlkit.union(P([(-71.4, -16.8), (-70.6, -16.6), (-69.9, -17.6), (-69.9, -18.8), (-70.4, -18.6), (-71.3, -17.7)]), P([(-67.2, -16.9), (-65.8, -16.9), (-65.3, -17.7), (-66.0, -18.3), (-67.2, -18.1)]), shapely.Point(-68.2, -22.9).buffer(0.7)), CORE)
    WARI = cut(P([(-79.4, -7.0), (-78.0, -7.4), (-76.4, -9.6), (-74.4, -11.8), (-72.0, -13.0), (-71.2, -14.2), (-71.6, -16.2), (-72.8, -16.9), (-75.6, -15.4), (-77.2, -12.4), (-78.8, -9.0), (-80.2, -7.3)]), CORE, COL)
    return cells([
        (500, {"tiwanaku": CORE0}),
        (700, {"tiwanaku": CORE, "colony": COL, "wari": WARI}),
        (800, {"tiwanaku": CORE, "colony": COL, "wari": WARI}),
        (1000, {"tiwanaku": CORE0, "wari": WARI}),
        (1100, {}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-77, -25, -62, -11)
V_L = V(-72, -19.5, -66, -14)
STOPS = [
    stop(500, "Near Lake Titicaca, 3,850 metres up, a holy town grows. Its people move stones of up to 130 tonnes, without wheels.", V_L,
         [("capital", -68.67, -16.55, "Tiwanaku")]),
    stop(700, "Raised fields with ditches between them keep out the frost. Llama caravans go down to the coast and the desert, to its colonies.", V_ALL,
         [("capital", -68.67, -16.55, "Tiwanaku"), ("city", -70.93, -17.19, "Moquegua"), ("city", -68.2, -22.91, "San Pedro de Atacama")]),
    stop(800, "In about 800 some 10,000 to 20,000 people live there. Pilgrims come to feast by the Gate of the Sun, cut from one stone.", V_L,
         [("capital", -68.67, -16.55, "Gate of the Sun")]),
    stop(1000, "In about 1000 the city empties. A long drought may be the reason, or people may have turned on their leaders.", V_L,
         [("star", -68.67, -16.55, "Tiwanaku")]),
    stop(1100, "The Inca later said that the world began here. Bolivia's Aymara people greet the new year at the ruins every June.", V_L,
         [("star", -68.67, -16.55, "Tiwanaku")]),
]
