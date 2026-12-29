"""Caesar's war in Gaul, 58–50 BC (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines, year by year.

Shapes: Gaul as Caesar left it (as far as the Rhine) and Rome's older province in the south by hand, over the app's map; Rome's other lands from Cliopatria (60 BC). How far the Roman armies held the country each year is approximate: they held camps and friends, not a line.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Gallic Wars", "Battle of Bibracte" (58 BC), "Battle of the Sabis" (57 BC), "Battle of Morbihan" (56 BC), "Caesar's Rhine bridges" (55 BC, ten days), "Julius Caesar's invasions of Britain" (55 and 54 BC), "Ambiorix's revolt" (54 to 53 BC), "Siege of Avaricum" (52 BC; about 40,000 people, 800 got away),
"Battle of Gergovia", "Battle of Alesia" (September 52 BC), "Vercingetorix" (killed in 46 BC, after the triumph). A million dead and a million enslaved is Plutarch's figure; modern historians think it too high. Nearly all of it comes from Caesar's own book.
"""
import functools

import shapely

import tlkit
from timelines.ukireland import nations
from warstory import War, arrow, both, c, clio, cut, ship, soft, spans, spot, stop

TITLE = "Caesar's war in Gaul, 58–50 BC"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "gallic"
MIN, MAX = -58, -45
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; Gaul and the front lines by hand, approximate."
NOTE = "The armies held camps and friendly towns, not a line. Fronts are approximate."
OFF_FRONT = {"Bibracte", "Sabis", "Morbihan", "Atuatuca", "Avaricum", "Gergovia", "Alesia"}

W = War(r={"n": "Rome", "by": "Caesar's army", "col": "#c0564c", "note": "Still a republic. Caesar was the governor of its two provinces in the north, with an army of his own to command."},
        g={"n": "The peoples of Gaul", "short": "Gaul", "col": "#4f9a6a", "taken": False, "note": "Some 60 or more peoples, most of them Celts, with towns, coins and roads. They fought each other as well as Rome; several were on Rome's side from the start."},
        others={"b": {"n": "The Britons", "short": "Britons", "col": "#7f95c0"}})
HOLDERS = W.HOLDERS
P = shapely.Polygon
RHINE = P([(-6, 49.5), (-6, 47), (-2.5, 43.45), (-1.75, 43.3), (-0.6, 42.75), (0.7, 42.7), (2.0, 42.4), (3.4, 42.3), (5.0, 42.6), (7.9, 43.5), (7.0, 44.3), (6.8, 45.2), (6.95, 45.95), (7.9, 46.4), (8.8, 46.9), (9.4, 47.5), (8.4, 47.6), (7.58, 47.6), (7.7, 48.3), (8.2, 48.95), (8.4, 49.5),
           (8.15, 49.98), (7.6, 50.35), (7.1, 50.75), (6.8, 51.25), (6.2, 51.75), (5.6, 51.9), (4.0, 51.95), (3, 51.9), (1.55, 51.1), (1.3, 50.6), (-1.0, 50.0)])
