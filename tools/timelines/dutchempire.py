"""The Dutch Empire, 1602–1975 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: the Netherlands, Suriname, Curaçao, Aruba and western New Guinea from the world map; Cliopatria's Dutch East India Company, Dutch East Indies,
New Netherland (with Dutch Brazil), Dutch Cape Colony, Ceylon and Gold Coast (states 338, 339, 989, 336, 337, 340).

Facts: English Wikipedia, in my own words: "Dutch colonial empire", "Dutch East India Company" (1602–1799), "Dutch conquest of the Banda Islands"
(1621: 2,800 killed and 1,700 enslaved in the massacre), "Dutch West India Company". Slave ships: about 550,000 people, by the estimates of
slavevoyages.org. The apology of 2022: the Dutch prime minister, for extreme violence in 1945–1949.
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Dutch Empire, 1602–1975"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["netherlands-empire"]
MIN, MAX = 1602, 1976
CREDIT = _CREDIT
NOTE = "Borders are approximate. Small ports and islands are drawn larger than they are."

HOLDERS = {
    "dutch": {"n": "Dutch Empire", "short": "Netherlands", "col": colour(338), "years": "1602–1975", "cap": "Amsterdam and The Hague; Batavia in Asia",
        "note": "At first run by two companies, with their own ships, soldiers and money."},
    "japan": {"n": "Occupied by Japan", "short": "Japan", "col": "#c96a6a", "years": "1942–1945"},
    "indonesia": {"n": "Indonesia", "short": "Indonesia", "col": "#7fae6a", "years": "independent from 1945 (the Netherlands agreed in 1949)", "cap": "Jakarta"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    within = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    C = tlkit.country
    dots = lambda *p: tlkit.union(*[shapely.Point(x, y).buffer(0.4) for x, y in p])
    HOME, SUR = C("NLD"), C("SUR")
    ANT = dots((-68.9, 12.2), (-70.0, 12.5), (-68.3, 12.2), (-63.1, 18.0), (-63.0, 17.5))
    NNG = within(C("IDN"), 130.8, -9.5, 141.1, 0.3)
    asia = lambda y, no: within(s(y, no), 90, -13, 142, 8)
    return cells([
        (1602, {"dutch": tlkit.union(HOME, dots((106.2, -6.0)))}),
        (1621, {"dutch": tlkit.union(HOME, s(1628, 338), s(1628, 989), dots((129.9, -4.5)))}),
        (1640, {"dutch": tlkit.union(HOME, s(1641, 338), s(1643, 989), ANT, dots((-1.4, 5.3)))}),
        (1652, {"dutch": tlkit.union(HOME, s(1654, 338), s(1650, 989), s(1654, 336), s(1654, 340), ANT, dots((129.9, 32.75), (102.25, 2.2)))}),
        (1667, {"dutch": tlkit.union(HOME, s(1675, 338), s(1675, 336), s(1675, 337), s(1675, 340), ANT, SUR, dots((129.9, 32.75), (102.25, 2.2)))}),
        (1780, {"dutch": tlkit.union(HOME, s(1789, 338), s(1789, 336), s(1789, 337), s(1789, 340), ANT, SUR, dots((129.9, 32.75), (102.25, 2.2)))}),
        (1816, {"dutch": tlkit.union(HOME, asia(1826, 339), s(1826, 340), ANT, SUR)}),
        (1860, {"dutch": tlkit.union(HOME, asia(1861, 339), s(1861, 340), ANT, SUR)}),
        (1914, {"dutch": tlkit.union(HOME, asia(1914, 339), ANT, SUR)}),
        (1942, {"dutch": tlkit.union(ANT, SUR), "japan": asia(1914, 339)}),
        (1949, {"dutch": tlkit.union(HOME, ANT, SUR, NNG), "indonesia": cut(asia(1914, 339), NNG)}),
        (1962, {"dutch": tlkit.union(HOME, ANT, SUR), "indonesia": asia(1914, 339)}),
        (1975, {"dutch": tlkit.union(HOME, ANT), "indonesia": asia(1914, 339)}),
    ], HOLDERS, tol=0.05, tiny=0.02, clip="50")


V = tlkit.view
V_OLD = V(-6, -36, 138, 54)
V_ASIA = V(76, -14, 142, 36)
V_IND = V(94, -12, 142, 9)
V_ATL = V(-78, -14, 14, 54)
STOPS = [
    stop(1602, "Dutch merchants join up in 1602 to buy spices in Asia. Their East India Company is the first with shares that anyone can buy and sell.", V_OLD,
         [("capital", 4.9, 52.37, "Amsterdam"), ("city", 106.15, -6.03, "Banten")]),
    stop(1621, "Only the Banda Islands grow nutmeg. In 1621 the company kills, enslaves or drives out almost all their people, to have it for itself.", V_IND,
         [("battle", 129.9, -4.53, "Banda Islands"), ("capital", 106.83, -6.17, "Batavia")]),
    stop(1640, "A second company takes north-east Brazil's sugar coast from Portugal, until 1654. It ships enslaved Africans there to work.", V_ATL,
         [("city", -34.88, -8.05, "Recife"), ("city", -1.35, 5.08, "Elmina")]),
    stop(1652, "From 1641, for 200 years, the Dutch are the only Europeans who may trade with Japan. In 1652 they start a station for their ships at the Cape.", V_OLD,
         [("city", 18.42, -33.92, "Cape Town"), ("city", 129.87, 32.75, "Nagasaki")]),
    stop(1667, "After a war with England it lets New Amsterdam, now New York, go, and keeps Suriname. Dutch ships carry about 550,000 enslaved Africans in all.", V_ATL,
         [("city", -74.01, 40.7, "New York"), ("city", -55.17, 5.85, "Paramaribo"), ("city", -1.35, 5.08, "Elmina")]),
    stop(1780, "War with Britain in 1780, debts and theft by its own staff ruin the company. In 1799 it closes, and the state takes over.", V_OLD,
         [("capital", 106.83, -6.17, "Batavia")]),
    stop(1816, "Britain takes most colonies in Napoleon's time. It gives Java back in 1816, but keeps the Cape and Ceylon.", V_OLD,
         [("city", 18.42, -33.92, "Cape Town"), ("city", 79.86, 6.93, "Colombo")]),
    stop(1860, "From 1830 farmers on Java have to grow coffee and sugar for the state. It pays for Dutch railways, while some villages starve.", V_IND,
         [("capital", 106.83, -6.17, "Batavia")]),
    stop(1914, "It takes 40 years of war, from 1873, to conquer Aceh. By 1914 the Dutch rule almost all of today's Indonesia.", V_IND,
         [("battle", 95.32, 5.55, "Aceh")]),
    stop(1942, "In 1942 Japan takes the islands in three months. Millions of Indonesians suffer hunger and forced labour.", V_ASIA,
         [("battle", 112.7, -6.0, "Java Sea")]),
    stop(1949, "Indonesia declares independence in 1945. The Dutch fight it for four years, then give in. In 2022 they said sorry for their extreme violence.", V_IND,
         [("star", 106.83, -6.17, "Jakarta"), ("city", 140.7, -2.5, "Hollandia")]),
    stop(1975, "Suriname is independent in 1975. Six Caribbean islands, such as Aruba and Curaçao, are still part of the kingdom.", V_ATL,
         [("star", -55.17, 5.85, "Paramaribo"), ("city", -68.93, 12.11, "Curaçao")]),
]
