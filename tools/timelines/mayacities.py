"""The Maya cities, 300 BC to today (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Mayan City-States, Later Mayan City-States and Itza (states 925, 855, 598), blurred at the edge: they were many cities, not one
state. The highlands are added by hand after 869, and today's area is the same as in 1500, roughly.

Facts: English Wikipedia, in my own words: "Maya civilization" (zero; Tikal and Calakmul; the collapse of the 800s; Nojpetén, 1697; over 6 million
Maya today), "Classic Maya collapse" (drought is the leading explanation, but the causes are debated), "Tikal", "Chichen Itza".
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, states, stop

TITLE = "The Maya cities, 300 BC to today"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["maya"]
MIN, MAX = -300, 2024
CREDIT = _CREDIT
NOTE = "Areas are approximate: many cities, not one state."

HOLDERS = {
    "maya": {"n": "Maya cities", "short": "Maya", "col": "#4fae8a", "soft": True,
        "note": "Never one empire: dozens of cities, each with a king of its own."},
    "spain": {"n": "Spanish Empire", "short": "Spain", "col": "#d9a441", "years": "1521–1821", "cap": "Mexico City, Guatemala"},
    "today": {"n": "Where most Maya people live today", "short": "Maya people today", "col": "#4fae8a", "soft": True,
        "note": "More than six million people, who speak about 30 Maya languages."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    # the highlands of Guatemala and Chiapas, Maya all along, which Cliopatria's later shapes leave out: drawn roughly
    HIGH = tlkit.polygonal(s(700, 925).intersection(shapely.Polygon([(-93.1, 16.6), (-92.2, 17.2), (-91.0, 16.9), (-90.0, 15.9), (-89.4, 15.3), (-89.6, 14.6), (-90.6, 14.2), (-91.8, 14.6), (-92.4, 15.4)])))
    return cells([
        (-300, {"maya": s(-200, 925)}),
        (292, {"maya": s(292, 925)}),
        (562, {"maya": s(562, 925)}),
        (700, {"maya": s(700, 925)}),
        (869, {"maya": tlkit.union(s(900, 855), HIGH)}),
        (1000, {"maya": tlkit.union(s(1000, 855), HIGH)}),
        (1250, {"maya": tlkit.union(s(1250, 855), HIGH)}),
        (1542, {"maya": s(1600, 598), "spain": cut(tlkit.union(s(1500, 855), HIGH), s(1600, 598))}),
        (1697, {"spain": tlkit.union(s(1500, 855), HIGH)}),
        (2024, {"today": tlkit.union(s(1500, 855), HIGH)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-94, 13.5, -85.5, 22)
STOPS = [
    stop(-300, "By about 300 BC Maya builders raise huge pyramids in the forest, with tools of stone, and no metal or carts.", V_ALL,
         [("city", -89.92, 17.75, "El Mirador")]),
    stop(292, "Each city has its own king. The oldest date carved at Tikal is from AD 292. The Maya can write anything they say, and use a zero.", V_ALL,
         [("capital", -89.62, 17.22, "Tikal")]),
    stop(562, "Two cities, Tikal and Calakmul, fight for hundreds of years. In 562 Tikal is beaten, by Calakmul's side.", V_ALL,
         [("battle", -89.62, 17.22, "Tikal"), ("capital", -89.81, 18.11, "Calakmul")]),
    stop(700, "In the 700s millions of people live here, in dozens of cities. Astronomers follow Venus for years on end.", V_ALL,
         [("city", -92.05, 17.48, "Palenque"), ("city", -89.14, 14.84, "Copán"), ("capital", -89.62, 17.22, "Tikal")]),
    stop(869, "One southern city after another is left empty. Tikal's last date is from 869. Long droughts and wars both played a part.", V_ALL,
         [("star", -89.62, 17.22, "Tikal")]),
    stop(1000, "In the north Chichén Itzá is great now. On its pyramid, at the equinox, a snake of light seems to slide down the steps.", V_ALL,
         [("capital", -88.57, 20.68, "Chichén Itzá")]),
    stop(1250, "Then Mayapán leads the north, behind a wall, until about 1450. Maya traders paddle big canoes round the coast.", V_ALL,
         [("capital", -89.46, 20.63, "Mayapán")]),
    stop(1542, "Spain needs 20 years to take the north, and founds Mérida in 1542. In 1562 a friar burns the Maya books he finds. Only four are left today.", V_ALL,
         [("battle", -89.62, 20.97, "Mérida")]),
    stop(1697, "The last free Maya city, Nojpetén, stands on an island in a lake. Spain takes it in 1697.", V_ALL,
         [("battle", -89.89, 16.93, "Nojpetén")]),
    stop(2024, "The Maya never disappeared. More than six million live here today, and speak about 30 Maya languages.", V_ALL,
         [("city", -90.51, 14.63, "Guatemala City"), ("city", -89.62, 20.97, "Mérida")]),
]
