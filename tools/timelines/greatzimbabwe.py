"""Great Zimbabwe and Mutapa, 1100–1760 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: no map of these states' borders exists, so rough areas drawn here: round Great Zimbabwe, and between the Zambezi and the sea for Mutapa at its
widest. Only the ruins, towns and markets are exact.

Facts: English Wikipedia, in my own words: "Great Zimbabwe" (built from the 11th to the 15th century; walls 11 metres high, without mortar; at most
about 10,000 people by a recent estimate; abandoned in the 16th or 17th century), "Kingdom of Mutapa" (Portuguese victory in 1629; Dombo's attack of
1693; broken up after about 1760).
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, states, stop

TITLE = "Great Zimbabwe and Mutapa, 1100–1760"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["zimbabwe-mutapa"]
MIN, MAX = 1100, 1761
CREDIT = "Areas: drawn roughly for this story, on the app's world map; the ruins and towns are exact."
NOTE = "No map of these states survives. The areas are rough."

HOLDERS = {
    "zimbabwe": {"n": "Great Zimbabwe", "short": "Great Zimbabwe", "col": "#c98a4a", "soft": True, "years": "about 1100–1550", "cap": "Great Zimbabwe",
        "note": "Built by ancestors of today's Shona people. The word means \"houses of stone\"."},
    "mutapa": {"n": "Kingdom of Mutapa", "short": "Mutapa", "col": "#6fa37a", "soft": True, "years": "about 1430–1760", "cap": "near the Zambezi",
        "note": "The Portuguese called it Monomotapa."},
    "rozvi": {"n": "Rozvi Empire", "short": "Rozvi", "col": "#8f7fc9", "soft": True, "years": "about 1684–1830s", "cap": "Danamombe"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    land = tlkit.land110()
    area = lambda *p: tlkit.polygonal(shapely.Polygon(p).buffer(0.35).simplify(0.05).intersection(land))
    GZ = area((29, -21.6), (28.7, -19.8), (29.8, -18.9), (31.6, -18.8), (32.6, -19.8), (32.4, -21.3), (30.8, -22))
    M1 = area((29.2, -16.2), (30.4, -15.8), (32.2, -16.3), (33.2, -16.6), (33.1, -17.8), (31.8, -18.2), (29.9, -18), (28.9, -17.2))
    M2 = area((28.9, -16.4), (30.4, -15.8), (32.2, -16.2), (33.6, -16.3), (35.2, -17.7), (36, -18.7), (34.9, -20), (33, -19.6), (31.6, -18.4), (29.6, -18.2))
    RZ = area((27.3, -19.6), (27.9, -18.4), (29.8, -18.3), (31.8, -18.5), (32.6, -19.8), (32.2, -21.4), (30, -21.9), (27.9, -21.2))
    return cells([
        (1100, {"zimbabwe": shapely.Point(30.9, -20.27).buffer(0.9)}),
        (1300, {"zimbabwe": GZ}),
        (1450, {"zimbabwe": GZ, "mutapa": cut(M1, GZ)}),
        (1550, {"mutapa": M2}),
        (1629, {"mutapa": M1}),
        (1693, {"mutapa": cut(M1, RZ), "rozvi": RZ}),
        (1760, {"rozvi": RZ}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(25.5, -23, 37, -14.5)
STOPS = [
    stop(1100, "Cattle farmers start to build with stone, in about 1100. They trade gold and ivory to the coast.", V_ALL,
         [("capital", 30.93, -20.27, "Great Zimbabwe"), ("city", 34.75, -20.15, "Sofala")]),
    stop(1300, "Its walls are up to 11 metres high, with no mortar at all. Up to 10,000 people live here. Glass and china come from Persia and China.", V_ALL,
         [("capital", 30.93, -20.27, "Great Zimbabwe"), ("city", 34.75, -20.15, "Sofala")]),
    stop(1450, "The city shrinks, perhaps because the land and gold are used up. By tradition, one of its princes founds Mutapa, in the north.", V_ALL,
         [("capital", 31.0, -16.6, "Mutapa"), ("city", 30.93, -20.27, "Great Zimbabwe")]),
    stop(1550, "Mutapa taxes the gold trade down the Zambezi. Portuguese traders arrive, and set up markets.", V_ALL,
         [("capital", 31.0, -16.6, "Mutapa"), ("city", 33.59, -16.16, "Tete"), ("city", 35.03, -17.45, "Sena")]),
    stop(1629, "Portugal wins a war against it in 1629, and picks the next king. He has to let Portuguese miners and priests in.", V_ALL,
         [("battle", 31.6, -16.9, "Masapa")]),
    stop(1693, "In 1693 Changamire Dombo, a rebel with a strong army, attacks the Portuguese markets. They have to leave the high country.", V_ALL,
         [("battle", 31.0, -17.3, "Dambarare")]),
    stop(1760, "Mutapa falls to pieces from about 1760. White-ruled Rhodesia denied that Africans built the ruins. In 1980 the free country took their name.", V_ALL,
         [("star", 30.93, -20.27, "Great Zimbabwe")]),
]
