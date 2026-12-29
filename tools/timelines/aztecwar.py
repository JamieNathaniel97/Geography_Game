"""The Spanish conquest of the Aztec Empire, 1519–1521 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: the Aztec Empire and Tlaxcala as in the Aztec story. The land that had gone over to the Spanish and their allies is by hand, approximate: it was a matter of which towns had changed sides.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Hernán Cortés" (about 11 ships, 500 men, 13 horses), "Spanish conquest of the Aztec Empire" (Tenochtitlan entered on 8 November 1519, taken on 13 August 1521; smallpox killed 5 to 8 million people in 1520), "Cholula massacre", "Tenochtitlan" (at least 200,000 people),
"Massacre in the Great Temple of Tenochtitlan" (May 1520), "La Noche Triste" (30 June 1520), "Fall of Tenochtitlan" (13 brigantines), "Population history of the Indigenous peoples of the Americas" (about a million left in Mexico by the end of the century).
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, cut, ship, soft, spans, spot, stop, told

TITLE = "The fall of the Aztecs, 1519–1521"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "spanish-aztec"
MIN, MAX = 1519, 1525
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Tenochtitlan"}

W = War(s={"n": "Spain and the peoples on its side", "by": "the Spanish and their allies", "short": "Spain and its allies", "col": "#c0564c", "taken": False, "note": "A few hundred Spaniards, later about a thousand, and tens of thousands of Tlaxcalans, Totonacs, Texcocans and others, who hated paying tribute to the Aztecs."},
        a={"n": "Aztec Empire (the Triple Alliance)", "short": "Aztec Empire", "col": "#4c9a6a", "taken": False, "note": "Three cities, led by Tenochtitlan, which hundreds of other towns had to pay tribute to."},
        others={"t": {"n": "Tlaxcala", "col": "#d9b15c", "note": "The Aztecs' great enemy, with their empire all round it, but never conquered."}})
HOLDERS = W.HOLDERS
P = shapely.Polygon
COAST = P([(-97.3, 20.4), (-96.0, 19.9), (-95.6, 18.8), (-96.4, 18.7), (-97.0, 19.3), (-97.4, 19.9)])
EAST = P([(-97.6, 20.6), (-95.6, 19.9), (-95.4, 18.7), (-96.6, 18.5), (-97.6, 18.6), (-98.3, 18.75), (-98.55, 19.1), (-98.6, 19.6), (-98.1, 20.0)])
RING = P([(-97.9, 20.8), (-95.6, 19.9), (-95.4, 18.6), (-96.6, 18.2), (-98.0, 18.2), (-99.0, 18.5), (-99.45, 18.8), (-99.55, 19.3), (-99.4, 19.85), (-98.8, 20.2)])
CITY = spot(-99.13, 19.43, 0.13, 0.95)


@functools.cache
def war():
    emp, tl = told("aztecempire", 1518.5, "aztec"), told("aztecempire", 1518.5, "tlaxcala")
    land = tlkit.union(emp, both(tlkit.country("MEX"), RING.buffer(0.05)))
    W.home("a", cut(land, tl))
    W.other("t", tl)
    W.take("s", both(land, COAST), 1519.45, 1519.7)
    W.take("s", both(land, tlkit.union(EAST, tl)), 1519.7, 1520.9)
    W.take("a", both(land, tlkit.union(spot(-98.3, 18.95, 0.35), spot(-97.9, 18.85, 0.4))), 1520.42, 1520.7)
    W.take("s", both(land, tlkit.union(RING, tl)), 1520.9, 1521.615)
    W.take("a", CITY, 1520.95, 1521.615)
    W.take("s", land, 1521.615)
    return W


V = tlkit.view
V_ALL, V_EAST, V_MID, V_LAKE = V(-103.4, 14.6, -91.6, 23.6), V(-100.2, 17.6, -94.9, 21.4), V(-100.1, 18.2, -97.0, 20.5), V(-99.75, 18.95, -98.45, 19.95)
B = "battle"
TEN, TLA, VER, CHO = ("capital", -99.13, 19.43, "Tenochtitlan"), ("city", -98.24, 19.32, "Tlaxcala"), ("city", -96.4, 19.65, "Veracruz"), ("city", -98.3, 19.06, "Cholula")
STOPS = [
    stop(1519.32, "In 1519 the Aztecs rule millions of people. In April Hernán Cortés lands on their coast, from Cuba, without leave, with some 500 men, 13 horses and a few cannons.", V_ALL,
         [VER, TEN]),
    stop(1519.73, "The people of the coast, tired of paying the Aztecs tribute, join him. So does Tlaxcala, which first fights him hard. Now thousands of its soldiers march with him.", V_EAST,
         [("treaty", -98.24, 19.32, "Tlaxcala"), VER, TEN]),
    stop(1519.8, "In October, at Cholula, a holy city, the Spanish and the Tlaxcalans kill thousands of people, most of them unarmed. The news runs ahead of them.", V_MID,
         [CHO, TLA, TEN]),
    stop(1519.86, "On 8 November they enter Tenochtitlan, built on a lake, with 200,000 people or more: larger than any city in Spain. The emperor, Moctezuma, greets them. Soon he's their prisoner.", V_MID,
         [TEN, TLA]),
    stop(1520.5, "In May 1520 the Spanish kill hundreds of nobles at a festival. The city rises, and Moctezuma dies. On the night of 30 June they flee along a causeway; hundreds of them, and thousands of allies, die.", V_LAKE,
         [(B, -99.13, 19.43, "Tenochtitlan"), ("city", -98.9, 19.51, "Texcoco")]),
    stop(1520.8, "Then comes smallpox, a disease from Europe that nobody in Mexico has ever had. In 1520 it kills some 5 to 8 million people. One of them is the new emperor, Cuitláhuac.", V_ALL,
         [TEN, TLA, VER]),
    stop(1521.42, "Cortés comes back with tens of thousands of allies, and 13 ships, carried over the mountains in pieces. In May 1521 they shut the city in, and cut off its water.", V_LAKE,
         [(B, -99.13, 19.43, "Tenochtitlan"), ("city", -98.9, 19.51, "Texcoco")]),
    stop(1521.62, "The people fight for every house, eating grass and lizards. On 13 August 1521 the last emperor, Cuauhtémoc, is caught. Tenochtitlan lies in ruins, full of the dead.", V_MID,
         [(B, -99.13, 19.43, "Tenochtitlan"), TLA]),
    stop(1524.9, "On the ruins the Spanish build Mexico City, to rule from it for 300 years. More epidemics, and forced labour, follow. By 1600 only about a million of Mexico's Native people are left.", V_ALL,
         [("capital", -99.13, 19.43, "Mexico City"), TLA, VER]),
]
BRIEFS = """
Cortés lands
Tlaxcala joins him
Cholula
The city on the lake
The night of sorrows
Smallpox
The siege
Tenochtitlan falls
New Spain
"""
MOMENTS = [s["y"] for s in STOPS]
RED = "#ffc4b8"
ROUTES = {
    "in": ship(RED, (-92.2, 19.6), (-94.2, 19.8), (-96.1, 19.7), at=1519.32), "tl": arrow(RED, (-96.5, 19.6), (-97.1, 19.6), (-97.9, 19.42), at=1519.73),
    "ch": arrow(RED, (-98.22, 19.27), (-98.2, 19.18), (-98.28, 19.1), at=1519.8), "te": arrow(RED, (-98.35, 19.08), (-98.7, 19.12), (-98.95, 19.25), (-99.08, 19.38), at=1519.86),
    "no": arrow(RED, (-99.15, 19.44), (-99.25, 19.52), (-99.1, 19.68), (-98.75, 19.68), at=1520.5), "si": arrow(RED, (-98.88, 19.5), (-98.98, 19.48), (-99.08, 19.45), at=1521.42),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.01, tiny=0.004)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if 1519.5 < y < 1521.6], 1521.6), pairs=("sa",), least=0.2, tol=0.01, slim=0.004, within=tlkit.box(-99.8, 17.6, -95.0, 21.4))
