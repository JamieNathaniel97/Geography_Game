"""The Crusades, 1095–1291 (Timelines.md, "C. World stories", 14): a story on the time machine's map.

Shapes: Cliopatria. Only the crusades to the eastern Mediterranean; those in Spain, the Baltic and southern France are not shown.

Facts: English Wikipedia, in my own words: "First Crusade", "Rhineland massacres", "Siege of Jerusalem (1099)", "Second Crusade", "Zengi", "Saladin", "Battle of Hattin", "Third Crusade", "Fourth
Crusade", "Sixth Crusade", "Seventh Crusade", "Siege of Acre (1291)".
"""
import functools

import tlkit
from worldstory import cells, route, states, stop

TITLE = "The Crusades, 1095–1291"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1095, 1292
CREDIT = "Borders: Cliopatria (CC BY 4.0). Routes drawn by hand; approximate."
NOTE = "Borders and routes are approximate."

HOLDERS = {
    "crusader": {"n": "Crusader states", "short": "Crusader states", "col": "#d8c04a", "years": "1098–1291", "note": "Edessa, Antioch, Tripoli and Jerusalem, and Cyprus from 1192. Most of their people were local Muslims, Christians and Jews."},
    "latin": {"n": "Latin Empire of Constantinople", "short": "Latin Empire", "col": "#a8883a", "years": "1204–1261"},
    "byzantine": {"n": "Byzantine Empire", "short": "Byzantines", "col": "#8e62b8", "cap": "Constantinople (Nicaea, 1204–1261)"},
    "seljuk": {"n": "Seljuk Turks", "short": "Seljuks", "col": "#4c9a8b", "note": "The Great Seljuks, and the Sultanate of Rum in Anatolia."},
    "fatimid": {"n": "Fatimid Caliphate", "short": "Fatimids", "col": "#4c9a5b", "years": "to 1171", "cap": "Cairo"},
    "zengid": {"n": "Zengid emirs", "short": "Zengids", "col": "#b5713a", "years": "from 1127", "cap": "Mosul and Aleppo"},
    "ayyubid": {"n": "Ayyubid Sultanate", "short": "Ayyubids", "col": "#c0504a", "years": "1171–1250", "cap": "Cairo", "note": "Founded by Saladin, a Kurd from Tikrit."},
    "mamluk": {"n": "Mamluk Sultanate", "short": "Mamluks", "col": "#9a4a6a", "years": "from 1250", "cap": "Cairo"},
}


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
    box = tlkit.box(10, 14, 62, 50)
    def at(y):
        H = {}
        for h, nos in (("crusader", (227, 246, 749, 1082, 710)), ("latin", (863,)), ("ayyubid", (94,)), ("mamluk", (911, 912)), ("zengid", (1579,)), ("fatimid", (404,)), ("byzantine", (154, 995)), ("seljuk", (1394, 507, 1306))):
            g = tlkit.union(*[tlkit.polity(n, y) for n in nos])
            if not g.is_empty:
                H[h] = tlkit.polygonal(g.intersection(box))
        return H
    y1187 = at(1190)
    return cells([(1095, at(1095)), (1099.5, at(1100)), (1144.95, at(1152)), (1174.5, at(1180)), (1187.8, y1187), (1192.7, at(1195)), (1204.3, at(1207)), (1229.2, at(1230)), (1250.4, at(1255)), (1261.6, at(1265)), (1291.4, {**at(1294)})],
                 HOLDERS, tol=0.05, tiny=0.3)


