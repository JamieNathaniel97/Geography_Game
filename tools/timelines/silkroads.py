"""The Silk Roads and spice routes, 200 BC to 1500 (Timelines.md, "C. World stories", 9): a story on the time machine's map.

Routes: drawn by hand through the main towns, by land, and round the coasts, by sea; approximate, as there were many roads. States: Cliopatria.

Facts: English Wikipedia, in my own words: "Silk Road", "Zhang Qian", "Incense trade route", "Spice trade", "Sogdia", "Smuggling of silkworm eggs into the Byzantine Empire", "Pax
Mongolica", "Marco Polo", "Ibn Battuta" (about 117,000 km), "Black Death", "Vasco da Gama".
"""
import functools

import chinalands
import tlkit
from worldstory import cells, route, states, stop

TITLE = "The Silk Roads and spice routes"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = -200, 1500
CREDIT = "Borders: Cliopatria (CC BY 4.0). Routes drawn by hand; approximate."
NOTE = "The main roads only, and roughly: there were many."

HOLDERS = {
    "china": {"n": "China (Han, then Tang)", "short": "China", "col": "#c0504a"},
    "rome": {"n": "Rome, later Byzantium", "short": "Rome", "col": "#8e62b8"},
    "persia": {"n": "Parthian Persia", "short": "Parthia", "col": "#c07a3a", "years": "247 BC to AD 224"},
    "kushan": {"n": "Kushan Empire", "short": "Kushans", "col": "#4c9a8b", "years": "1st to 3rd centuries"},
    "caliphate": {"n": "Abbasid Caliphate", "short": "Abbasids", "col": "#3f9e63", "years": "750–1258", "cap": "Baghdad"},
    "mongol": {"n": "Mongol empires", "short": "Mongols", "col": "#5a7fb8", "years": "13th and 14th centuries"},
}


@functools.cache
def pieces():
    return cells([
        (-130, {"china": states((531, -126))}),
        (100, {"china": states((531, 100)), "rome": states((1254, 100)), "persia": states((1048, 100)), "kushan": states((840, 110))}),
        (552, {"rome": states((362, 552))}),
        (750, {"china": chinalands.tang(745), "caliphate": tlkit.polygonal(states((43, 760)).intersection(tlkit.box(5, 8, 80, 47))), "rome": states((154, 750))}),
        (1275, {"mongol": chinalands.mongol(1275)}),
        (1346, {}),
    ], HOLDERS, tol=0.08, tiny=0.6)


LAND, SEA, SPICE = "#f0b429", "#4fb3e8", "#e8743b"
XIAN, DUNHUANG, KASHGAR, SAMARKAND = (108.9, 34.3), (94.7, 40.1), (76.0, 39.5), (66.97, 39.65)
ROUTES = {
    "zhang": route([XIAN, (103.8, 36.1), (100.4, 38.9), DUNHUANG, (89.2, 42.9), (83.0, 41.7), KASHGAR, (71.8, 40.4), SAMARKAND, (66.9, 36.8)], [(-138, 1), (-129, 10)], LAND, "Roads by land", kind="arrow", slim=True, dot=True),
    "north": route([XIAN, (103.8, 36.1), (100.4, 38.9), DUNHUANG, (89.2, 42.9), (83.0, 41.7), KASHGAR, (71.8, 40.4), SAMARKAND, (62.2, 37.7), (58.8, 36.2), (51.4, 35.6), (48.5, 34.8), (44.6, 33.1), (40.7, 34.7), (38.3, 34.6), (36.2, 36.2)],
                   [(60, 1), (100, 16)], LAND, "Roads by land", kind="line"),
    "south": route([DUNHUANG, (88.2, 39.0), (79.9, 37.1), KASHGAR, (71.5, 36.7), (66.9, 36.8), (62.2, 37.7)], [(60, 1), (100, 7)], LAND, kind="line"),
    "india": route([(66.9, 36.8), (69.2, 34.5), (72.8, 33.7), (77.7, 27.5), (75.8, 23.2), (73.0, 21.7)], [(60, 1), (100, 6)], LAND, kind="line"),
    "incense": route([(48.3, 14.6), (45.3, 15.4), (44.2, 17.5), (39.6, 24.5), (37.9, 26.6), (35.4, 30.3), (34.4, 31.5)], [(-200, 7)], SPICE, "Incense and spices", kind="line", to=600),
    "roman": route([(35.6, 23.9), (38.5, 19.0), (43.2, 12.5), (51.8, 12.2), (62.0, 14.0), (75.8, 10.2)], [(0, 1), (100, 6)], SEA, "Ways by sea"),
    "gulf": route([(48.6, 29.8), (56.8, 26.4), (66.6, 24.6), (72.4, 21.0), (75.4, 11.0), (79.6, 6.2), (95.0, 6.2), (100.8, 3.2), (103.7, 1.1), (107.0, 6.0), (109.8, 13.0), (113.6, 21.8)], [(500, 1), (750, 12)], SEA, "Ways by sea"),
    "moluccas": route([(127.2, 0.6), (125.0, -4.0), (118.0, -6.4), (112.6, -6.6), (106.4, -4.4), (103.7, 1.1)], [(500, 1), (750, 6)], SPICE, "Incense and spices"),
    "venice": route([(30.0, 31.5), (24.5, 34.4), (19.0, 38.0), (18.0, 42.0), (12.7, 45.1)], [(1000, 1), (1275, 5)], SPICE, "Incense and spices"),
    "redsea": route([(75.4, 11.0), (62.0, 14.0), (51.8, 12.2), (43.2, 12.5), (38.5, 19.0), (32.6, 29.7)], [(1000, 1), (1275, 6)], SPICE),
    "steppe": route([(116.4, 39.9), (111.7, 40.8), (102.8, 47.2), (87.0, 46.5), (80.0, 44.0), (71.4, 42.9), (61.0, 42.0), (47.5, 47.2), (39.4, 47.2)], [(1240, 1), (1275, 9)], LAND, kind="line"),
    "gama": route([(-9.6, 38.6), (-24.0, 15.2), (-24.0, -12.0), (-12.0, -31.0), (18.0, -36.0), (32.4, -30.0), (41.4, -15.0), (40.6, -3.4), (52.0, 3.0), (75.4, 11.0)], [(1497.5, 1), (1498.4, 10)], "#3f9e63", "Portugal's way, 1498"),
}

