"""Independence of the Americas, 1775–1902 (Timelines.md, "C. World stories", 11): a story on the time machine's map.

Shapes: today's countries (data/story-world.json), with the land that became the United States in the pieces it came in (tools/usalands.py): the United States of 1783, Louisiana, Florida, and New
Spain's north, from Texas to California; Canada's colonies of 1775 by its provinces of today; and Argentina and Chile without Patagonia, which belonged to its own peoples until the 1880s, from
Cliopatria. Canada is a lighter shade from 1867, when it began to govern itself. A country turns green when it was free of its old ruler in fact, not when it first declared it: Mexico in 1821, not 1810; Peru in 1824.

Facts: English Wikipedia, in my own words: "American Revolutionary War", "Treaty of Paris (1783)", "Haitian Revolution", "Spanish American wars of independence", "Simón Bolívar", "José de San Martín",
"Mexican War of Independence", "Independence of Brazil", "Gran Colombia", "Federal Republic of Central America", "Cuban War of Independence",
"Spanish–American War".
"""
import functools

import shapely

import tlkit
from usalands import canada_south, lands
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
    "dutch": {"n": "Ruled by the Netherlands", "short": "Netherlands", "col": "#b9a04a"},
    "usa": {"n": "Under the United States", "short": "Under the USA", "col": "#7d5fb2"},
    "dominion": {"n": "Canada: governing itself, under Britain's crown", "short": "Canada, self-governing", "col": "#c8506e", "light": True, "years": "from 1867"},
}


def _until(holder, **when):
    return {c: [(1775, y, holder), (y, None, "free")] for c, y in when.items()}


