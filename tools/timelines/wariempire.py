"""The Wari Empire, 600–1100 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: drawn by hand, roughly, from the sites named in the articles; Cliopatria has no shape for it.

Facts: English Wikipedia, in my own words: "Wari Empire" (about 600 to 1100; roads, terraces, planned towns such as Pikillacta; the oldest known
quipus; Cerro Pátapo in the north), "Tiwanaku Empire" (both peoples lived at Moquegua). How far Wari really ruled is debated.
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, states, stop

TITLE = "The Wari Empire, 600–1100"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["wari"]
MIN, MAX = 600, 1101
CREDIT = "Areas: drawn roughly for this story, on the app's world map; the ruins are exact."
NOTE = "Areas are drawn roughly."

HOLDERS = {
    "wari": {"n": "Wari Empire", "short": "Wari", "col": "#5f9fb8", "soft": True, "years": "about 600–1100", "cap": "Wari, near Ayacucho",
        "note": "How tightly it ruled is debated."},
    "tiwanaku": {"n": "Tiwanaku", "short": "Tiwanaku", "col": "#d08a4a", "soft": True, "years": "about 600–1000", "cap": "Tiwanaku"},
    "later": {"n": "Chimú and other kingdoms", "short": "Later kingdoms", "col": "#a9a27a", "soft": True, "years": "from about 1100"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    P = shapely.Polygon
    W0 = P([(-75.2, -12.4), (-74.2, -12.3), (-73.4, -12.9), (-73.4, -13.8), (-74.2, -14.3), (-75.1, -13.8)])
    W1 = P([(-77.4, -11.0), (-75.8, -10.8), (-74.2, -11.8), (-72.0, -13.0), (-71.2, -14.2), (-71.9, -15.9), (-73.2, -16.4), (-75.4, -15.3), (-76.6, -13.6), (-77.6, -12.0)])
    W2 = tlkit.union(P([(-79.4, -6.4), (-78.0, -7.2), (-76.4, -9.6), (-74.4, -11.8), (-72.0, -13.0), (-71.2, -14.2), (-71.6, -16.0), (-72.8, -16.9), (-75.6, -15.4), (-77.2, -12.4), (-78.8, -9.0), (-80.3, -6.9)]), shapely.Point(-70.9, -17.1).buffer(0.35))
    TI = P([(-70.5, -15.0), (-69.4, -14.8), (-68.3, -15.5), (-67.3, -16.5), (-67.0, -17.8), (-67.8, -18.6), (-69.2, -18.0), (-70.2, -17.0), (-70.8, -16.0)])
    return cells([
        (600, {"wari": W0, "tiwanaku": TI}),
        (750, {"wari": W1, "tiwanaku": cut(TI, W1)}),
        (850, {"wari": W2, "tiwanaku": cut(TI, W2)}),
        (1000, {"wari": W1}),
        (1100, {"later": W2}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-81.5, -19, -66, -5)
V_C = V(-77, -17, -69, -10.5)
STOPS = [
    stop(600, "In about 600, high in the Andes of Peru, the town of Wari grows into a city. Farming here needs clever ways to save water.", V_C,
         [("capital", -74.2, -13.06, "Wari")]),
    stop(750, "It cuts terraces into dry hillsides, and brings water to them. It builds towns to one plan, with high walls.", V_C,
         [("capital", -74.2, -13.06, "Wari"), ("city", -71.71, -13.62, "Pikillacta")]),
    stop(850, "Now it reaches more than 1,000 km along the Andes, joined by roads. Its officials record things with knotted strings, called quipu.", V_ALL,
         [("city", -79.65, -6.75, "Cerro Pátapo"), ("city", -78.15, -10.07, "Huarmey"), ("capital", -74.2, -13.06, "Wari")]),
    stop(1000, "At Moquegua Wari and Tiwanaku live side by side for centuries. When Wari leaves its hilltop there, it holds a feast, and burns the brewery.", V_ALL,
         [("star", -70.87, -17.07, "Cerro Baúl"), ("city", -68.67, -16.55, "Tiwanaku")]),
    stop(1100, "By about 1100 it has fallen apart, nobody knows quite why. 300 years later the Inca use some of its roads and ideas.", V_ALL,
         [("star", -74.2, -13.06, "Wari"), ("city", -71.97, -13.53, "Cusco")]),
]