V = tlkit.view
V_CHN = V(60, 22, 125, 50)
V_ALL = V(10, -8, 125, 52)
STOPS = [
    stop(-200, "Long before the Silk Roads, camels carry incense from southern Arabia to the Mediterranean, for temples and tombs.", V(28, 10, 60, 36), [("city", 35.44, 30.33, "Petra"), ("city", 45.34, 15.43, "Marib")]),
    stop(-129, "In 138 BC China's emperor sends Zhang Qian west to find allies. He comes back with news of rich lands and fine horses. Trade follows.", V_CHN, [("capital", 108.9, 34.3, "Chang'an")]),
    stop(100, "By AD 100 silk goes west to Rome, and glass, gold and wool come east. Few people go all the way: goods pass from trader to trader.", V_ALL,
         [("city", 108.9, 34.3, "Chang'an"), ("city", 36.2, 36.2, "Antioch")]),
    stop(140, "Roman ships use the monsoon winds to cross to India in weeks, for pepper. Buddhism travels the roads to China.", V(28, 2, 95, 42), [("city", 76.2, 10.2, "Muziris"), ("city", 94.8, 40.04, "Dunhuang")]),
    stop(552.5, "For centuries only China knows how to make silk. In about 552 monks smuggle silkworm eggs to Constantinople.", V_ALL, [("capital", 28.95, 41.01, "Constantinople")]),
    stop(750.5, "Sogdian merchants from Samarkand trade right across Asia. Ships link Baghdad's empire with Tang China, and with the islands where cloves grow.", V_ALL,
         [("city", 66.97, 39.65, "Samarkand"), ("city", 113.26, 23.13, "Guangzhou"), ("city", 127.4, 0.8, "Spice Islands")]),
    stop(1275.5, "The Mongols rule most of the roads, and keep them safe. Marco Polo travels from Venice to China. Venice grows rich on spices.", V_ALL,
         [("city", 12.33, 45.44, "Venice"), ("capital", 116.4, 39.9, "Khanbaliq (Beijing)")]),
    stop(1346.5, "Ibn Battuta, from Morocco, travels about 117,000 km. The plague probably travels these roads too, and the Mongol empires break up.", V_ALL, [("city", -5.81, 35.77, "Tangier")]),
    stop(1498.5, "In 1498 the Portuguese reach India by sea. More and more goods go by ship, and many of the old caravan towns fade.", V(-28, -38, 88, 45), [("city", 75.78, 11.25, "Calicut")]),
]