ISO = merge(
    _until("spain", MEX=1821.74, GTM=1821.71, HND=1821.71, SLV=1821.71, NIC=1821.71, CRI=1821.71, PAN=1821.9, COL=1819.6, VEN=1821.48, ECU=1822.4, PER=1824.94, BOL=1825.6, PRY=1811.37),
    _until("portugal", BRA=1822.68), _until("france", HTI=1804.0),
    {"DOM": [(1775, 1795.55, "spain"), (1795.55, 1809.52, "france"), (1809.52, 1821.92, "spain"), (1821.92, 1861.2, "free"), (1861.2, 1865.52, "spain"), (1865.52, None, "free")], "URY": [(1775, 1817, "spain"), (1817, 1822.68, "portugal"), (1822.68, None, "free")],
     "CUB": [(1775, 1898.95, "spain"), (1898.95, 1902.38, "usa"), (1902.38, None, "free")], "T-630": [(1775, 1898.95, "spain"), (1898.95, None, "usa")]},
    {"GUY": [(1775, 1803, "dutch"), (1803, None, "britain")], "SUR": [(1775, 1799.6, "dutch"), (1799.6, 1816.15, "britain"), (1816.15, None, "dutch")],
     "LCA": [(1775, 1803, "france"), (1803, None, "britain")]},
    whole("britain", "JAM BHS BRB BLZ GRD VCT DMA ATG KNA T-660 T-500 T-092 T-136 T-796 T-060", 1775), whole("britain", "T-238", 1833),
    whole("dutch", ["T-533", "T-531", "T-534", "T-Caribbean Netherlands"], 1775), whole("france", "T-663", 1775),
    {"T-652": [(1775, 1784.5, "france"), (1878.2, None, "france")]},  # (St Barthélemy, Sweden's in between)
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
    L = lands(0.06)
    P = lambda i, n, g, held, clip="110": tlkit.piece(i, n, g, held, clip=clip, tol=0.05 if clip == "110" else 0.01)
    TOBAGO = tlkit.box(-60.95, 11.0, -60.4, 11.45)
    CAN = tlkit.country("CAN")
    old = canada_south()
    # (Newfoundland, with Labrador, stayed a colony of its own until 1949)
    newfoundland = tlkit.polygonal(tlkit.admin1("CAN", ["Newfoundland and Labrador"]))
    island = tlkit.polygonal(newfoundland.intersection(shapely.Polygon([(-60, 46.3), (-60, 47.9), (-57.2, 51.3), (-56.4, 51.62), (-55, 51.9), (-52, 50.5), (-52, 46.3)])))
    argentina, chile = tlkit.polygonal(_s(1826, 1268).intersection(_c("ARG"))), tlkit.polygonal(_s(1826, 1180).intersection(_c("CHL")))
    return [P("usa", "The United States of 1783", L["orig"], [(1775, 1783.67, "britain"), (1783.67, None, "free")]),
            P("louisiana", "Louisiana", L["louisiana"], [(1775, 1803.9, "spain"), (1803.9, None, "free")]),
            P("florida", "Florida", tlkit.union(L["florida"], L["wflorida"]), [(1775, 1783.67, "britain"), (1783.67, 1821.54, "spain"), (1821.54, None, "free")]),
            P("north", "The north of New Spain, then of Mexico", tlkit.union(L["texas"], L["cession"], L["gadsden"]), [(1775, 1821.74, "spain"), (1821.74, None, "free")]),
            P("northwest", "The north-west of the United States", L["oregon"], [(1846.46, None, "free")]),
            P("redriver", "The Red River's basin", L["redriver"], [(1818.8, None, "free")]),
            P("alaska", "Alaska", L["alaska"], [(1867.8, None, "free")]),
            P("canada", "Britain's colonies in Canada in 1775", old, [(1775, 1867.5, "britain"), (1867.5, None, "dominion")]),
            P("canada2", "The rest of Canada", _cut(CAN, old, newfoundland), [(1870.54, None, "dominion")]),
            P("newfoundland", "Newfoundland", island, [(1775, None, "britain")]),
            P("labrador", "Labrador", _cut(newfoundland, island), [(1870.54, None, "britain")]),
            P("argentina", "Argentina, without Patagonia", argentina, [(1775, 1816.52, "spain"), (1816.52, None, "free")]),
            P("chile", "Chile, without Patagonia", chile, [(1775, 1818.12, "spain"), (1818.12, None, "free")]),
            # (the desert that Chile won from Peru and Bolivia in 1879–1883)
            P("atacama", "The desert in the north of today's Chile", _cut(tlkit.admin1("CHL", ["Arica y Parinacota", "Tarapacá", "Antofagasta"]), chile), [(1775, 1824.94, "spain"), (1824.94, None, "free")]),
            P("patagonia", "Patagonia and the Chaco", _cut(_c("ARG", "CHL"), argentina, chile, tlkit.admin1("CHL", ["Arica y Parinacota", "Tarapacá", "Antofagasta"])), [(1885, None, "free")]),
            P("antilles", "French Guiana, Guadeloupe and Martinique", tlkit.polygonal(_c("T-France overseas").intersection(tlkit.box(-65, 0, -50, 19))), [(1775, None, "france")], clip="50"),
            P("trinidad", "Trinidad", _cut(_c("TTO"), TOBAGO), [(1775, 1797.13, "spain"), (1797.13, None, "britain")], clip="50"),
            P("tobago", "Tobago", tlkit.polygonal(_c("TTO").intersection(TOBAGO)), [(1775, 1781.42, "britain"), (1781.42, 1793.3, "france"), (1793.3, None, "britain")], clip="50")]


ROUTES = {
    "sanmartin": route([(-68.8, -32.9), (-70.1, -32.6), (-70.65, -33.4)], [(1817.0, 1), (1817.15, 3)], "#ffffff", "San Martín", kind="arrow", slim=True, dot=True),
    "sanmartin2": route([(-71.6, -33.0), (-74.0, -25.0), (-76.6, -13.8)], [(1820.6, 1), (1820.75, 3)], "#ffffff", "San Martín", kind="arrow", slim=True, dot=True, sea=True),
    "bolivar": route([(-67.5, 7.6), (-71.0, 6.4), (-72.9, 5.7), (-74.1, 4.7)], [(1819.4, 1), (1819.62, 4)], "#ffe066", "Bolívar", kind="arrow", slim=True),
    "bolivar2": route([(-74.1, 4.7), (-77.3, 1.2), (-78.5, -0.2), (-79.0, -8.1), (-76.0, -11.0), (-74.2, -13.1)], [(1822.0, 1), (1822.4, 3), (1824.94, 6)], "#ffe066", "Bolívar", kind="arrow", slim=True, dot=True),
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
    stop(1818.15, "José de San Martín leads an army over the Andes in 1817, and frees Chile.", V(-78, -39, -60, -26), [("star", -70.65, -33.45, "Santiago")]),
    stop(1819.7, "Simón Bolívar crosses the Andes farther north in 1819, and frees New Granada, now Colombia.", V_S, [("battle", -73.4, 5.45, "Boyacá")]),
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
