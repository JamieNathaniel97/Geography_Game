"""The Black Death, 1346–1353 (Timelines.md, "C. World stories", 8): a story on the time machine's map.

Shapes: where the plague had come by each moment, drawn by hand with soft edges from the places and dates in the articles: very approximate. Places it is thought to have
mostly spared (much of Poland, Milan) are left lighter only where the articles say so. Its earlier path through Asia is disputed and is left out.

Facts: English Wikipedia, in my own words: "Black Death", "Black Death migration", "Siege of Caffa", "Persecution of Jews during the Black Death".
"""
import functools

import shapely

import tlkit
from worldstory import cells, discs, route, stop

TITLE = "The Black Death, 1346–1353"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1346, 1354
CREDIT = "Drawn by hand from dated reports; very approximate."
NOTE = "Very approximate: where the plague had come by each moment."

HOLDERS = {
    "plague": {"n": "Reached by the plague, roughly", "short": "Reached by the plague", "col": "#a4508b", "soft": True, "years": "1346–1353",
               "note": "Bubonic plague, a disease carried by fleas and rats and, in some forms, passed between people. Nobody then knew its cause."},
}


@functools.cache
def _c(*a3):
    return tlkit.union(*[tlkit.country(x) for x in a3])


def _near(*spots):
    """Land round places: (lon, lat, how many degrees round it), ..."""
    return tlkit.union(*[discs([(x, y)], r) for x, y, r in spots])


@functools.cache
def pieces():
    from shapely.geometry import Polygon
    g = {}
    g[1346.8] = _near((48, 46.3, 2.4), (47, 48.5, 2), (39.4, 47.2, 1.6), (35.4, 45.1, 1.6), (44, 45, 2.4))
    g[1347.9] = tlkit.union(g[1346.8], _near((29, 41, 1.8), (26.5, 39.5, 1.5), (39.7, 41, 1), (23, 38.5, 1.3), (25, 35.2, 1.2), (14.5, 37.6, 1.6), (15.8, 38.6, 0.8), (5.4, 43.4, 0.8), (8.9, 44.4, 0.6), (30, 31.1, 1), (33, 35, 1), (9, 40, 1.2), (9, 42.2, 0.7), (18.1, 42.7, 0.5)))
    italy = tlkit.polygonal(_c("ITA").difference(discs([(9.2, 45.5)], 0.9)))
    g[1348.45] = tlkit.union(g[1347.9], italy, _near((3.5, 44, 2.2), (0.8, 44.5, 1.6), (2.3, 48.8, 0.8), (2.2, 41.5, 1.3), (-0.4, 39.5, 1.1), (2.8, 39.6, 0.8), (16.5, 43.5, 1.3), (31, 29.8, 1.6), (34.8, 32, 1.2), (36.2, 34, 1.4), (10.2, 36.6, 1.3), (22.5, 39, 2)))
    f = _c("FRA")
    g[1348.95] = tlkit.union(g[1348.45], tlkit.polygonal(f.difference(tlkit.box(3.2, 49.6, 9, 52))), tlkit.polygonal(_c("ESP").difference(tlkit.box(-10, 40, -4, 44))), _near((-1.5, 51, 1.7), (0, 51.5, 1), (-6.3, 53.3, 0.8), (7.5, 47, 1.5), (13, 47.3, 1.8), (16, 45.5, 1.6), (31.5, 27, 2.2), (37, 36, 1.6), (5, 36.3, 2), (-1, 35, 1.6), (43, 36.3, 1.2), (20, 41.5, 1.6)))
    g[1349.8] = tlkit.union(g[1348.95], f, _c("ESP", "PRT", "CHE", "AUT", "HUN", "HRV", "SVN", "BIH", "SRB", "ALB", "GRC", "TUR", "TUN", "LBN", "ISR", "PSE", "IRL", "NLD", "LUX"),
                            tlkit.polygonal(_c("GBR").difference(tlkit.box(-9, 55.6, 0, 61))), tlkit.box(5, 47, 11.6, 52.6).intersection(_c("DEU")), tlkit.box(4, 58, 12.5, 64).intersection(_c("NOR")), _near((39.8, 21.4, 1), (44.4, 33.3, 1.4), (-6, 34, 2.5), (9.5, 55.8, 1.2), (45, 14, 1)))
    g[1350.9] = tlkit.union(g[1349.8], _c("GBR", "DEU", "DNK", "BEL"), tlkit.polygonal(_c("NOR").intersection(tlkit.box(2, 55, 35, 73))), tlkit.box(10, 55, 19, 61.5).intersection(_c("SWE")), _near((19.5, 54.2, 1.6), (18.3, 57.5, 0.6)))
    g[1353.5] = tlkit.union(g[1350.9], _c("LVA", "EST"), _near((28.4, 57.8, 1.6), (31.3, 58.5, 2), (37.6, 55.8, 2.2), (32, 54.8, 1.8), (30.5, 50.5, 2), (24, 55.3, 1.4), (34.5, 57, 1.8)))
    return cells([(y, {"plague": x}) for y, x in g.items()], HOLDERS, tol=0.12, tiny=0.4, coast=False)


