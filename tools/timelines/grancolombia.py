"""Gran Colombia, 1819–1831 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Gran Colombia (state 491), Peru and Bolivia; Colombia, Venezuela, Ecuador and Panama from the world map, parted roughly by hand
for 1819–1821 and as whole countries from 1831.

Facts: English Wikipedia, in my own words: "Gran Colombia" (proclaimed in 1819, a constitution in 1821), "Simón Bolívar" (died of tuberculosis on 17
December 1830), "Dissolution of Gran Colombia". The children of slaves were free from 1821; slavery ended in Colombia in 1851 and in Venezuela in
1854.
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, states, stop

TITLE = "Gran Colombia, 1819–1831"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["gran-colombia"]
MIN, MAX = 1819, 1832
CREDIT = "Borders: the app's world map; approximate."
NOTE = "Today's borders. The lines inside the country in 1819–1821 are rough."

HOLDERS = {
    "gc": {"n": "Gran Colombia", "short": "Gran Colombia", "col": "#d9b13a", "years": "1819–1831", "cap": "Bogotá",
        "note": "At the time it was just called Colombia."},
    "spain": {"n": "Held by Spain", "short": "Spain", "col": "#c8506e"},
    "peru": {"n": "Peru", "short": "Peru", "col": "#4fb8c0", "years": "from 1821", "cap": "Lima"},
    "bolivia": {"n": "Bolivia", "short": "Bolivia", "col": "#7fae6a", "years": "from 1825", "cap": "Sucre"},
    "venezuela": {"n": "Venezuela", "short": "Venezuela", "col": "#6f9fd8", "years": "from 1830", "cap": "Caracas"},
    "ecuador": {"n": "Ecuador", "short": "Ecuador", "col": "#b98ad0", "years": "from 1830", "cap": "Quito"},
    "colombia": {"n": "New Granada, today's Colombia and Panama", "short": "New Granada", "col": "#e0a050", "years": "from 1831", "cap": "Bogotá"},
}


# (Margarita, free from 1816, with the lands on the Orinoco)
ISLANDS = {(-64.5, 10.7, -63.7, 11.2): (-63.5, 7.5)}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    CO, VE, EC, PA, PE, BO = (tlkit.country(c) for c in ("COL", "VEN", "ECU", "PAN", "PER", "BOL"))
    # won by August 1819, roughly: the highlands round Bogotá and the plains, and the Orinoco with Angostura
    IN = tlkit.polygonal(CO.intersection(shapely.Polygon([(-76, 2.5), (-76.2, 6), (-75.6, 7.5), (-73.6, 7.9), (-72, 7.4), (-66, 7), (-66, 0), (-71, -1), (-75, 1)])))
    EAST = tlkit.polygonal(VE.intersection(shapely.Polygon([(-72.5, 6.8), (-69, 8.1), (-66, 8.3), (-63.5, 8.8), (-61, 9.3), (-59, 8), (-59, 0), (-68, 0), (-68, 6)])))
    PASTO = tlkit.admin1("COL", ["Nariño", "Putumayo"])  # (the king's until 1822)
    return cells([
        (1819.6, {"gc": tlkit.union(IN, EAST), "spain": cut(tlkit.union(CO, VE, EC, PA, PE, BO), IN, EAST)}),
        (1821.5, {"gc": tlkit.union(cut(CO, PASTO), VE), "spain": tlkit.union(EC, PA, tlkit.polygonal(CO.intersection(PASTO)), PE, BO)}),
        (1822.4, {"gc": tlkit.union(CO, VE, EC, PA), "spain": cut(tlkit.union(PE, BO), CO, EC)}),
        (1824.95, {"gc": tlkit.union(CO, VE, EC, PA), "peru": cut(PE, CO, EC), "bolivia": cut(BO, PE)}),
        (1828, {"gc": tlkit.union(CO, VE, EC, PA), "peru": cut(PE, CO, EC), "bolivia": cut(BO, PE)}),
        (1830.5, {"gc": tlkit.union(CO, PA), "venezuela": VE, "ecuador": EC, "peru": cut(PE, CO, EC), "bolivia": cut(BO, PE)}),
        (1831.9, {"colombia": tlkit.union(CO, PA), "venezuela": VE, "ecuador": EC, "peru": cut(PE, CO, EC), "bolivia": cut(BO, PE)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-84, -20, -58, 13)
V_N = V(-84, -6, -58, 13)
STOPS = [
    stop(1819.6, "Simón Bolívar leads an army over the icy Andes in 1819, and beats Spain at Boyacá. He wants one great free country.", V_N,
         [battle("Battle of Boyacá", "Boyacá"), ("city", -63.55, 8.12, "Angostura")]),
    stop(1821.5, "Victory at Carabobo frees Venezuela in 1821. The new country says that children of slaves are born free.", V_N,
         [battle("Battle of Carabobo", "Carabobo")]),
    stop(1822.4, "Panama joins by itself. In May 1822 his general Sucre wins high above Quito, and today's Ecuador joins too.", V_N,
         [("battle", -78.6, -0.17, "Pichincha"), ("city", -79.52, 8.98, "Panama")]),
    stop(1824.95, "Bolívar and Sucre go on to Peru. At Ayacucho, in December 1824, they end Spain's rule. Bolivia is named after him.", V_ALL,
         [battle("Battle of Ayacucho", "Ayacucho")]),
    stop(1828, "The regions don't trust each other, and roads take weeks. In 1828 Bolívar makes himself dictator. Rivals try to kill him.", V_N,
         [("capital", -74.07, 4.71, "Bogotá")]),
    stop(1830.5, "Venezuela and Ecuador leave in 1830. Bolívar gives up, ill and poor, and dies that December, aged 47.", V_N,
         [("star", -74.2, 11.24, "Santa Marta"), ("city", -66.9, 10.49, "Caracas"), ("city", -78.5, -0.22, "Quito")]),
    stop(1831.9, "By the end of 1831 it's three countries. Their flags still share the yellow, blue and red of Gran Colombia.", V_N,
         [("capital", -74.07, 4.71, "Bogotá"), ("capital", -66.9, 10.49, "Caracas"), ("capital", -78.5, -0.22, "Quito")]),
]
