"""The Dutch Empire, 1602–1975 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: from 1816 today's countries and Indonesia's provinces, in the years when the Dutch took them (tools/colonies.py: Cliopatria's Dutch East Indies, 339, leaves out West
Sumatra). Before, Cliopatria's Dutch East India Company, New Netherland (with Dutch Brazil), Dutch Cape Colony and Gold Coast (states 338, 989, 336, 340), with
the company's ports as dots, the western plain of Taiwan, and Ceylon without the kingdom of Kandy, which stayed free.

Facts: English Wikipedia, in my own words: "Dutch colonial empire", "Dutch East India Company" (1602–1799), "Dutch conquest of the Banda Islands"
(1621: 2,800 killed and 1,700 enslaved in the massacre), "Dutch West India Company". Slave ships: about 550,000 people, by the estimates of
slavevoyages.org. The apology of 2022: the Dutch prime minister, for extreme violence in 1945–1949.
"""
import functools

import shapely

import tlkit
from colonies import held, land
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


# islands beside a post, or on a coast the Dutch only claimed then: Amakusa by Nagasaki, Lembata, Pantar and Alor by Timor, Buton and Muna, Misool; and Penghu,
# where the Dutch had a fort only in 1622–1624
ISLANDS = {(98.1, -1.9, 99.4, 0.1): (98.9, -1.4), (99.4, -3.6, 100.6, -1.9): (98.9, -1.4), (129.9, 32.1, 130.5, 32.65): None, (122.95, -8.7, 125.2, -8.05): None, (122.2, -5.9, 123.3, -4.2): None, (129.5, -2.3, 130.6, -1.6): None, (119.2, 23.1, 119.9, 23.9): None}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    within = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    C = tlkit.country
    dots = lambda *p, r=0.4: tlkit.union(*[shapely.Point(x, y).buffer(r) for x, y in p])
    HOME, IDN = C("NLD"), C("IDN")
    ANT = land("T-533 T-531 T-534 T-Caribbean_Netherlands")
    NNG = land("IDN:Papua+Papua_Barat")
    BATAVIA, AMBON, BANDA, TERNATE, PULICAT, MALACCA, DEJIMA, GALLE, ELMINA = (106.8, -6.3), (128.2, -3.65), (129.9, -4.5), (127.5, 0.8), (80.2, 13.4), (102.25, 2.2), (129.9, 32.75), (80.3, 6.3), (-1.35, 5.2)
    spice = tlkit.union(dots(BATAVIA, AMBON, BANDA, TERNATE), dots(PULICAT, r=0.25))
    formosa = tlkit.polygonal(C("TWN").intersection(shapely.Polygon([(119.8, 22.3), (120.7, 22.3), (120.75, 23.6), (121.05, 24.6), (121.7, 25.0), (121.5, 25.4), (119.8, 24)])))
    ceylon = land("LKA -@kandy")
    guiana, surinam = within(s(1643, 989), -61, 4, -56, 9), within(C("SUR"), -58, 4.8, -53, 7)
    america = lambda y: within(s(y, 989), -80, 38, -70, 44)  # (New Netherland)
    brazil = tlkit.union(within(s(1643, 989), -42, -12, -34, 0))  # (São Luís, further west, was taken only in November 1641)
    gold = tlkit.polygonal(C("GHA").intersection(tlkit.box(-3.2, 4.5, -1.25, 5.3)))  # (the Dutch Gold Coast, from Axim to Elmina, until 1872; Cliopatria also gives it Lagos)
    java = lambda y: within(s(y, 338), 90, -13, 142, 8)
    return cells([
        (1602, {"dutch": tlkit.union(HOME, dots((106.2, -6.0)))}),
        (1621, {"dutch": tlkit.union(HOME, spice, dots((-58.5, 6.7)))}),
        (1640, {"dutch": tlkit.union(HOME, spice, brazil, america(1643), guiana, dots(ELMINA, (120.2, 23.0), GALLE), dots((-17.4, 14.67), r=0.3), C("MUS"), ANT)}),
        (1652, {"dutch": tlkit.union(HOME, spice, america(1650), guiana, dots(ELMINA, DEJIMA, MALACCA, GALLE, (-35.1, -8.1), (-35.1, -7.1), (-35.4, -5.8)), dots((79.85, 7.25), r=0.2), formosa, C("MUS"), ANT, s(1654, 336))}),
        (1667, {"dutch": tlkit.union(HOME, spice, java(1675), guiana, surinam, dots(ELMINA, DEJIMA, MALACCA, (100.4, -0.9), (124.9, 1.4), (76.3, 10.0)), land("@makassar"), ceylon, C("MUS"), ANT, s(1675, 336))}),
        (1780, {"dutch": tlkit.union(HOME, spice, java(1789), guiana, surinam, dots(ELMINA, DEJIMA, MALACCA, (100.4, -0.9), (124.9, 1.4), (76.3, 10.0), (123.7, -10.2)), land("@makassar"), ceylon, ANT, s(1789, 336))}),
        (1816, {"dutch": tlkit.union(HOME, held("netherlands", 1816.7), gold, dots(DEJIMA))}),  # (its trading post at Nagasaki lasted until 1860)
        (1860, {"dutch": tlkit.union(HOME, held("netherlands", 1860.5), gold)}),
        (1914, {"dutch": tlkit.union(HOME, held("netherlands", 1914.5))}),
        (1942, {"dutch": tlkit.union(ANT, C("SUR")), "japan": IDN}),
        (1949, {"dutch": tlkit.union(HOME, ANT, C("SUR"), NNG), "indonesia": cut(IDN, NNG)}),
        (1962, {"dutch": tlkit.union(HOME, ANT, C("SUR")), "indonesia": IDN}),
        (1975, {"dutch": tlkit.union(HOME, ANT), "indonesia": IDN}),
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
