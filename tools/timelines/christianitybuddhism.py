"""Christianity and Buddhism spreading, 450 BC to 2020 (Timelines.md, "C. World stories", 7): a story on the time machine's map.

Shapes: soft areas drawn by hand round the places and with the old states' and today's countries' outlines (Cliopatria, the app's world map): very
approximate. A colour shows where a faith was widespread, not that everybody held it. The last moment: the countries where most people belong to it
(Pew's figures for 2020), and Tibet.

Facts: English Wikipedia, in my own words: "History of Buddhism", "Silk Road transmission of Buddhism", "Buddhism by country", "History of Christianity", "Edict of Milan",
"Christianization of Armenia", "Christianity by country", "Kalinga War".
"""
import functools

import isles
import tlkit
from worldstory import cells, discs, states, stop

TITLE = "Christianity and Buddhism spreading"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = -450, 2020
CREDIT = "Drawn by hand from Cliopatria (CC BY 4.0) and the app's world map; very approximate."
NOTE = "Very approximate: a colour means a faith was widespread, not that everyone held it."

HOLDERS = {
    "buddhist": {"n": "Buddhism, roughly", "short": "Buddhism", "col": "#e39a2d", "soft": True, "years": "since the 5th century BC"},
    "christian": {"n": "Christianity, roughly", "short": "Christianity", "col": "#4f7fd0", "soft": True, "years": "since the 1st century"},
}


@functools.cache
def _c(*a3):
    return tlkit.union(*[tlkit.country(x) for x in a3])


def _near(*spots):
    """Land round places: (lon, lat, how many degrees round it), ..."""
    return tlkit.union(*[discs([(x, y)], r) for x, y, r in spots])


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian balearics rugen", "own": {**isles.all_of("aegean", (313, None, "christian")), **isles.all_of("ionian kythira", (380, None, "christian")), **isles.all_of("balearics", (400, 902.9, "christian"), (1229.99, None, "christian")),
                                                        "rugen": [(1168.45, None, "christian")]}}