ROUTES = {
    "genoese": route([(35.4, 44.9), (29.2, 41.3), (26.0, 40.0), (25.2, 37.4), (22.0, 36.0), (15.7, 38.1)], [(1347.3, 1), (1347.8, 6)], "#f0b429", "Genoese ships, 1347"),
    "west": route([(15.7, 38.1), (12.0, 38.6), (8.4, 43.9), (5.3, 43.2)], [(1347.8, 1), (1347.89, 4)], "#f0b429"),
    "alexandria": route([(26.0, 37.0), (29.9, 31.4)], [(1347.6, 1), (1347.85, 2)], "#f0b429"),
    "england": route([(-1.0, 44.8), (-5.8, 48.6), (-2.4, 50.5)], [(1348.4, 1), (1348.6, 3)], "#f0b429"),
    "norway": route([(0.6, 51.5), (3.0, 55.0), (5.0, 60.3)], [(1349.2, 1), (1349.7, 3)], "#f0b429"),
}

V = tlkit.view
V_BLACK = V(18, 34, 52, 52)
V_MED = V(-6, 28, 44, 50)
V_EU = V(-11, 33, 44, 64)
STOPS = [
    stop(1346.85, "In 1346 plague is killing people near the Caspian and Black Seas. A Mongol army besieging the port of Caffa carries it there.", V_BLACK, [("battle", 35.4, 45.03, "Caffa")]),
    stop(1347.92, "Ships bring it to Constantinople, and in October 1347 to Sicily. By the end of the year it's in Marseille and Alexandria.", V_MED,
         [("city", 15.55, 38.19, "Messina"), ("city", 28.95, 41.01, "Constantinople"), ("city", 29.92, 31.2, "Alexandria")]),
    stop(1348.5, "In 1348 it sweeps through Italy, France and Spain, Egypt and Syria. Fever and swellings kill most who catch it, often within eight days.", V_MED,
         [("city", 11.25, 43.77, "Florence"), ("city", 31.25, 30.03, "Cairo")]),
    stop(1348.97, "It crosses to England in the summer. Doctors have no cure, and nobody knows that fleas and rats carry it.", V_EU, [("city", -0.12, 51.5, "London"), ("city", 2.35, 48.86, "Paris")]),
    stop(1349.85, "Frightened people look for someone to blame. Mobs murder Jewish people in hundreds of towns, though Jews die of the plague too.", V_EU,
         [("battle", 7.75, 48.58, "Strasbourg"), ("battle", 11.03, 50.98, "Erfurt"), ("city", 5.32, 60.39, "Bergen")]),
    stop(1350.95, "By the end of 1350 it has crossed Germany and reached Scotland and Sweden. Some places, among them Milan and much of Poland, lose fewer people.", V_EU,
         [("city", 9.19, 45.46, "Milan")]),
    stop(1353.6, "In 1353 it reaches Moscow. Up to 50 million people have died in Europe, North Africa and the Middle East: 30 to 60% of Europeans.", V_EU, [("city", 37.62, 55.75, "Moscow")]),
    stop(1353.95, "It comes back many times in the next centuries. With so few workers left, many who survive can ask for better pay.", V_EU),
]
