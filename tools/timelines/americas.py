"""Independence of the Americas, 1775–1902 (Timelines.md, "C. World stories", 11): a story on the time machine's map.

Shapes: today's countries (data/story-world.json), with the United States of 1783, New Spain's north, Argentina and Chile from Cliopatria (Patagonia belonged to its own peoples until the 1870s
and 1880s). A country turns green when it was free of its old ruler in fact, not when it first declared it: Mexico in 1821, not 1810; Peru in 1824.

Facts: English Wikipedia, in my own words: "American Revolutionary War", "Treaty of Paris (1783)", "Haitian Revolution", "Spanish American wars of independence", "Simón Bolívar", "José de San Martín",
"Mexican War of Independence", "Independence of Brazil", "Gran Colombia", "Federal Republic of Central America", "Cuban War of Independence",
"Spanish–American War".
"""
import functools

import tlkit
from worldstory import merge, route, states, stop, whole

TITLE = "Independence of the Americas"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1775, 1903
CREDIT = "Borders: the app's world map, and Cliopatria (CC BY 4.0); approximate."
NOTE = "Approximate. A country turns green when it was free in fact, not when it first declared it."

HOLDERS = {
    "spain": {"n": "Ruled by Spain", "short": "Spain", "col": "#d98a3a", "note": "Much of this land, above all in the north and in the forests, was still lived in and held by its Native peoples."},
    "portugal": {"n": "Ruled by Portugal", "short": "Portugal", "col": "#3d8a7a"},
    "britain": {"n": "Ruled by Britain", "short": "Britain", "col": "#c8506e"},
    "france": {"n": "Ruled by France", "short": "France", "col": "#4d6fc4"},
    "free": {"n": "Independent countries", "short": "Independent", "col": "#4caf6a"},
    "usa": {"n": "Under the United States", "short": "Under the USA", "col": "#7d5fb2"},
}


def _until(holder, **when):
    return {c: [(1775, y, holder), (y, None, "free")] for c, y in when.items()}


ISO = merge(
    _until("spain", MEX=1821.74, GTM=1821.71, HND=1821.71, SLV=1821.71, NIC=1821.71, CRI=1821.71, PAN=1821.9, COL=1819.6, VEN=1821.48, ECU=1822.4, PER=1824.94, BOL=1825.6, PRY=1811.37),
    _until("portugal", BRA=1822.68), _until("france", HTI=1804.0),
    {"DOM": [(1775, 1821.9, "spain"), (1821.9, None, "free")], "URY": [(1775, 1817, "spain"), (1817, 1822.68, "portugal"), (1822.68, None, "free")],
     "CUB": [(1775, 1898.95, "spain"), (1898.95, 1902.38, "usa"), (1902.38, None, "free")], "T-630": [(1775, 1898.95, "spain"), (1898.95, None, "usa")]},
    whole("britain", "JAM BHS BRB BLZ GRD VCT DMA ATG KNA", 1775), whole("britain", "GUY TTO LCA", 1803),
)


@functools.cache
def _c(*a3):
    return tlkit.union(*[tlkit.country(x) for x in a3])


def _s(y, *nos):
    """Cliopatria's states of year y, as one shape"""
    return states(*[(n, y) for n in nos])


def _cut(g, *q):
    return tlkit.polygonal(g.difference(tlkit.union(*q)))


@functools.cache
def pieces():
    usa = _s(1784, 1503)
    north = tlkit.polygonal(_cut(_s(1822, 419), _c("MEX", "GTM", "HND", "SLV", "NIC", "CRI", "PAN", "BLZ"), usa))
    P = lambda i, n, g, held: tlkit.piece(i, n, g, held, clip="110", tol=0.05)
    return [P("usa", "The United States of 1783", usa, [(1775, 1783.67, "britain"), (1783.67, None, "free")]),
            P("canada", "Britain's colonies in Canada in 1775", tlkit.polygonal(_cut(_s(1775, 142), usa).intersection(tlkit.box(-100, 40, -50, 62))), [(1775, None, "britain")]),
            P("north", "The north of New Spain, then of Mexico", north, [(1775, 1821.74, "spain"), (1821.74, None, "free")]),
            P("argentina", "Argentina, without Patagonia", tlkit.polygonal(_s(1826, 1268).intersection(_c("ARG"))), [(1775, 1816.52, "spain"), (1816.52, None, "free")]),
            P("chile", "Chile, without Patagonia", tlkit.polygonal(_s(1826, 1180).intersection(_c("CHL"))), [(1775, 1818.12, "spain"), (1818.12, None, "free")])]


