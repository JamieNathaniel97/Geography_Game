"""The English Civil War, and the wars in Scotland and Ireland that went with it, 1639–1651 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines, year by year.

Shapes: England with Wales, Scotland and Ireland from the app's map. What each side held is by hand, from the maps of the war's histories and the towns each side had; approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Wars of the Three Kingdoms", "Battle of Newburn" (28 August 1640), "Irish Rebellion of 1641", "First English Civil War" (Edgehill, 23 October 1642; Bristol, 26 July 1643; Marston Moor, 2 July 1644; Naseby, 14 June 1645), "Battle of Preston (1648)", "Execution of Charles I" (30 January 1649),
"Siege of Drogheda" (11 September 1649), "Irish Confederate Wars" (200,000 deaths or more in Ireland, most of hunger and disease), "Battle of Worcester" (3 September 1651), "English Civil War" (about 190,000 dead in England of some 5 million people, and perhaps 60,000 in Scotland of 1 million). English dates, by the old calendar.
"""
import functools

import shapely

import tlkit
from timelines.ukireland import nations
from warstory import War, arrow, both, c, cut, ship, soft, spans, spot, stop

TITLE = "The English Civil War, 1640–1651"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "english-civil"
MIN, MAX = 1640, 1661
CREDIT = "Borders: the app's world map (Natural Earth); front lines by hand, approximate."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Preston", "Edgehill", "Drogheda", "Worcester", "Newburn", "Naseby"}

W = War(k={"n": "King Charles I, and the Royalists", "by": "the Royalists", "short": "King", "col": "#8a63b8", "taken": False, "note": "Charles believed that God had given him the right to rule, without asking anyone. Many lords, much of the north and west, and Wales stood by him. “Cavaliers”, their enemies called them."},
        p={"n": "Parliament", "col": "#d08a3a", "taken": False, "note": "It held London, the ports and the richest part of the country. Its soldiers were called “Roundheads”, for their short hair."},
        others={"c": {"n": "The Scots", "short": "Scots", "col": "#4a78c8", "note": "Most had signed the Covenant, to keep the king's bishops out of their church. They fought against Charles in 1640, for Parliament in 1644, and for the kings in 1648 and 1650."},
                "i": {"n": "The Irish Confederates", "short": "Irish Confederates", "col": "#4c9a6a", "note": "Catholics who ruled most of Ireland from Kilkenny, from 1642 to 1649."}})
HOLDERS = W.HOLDERS
P = shapely.Polygon
R42 = P([(-6.5, 49.8), (-4.0, 49.8), (-4.2, 50.6), (-4.5, 51.1), (-3.4, 51.3), (-2.6, 51.75), (-1.6, 51.4), (-1.0, 51.55), (-0.9, 51.95), (-1.6, 52.2), (-2.0, 52.7), (-1.6, 53.2), (-1.2, 53.4), (-0.7, 54.1), (0.2, 54.4), (-1.5, 55.9), (-3.4, 55.2), (-4, 54.0), (-2.5, 53.6), (-3.0, 53.2), (-6, 53.5)])
R43 = P([(-6.5, 49.8), (-2.2, 50.3), (-1.8, 50.9), (-1.3, 51.3), (-0.95, 51.6), (-0.9, 52.0), (-1.4, 52.3), (-1.3, 52.7), (-0.9, 52.9), (-0.7, 53.2), (-0.8, 53.65), (-0.5, 53.85), (0.2, 53.9), (0.3, 54.6), (-1.5, 55.9), (-3.4, 55.2), (-4, 54.0), (-2.9, 53.9), (-2.2, 53.9), (-1.9, 53.4), (-2.6, 53.0), (-3.1, 53.35), (-6, 53.6)])
R44 = P([(-6.5, 49.8), (-2.2, 50.3), (-1.8, 50.9), (-1.3, 51.3), (-1.0, 51.6), (-1.1, 51.95), (-1.6, 52.2), (-1.4, 52.7), (-0.9, 53.05), (-1.4, 53.25), (-2.4, 53.0), (-2.8, 53.4), (-3.1, 53.5), (-6, 53.6)])
R45 = P([(-6.5, 49.8), (-3.0, 50.4), (-2.6, 51.0), (-1.9, 51.25), (-1.3, 51.5), (-1.05, 51.75), (-1.5, 52.1), (-1.9, 52.6), (-2.4, 52.75), (-2.8, 53.25), (-6, 53.6)])
DUB = P([(-6.0, 53.6), (-6.5, 53.65), (-6.7, 53.3), (-6.4, 53.1), (-5.9, 53.1)])
ULS = P([(-5.2, 54.2), (-6.2, 54.3), (-6.5, 54.8), (-7.6, 54.9), (-7.5, 55.4), (-5.5, 55.5)])
CROM = P([(-5.5, 54.4), (-6.6, 54.2), (-6.9, 53.5), (-7.0, 52.9), (-7.7, 52.4), (-8.6, 52.0), (-8.6, 51.4), (-5.6, 51.9)])


