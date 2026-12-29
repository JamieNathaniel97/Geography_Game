"""The Hundred Years' War, 1337–1453 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines, year by year.

Shapes: the kingdom of France of 1337 from Cliopatria, with the English king's lands in it. What each side held is by hand, from the maps of the treaties and the towns that changed hands; approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Hundred Years' War", "Battle of Sluys" (24 June 1340), "Battle of Crécy" (26 August 1346), "Siege of Calais (1346–1347)", "Battle of Poitiers" (19 September 1356), "Treaty of Brétigny" (1360), "Bertrand du Guesclin", "Battle of Agincourt" (25 October 1415), "Treaty of Troyes" (21 May 1420),
"Joan of Arc" (Orléans, 8 May 1429; Reims, 17 July 1429; burnt on 30 May 1431, aged about 19), "Battle of Formigny" (15 April 1450), "Battle of Castillon" (17 July 1453), "Black Death".
"""
import functools

import shapely

import tlkit
from timelines.ukireland import nations
from warstory import War, arrow, both, c, clio, cut, ship, soft, spans, spot, stop

TITLE = "The Hundred Years' War, 1337–1453"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "hundred-years"
MIN, MAX = 1337, 1454
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Sluys", "Crécy", "Poitiers", "Agincourt", "Castillon", "Formigny"}

W = War(e={"n": "The King of England", "by": "the English", "short": "King of England", "col": "#c0564c", "taken": False, "note": "England's kings also held land in France, as dukes of Guyenne, ever since Henry II married its duchess in 1152. From 1340 they called themselves kings of France too."},
        f={"n": "The King of France", "by": "the French", "short": "King of France", "col": "#4a78c8", "taken": False},
        others={"b": {"n": "The Duke of Burgundy", "short": "Duke of Burgundy", "col": "#8a63b8", "note": "A cousin of the French king, and nearly as rich. On England's side from 1419 to 1435."}})
HOLDERS = W.HOLDERS
P = shapely.Polygon
GUY = P([(-2.5, 43.2), (-0.9, 43.3), (-0.4, 43.8), (0.1, 44.4), (0.1, 44.9), (-0.5, 45.4), (-1.4, 45.6)])
PON = P([(1.4, 50.05), (2.0, 50.05), (2.1, 50.35), (1.5, 50.45)])
CAL = spot(1.95, 50.92, 0.26, 0.6)
AQ60 = P([(-2.6, 43.2), (-0.6, 42.7), (0.5, 42.7), (0.6, 43.3), (1.3, 43.7), (2.6, 43.75), (3.0, 44.4), (2.3, 45.0), (2.4, 45.9), (1.4, 46.5), (0.5, 47.0), (-0.9, 47.1), (-2.4, 46.9)])
BOR = P([(-2.5, 43.2), (-1.1, 43.4), (-0.6, 43.9), (-0.2, 44.5), (0.0, 44.85), (-0.6, 45.3), (-1.4, 45.5)])
NOR = P([(-2.2, 49.9), (-1.6, 48.5), (0.0, 48.35), (0.9, 48.6), (1.6, 48.95), (1.7, 49.6), (1.4, 50.2), (0, 50.1)])
NOR17 = P([(0.0, 49.7), (0.4, 49.35), (0.6, 49.55), (0.3, 49.75)])
N29 = P([(-2.2, 49.9), (-1.6, 48.4), (-0.7, 47.95), (0.5, 47.75), (1.6, 47.72), (1.75, 47.95), (2.05, 47.92), (2.2, 47.7), (3.0, 47.7), (4.0, 47.9), (5.1, 48.3), (5.0, 49.6), (3.5, 49.9), (2.2, 49.9), (1.6, 50.1)])
N30 = P([(-2.2, 49.9), (-1.6, 48.4), (-0.7, 48.0), (0.7, 48.0), (1.7, 48.2), (2.5, 48.35), (2.9, 48.7), (2.6, 49.2), (1.7, 49.7), (1.6, 50.1)])
BURG = P([(1.6, 50.75), (2.0, 49.95), (3.3, 49.75), (4.3, 50.3), (4.4, 51.6), (2.3, 51.5)])
BURS = P([(3.3, 47.7), (3.8, 46.7), (4.2, 46.2), (5.0, 46.3), (5.6, 47.2), (5.4, 48.0), (4.4, 48.0)])