PROV = P([(0.9, 42.7), (1.0, 43.4), (1.2, 43.9), (2.4, 43.9), (3.4, 44.2), (4.3, 44.7), (4.75, 45.6), (5.6, 45.95), (6.2, 46.25), (6.9, 46.1), (8, 45), (8, 43), (3, 42)])
Z58 = P([(4.6, 45.6), (3.6, 46.2), (3.4, 47.3), (4.6, 48.0), (6.6, 48.1), (7.7, 48.4), (7.9, 47.5), (6.6, 47.0), (6.3, 46.1)])
Z57 = P([(4.6, 45.6), (3.4, 46.2), (3.0, 47.4), (2.6, 48.6), (1.6, 49.6), (2.3, 50.6), (3.7, 51.0), (5.6, 50.9), (6.3, 50.1), (6.2, 49.0), (7.9, 48.6), (7.9, 47.5), (6.6, 47.0), (6.3, 46.1)])
MORI = P([(1.2, 50.2), (2.3, 50.7), (3.6, 51.05), (5.3, 51.2), (6.3, 51.4), (6.3, 52.2), (3, 52.2), (1.2, 51.2)])
ARMO = P([(-5.6, 47.2), (-2.4, 47.0), (-1.6, 47.5), (-1.4, 48.2), (-1.3, 49.0), (-5.6, 49.2)])
EBUR = P([(4.9, 51.2), (4.8, 50.4), (5.6, 50.1), (6.6, 50.4), (7.2, 51.0), (6.2, 52), (4.0, 52.2), (3.4, 51.3)])
Z52 = P([(4.6, 45.6), (4.55, 46.1), (4.9, 46.9), (4.6, 47.6), (3.6, 48.0), (3.1, 48.9), (3.3, 49.6), (4.6, 49.9), (6.0, 49.3), (7.9, 48.9), (7.9, 47.6), (6.6, 47.0), (6.3, 46.1)])


@functools.cache
def war():
    U = tlkit.union
    ga = both(U(c("FRA", "BEL", "LUX", "NLD", "DEU", "CHE")), RHINE)
    ga = both(tlkit.polygonal(ga.buffer(0.02).buffer(-0.02)), tlkit.land())
    prov = both(ga, PROV)
    N = nations()
    W.home("g", ga)
    W.home("r", U(prov, both(cut(clio(-60, 1256), ga), tlkit.box(-10, 40, 19, 47))))
    W.other("b", U(N["N-ENG"], N["N-WAL"], N["N-SCO"]))
    T = lambda g, a, b: W.take("r", both(ga, g), a, b)
    T(soft(Z58, 0.1), -58, -56.9)
    T(soft(Z57, 0.1), -56.9, -55.9)
    T(cut(ga, soft(MORI, 0.1), soft(ARMO, 0.1)), -55.9, -55)
    T(ga, -55, -53.3)
    T(cut(ga, soft(EBUR, 0.1)), -53.3, -52.5)
    T(soft(U(Z52, P([(4.6, 47.6), (3.4, 46.9), (2.3, 46.95), (2.3, 47.25), (3.4, 48.1)])), 0.08), -52.5, -51.4)
    T(cut(U(Z52, P([(5.6, 46.5), (4.0, 47.0), (3.4, 48.1), (4.6, 48.6)])), spot(4.5, 47.54, 0.13, 0.7)), -51.4, -50.9)
    W.home("r", ga, -50.9)
    return W