@functools.cache
def war():
    U = tlkit.union
    N = nations()
    ew, sc = U(N["N-ENG"], N["N-WAL"]), N["N-SCO"]
    ie = U(N["N-IRL"], N["N-NIR"])
    W.home("k", U(ew, ie), None, 1642.3)
    W.home("p", ew, 1642.3)
    W.other("c", sc, None, 1650.9)
    W.home("p", both(sc, tlkit.box(-7, 54.5, 0, 56.1)), 1650.9, 1651.85)
    W.other("c", cut(sc, tlkit.box(-7, 54.5, 0, 56.1)), 1650.9, 1651.85)
    W.home("p", sc, 1651.85, 1660.4)
    W.home("k", ie, 1642.3, 1652.4)
    W.home("p", ie, 1652.4, 1660.4)
    W.home("k", U(ew, sc, ie), 1660.4)
    W.take("c", both(ew, P([(-3.2, 54.95), (-2.4, 54.75), (-1.2, 54.55), (-1.0, 54.8), (-1.5, 55.9), (-3.4, 55.3)])), 1640.65, 1641.6)
    W.take("i", cut(ie, DUB, ULS, tlkit.box(-9, 51.4, -8.2, 52.0)), 1641.83, 1649.65)
    for g, a, b in ((R42, 1642.6, 1643.4), (R43, 1643.4, 1644.4), (R44, 1644.4, 1645.3), (R45, 1645.3, 1646.1), (U(spot(-1.26, 51.75, 0.3, 0.7), P([(-4.6, 52.3), (-3.6, 52.5), (-3.6, 53.4), (-5, 53.4)])), 1646.1, 1646.48)):
        W.take("k", both(ew, g if a > 1646 else soft(g, 0.05)), a, b)
    W.take("k", cut(both(ew, P([(-4.8, 51.4), (-3.4, 51.6), (-4.2, 52.1), (-5.5, 52.1)])), sc), 1648.4, 1648.58)
    W.take("c", both(ew, P([(-3.7, 55.1), (-3.6, 54.2), (-3.1, 53.75), (-2.45, 53.75), (-2.2, 54.3), (-2.3, 55.3)])), 1648.5, 1648.65)
    W.take("p", both(ie, DUB), 1647.45, 1649.65)
    W.take("p", both(ie, CROM), 1649.65, 1650.6)
    W.take("k", spot(-2.22, 52.19, 0.25, 0.7), 1651.6, 1651.7)
    return W


