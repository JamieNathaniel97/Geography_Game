"""The Thirty Years' War, 1618–1648 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines, year by year.

Shapes: the states of 1618 and 1648 from Cliopatria. Where the armies stood is by hand, very approximate: they moved all the time, and held towns and rivers, not lines.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Thirty Years' War" (4.5 to 8 million dead; parts of Germany lost more than half of their people), "Defenestrations of Prague" (23 May 1618), "Battle of White Mountain" (8 November 1620), "Battle of Lutter" (27 August 1626), "Edict of Restitution" (1629), "Sack of Magdeburg" (20 May 1631; about 20,000 dead, 5,000 left alive),
"Battle of Breitenfeld (1631)" (17 September), "Battle of Lützen (1632)" (16 November), "Battle of Nördlingen (1634)" (6 September), "Battle of Rocroi" (19 May 1643), "Battle of Prague (1648)", "Peace of Westphalia" (24 October 1648). All dates by the new calendar.
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, clio, cut, ship, soft, spans, stop, zone

TITLE = "The Thirty Years' War, 1618–1648"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "thirty-years"
MIN, MAX = 1618, 1650
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Nördlingen", "Lutter", "Rocroi", "Prague", "White Mountain"}

W = War(e={"n": "The Emperor, Bavaria and Spain", "by": "the Emperor and his allies", "short": "Emperor, Bavaria, Spain", "col": "#d9b15c", "note": "The Habsburgs, who were Catholic, ruled Austria, Bohemia, and Spain with its lands in Italy and the Low Countries. Their head was elected Holy Roman Emperor each time."},
        p={"n": "The Emperor's enemies", "by": "the Emperor's enemies", "col": "#4a78c8", "note": "Not all at once: Bohemia (1618–1620), the Dutch, Denmark (1625–1629), Sweden (from 1630), Saxony for a time, and Catholic France (from 1635)."},
        others={"h": {"n": "Other states of the Holy Roman Empire", "short": "Other German states", "col": "#7f9c8a", "note": "Hundreds of them, Catholic, Lutheran and Calvinist. Many changed sides, or were marched over by both."},
                "x": {"n": "Denmark, Sweden and France, while they aren't in it", "short": "Not in the war", "col": "#8aa0b8"}})
HOLDERS = W.HOLDERS
P = shapely.Polygon
BOH = P([(11.9, 50.6), (12.0, 49.9), (12.6, 49.2), (13.6, 48.75), (14.6, 48.65), (15.5, 48.95), (16.6, 48.75), (17.6, 48.9), (18.9, 49.5), (19.6, 50.5), (18, 52.8), (13.5, 52.8), (13, 51)])
N26 = P([(8.0, 54.2), (8.1, 53.2), (8.9, 52.6), (9.3, 51.9), (10.2, 51.85), (10.9, 52.3), (11.7, 52.8), (12.4, 53.1), (12.6, 54.8), (10.5, 55.2)])
N28 = P([(6.8, 53.6), (7.0, 51.8), (8.0, 50.6), (10, 50.2), (15.5, 50.8), (19, 53), (18.5, 55.2), (12.4, 54.65), (11.0, 54.5), (10.9, 57.9), (8, 57.4)])
PAL = P([(7.3, 49.3), (7.6, 49.9), (8.2, 49.95), (8.9, 49.6), (9.1, 49.2), (8.5, 49.0), (7.8, 49.0)])
E32 = tlkit.union(P([(11.9, 50.9), (11.95, 51.24), (12.1, 51.6), (12.9, 51.6), (13.6, 51.0), (12.6, 50.3)]), P([(6.9, 50.6), (8.0, 50.7), (9.0, 51.3), (9.3, 52.6), (8.5, 53.4), (7.2, 53.2), (6.8, 51.8)]))
E34 = P([(7.6, 47.2), (7.6, 48.2), (8.0, 48.6), (8.8, 49.6), (10.0, 50.2), (11.0, 50.4), (12.4, 50.3), (13.5, 48), (12.4, 47.2)])
S31 = P([(11.0, 54.5), (11.2, 53.6), (12.0, 53.0), (12.6, 52.5), (13.6, 52.2), (14.8, 52.0), (15.6, 52.6), (18.8, 54.0), (18.5, 55.2)])
S31B = P([(10.7, 54.5), (10.9, 53.2), (11.4, 52.4), (11.3, 51.6), (10.8, 51.1), (11.4, 50.6), (12.6, 50.2), (14.2, 50.9), (15.0, 51.2), (15.3, 52.4), (18.8, 54.0), (18.5, 55.2)])
S32 = P([(9.0, 54.0), (9.3, 52.6), (9.0, 51.3), (8.0, 50.4), (7.6, 49.6), (7.6, 48.3), (8.6, 48.2), (10.2, 48.0), (11.0, 48.3), (11.5, 49.2), (11.3, 50.3), (11.8, 50.9), (11.9, 51.5), (13.0, 51.5), (13.6, 51.0), (14.6, 51.0), (15.3, 52.4), (18.8, 54.0), (18.5, 55.2)])
S34 = P([(9.0, 54.0), (9.3, 52.6), (9.0, 51.3), (8.2, 50.4), (7.7, 49.6), (7.5, 48.3), (8.0, 48.6), (8.8, 49.6), (10.0, 50.2), (11.0, 50.4), (12.4, 50.3), (14.6, 51.0), (15.3, 52.4), (18.8, 54.0), (18.5, 55.2)])
S36 = P([(10.9, 54.5), (11.2, 53.4), (12.2, 53.0), (13.4, 53.0), (14.6, 52.9), (16, 53.4), (18.8, 54.0), (18.5, 55.2)])
F36 = P([(6.6, 47.4), (7.7, 47.5), (7.9, 48.2), (8.2, 49.0), (7.4, 49.0), (6.2, 49.4), (5.2, 49.6), (5.0, 48.0)])
COR = P([(2.0, 50.3), (2.3, 49.85), (3.3, 49.75), (4.0, 50.0), (3.2, 50.6)])
S43 = P([(10.9, 54.5), (11.0, 53.0), (11.2, 52.0), (11.6, 51.1), (12.6, 50.9), (13.0, 51.6), (14.2, 51.6), (15.6, 51.2), (16.6, 49.9), (17.2, 49.45), (17.6, 49.8), (17.0, 51.2), (16.0, 52.4), (18.8, 54.0), (18.5, 55.2)])
F43 = P([(6.4, 47.4), (7.7, 47.45), (8.1, 48.2), (8.3, 49.2), (7.4, 49.2), (6.2, 49.5), (5.2, 49.6), (5.0, 48.0)])
ART = P([(1.4, 50.7), (2.5, 50.6), (3.3, 50.2), (3.3, 49.6), (1.4, 49.8)])
S48 = P([(10.0, 54.5), (10.0, 52.6), (10.4, 51.4), (10.2, 50.2), (10.4, 49.0), (11.2, 48.6), (12.2, 48.7), (12.4, 49.6), (13.2, 50.0), (14.35, 50.0), (14.7, 50.5), (15.6, 50.6), (16.8, 49.6), (17.6, 49.6), (17.4, 51.0), (16.0, 52.4), (18.8, 54.0), (18.5, 55.2)])
F48 = P([(6.4, 47.4), (7.7, 47.45), (8.3, 48.2), (9.0, 49.0), (8.6, 50.0), (7.6, 49.9), (6.2, 49.5), (5.0, 49.6), (5.0, 48.0)])


@functools.cache
def war():
    U = tlkit.union
    B = tlkit.box(-1.5, 43.5, 28, 61)
    hre = both(clio(1618, 543, 369, 373, 374, 291, 308), B)
    bav, hab = clio(1618, 291, 374), clio(1618, 524)
    sp = both(clio(1618, 572), tlkit.box(1, 44, 11, 52))
    dutch, dk, se, fr = clio(1618, 341), both(clio(1618, 277), B), both(clio(1618, 1407), B), both(clio(1618, 725), B)
    W.home("h", cut(hre, bav))
    W.home("e", U(bav, hab, sp))
    W.home("p", dutch)
    for g, a, b in ((dk, 1625.4, 1629.4), (se, 1630.5, None), (fr, 1635.4, None)):
        W.other("x", g, None, a)
        W.home("p", g, a, b)
        if b:
            W.other("x", g, b)
    lands = U(hre, hab)
    boh = both(hab, BOH)
    W.take("p", boh, 1618.38, 1620.9)
    W.take("e", both(hre, soft(PAL, 0.1)), 1620.8, 1631.9)
    W.take("p", both(cut(hre, dk), N26), 1625.4, 1627.5)
    W.take("e", cut(both(U(hre, dk), N28), tlkit.box(10.98, 54.8, 13, 58), P([(9.95, 54.85), (9.75, 55.3), (9.72, 55.5), (9.95, 55.62), (10.6, 55.7), (11, 55.7), (11, 54.8)])), 1627.5, 1629.4)
    W.take("p", both(hre, shapely.Point(13.1, 54.31).buffer(0.17)), 1628.4, 1629.4)
    W.take("e", both(hre, N28), 1629.4, 1631.7)
    W.take("p", both(cut(hre, dk), S31), 1631.0, 1631.7)
    W.take("e", both(hre, E32), 1631.95, 1633.0)
    W.take("e", both(hre, E34), 1634.65, 1635.4)
    W.take("e", hre, 1635.4, 1641.5)  # (the Peace of Prague, 1635: most princes made their peace with the emperor)
    W.take("e", cut(hre, clio(1618, 369)), 1641.5, 1648.82)  # (Brandenburg stood aside from 1641)
    for g, a, b in ((S31B, 1631.7, 1631.95), (S32, 1631.95, 1633.0), (S34, 1633.0, 1635.4), (U(S36, F36), 1635.4, 1638.9), (U(S43, F43), 1638.9, 1646), (U(S48, F48), 1646, 1648.82)):
        W.take("p", both(cut(lands, dk), soft(g, 0.12)), a, b)
    W.take("e", both(fr, COR), 1636.5, 1636.9)
    W.take("p", both(sp, ART), 1640.6, None)
    W.take("p", both(clio(1618, 1238, 26, 725, 308), P([(5.0, 48.0), (5.0, 49.6), (7.6, 49.3), (7.4, 48.2), (6.6, 47.9)])), 1635.4, 1648.82)
    W.take("p", both(clio(1618, 543), P([(12.9, 53.2), (14.7, 53.2), (14.7, 55), (12.3, 54.6)])), 1648.82)  # (Sweden's share of 1648: Western Pomerania, and Bremen and Verden)
    W.take("p", both(clio(1618, 543), P([(8.5, 52.9), (9.5, 52.9), (9.6, 53.6), (8.4, 53.95)])), 1648.82)
    W.take("p", both(clio(1618, 524, 543), P([(6.9, 47.4), (7.6, 47.5), (7.75, 48.3), (7.2, 48.3)])), 1648.82)  # (France's: the Sundgau and part of Alsace)
    return W


V = tlkit.view
V_ALL, V_BOH, V_N, V_MID, V_W = V(1.5, 45.6, 20.5, 57.8), V(10.2, 47.4, 19.4, 52.6), V(6.2, 50.4, 16.4, 57.6), V(6.0, 46.8, 17.0, 54.8), V(0.8, 46.8, 12.0, 52.6)
B = "battle"
PRA, VIE, MUN, MAG, STR = ("capital", 14.42, 50.09, "Prague"), ("capital", 16.37, 48.21, "Vienna"), ("city", 11.58, 48.14, "Munich"), ("city", 11.63, 52.13, "Magdeburg"), ("city", 13.09, 54.31, "Stralsund")
STOPS = [
    stop(1618.42, "The Empire is hundreds of states, Catholic and Protestant. On 23 May 1618 Protestant nobles in Prague throw the emperor's men out of a castle window. The men live. Bohemia rebels.", V_ALL,
         [PRA, VIE]),
    stop(1620.86, "On 8 November 1620, on White Mountain by Prague, the emperor's army beats the rebels in about an hour. Their leaders are beheaded, and Bohemia has to become Catholic again.", V_BOH,
         [(B, 14.32, 50.08, "White Mountain"), VIE]),
    stop(1626.66, "Protestant Denmark comes in, and is beaten at Lutter in 1626. The emperor's general, Albrecht von Wallenstein, feeds his army by making the towns pay, friend or enemy.", V_N,
         [(B, 10.27, 51.99, "Lutter"), ("capital", 12.57, 55.68, "Copenhagen")]),
    stop(1628.55, "By 1628 Wallenstein holds the north as far as the Baltic Sea; only Stralsund keeps him out. In 1629 the emperor orders the Protestants to give back all they've taken from the Church.", V_N,
         [(B, 13.09, 54.31, "Stralsund"), ("capital", 12.57, 55.68, "Copenhagen")]),
    stop(1631.39, "Then Sweden's king, Gustavus Adolphus, lands with an army. He's too late for Magdeburg. On 20 May 1631 the emperor's men storm the city and burn it: 20,000 of its people die.", V_N,
         [(B, 11.63, 52.13, "Magdeburg"), STR]),
    stop(1631.74, "On 17 September 1631, at Breitenfeld, the Swedes and the Saxons smash the emperor's army. The whole of Germany lies open.", V_MID,
         [(B, 12.33, 51.42, "Breitenfeld"), STR, VIE]),
    stop(1632.88, "By 1632 the Swedes are on the Rhine, and in Munich. On 16 November, in the fog at Lützen, they hold the field; but Gustavus Adolphus is killed.", V_MID,
         [(B, 12.14, 51.26, "Lützen"), MUN, ("city", 8.27, 50.0, "Mainz")]),
    stop(1634.69, "On 6 September 1634, at Nördlingen, the emperor and Spain destroy the Swedish army in the south. Most Protestant princes make their peace with him.", V_MID,
         [(B, 10.49, 48.85, "Nördlingen"), MUN]),
    stop(1636.65, "The war could end here. But France fears the Habsburgs more than Protestants. Catholic France joins Sweden, in 1635. In 1636 a Spanish army comes within 100 km of Paris.", V_W,
         [(B, 2.51, 49.91, "Corbie"), ("capital", 2.35, 48.86, "Paris")]),
    stop(1643.39, "The war goes on for years. Armies live off the land, and bring hunger and plague; villages stand empty. On 19 May 1643, at Rocroi, France breaks Spain's best soldiers.", V_ALL,
         [(B, 4.52, 49.93, "Rocroi"), VIE]),
    stop(1648.6, "For four years they talk about peace, while they fight on. In July 1648 the Swedes take half of Prague, where it all began, and carry off its treasures.", V_BOH,
         [(B, 14.42, 50.09, "Prague"), VIE]),
    stop(1648.9, "Peace is signed in Westphalia on 24 October 1648. Each prince may rule as he likes, and the Dutch and Swiss are free. Up to 8 million people have died; parts of Germany lost over half.", V_ALL,
         [("treaty", 7.63, 51.96, "Münster"), ("treaty", 8.05, 52.28, "Osnabrück")]),
]
BRIEFS = """
Out of the window
White Mountain
Denmark comes in
Wallenstein on the Baltic
Magdeburg
Breitenfeld
A king is killed
Nördlingen
France joins in
The endless war
Back in Prague
The Peace of Westphalia
"""
MOMENTS = [s["y"] for s in STOPS]
SAND, BLUE = "#f7e2ad", "#c3d3f2"
ROUTES = {
    "wm": arrow(SAND, (14.3, 48.4), (14.1, 49.2), (14.25, 49.98), at=1620.86), "dk": arrow(BLUE, (9.6, 54.3), (9.8, 53.2), (10.2, 52.15), at=1626.66), "wa": arrow(SAND, (11.4, 51.6), (12.3, 52.9), (12.95, 54.15), at=1628.55),
    "ga": ship(BLUE, (15.6, 55.9), (14.6, 55.0), (13.9, 54.2), at=1631.39), "br": arrow(BLUE, (12.7, 52.6), (12.6, 52.0), (12.4, 51.52), at=1631.74),
    "lu": arrow(BLUE, (11.0, 49.6), (11.2, 50.6), (12.0, 51.18), at=1632.88), "no": arrow(SAND, (12.0, 48.9), (11.2, 48.95), (10.62, 48.88), at=1634.69), "sp": arrow(SAND, (4.3, 50.8), (3.3, 50.4), (2.62, 49.97), at=1636.65),
    "ro": arrow(BLUE, (3.2, 49.3), (3.8, 49.6), (4.4, 49.88), at=1643.39), "pr": arrow(BLUE, (13.0, 50.2), (13.6, 50.25), (14.3, 50.12), at=1648.6),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.02, tiny=0.02)


def FRONTS():
    land = tlkit.box(5.9, 46.9, 19.2, 57)
    west = tlkit.union(P([(1.3, 51.2), (3.4, 50.9), (6.2, 49.7), (6.2, 47.2), (8.4, 47.4), (19.2, 47.4), (19.2, 57), (6.9, 57), (6.9, 50.3), (5.4, 49.5), (3.5, 49.4), (1.3, 49.4)]))
    return war().fronts(spans([y for y in MOMENTS if y < 1648.8], 1648.8), pairs=("ep",), least=0.5, slim=0.03, within=lambda t: P([(7.6, 47.2), (19.2, 47.2), (19.2, 57.9), (7.6, 57.9)]) if t < 1635 else west)