@functools.cache
def pieces():
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    # Buddhism
    maurya = states((924, -240))
    b = {-430: _near((85.0, 24.7, 1.8), (83.0, 25.4, 1.6), (85.1, 25.6, 1.5))}
    b[-240] = tlkit.union(maurya, _c("LKA"))
    b[150] = tlkit.union(b[-240], _near((69, 34.5, 3), (67, 37.5, 2.5), (72.5, 34.5, 3), (76, 39.5, 1.8), (80, 37.2, 1.6), (83, 41.6, 1.6), (89.2, 42.8, 1.6), (94.7, 40.1, 1.6), (112.5, 34.6, 1.8)))
    south = _near((96, 19, 4), (105, 12.5, 3), (100.5, 15, 3))
    east = tlkit.polygonal(_c("CHN").intersection(tlkit.union(tlkit.box(103, 21, 123, 41), _near((103.8, 36.1, 3), (98, 39.5, 2.5), (94.7, 40.1, 2)))))
    b[550] = tlkit.union(b[150], east, _c("KOR", "PRK"), south, _near((135.8, 34.6, 1.6), (104.8, -2.9, 1.6)))
    b[800] = tlkit.union(b[550], tlkit.polygonal(_c("CHN").intersection(tlkit.box(78, 27, 103, 37))), _c("JPN"), _near((110.2, -7.6, 1.8), (102, -1.5, 3)))
    b[1100] = tlkit.union(east, tlkit.polygonal(_c("CHN").intersection(tlkit.box(78, 27, 103, 43))), _c("KOR", "PRK", "JPN", "LKA", "MMR", "THA", "KHM", "NPL", "BTN", "VNM"), _near((87, 24.5, 3.2), (102, -1.5, 3), (110.2, -7.6, 1.8)))
    b[1250] = cut(tlkit.union(b[1100], _c("LAO")), _near((87, 24.0, 3.2)), _c("IND", "BGD", "IDN"))
    b[1600] = tlkit.union(cut(b[1250], tlkit.box(73, 37.5, 92, 50)), _c("MNG"))
    b[2020] = tlkit.union(_c("THA", "KHM", "MMR", "BTN", "LKA", "LAO", "MNG"), tlkit.polygonal(_c("CHN").intersection(tlkit.box(78, 27, 100, 36))))
    # Christianity
    c = {60: _near((35.2, 31.8, 1.3), (36.2, 36.0, 1.3), (36.3, 33.5, 1.0), (27.6, 37.9, 1.4), (22.9, 38.0, 1.1), (24.0, 41.0, 0.9), (12.5, 41.9, 1.0), (32.5, 37.8, 1.3))}
    c[150] = tlkit.union(c[60], _near((30.5, 31, 1.6), (30, 39, 3), (35, 34, 2), (4.8, 45.7, 0.9), (10.2, 36.6, 1.1), (39, 37.2, 1.5), (14.3, 40.9, 1)))
    c[313] = tlkit.union(c[150], tlkit.polygonal(_c("TUR").buffer(0)), _c("ARM"), _near((31, 28.5, 2.6), (32, 25.8, 1.6), (36, 33.5, 3), (9, 36, 3), (22.5, 39.5, 2.6), (13.5, 41.5, 2.2), (-5, 37.6, 1.8), (5, 44, 1.6), (44, 36, 2), (6.5, 49.7, 1)))
    rome = tlkit.polygonal(states((1254, 390)).intersection(tlkit.box(-12, 23, 48, 56)))
    abroad = _near((38.7, 14.1, 2.2), (44, 35, 3), (76.4, 10, 1.3))
    c[500] = tlkit.union(rome, _c("ARM", "GEO", "IRL"), abroad)
    muslim = tlkit.union(_c("MAR", "DZA", "TUN", "LBY"), tlkit.box(-10, 35, 4.2, 41.6).intersection(_c("ESP", "PRT")))
    west = _c("GBR", "IRL", "FRA", "BEL", "NLD", "LUX", "DEU", "CHE", "AUT", "ITA", "SVN", "HRV")
    c[800] = tlkit.union(cut(c[500], muslim), west, _c("ETH", "ERI"), _near((32, 17, 3)))
    slav = _c("POL", "CZE", "SVK", "HUN", "ROU", "BGR", "SRB", "BIH", "MNE", "MKD", "GRC", "ALB", "XKX", "DNK", "SWE", "ISL", "UKR", "BLR", "MDA")
    slav = tlkit.union(slav, tlkit.polygonal(_c("NOR").intersection(tlkit.box(2, 55, 35, 73))))  # (without Svalbard and Jan Mayen, where nobody lived)
    c[1100] = tlkit.union(c[800], slav, tlkit.box(27, 50, 45, 61).intersection(_c("RUS")))
    east_end = tlkit.union(_c("TUR", "SYR", "IRQ", "JOR", "ISR", "PSE", "EGY", "SAU", "SDN"))
    c[1250] = tlkit.union(cut(c[1100], tlkit.union(_c("SYR", "IRQ", "JOR", "SAU", "EGY", "TUR"))), _near((31, 27.5, 1.2), (35.8, 34, 0.8)), _c("ESP", "PRT", "FIN", "LVA", "EST"))
    europe = tlkit.union(west, slav, _c("ESP", "PRT", "FIN", "LVA", "EST", "LTU", "ARM", "GEO", "ETH", "CYP"), tlkit.box(27, 45, 60, 68).intersection(_c("RUS")))
    america = tlkit.union(_c("MEX", "GTM", "HND", "SLV", "NIC", "CRI", "PAN", "CUB", "DOM", "HTI", "ECU"), tlkit.polygonal(_c("PER", "BOL", "COL", "CHL").intersection(tlkit.box(-82, -34, -64, 12)).difference(tlkit.box(-73.5, -12, -50, 3))))
    c[1560] = tlkit.union(europe, america, _near((-38.5, -11, 3), (-43.5, -21.5, 2.5), (14.5, -6, 2)))
    c[1600] = tlkit.union(c[1560], tlkit.polygonal(_c("PHL").intersection(tlkit.box(116, 9.4, 127, 20))))  # (Luzon and the Visayas; Mindanao and Sulu stayed apart)
    many = "USA CAN GRL MEX GTM HND SLV NIC CRI PAN CUB DOM HTI JAM ECU PER BOL COL CHL ARG PRY BRA VEN GUY SUR TTO BHS PHL PNG FJI SLB VUT AUS NZL TLS ZAF NAM BWA ZMB ZWE MOZ MWI AGO COD COG GAB CMR CAF UGA KEN RWA BDI TZA GHA TGO LBR LSO SWZ SSD GNQ MDG RUS NLD GBR NOR"
    now = [x for x in many.split() if x not in ("GRL",)]
    c[2020] = tlkit.union(cut(europe, _c("CZE", "EST", "ALB", "XKX", "BIH")), _c(*now), _c("T-304", "T-630", "T-France overseas", "T-540", "T-238"))
    ys = [-430, -240, 60, 150, 313, 500, 550, 800, 1100, 1250, 1560, 1600, 2020]
    at = lambda t, y: next((t[k] for k in sorted(t, reverse=True) if k <= y), None)
    out = []
    for y in ys:
        m = {"buddhist": at(b, y), "christian": at(c, y)}
        out.append((y, {k: g for k, g in m.items() if g is not None}))
    return cells(out, HOLDERS, tol=0.35, tiny=0.8, coast=False)