V = tlkit.view
V_ALL, V_EN, V_NO, V_IE, V_MID = V(-10.8, 49.6, 2.2, 59.2), V(-6.2, 49.7, 1.9, 55.6), V(-4.6, 52.6, 0.6, 56.4), V(-10.8, 51.2, -4.8, 55.6), V(-4.2, 50.4, 1.4, 54.2)
B = "battle"
LON, OXF, YOR, EDI, DUBL = ("capital", -0.12, 51.51, "London"), ("capital", -1.26, 51.75, "Oxford"), ("city", -1.08, 53.96, "York"), ("capital", -3.19, 55.95, "Edinburgh"), ("city", -6.26, 53.35, "Dublin")
STOPS = [
    stop(1640.66, "King Charles I rules England without Parliament for 11 years. He forces a new prayer book on the Scots. They refuse, march in, and win at Newburn, in August 1640. To pay, he needs Parliament.", V_ALL,
         [(B, -1.75, 54.98, "Newburn"), EDI, LON]),
    stop(1641.85, "In October 1641 Catholics in Ireland rise against English rule. They kill thousands of Protestant settlers, and thousands of Catholics are killed in return. Who should command the army?", V_IE,
         [DUBL, ("city", -7.25, 52.65, "Kilkenny")]),
    stop(1642.81, "King and Parliament go to war. On 23 October 1642, at Edgehill, neither wins. London shuts the king out. He makes Oxford his capital.", V_EN,
         [(B, -1.48, 52.14, "Edgehill"), LON, OXF, ("city", -1.15, 52.95, "Nottingham")]),
    stop(1643.72, "1643 is the king's year. His nephew, Prince Rupert, storms Bristol, the second port of England. He holds Wales, the west and most of the north. Families fight on both sides.", V_EN,
         [("city", -2.59, 51.45, "Bristol"), (B, -1.32, 51.4, "Newbury"), LON, OXF, YOR]),
    stop(1644.51, "Then the Scots join Parliament. On 2 July 1644, on Marston Moor, their army and Oliver Cromwell's horsemen win the largest battle of the war. The king has lost the north.", V_NO,
         [(B, -1.26, 53.97, "Marston Moor"), YOR, EDI]),
    stop(1645.46, "Parliament makes a new army: paid, in red coats, and led by skill, not by birth. On 14 June 1645, at Naseby, this New Model Army breaks the king's.", V_MID,
         [(B, -0.98, 52.4, "Naseby"), LON, OXF]),
    stop(1646.46, "In May 1646 the king gives himself up to the Scots. In June Oxford surrenders. The Scots hand him to Parliament, and he starts to plot with all of them.", V_EN,
         [OXF, LON, ("city", -0.81, 53.08, "Newark")]),
    stop(1648.63, "He makes a deal with the Scots, and in 1648 it's war again, for a summer. In August Cromwell destroys the Scottish army round Preston. The army has had enough of the king.", V_NO,
         [(B, -2.7, 53.76, "Preston"), EDI]),
    stop(1649.08, "On 30 January 1649 Charles I is beheaded in the street in London, as a traitor to his people. It has never happened before. England is a republic.", V_MID,
         [LON]),
    stop(1649.71, "Cromwell takes the army to Ireland. In September it kills most of Drogheda's 2,500 soldiers, and many townspeople. By 1653 war, hunger and disease kill some 200,000 people there, or more.", V_IE,
         [(B, -6.35, 53.72, "Drogheda"), DUBL, ("city", -7.25, 52.65, "Kilkenny")]),
    stop(1651.675, "The Scots crown the dead king's son. On 3 September 1651, at Worcester, Cromwell beats him too, and he flees to France: they say he hid in an oak tree.", V_EN,
         [(B, -2.22, 52.19, "Worcester"), LON]),
    stop(1660.5, "Cromwell rules all three countries, until he dies in 1658. In 1660 people ask the king's son back, as Charles II. But no king will ever rule for long without Parliament again.", V_ALL,
         [LON, EDI, DUBL]),
]
OFF_FRONT |= {"Newbury", "Marston Moor"}
BRIEFS = """
A king without Parliament
Ireland rises
Edgehill
The king's year
Marston Moor
Naseby
Oxford surrenders
War again
The king is beheaded
Cromwell in Ireland
Worcester
A king again
"""
MOMENTS = [s["y"] for s in STOPS]
BLUE, LILAC, SAND = "#c3d3f2", "#e0d0f4", "#f7dcb5"
ROUTES = {
    "nb": arrow(BLUE, (-2.4, 55.7), (-2.0, 55.4), (-1.8, 55.05), at=1640.66), "ed": arrow(LILAC, (-2.5, 52.65), (-2.0, 52.45), (-1.55, 52.2), at=1642.81), "br": arrow(LILAC, (-1.45, 51.68), (-2.0, 51.62), (-2.48, 51.5), at=1643.72),
    "sc": arrow(BLUE, (-1.8, 55.5), (-1.7, 54.8), (-1.33, 54.07), at=1644.51), "ea": arrow(SAND, (-0.4, 52.9), (-0.7, 53.4), (-1.18, 53.9), at=1644.51), "na": arrow(SAND, (-0.9, 51.95), (-0.8, 52.15), (-0.95, 52.32), at=1645.46),
    "pr": arrow(SAND, (-1.3, 53.6), (-1.9, 53.9), (-2.6, 53.8), at=1648.63), "ps": arrow(BLUE, (-3.0, 55.1), (-2.8, 54.5), (-2.72, 53.85), at=1648.63), "ir": ship(SAND, (-5.1, 52.4), (-5.6, 52.9), (-6.1, 53.32), at=1649.71),
    "wo": arrow(BLUE, (-3.0, 55.2), (-2.7, 54.0), (-2.5, 53.0), (-2.26, 52.28), at=1651.675),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.01, tiny=0.01)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if y < 1651.8], 1651.8), pairs=("kp", ("c", "k"), ("c", "p"), ("i", "k"), ("i", "p")), least=0.3, tol=0.01, slim=0.01, within=lambda t: _front_area(t))


def _front_area(t):
    if t < 1641:
        return tlkit.box(-3.3, 54.4, -1, 54.98)
    if t < 1642:
        return tlkit.box(-11, 51, -5, 56)
    if t < 1647:
        return tlkit.box(-6.5, 49.5, 2, 54.95)
    if 1648 < t < 1648.8:
        return tlkit.box(-3.9, 53, -2, 54.9)
    if 1649.5 < t < 1650:
        return tlkit.box(-11, 51, -5, 56)
    if t > 1651:
        return tlkit.box(-3, 51.8, -1.5, 52.7)
    return shapely.Polygon()