ROUTES = {
    "first": route([(3.1, 45.8), (11.0, 45.4), (17.0, 44.0), (20.5, 41.3), (28.9, 41.0), (29.7, 40.4), (32.5, 37.9), (36.2, 36.2), (35.5, 34.0), (35.2, 31.8)], [(1096.6, 1), (1097.3, 5), (1099.55, 10)], "#fff0a0", "First Crusade", kind="arrow", to=1140),
    "second": route([(6.2, 49.1), (12.1, 49.0), (20.5, 44.8), (28.9, 41.0), (30.5, 36.8), (36.0, 36.1), (36.3, 33.5)], [(1147.3, 1), (1147.8, 4), (1148.6, 7)], "#f2b27a", "Second Crusade", kind="arrow", to=1180),
    "third": route([(5.4, 43.2), (9.0, 42.8), (12.0, 39.4), (15.7, 38.1), (18.0, 36.0), (27.0, 35.2), (33.0, 34.5), (35.0, 32.9)], [(1190.6, 1), (1191.5, 8)], "#f58f8f", "Third Crusade (Richard)", to=1200),
    "fourth": route([(12.6, 45.2), (15.0, 44.0), (18.4, 41.6), (19.4, 39.4), (21.4, 36.3), (24.4, 37.4), (26.0, 39.9), (28.9, 40.9)], [(1202.8, 1), (1202.9, 2), (1203.5, 8)], "#c8a8f0", "Fourth Crusade", to=1220),
    "seventh": route([(4.2, 43.4), (9.0, 38.0), (18.0, 36.0), (32.8, 34.5), (31.9, 31.6)], [(1248.6, 1), (1249.5, 5)], "#a8d8f0", "Seventh Crusade", to=1255),
}

V = tlkit.view
V_ALL = V(4, 28, 48, 50)
V_LEV = V(24, 27, 46, 42.5)
STOPS = [
    stop(1095.95, "In 1095 Pope Urban II calls on Christians to help Byzantium against the Turks and to take Jerusalem, which Muslims have ruled for over 400 years.", V_ALL,
         [("city", 3.09, 45.78, "Clermont"), ("city", 35.24, 31.78, "Jerusalem")]),
    stop(1096.6, "Tens of thousands set out. In the Rhineland, some of the first bands murder whole Jewish communities.", V_ALL, [("battle", 8.27, 50.0, "Mainz")]),
    stop(1099.6, "In July 1099 the crusaders take Jerusalem, and kill thousands of Muslims and Jews. They set up four states of their own.", V_LEV, [("battle", 35.24, 31.78, "Jerusalem"), ("city", 36.16, 36.2, "Antioch")]),
    stop(1148.7, "In 1144 the emir Zengi takes Edessa. Two kings lead a second crusade. It fails outside Damascus.", V_LEV, [("battle", 38.79, 37.16, "Edessa"), ("battle", 36.3, 33.51, "Damascus")]),
    stop(1187.85, "Saladin unites Egypt and Syria. In 1187 he destroys the crusaders' army at Hattin and takes Jerusalem, without a massacre this time.", V_LEV,
         [("battle", 35.44, 32.8, "Hattin"), ("city", 35.24, 31.78, "Jerusalem")]),
    stop(1192.75, "Richard of England takes back Acre and the coast, not Jerusalem. He and Saladin agree that pilgrims may visit it.", V_ALL, [("battle", 35.07, 32.92, "Acre"), ("treaty", 34.75, 32.05, "Jaffa")]),
    stop(1204.35, "The Fourth Crusade never gets to the Holy Land. In 1204 it loots Constantinople, the greatest Christian city, and splits up the Byzantine Empire.", V_ALL,
         [("battle", 28.95, 41.01, "Constantinople")]),
    stop(1229.3, "In 1229 the emperor Frederick II gets Jerusalem back by talking, not fighting. It's lost again in 1244.", V_LEV, [("treaty", 35.24, 31.78, "Jerusalem")]),
    stop(1250.5, "Louis IX of France attacks Egypt and is taken prisoner in 1250. The Mamluks, slave soldiers, seize power there.", V_LEV, [("battle", 31.38, 31.04, "Mansura"), ("capital", 31.25, 30.03, "Cairo")]),
    stop(1291.5, "In 1291 the Mamluks take Acre, the crusaders' last big city. After almost 200 years their states are gone from the mainland.", V_LEV, [("battle", 35.07, 32.92, "Acre")]),
]