V = tlkit.view
V_IND = V(64, 4, 94, 38)
V_MED = V(-10, 26, 48, 54)
V_ASIA = V(62, -10, 146, 48)
V_OLD = V(-12, 0, 125, 62)
STOPS = [
    stop(-430, "Siddhartha Gautama, the Buddha, teaches in northern India in about the 5th century BC. His followers live as monks and nuns.", V_IND, [("star", 84.99, 24.7, "Bodh Gaya")]),
    stop(-240, "The emperor Ashoka turns to Buddhism after a terrible war, and sends teachers across India and to Sri Lanka.", V_IND, [("capital", 85.14, 25.61, "Pataliputra"), ("battle", 85.8, 20.2, "Kalinga")]),
    stop(60, "Jesus is crucified in Jerusalem in about AD 30. Followers such as Paul carry the new faith round the eastern Mediterranean, and to Rome.", V_MED,
         [("star", 35.24, 31.78, "Jerusalem"), ("city", 12.5, 41.9, "Rome")]),
    stop(150, "Merchants and monks bring Buddhism along the Silk Road to China.", V_ASIA, [("city", 112.45, 34.62, "Luoyang"), ("city", 72.8, 33.75, "Taxila")]),
    stop(313.5, "Armenia is one of the first Christian kingdoms. In 313 Rome's emperors stop persecuting Christians. In 380 theirs is the empire's official religion.", V_MED,
         [("city", 44.3, 40.16, "Vagharshapat"), ("city", 9.19, 45.46, "Milan")]),
    stop(500, "Christianity has reached Ireland, Ethiopia, Persia and the south of India.", V(-12, 2, 82, 58), [("city", 38.72, 14.13, "Aksum")]),
    stop(552.5, "Buddhism reaches Japan from Korea in the 6th century. It's also growing in Southeast Asia.", V_ASIA, [("city", 135.8, 34.6, "Nara")]),
    stop(800, "Tibet turns to Buddhism, and on Java the huge temple of Borobudur is begun. Christian missionaries work among Saxons and Slavs.", V_ASIA,
         [("city", 91.1, 29.65, "Lhasa"), ("city", 110.2, -7.6, "Borobudur")]),
    stop(1100, "Kyiv's ruler is baptised in 988, and the Norse turn Christian too. In 1054 the churches of Rome and Constantinople split.", V(-22, 28, 48, 66),
         [("city", 30.52, 50.45, "Kyiv"), ("city", 28.95, 41.01, "Constantinople")]),
    stop(1250, "Buddhism has all but gone from India, where it began. In Syria and Egypt, once mostly Christian, more and more people are Muslims.", V_OLD),
    stop(1560, "Spain and Portugal take Christianity to the Americas, with conquest.", V(-120, -40, -20, 55),
         [("city", -99.13, 19.43, "Mexico City")]),
    stop(1600, "Spain takes Christianity to the Philippines too. Mongolia turns to Tibet's Buddhism, and in 1578 one of its rulers gives the Dalai Lama his title.", V(84, -2, 132, 52),
         [("city", 120.98, 14.6, "Manila"), ("city", 91.1, 29.65, "Lhasa")]),
    stop(2020, "Today about 2.3 billion people are Christians and about 320 million are Buddhists. The colours show the countries where they're most of the people.", V_OLD),
]
