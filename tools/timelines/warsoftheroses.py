"""The Wars of the Roses, 1455–1487 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map. There were no front lines: lords called up their men, fought a battle, and went home. The map is coloured by whose king ruled, with the parts that held out against him (by hand, approximate).

Shapes: England and Wales from the app's map.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Wars of the Roses", "First Battle of St Albans" (22 May 1455), "Battle of Wakefield" (30 December 1460), "Battle of Towton" (29 March 1461; some 50,000 men; the figure of 28,000 dead is from its time and is doubted), "Battle of Barnet" (14 April 1471), "Battle of Tewkesbury" (4 May 1471),
"Princes in the Tower", "Battle of Bosworth Field" (22 August 1485), "Battle of Stoke Field" (16 June 1487), "Exhumation and reburial of Richard III of England" (2012 and 2015).
"""
import functools

import shapely

import tlkit
from timelines.ukireland import nations
from warstory import War, arrow, both, soft, ship, spot, stop

TITLE = "The Wars of the Roses, 1455–1487"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "roses"
MIN, MAX = 1453, 1488
CREDIT = "Borders: the app's world map (Natural Earth); who held what is by hand, approximate."
NOTE = "There were no front lines in this war. Who held what is approximate."

W = War(l={"n": "House of Lancaster, then Tudor", "short": "Lancaster, then Tudor", "col": "#c0564c", "taken": False, "note": "The family of King Henry VI. The red rose became its badge only at the end, with Henry Tudor."},
        y={"n": "House of York", "col": "#7f95c0", "taken": False, "note": "Another branch of the same royal family. The white rose was one of its badges."})
HOLDERS = W.HOLDERS
P = shapely.Polygon
SOUTH = P([(-3.2, 50.0), (2.2, 50.0), (2.2, 53.0), (0.4, 53.0), (-1.0, 52.6), (-1.7, 52.9), (-3.4, 53.0), (-3.4, 52.0), (-2.4, 51.4)])
NORTH = P([(-3.7, 55.4), (-1.0, 56.0), (0.4, 53.7), (-0.6, 53.0), (-1.6, 53.3), (-2.6, 53.6), (-3.6, 54.2)])
HARL = P([(-5, 53.5), (-5, 52.5), (-3.9, 52.5), (-3.8, 53.0), (-4.0, 53.4)])
NE = P([(-2.4, 55.9), (-1.2, 55.9), (-1.4, 55.15), (-1.95, 55.2), (-2.5, 55.45)])
WALES = P([(-5.6, 51.4), (-3.0, 51.4), (-3.1, 52.4), (-2.6, 52.8), (-3.3, 53.5), (-5.6, 53.5)])


@functools.cache
def war():
    N = nations()
    en = tlkit.union(N["N-ENG"], N["N-WAL"])
    W.home("l", en)
    W.take("y", both(en, soft(SOUTH, 0.1)), 1460.5, 1461.23)
    W.take("y", en, 1461.23, 1470.75)
    W.take("l", both(en, tlkit.union(HARL, NE)), 1461.23, 1468.6)
    W.take("y", en, 1471.27, 1485.63)
    W.take("l", both(en, P([(-6, 49.8), (-2.6, 50.3), (-2.4, 51.5), (-2.8, 52.0), (-5.6, 52.4)])), 1471.27, 1471.34)
    W.take("l", both(en, soft(WALES, 0.05)), 1485.6, 1485.63)
    return W


V = tlkit.view
V_EN, V_SE, V_NO, V_MID = V(-6.2, 49.7, 2.2, 56.0), V(-3.4, 50.4, 1.7, 53.6), V(-3.6, 52.6, 0.8, 55.8), V(-5.9, 51.0, 1.0, 54.2)
B = "battle"
LON, YOR = ("capital", -0.12, 51.51, "London"), ("city", -1.08, 53.96, "York")
STOPS = [
    stop(1453.7, "Henry VI has been king of England since he was a baby. In 1453, the year France is lost, he falls ill, and for over a year knows nobody. His cousin Richard, Duke of York, rules for him.", V_EN,
         [LON, YOR]),
    stop(1455.39, "Henry gets better, and York is out. On 22 May 1455 he attacks the king's men in the streets of St Albans, kills his enemies among the lords, and takes the king.", V_SE,
         [(B, -0.34, 51.75, "St Albans"), LON]),
    stop(1460.99, "Now York wants the crown itself. But the queen, Margaret of Anjou, fights for her son. On 30 December 1460 York is killed at Wakefield. His head is put on a gate of York, in a paper crown.", V_NO,
         [(B, -1.49, 53.65, "Wakefield"), YOR]),
    stop(1461.24, "On 29 March 1461 York's son Edward, aged 18, meets the queen's army at Towton. Some 50,000 men fight for ten hours in a snowstorm: perhaps England's bloodiest battle. Edward IV is king.", V_NO,
         [(B, -1.27, 53.84, "Towton"), YOR]),
    stop(1470.8, "The richest lord, the Earl of Warwick, “the Kingmaker”, made Edward king. Then they quarrel. In 1470 he changes sides, and puts poor Henry back on the throne.", V_EN,
         [LON, ("city", -1.58, 52.28, "Warwick")]),
    stop(1471.285, "It lasts six months. In March 1471 Edward sails back, and on 14 April, in thick fog at Barnet, Warwick's men shoot at their own side. Warwick is killed.", V_SE,
         [(B, -0.2, 51.66, "Barnet"), LON]),
    stop(1471.345, "On 4 May, at Tewkesbury, he beats the queen too. Her only son is killed, and Henry dies in the Tower of London, probably murdered. For 12 years there's peace.", V_MID,
         [(B, -2.16, 51.99, "Tewkesbury"), LON]),
    stop(1483.55, "Edward IV dies in 1483. His son, aged 12, is to be king. His uncle Richard puts him and his brother in the Tower, and takes the crown himself. The boys are never seen again.", V_EN,
         [LON]),
    stop(1485.64, "Henry Tudor, the last hope of Lancaster, lands in Wales with a small army. On 22 August 1485, at Bosworth, Richard III is killed: the last English king to die in battle.", V_MID,
         [(B, -1.41, 52.59, "Bosworth"), LON]),
    stop(1487.46, "Henry VII marries Edward's daughter, and joins the red rose to the white. He wins the last battle in 1487. In 2012 Richard's bones are found, under a car park in Leicester.", V_EN,
         [(B, -0.9, 53.03, "Stoke"), ("city", -1.14, 52.63, "Leicester"), LON]),
]
BRIEFS = """
A king who falls ill
St Albans
A paper crown
Snow at Towton
The Kingmaker
Fog at Barnet
Tewkesbury
The princes in the Tower
Bosworth
One rose
"""
MOMENTS = [s["y"] for s in STOPS]
BLUE, RED = "#d5def0", "#ffc4b8"
ROUTES = {
    "to": arrow(BLUE, (-0.55, 52.85), (-1.0, 53.3), (-1.28, 53.74), at=1461.24), "ba": arrow(BLUE, (-1.3, 52.5), (-0.6, 52.0), (-0.28, 51.72), at=1471.285), "te": arrow(BLUE, (-1.0, 51.5), (-1.8, 51.65), (-2.13, 51.92), at=1471.345),
    "tq": arrow(RED, (-2.75, 51.12), (-2.45, 51.5), (-2.22, 51.9), at=1471.345), "bo": arrow(RED, (-5.1, 51.75), (-4.0, 52.45), (-2.7, 52.7), (-1.52, 52.62), at=1485.64),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.01, tiny=0.01)