V = tlkit.view
V_ALL, V_E, V_N, V_BR, V_RH, V_GB, V_MID, V_AL, V_IT = V(-5.4, 42.0, 9.6, 52.4), V(1.4, 44.6, 8.8, 49.6), V(0.6, 47.8, 7.6, 51.8), V(-5.4, 45.8, 1.6, 50.0), V(3.4, 48.6, 9.6, 52.2), V(-3.4, 49.2, 3.4, 53.4), V(0.4, 44.6, 6.6, 49.0), V(3.0, 46.6, 6.0, 48.6), V(-2.0, 40.4, 14.6, 50.6)
B = "battle"
GAUL, GREEN, RED = "#cfe8c8", "#cfe8c8", "#ffc4b8"
STOPS = [
    stop(-57.4, "Julius Caesar has debts, and wants glory. In 58 BC a whole people, the Helvetii, leave today's Switzerland to find new land. He says that it's a danger, marches into Gaul, and beats them.", V_E,
         [(B, 4.04, 46.93, "Bibracte"), ("city", 6.14, 46.2, "Geneva")]),
    stop(-56.4, "In 57 BC he goes on north, against the Belgae. By the river Sabis the Nervii rush out of the woods, and nearly destroy his army. He grabs a shield, and fights too. Few Nervii live.", V_N,
         [(B, 3.95, 50.27, "Sabis")]),
    stop(-55.4, "In 56 BC the Veneti, a people of sailors, rise. Rome's ships cut their sails down with hooks on long poles. He has their leaders killed, and sells the others as slaves.", V_BR,
         [(B, -2.95, 47.5, "Morbihan")]),
    stop(-54.6, "In 55 BC his men build a bridge over the Rhine, in ten days, to show the Germans that they can. After 18 days, and some burnt villages, they go back and pull it down.", V_RH,
         [("city", 7.45, 50.42, "Rhine bridge")]),
    stop(-53.6, "He crosses the sea to Britain, too: with two legions in 55 BC, and with 800 ships in 54. He gets as far as the Thames, and a promise of tribute. No Roman soldier stays.", V_GB,
         [("city", 1.4, 51.2, "Landing"), ("city", -0.12, 51.51, "Thames")]),
    stop(-53.2, "That winter there's hunger, and Rome's camps take the corn. The Eburones, under Ambiorix, talk a legion and a half out of its camp, and kill nearly all of them in a valley.", V_N,
         [(B, 5.46, 50.78, "Atuatuca")]),
    stop(-51.6, "In 52 BC a young noble, Vercingetorix, gets nearly all of Gaul to rise together. The Romans storm Avaricum, and kill about 40,000 people. At Gergovia he beats them.", V_MID,
         [("city", 2.4, 47.08, "Avaricum"), (B, 3.12, 45.71, "Gergovia")]),
    stop(-51.3, "Caesar shuts him in at Alesia, with a wall round the hill. A second wall, outside it, keeps off a huge army that comes to help. With no food left, Vercingetorix gives himself up.", V_AL,
         [(B, 4.5, 47.54, "Alesia")]),
    stop(-49.5, "By 50 BC all of Gaul, as far as the Rhine, is Rome's. An ancient writer counts a million dead, and a million sold as slaves. That's probably too many, but some peoples are gone.", V_ALL,
         []),
    stop(-45.5, "With his army Caesar makes himself master of Rome. In 46 BC he shows Vercingetorix off in its streets, then has him killed. In time Gaul learns Latin, which turns into French.", V_IT,
         [("capital", 12.48, 41.89, "Rome")]),
]
BRIEFS = """
The Helvetii on the move
The river Sabis
The ships of the Veneti
A bridge over the Rhine
Over the sea to Britain
Ambiorix
Gaul rises together
Alesia
All of Gaul
A chief in Rome's streets
"""
MOMENTS = [s["y"] for s in STOPS]
ROUTES = {
    "hel": arrow(GREEN, (7.2, 46.95), (6.2, 46.6), (5.0, 46.35), (4.2, 46.8), at=-57.4, name="The Helvetii"), "cae": arrow(RED, (5.6, 45.6), (4.75, 46.0), (4.02, 46.8), at=-57.4), "sab": arrow(RED, (4.1, 49.3), (3.7, 49.8), (3.93, 50.18), at=-56.4),
    "ven": ship(RED, (-2.5, 46.7), (-3.0, 47.0), (-3.0, 47.38), at=-55.4), "rhi": arrow(RED, (6.3, 49.8), (6.9, 50.3), (7.75, 50.5), at=-54.6), "bri": ship(RED, (1.65, 50.75), (1.75, 51.0), (1.5, 51.2), at=-53.6),
    "tha": arrow(RED, (1.3, 51.2), (0.5, 51.3), (-0.2, 51.4), at=-53.6), "ava": arrow(RED, (4.2, 48.0), (3.0, 47.9), (2.45, 47.2), at=-51.6), "ger": arrow(RED, (2.5, 46.9), (3.0, 46.5), (3.12, 45.83), at=-51.6),
    "ale": arrow(GREEN, (3.3, 46.95), (3.9, 47.1), (4.33, 47.45), at=-51.3),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.015, tiny=0.01)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if y < -50.9], -50.9), pairs=("rg",), least=0.3, slim=0.03, within=tlkit.box(-5.5, 43.0, 8.8, 52.2))
