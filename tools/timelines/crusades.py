"""The Crusades, 1095–1291 (Timelines.md, "C. World stories", 14): a story on the time machine's map.

Shapes: Cliopatria, and tools/medieval.py for the crusader states and the Muslim rulers round them. Only the crusades to the eastern Mediterranean; those in Spain, the Baltic and southern France are not shown.

Facts: English Wikipedia, in my own words: "First Crusade", "Rhineland massacres", "Siege of Jerusalem (1099)", "Second Crusade", "Zengi", "Saladin", "Battle of Hattin", "Third Crusade", "Fourth
Crusade", "Sixth Crusade", "Seventh Crusade", "Siege of Acre (1291)".
"""
import functools

import medieval
import tlkit
from worldstory import cells, route, stop

TITLE = "The Crusades, 1095–1291"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1095, 1292
CREDIT = "Borders: Cliopatria (CC BY 4.0). Routes drawn by hand; approximate."
NOTE = "Borders and routes are approximate."

HOLDERS = {
    "crusader": {"n": "Crusader states", "short": "Crusader states", "col": "#d8c04a", "years": "1098–1291", "note": "Edessa, Antioch, Tripoli and Jerusalem, and Cyprus from 1192. Most of their people were local Muslims, Christians and Jews."},
    "latin": {"n": "Latin Empire of Constantinople", "short": "Latin Empire", "col": "#a8883a", "years": "1204–1261"},
    "byzantine": {"n": "Byzantine Empire", "short": "Byzantines", "col": "#8e62b8", "cap": "Constantinople (Nicaea, 1204–1261)"},
    "seljuk": {"n": "Seljuk Turks", "short": "Seljuks", "col": "#5b8def", "note": "The Great Seljuks, and the Sultanate of Rum in Anatolia."},
    "fatimid": {"n": "Fatimid Caliphate", "short": "Fatimids", "col": "#4c9a5b", "years": "to 1171", "cap": "Cairo"},
    "zengid": {"n": "Zengid emirs", "short": "Zengids", "col": "#b5713a", "years": "from 1127", "cap": "Mosul and Aleppo"},
    "ayyubid": {"n": "Ayyubid Sultanate", "short": "Ayyubids", "col": "#c0504a", "years": "1171–1260", "cap": "Cairo", "note": "Founded by Saladin, a Kurd from Tikrit."},
    "mamluk": {"n": "Mamluk Sultanate", "short": "Mamluks", "col": "#9a4a6a", "years": "from 1250", "cap": "Cairo"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian", "byz": "byzantine", "latin": "latin"}


# (the coast of the Gaza Strip with the land beside it: the coarse land leaves the strip out)
ISLANDS = {(34.2, 31.2, 34.6, 31.6): (34.72, 31.65)}


@functools.cache
def pieces():
    box = tlkit.box(10, 12, 90, 50)

    def at(y, ref):
        """Who held what at y. The crusaders and the Muslim rulers they fought are tools/medieval.py's; for everyone else ref is the source's year"""
        old = lambda *nos: tlkit.union(*[tlkit.polity(n, ref) for n in nos])
        H = {"crusader": tlkit.union(medieval.crusader(y), old(710)), "latin": old(863), "ayyubid": medieval.ayyubid(y), "mamluk": medieval.mamluk(y), "zengid": medieval.zengid(y),
             "fatimid": medieval.fatimid(y), "byzantine": tlkit.union(medieval.byzantium(ref), old(995)), "seljuk": old(1394, 507, 1306)}
        return {h: tlkit.polygonal(g.intersection(box)) for h, g in H.items() if not g.is_empty}
    def cyprus():
        """1191: as before Richard's landing, but for Cyprus"""
        H, isle = at(1191.4, 1190), tlkit.polygonal(at(1192.7, 1195)["crusader"].intersection(tlkit.box(31.5, 34, 35, 36)))
        return {**H, "crusader": tlkit.union(H["crusader"], isle)}
    moments = [(y, at(max(y, 1095.5), ref)) for y, ref in (
        (1095, 1095), (1098.6, 1095), (1099.55, 1100), (1104.4, 1107), (1110.95, 1115), (1124.6, 1130), (1144.98, 1152), (1150.7, 1152), (1154.4, 1155), (1171.8, 1172), (1174.9, 1180),
        (1183.5, 1185), (1187.8, 1190), (1189.3, 1190), (1192.7, 1195), (1197.8, 1199), (1204.3, 1207), (1229.2, 1230), (1244.7, 1245), (1250.45, 1255), (1261.6, 1265), (1268.4, 1274),
        (1289.4, 1290), (1291.4, 1294))]
    return cells(sorted(moments + [(1191.4, cyprus())], key=lambda m: m[0]), HOLDERS, tol=0.03, tiny=0.02)

ROUTES = {
    "first": route([(3.1, 45.8), (4.85, 45.7), (5.75, 45.2), (6.8, 45.0), (7.65, 45.05), (9.7, 45.05), (11.0, 45.4), (13.3, 45.85), (14.6, 45.35), (16.2, 44.05), (17.6, 43.3), (19.5, 42.1), (19.7, 41.75), (19.65, 41.35), (20.8, 41.1), (22.9, 40.72), (24.4, 41.05), (25.9, 41.05), (27.4, 41.05), (28.9, 41.05), (29.8, 40.8), (29.7, 40.43), (30.5, 39.78), (31.2, 38.35), (32.5, 37.87), (34.05, 37.5), (35.4, 38.6), (36.9, 37.6), (36.2, 36.2), (36.6, 35.6), (36.0, 34.55), (35.55, 33.8), (35.22, 33.0), (34.95, 32.4), (34.9, 31.95), (35.2, 31.8)], [(1096.6, 1), (1097.3, 20), (1098.5, 29), (1099.55, 36)], "#fff0a0", "First Crusade", kind="arrow", slim=True, land=(20,)),
    "second": route([(6.2, 49.1), (8.35, 49.6), (12.1, 49.0), (13.4, 48.6), (16.3, 48.2), (18.7, 47.8), (19.1, 46.8), (20.4, 44.8), (21.9, 43.3), (23.3, 42.7), (24.75, 42.15), (26.55, 41.65), (28.9, 41.05), (29.8, 40.8), (29.5, 40.4), (28.3, 40.15), (27.3, 39.1), (27.25, 38.45), (27.4, 37.95), (29.1, 37.83), (30.7, 36.92), (33.0, 35.9), (35.98, 36.12), (36.3, 35.3), (35.95, 34.5), (35.55, 33.8), (35.15, 32.92), (35.6, 32.85), (36.25, 33.5)], [(1147.3, 1), (1147.8, 13), (1148.2, 23), (1148.6, 29)], "#f2b27a", "Second Crusade", kind="arrow", slim=True, land=(13, 21, 22), dot=True),
    "third": route([(5.4, 43.2), (9.0, 42.8), (12.0, 39.4), (15.7, 38.1), (18.0, 36.0), (27.0, 35.2), (33.0, 34.5), (35.0, 32.9)], [(1190.6, 1), (1191.4, 7), (1191.5, 8)], "#f58f8f", "Third Crusade (Richard)", to=1200),
    "fourth": route([(12.6, 45.2), (15.0, 44.0), (18.4, 41.6), (19.4, 39.4), (21.4, 36.3), (24.4, 37.4), (26.0, 39.9), (28.9, 40.9)], [(1202.8, 1), (1202.9, 2), (1203.5, 8)], "#c8a8f0", "Fourth Crusade", to=1220),
    "seventh": route([(4.2, 43.4), (9.0, 38.0), (18.0, 36.0), (32.8, 34.5), (31.9, 31.6)], [(1248.6, 1), (1249.45, 5)], "#a8d8f0", "Seventh Crusade", to=1250),
}

V = tlkit.view
V_ALL = V(4, 28, 48, 50)
V_LEV = V(24, 27, 46, 42.5)
V_MARCH = V(1, 28, 45, 51)  # a crusade's whole way there
STOPS = [
    stop(1095.95, "In 1095 Pope Urban II calls on Christians to help Byzantium against the Turks and to take Jerusalem, which Muslims have ruled for over 400 years.", V_ALL,
         [("city", 3.09, 45.78, "Clermont"), ("city", 35.24, 31.78, "Jerusalem")]),
    stop(1096.6, "Tens of thousands set out. In the Rhineland, some of the first bands murder whole Jewish communities.", V_ALL, [("battle", 8.27, 50.0, "Mainz")]),
    stop(1098.6, "The armies cross Europe and Anatolia. In 1098 they take Edessa, and then Antioch, after a siege of more than seven months.", V_MARCH,
         [("city", 38.79, 37.16, "Edessa"), ("battle", 36.16, 36.2, "Antioch")]),
    stop(1099.6, "In July 1099 the crusaders take Jerusalem, and kill thousands of Muslims and Jews. They set up four states of their own.", V_LEV, [("battle", 35.24, 31.78, "Jerusalem"), ("city", 36.16, 36.2, "Antioch")]),
    stop(1148.25, "In 1144 the emir Zengi takes Edessa. The kings of France and Germany lead a second crusade.", V_MARCH, [("battle", 38.79, 37.16, "Edessa")]),
    stop(1148.7, "It fails. In July 1148 the crusaders attack Damascus, and give up within a week.", V_LEV, [("battle", 36.3, 33.51, "Damascus")]),
    stop(1187.85, "Saladin unites Egypt and Syria. In 1187 he destroys the crusaders' army at Hattin and takes Jerusalem, without a massacre this time.", V_LEV,
         [("battle", 35.44, 32.8, "Hattin"), ("city", 35.24, 31.78, "Jerusalem")]),
    stop(1191.45, "The rulers of England, France and Germany set out on a third crusade. In 1191 Richard of England takes Cyprus on his way.", V_MARCH, [("battle", 33.05, 34.68, "Cyprus")]),
    stop(1192.75, "Richard takes back Acre and the coast, not Jerusalem. He and Saladin agree that pilgrims may visit it.", V_LEV, [("battle", 35.07, 32.92, "Acre"), ("treaty", 34.75, 32.05, "Jaffa")]),
    stop(1204.35, "The Fourth Crusade never gets to the Holy Land. In 1204 it loots Constantinople, the greatest Christian city, and splits up the Byzantine Empire.", V_ALL,
         [("battle", 28.95, 41.01, "Constantinople")]),
    stop(1229.3, "In 1229 the emperor Frederick II gets Jerusalem back by talking, not fighting. It's lost again in 1244.", V_LEV, [("treaty", 35.24, 31.78, "Jerusalem")]),
    stop(1249.5, "Louis IX of France sails to attack Egypt. In June 1249 he takes Damietta.", V_MARCH, [("battle", 31.81, 31.42, "Damietta")]),
    stop(1250.5, "In 1250 Louis is beaten and taken prisoner. The Mamluks, slave soldiers, seize power in Egypt.", V_LEV, [("battle", 31.38, 31.04, "Mansura"), ("capital", 31.25, 30.03, "Cairo")]),
    stop(1291.5, "In 1291 the Mamluks take Acre, the crusaders' last big city. After almost 200 years their states are gone from the mainland.", V_LEV, [("battle", 35.07, 32.92, "Acre")]),
]