@functools.cache
def war():
    U = tlkit.union
    N = nations()
    en = U(N["N-ENG"], N["N-WAL"])
    fr = both(cut(U(clio(1337, 26), clio(1337, 25)), en.buffer(0.15)), tlkit.box(-5.5, 42.2, 8.3, 51.6))
    fr = U(fr, both(c("FRA"), P([(3.5, 43.0), (3.5, 48.5), (5.6, 48.5), (5.6, 43.0)])))
    fr = cut(fr, P([(4.85, 43.2), (4.65, 43.9), (4.8, 44.8), (4.85, 45.75), (4.9, 46.3), (5.3, 46.9), (5.5, 47.3), (5.7, 47.9), (8.5, 47.9), (8.5, 42.5), (5.0, 42.5)]))  # (east of the Rhône and the Saône: not yet the king's)
    fr = U(fr, both(c("FRA"), P([(-2.2, 49.8), (-1.5, 48.5), (3.0, 49.0), (3.3, 49.9), (3.1, 50.2), (3.15, 50.8), (2.4, 51.2), (1.4, 51.0)])))  # (Artois and Picardy, which the source leaves out)
    fr = both(cut(tlkit.polygonal(fr.buffer(0.06).buffer(-0.06)), en.buffer(0.02)), tlkit.land())
    W.home("e", en)
    W.home("f", fr)
    T = lambda s, g, a, b: W.take(s, both(fr, g), a, b)
    T("b", U(BURG, BURS), 1419.8, 1454)
    for g, a, b in ((U(GUY, PON), 1337, 1346.6), (U(GUY, PON), 1346.6, 1347.6), (U(GUY, PON, CAL), 1347.6, 1360.4), (U(AQ60, PON, CAL), 1360.4, 1369.5), (U(BOR, CAL), 1369.5, 1415.7), (U(BOR, CAL, NOR17), 1415.7, 1417.7), (U(BOR, CAL, NOR, P([(1.6, 48.4), (3.0, 48.4), (3.2, 49.3), (1.6, 49.4)])), 1420.3, 1424.7),
                    (U(BOR, CAL, N29), 1424.7, 1429.5), (U(BOR, CAL, N30), 1429.5, 1436.3), (U(BOR, CAL, NOR), 1436.3, 1449.7), (U(BOR, CAL, spot(-1.1, 49.25, 0.6, 0.7)), 1449.7, 1450.6), (U(BOR, CAL), 1450.6, 1451.5), (U(spot(-0.4, 44.85, 0.55, 0.7), CAL), 1452.8, 1453.8), (CAL, 1453.8, None)):
        T("e", g, a, b)
    return W


