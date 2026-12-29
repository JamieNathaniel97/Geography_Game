"""The Paraguayan War, 1864–1870 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: the countries as they were in 1864 from Cliopatria, and today's borders for what Paraguay had lost. The land it claimed and the land Brazil and Argentina claimed overlapped. Front lines by hand, approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Paraguayan War" (Mato Grosso, 14 December 1864; Corrientes, 13 April 1865; the Triple Alliance, 1 May 1865), "Battle of the Riachuelo" (11 June 1865), "Siege of Uruguaiana", "Battle of Tuyutí" (24 May 1866), "Battle of Curupayty" (22 September 1866: some 4,000 of nearly 20,000 lost, against fewer than 100),
"Siege of Humaitá", "Battle of Acosta Ñu" (16 August 1869), "Battle of Cerro Corá" (1 March 1870), "Paraguayan War casualties" (historians' estimates of Paraguay's loss run from under a tenth to over two thirds of its people; the caption gives both ends).
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, clio, cut, soft, spans, stop

TITLE = "The Paraguayan War, 1864–1870"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "paraguayan"
MIN, MAX = 1864, 1877
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Riachuelo"}

W = War(p={"n": "Paraguay", "by": "Paraguay", "col": "#c0564c", "note": "Ruled by Francisco Solano López. Some 450,000 people lived there."},
        a={"n": "The Triple Alliance: Brazil, Argentina and Uruguay", "by": "the Alliance", "short": "Brazil, Argentina, Uruguay", "col": "#4a78c8", "note": "Together some 11 million people. Thousands of Brazil's soldiers were enslaved men, freed so that they could be sent to fight."},
        others={"n": {"n": "Argentina and Uruguay, before they join the war", "short": "Not yet in the war", "col": "#8aa0b8"}, "b": {"n": "Bolivia", "col": "#8a7fb8", "note": "Not in the war. It claimed part of the Chaco too."}})
HOLDERS = W.HOLDERS
P = shapely.Polygon
MATO = P([(-58.2, -22.3), (-58.3, -20.0), (-57.9, -18.2), (-56.6, -17.8), (-55.3, -18.3), (-54.8, -19.6), (-54.9, -21.0), (-55.6, -22.4), (-57.0, -22.4)])
CORR = P([(-58.9, -27.3), (-59.4, -28.6), (-59.3, -29.4), (-58.6, -29.2), (-57.9, -28.6), (-57.0, -29.4), (-56.9, -29.9), (-56.3, -29.6), (-55.6, -28.6), (-55.6, -27.4), (-56.6, -27.3)])
SW66 = P([(-59.0, -27.6), (-58.95, -27.0), (-58.5, -26.85), (-58.0, -27.05), (-57.7, -27.5)])
SW68 = P([(-59.2, -27.6), (-58.6, -26.6), (-57.9, -26.1), (-57.3, -26.5), (-56.8, -27.6)])
ASU = P([(-59.6, -27.8), (-58.9, -26.2), (-58.2, -24.9), (-57.5, -24.6), (-57.05, -25.15), (-57.0, -25.9), (-56.2, -26.6), (-55.6, -27.6)])
END = P([(-63, -28), (-63, -19), (-56.3, -19), (-56.15, -21.9), (-56.6, -22.5), (-56.6, -23.4), (-55.5, -24.2), (-54.0, -24.2), (-54.0, -28)])


@functools.cache
def war():
    pa, br, ar, uy, bo = (clio(1864, n) for n in (1046, 388, 77, 1027, 132))
    now = c("PRY")
    new = cut(now, tlkit.box(-63.5, -23.2, -58.6, -19))  # (the northern Chaco stayed with Paraguay only on paper)
    box = tlkit.box(-70, -40, -42, -8)
    br, ar = both(br, box), both(ar, box)
    lost = cut(pa, now)
    W.home("a", br)
    for s, g, t in (("a", ar, 1865.25), ("a", uy, 1865.15)):
        W.other("n", g, None, t)
        W.home(s, g, t)
    W.other("b", both(bo, box))
    W.home("p", pa, None, 1870.3)
    W.home("p", both(pa, now), 1870.3)
    W.home("a", lost, 1870.3)
    big = tlkit.union(br, ar, uy)
    W.take("p", both(big, soft(MATO, 0.2)), 1864.98, 1868.3)
    W.take("p", both(big, soft(CORR, 0.15)), 1865.35, 1865.82)
    for g, a, b in ((SW66, 1866.32, 1868.3), (SW68, 1868.3, 1868.95), (ASU, 1868.95, 1869.7), (END, 1869.7, 1870.3)):
        W.take("a", both(pa, g), a, b)
    return W


V = tlkit.view
V_ALL, V_MATO, V_COR, V_SW, V_PY = V(-66.5, -36.5, -45.5, -14.5), V(-62.5, -26.2, -51.8, -16.2), V(-62.4, -31.6, -53.2, -23.6), V(-60.0, -28.8, -56.0, -24.6), V(-61.6, -28.8, -53.4, -21.0)
B = "battle"
ASC, HUM, COR = ("capital", -57.64, -25.28, "Asunción"), ("city", -58.5, -27.06, "Humaitá"), ("city", -58.83, -27.47, "Corrientes")
STOPS = [
    stop(1864.8, "Paraguay is small and far from the sea, between two giants. When Brazil sends an army into Uruguay, in October 1864, Paraguay's ruler, Francisco Solano López, sees a threat to his own country.", V_ALL,
         [ASC, ("capital", -56.18, -34.9, "Montevideo"), ("flag", -58.6, -23.3, "py-1842"), ("flag", -52.0, -21.5, "br-1853")]),
    stop(1865.0, "He strikes first. In December 1864 his soldiers go up the river, and take a wide part of Brazil's Mato Grosso.", V_MATO,
         [(B, -57.65, -19.0, "Corumbá"), ASC]),
    stop(1865.45, "In April 1865 he attacks Argentina too, which wouldn't let his army through. Brazil, Argentina and Uruguay join against him. On 11 June Brazil's ships smash his fleet at Riachuelo.", V_COR,
         [(B, -58.85, -27.56, "Riachuelo"), ("city", -57.09, -29.76, "Uruguaiana"), ASC]),
    stop(1866.4, "By 1866 the Alliance is in Paraguay. At Tuyutí, on 24 May, more than 50,000 men fight in the marshes: the bloodiest battle there has ever been in South America. Paraguay loses.", V_SW,
         [(B, -58.55, -27.2, "Tuyutí"), HUM, ASC]),
    stop(1866.73, "But on 22 September the Alliance runs at the trenches of Curupayty. It loses some 4,000 men, Paraguay fewer than 100. For a year it hardly moves; cholera kills thousands.", V_SW,
         [(B, -58.6, -27.13, "Curupayty"), HUM, ASC]),
    stop(1868.6, "The fort of Humaitá, which closes the river, holds out for two years. When it falls, in July 1868, the way to the capital is open.", V_SW,
         [(B, -58.5, -27.06, "Humaitá"), ASC]),
    stop(1869.62, "On New Year's Day 1869 Brazil's army enters Asunción, and plunders it. López fights on in the hills. In August, at Acosta Ñu, 3,500 mostly boys and old men face 20,000 soldiers.", V_PY,
         [(B, -56.95, -25.3, "Acosta Ñu"), ASC]),
    stop(1870.17, "On 1 March 1870 Brazil's soldiers find López at Cerro Corá, with his last few hundred men, and kill him. The war is over.", V_PY,
         [(B, -56.02, -22.65, "Cerro Corá"), ASC]),
    stop(1876.5, "Paraguay loses a large part of its land. How many of its people died is argued over: some say under a tenth, many say more than half. Most of those left are women and children.", V_ALL,
         [ASC, ("flag", -56.9, -23.6, "py-1842")]),
]
OFF_FRONT |= {"Cerro Corá", "Acosta Ñu", "Corumbá"}
BRIEFS = """
Between two giants
Into Mato Grosso
Three against one
Tuyutí
Curupayty
Humaitá falls
Boys and old men
Cerro Corá
What Paraguay lost
"""
MOMENTS = [s["y"] for s in STOPS]
RED, BLUE = "#ffc4b8", "#c3d3f2"
ROUTES = {
    "mg": arrow(RED, (-57.6, -23.4), (-57.95, -21.6), (-57.7, -19.4), at=1865.0), "mg2": arrow(RED, (-56.6, -22.9), (-56.0, -22.0), (-55.8, -20.7), at=1865.0),
    "co": arrow(RED, (-58.4, -27.0), (-59.0, -27.9), (-59.2, -28.9), at=1865.45), "ur": arrow(RED, (-55.9, -27.5), (-55.9, -28.5), (-56.85, -29.6), at=1865.45),
    "tu": arrow(BLUE, (-58.65, -27.75), (-58.62, -27.5), (-58.57, -27.28), at=1866.4), "hu": arrow(BLUE, (-58.35, -27.35), (-58.3, -27.15), (-58.44, -27.05), at=1868.6),
    "as": arrow(BLUE, (-58.2, -26.6), (-57.75, -26.0), (-57.62, -25.4), at=1869.62), "ac": arrow(BLUE, (-57.5, -25.42), (-57.25, -25.48), (-57.0, -25.36), at=1869.62),
    "cc": arrow(BLUE, (-56.75, -23.9), (-56.6, -23.2), (-56.12, -22.73), at=1870.17),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.015, tiny=0.01)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if 1864.9 < y < 1870], 1870), pairs=("ap",), least=0.3, slim=0.02, within=lambda t: tlkit.box(-59.6, -22.6, -54.3, -17.6) if t < 1865.2 else tlkit.box(-59.6, -30.2, -55.5, -26.9) if t < 1866 else tlkit.box(-59.4, -28, -56.7, -24.6))