ROUTES = {
    "sanmartin": route([(-68.8, -32.9), (-70.1, -32.6), (-70.65, -33.4)], [(1817.0, 1), (1817.15, 3)], "#ffffff", "San Martín", kind="arrow", to=1830),
    "sanmartin2": route([(-71.6, -33.0), (-74.0, -25.0), (-76.6, -13.8)], [(1820.6, 1), (1820.75, 3)], "#ffffff", "San Martín", kind="arrow", sea=True, to=1830),
    "bolivar": route([(-67.5, 7.6), (-71.0, 6.4), (-72.9, 5.7), (-74.1, 4.7)], [(1819.4, 1), (1819.62, 4)], "#ffe066", "Bolívar", kind="arrow", to=1830),
    "bolivar2": route([(-74.1, 4.7), (-77.3, 1.2), (-78.5, -0.2), (-79.0, -8.1), (-76.0, -11.0), (-74.2, -13.1)], [(1822.0, 1), (1822.4, 3), (1824.94, 6)], "#ffe066", "Bolívar", kind="arrow", to=1830),
}

V = tlkit.view
V_ALL = V(-122, -50, -34, 48)
V_USA = V(-96, 24, -60, 48)
V_CAR = V(-100, 5, -58, 34)
V_S = V(-84, -42, -44, 13)
STOPS = [
    stop(1775.3, "In 1775 European kings claim most of the Americas. People there pay taxes to rulers across an ocean, with little say.", V_ALL,
         [("city", -71.06, 42.36, "Boston"), ("city", -99.13, 19.43, "Mexico City"), ("city", -77.04, -12.05, "Lima")]),
    stop(1783.7, "Thirteen British colonies declare independence in 1776 and, with French help, win a long war. Britain accepts it in 1783.", V_USA,
         [("star", -75.16, 39.95, "Philadelphia"), ("battle", -76.51, 37.24, "Yorktown")]),
    stop(1804, "In Saint-Domingue enslaved people rise up in 1791, and beat France. In 1804 it becomes Haiti: the first country founded by people who had freed themselves.", V_CAR,
         [("star", -72.69, 19.45, "Gonaïves")]),
    stop(1810.75, "In 1808 Napoleon seizes Spain's king, and Spanish America asks whom it should obey. Buenos Aires, Caracas and the priest Miguel Hidalgo's Mexico rise up.", V_ALL,
         [("star", -100.93, 21.16, "Dolores"), ("star", -66.9, 10.5, "Caracas"), ("star", -58.38, -34.6, "Buenos Aires")]),
    stop(1818.15, "José de San Martín leads an army over the Andes in 1817, and frees Chile.", V_S, [("star", -70.65, -33.45, "Santiago")]),
    stop(1819.7, "Simón Bolívar crosses the Andes farther north in 1819, and frees New Granada, now Colombia.", V_S, [("battle", -73.4, 5.45, "Boyacá"), ("star", -74.08, 4.6, "Bogotá")]),
    stop(1821.95, "In 1821 Venezuela, Mexico and Central America are free, and San Martín declares Peru independent.", V_ALL,
         [("battle", -68.2, 10.0, "Carabobo"), ("star", -99.13, 19.43, "Mexico City"), ("star", -77.04, -12.05, "Lima")]),
    stop(1822.7, "Brazil's ruler Pedro, son of Portugal's king, declares it independent on 7 September 1822 and becomes its emperor.", V_S, [("star", -46.6, -23.6, "Ipiranga")]),
    stop(1825.7, "At Ayacucho in December 1824 Spain loses its last big army in South America. Upper Peru becomes Bolivia, named after Bolívar.", V_S,
         [("battle", -74.2, -13.1, "Ayacucho")]),
    stop(1831, "Bolívar's Gran Colombia breaks up into Colombia, Venezuela and Ecuador. For many people little changes: slavery goes on, and Native land is taken.", V_ALL),
    stop(1898.97, "Cuba fights Spain from 1895. The United States joins in 1898 and beats Spain, but then rules Cuba itself, and takes Puerto Rico.", V_CAR,
         [("battle", -75.82, 20.02, "Santiago de Cuba")]),
    stop(1902.4, "Cuba becomes independent in 1902. The islands and coasts still in one colour stay colonies for now: most are free after 1960.", V_CAR, [("star", -82.38, 23.13, "Havana")]),
]