V = tlkit.view
V_ALL, V_N, V_MID, V_SW = V(-6.2, 42.4, 6.6, 54.6), V(-3.6, 47.4, 5.0, 52.6), V(-3.2, 45.6, 6.2, 51.4), V(-3.4, 42.6, 5.4, 48.6)
B = "battle"
LON, PAR, BOR_, CAL_ = ("capital", -0.12, 51.51, "London"), ("capital", 2.35, 48.86, "Paris"), ("city", -0.58, 44.84, "Bordeaux"), ("city", 1.86, 50.95, "Calais")
STOPS = [
    stop(1337.4, "England's king, Edward III, is also a duke in France, and has a claim to its throne. In 1337 the French king, Philip VI, takes the duchy away. The war will go on, with breaks, for 116 years.", V_ALL,
         [LON, PAR, BOR_]),
    stop(1340.48, "On 24 June 1340 Edward's ships trap the French fleet at Sluys, and destroy it. From now on most of the war will be fought in France.", V_N,
         [(B, 3.35, 51.35, "Sluys"), LON, PAR]),
    stop(1346.65, "At Crécy, on 26 August 1346, his archers, with longbows as tall as a man, shoot down France's knights. In 1347 he takes the port of Calais.", V_N,
         [(B, 1.9, 50.25, "Crécy"), CAL_, PAR]),
    stop(1348.8, "Then something worse comes. The Black Death, a plague, kills a third or more of the people in both countries, in two years. The war stops, for a while.", V_ALL,
         [LON, PAR, BOR_]),
    stop(1356.72, "In 1356 Edward's son, the Black Prince, burns his way through France. On 19 September, near Poitiers, he beats a larger army, and catches the king of France himself, John II.", V_SW,
         [(B, 0.4, 46.55, "Poitiers"), BOR_]),
    stop(1360.8, "To get its king back, France promises three million gold coins, and about a third of its land. But the money can't all be paid, and John dies in London.", V_ALL,
         [LON, PAR, BOR_, CAL_]),
    stop(1380.0, "The next king, Charles V, is careful. His general, Bertrand du Guesclin, avoids big battles, and wins nearly all of it back, castle by castle.", V_ALL,
         [PAR, BOR_, CAL_]),
    stop(1415.82, "France's king goes mad, and its dukes fight each other. Henry V of England sees his chance. On 25 October 1415, in the mud of Agincourt, his small, hungry army kills thousands of knights.", V_N,
         [(B, 2.14, 50.46, "Agincourt"), CAL_, PAR]),
    stop(1420.4, "He takes Normandy, and the Duke of Burgundy joins him. In 1420, at Troyes, the mad king makes Henry his heir. But Henry dies in 1422, and leaves both crowns to a baby.", V_MID,
         [("treaty", 4.08, 48.3, "Troyes"), PAR, ("city", 1.1, 49.44, "Rouen")]),
    stop(1429.35, "By 1429 the English besiege Orléans, the gate to the south. A farmer's daughter of about 17, Joan of Arc, says that God has sent her. She leads soldiers in, and in nine days the siege is over.", V_MID,
         [(B, 1.91, 47.9, "Orléans"), PAR]),
    stop(1429.55, "She takes the king's son to Reims, through enemy land, to be crowned Charles VII. In 1430 Burgundians catch her, and sell her to the English, who have her burnt in Rouen, in 1431.", V_MID,
         [("city", 4.03, 49.26, "Reims"), ("city", 1.1, 49.44, "Rouen"), PAR]),
    stop(1450.3, "But now France is winning. Burgundy changes sides in 1435, and Paris opens its gates in 1436. Charles pays a regular army, with cannons, and by 1450 Normandy is his.", V_MID,
         [(B, -0.9, 49.33, "Formigny"), PAR, ("city", 1.1, 49.44, "Rouen")]),
    stop(1453.54, "The last battle is at Castillon, on 17 July 1453. The English run straight at some 300 French guns. Bordeaux, English for 300 years, is France's.", V_SW,
         [(B, -0.04, 44.85, "Castillon"), BOR_]),
    stop(1453.95, "Only Calais is left, until 1558. The two peoples now think of themselves as English and French. And in England the lords who came home will soon fight each other.", V_ALL,
         [LON, PAR, CAL_]),
]
OFF_FRONT |= {"Orléans"}
BRIEFS = """
A duke and a king
Sluys
Crécy, and Calais
The Black Death
A king is caught
A third of France
Castle by castle
Agincourt
King of both
Joan of Arc
Reims, and Rouen
Paris and Normandy
Castillon
Two countries
"""
MOMENTS = [s["y"] for s in STOPS]
RED, BLUE = "#ffc4b8", "#c3d3f2"
ROUTES = {
    "sl": ship(RED, (1.4, 51.75), (2.2, 51.55), (3.1, 51.42), at=1340.48), "cr": arrow(RED, (-1.25, 49.55), (0.2, 49.15), (1.6, 49.0), (1.85, 50.1), at=1346.65), "po": arrow(RED, (-0.4, 45.0), (1.2, 46.2), (1.3, 47.3), (0.5, 46.75), at=1356.72),
    "ag": arrow(RED, (0.2, 49.5), (1.3, 49.95), (2.4, 49.95), (2.2, 50.36), at=1415.82), "jo": arrow(BLUE, (0.3, 47.2), (1.1, 47.5), (1.8, 47.82), at=1429.35), "re": arrow(BLUE, (2.6, 47.7), (3.6, 48.0), (4.05, 48.5), (4.05, 49.15), at=1429.55),
    "fo": arrow(BLUE, (0.6, 48.4), (-0.3, 48.9), (-0.82, 49.25), at=1450.3), "ca": arrow(BLUE, (0.9, 45.4), (0.5, 45.1), (0.05, 44.92), at=1453.54),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.015, tiny=0.01)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if y < 1453.8], 1453.8), pairs=("ef",), least=0.4, slim=0.02, within=tlkit.box(-2.5, 42.6, 5.5, 51.2))
