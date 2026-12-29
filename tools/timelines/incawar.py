"""The Spanish conquest of the Inca Empire, 1532–1572 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: the Inca Empire of 1530 from Cliopatria. Who held which part of it is by hand, approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Spanish conquest of the Inca Empire" (168 Spaniards; an empire of 12 to 16 million people), "Battle of Cajamarca" (16 November 1532), "Atahualpa" (a room of 6.7 by 5.2 m filled with gold once and with silver twice; killed in July or August 1533), "Siege of Cusco" (6 May 1536 to March 1537),
"Francisco Pizarro" (killed on 26 June 1541), "Neo-Inca State", "Túpac Amaru" (beheaded on 24 September 1572), "Mita (Inca)", "Population history of the Indigenous peoples of the Americas".
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, clio, soft, spans, stop

TITLE = "The fall of the Incas, 1532–1572"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "spanish-inca"
MIN, MAX = 1531, 1580
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Cajamarca", "Cusco", "Lima", "Vilcabamba"}

W = War(s={"n": "Spain and the peoples on its side", "by": "the Spanish and their allies", "short": "Spain and its allies", "col": "#c0564c", "taken": False, "note": "Francisco Pizarro had 168 men at first. The Cañari, Chachapoya, Huanca and other peoples whom the Incas had conquered not long before joined him by the thousand."},
        i={"n": "Inca Empire (Tawantinsuyu)", "short": "Inca Empire", "col": "#d9a13a", "taken": False, "note": "12 to 16 million people, joined by 40,000 km of roads."},
        others={"h": {"n": "Huáscar's half, in the Incas' civil war", "short": "Huáscar's half", "col": "#8a7fb8", "note": "Two sons of the emperor fought for his throne: Huáscar in Cusco, and Atahualpa, with the army, in Quito."}})
HOLDERS = W.HOLDERS
P = shapely.Polygon
SOUTH = P([(-82, -8.5), (-78.5, -8.3), (-76.0, -8.0), (-73, -8), (-60, -10), (-60, -40), (-76, -40)])
NW = P([(-82, -3.0), (-79.9, -4.0), (-78.3, -6.3), (-78.0, -7.6), (-79.0, -8.4), (-82, -8)])
S33 = P([(-82, -3.0), (-79.9, -4.0), (-78.0, -5.8), (-77.2, -8.2), (-75.6, -10.6), (-74.2, -12.3), (-72.4, -13.0), (-71.5, -13.4), (-71.8, -14.2), (-73.4, -14.0), (-75.0, -13.3), (-76.2, -13.8), (-79, -13), (-82, -7)])
S36 = tlkit.union(P([(-82, 1.5), (-77.4, 1.4), (-77.6, -1.2), (-78.3, -3.6), (-77.8, -5.8), (-77.2, -8.2), (-76.1, -10.4), (-76.0, -11.7), (-76.4, -13.6), (-78, -13.4), (-82, -7)]), P([(-72.3, -13.3), (-71.8, -13.25), (-71.6, -13.6), (-71.9, -13.85), (-72.3, -13.7)]))
VILCA = P([(-73.6, -12.2), (-72.6, -12.0), (-72.0, -12.6), (-72.3, -13.15), (-73.0, -13.4), (-73.6, -13.0)])


@functools.cache
def war():
    e = clio(1530, 580)
    W.home("i", e)
    W.other("h", both(e, SOUTH), None, 1532.4)
    W.take("s", both(e, soft(NW, 0.1)), 1532.8, 1533.85)
    W.take("s", both(e, soft(S33, 0.1)), 1533.85, 1536.3)
    W.take("s", both(e, S36), 1536.3, 1537.2)
    W.take("s", e, 1537.2)
    W.take("i", both(e, soft(VILCA, 0.1)), 1537.2, 1572.6)
    return W


V = tlkit.view
V_ALL, V_N, V_CUS, V_PE = V(-84, -37.5, -60, 3.5), V(-82.5, -14.6, -70.0, -1.6), V(-76.8, -15.4, -69.6, -10.4), V(-83, -18.6, -67.5, 1.6)
B = "battle"
CUS, CAJ, QUI, LIM = ("capital", -71.97, -13.52, "Cusco"), ("city", -78.5, -7.16, "Cajamarca"), ("city", -78.5, -0.2, "Quito"), ("city", -77.04, -12.05, "Lima")
STOPS = [
    stop(1531.9, "The Incas rule 12 million people or more. Then a disease from the north, probably smallpox, kills their emperor, before the Spanish come. Two of his sons, Atahualpa and Huáscar, fight for the throne.", V_ALL,
         [QUI, CUS]),
    stop(1532.875, "Atahualpa has just won when Francisco Pizarro climbs into the Andes with 168 men. At Cajamarca, on 16 November 1532, he asks the emperor to visit; his guns and horsemen kill thousands, and take him.", V_N,
         [(B, -78.5, -7.16, "Cajamarca"), CUS]),
    stop(1533.6, "For his freedom Atahualpa offers a room full of gold, and two of silver. It comes, from temples all over the empire. The Spanish melt it down, and kill him all the same.", V_N,
         [CAJ, CUS]),
    stop(1533.88, "They march on Cusco, along the Incas' own roads. Thousands of soldiers go with them, from peoples the Incas had conquered. In November 1533 they take it.", V_N,
         [(B, -71.97, -13.52, "Cusco"), ("city", -75.5, -11.78, "Jauja"), CAJ]),
    stop(1536.6, "The Spanish made Manco Inca emperor, as their puppet, and treated him badly. In May 1536 he comes back with an army, and shuts them up in Cusco for ten months. Another army attacks Lima.", V_N,
         [(B, -71.97, -13.52, "Cusco"), (B, -77.04, -12.05, "Lima")]),
    stop(1537.6, "He can't win. In 1537 he goes over the mountains to Vilcabamba, in the forest, and keeps a small Inca state there. The Spanish fight each other: in 1541 Pizarro is murdered.", V_CUS,
         [("city", -73.2, -12.9, "Vilcabamba"), ("city", -71.97, -13.52, "Cusco")]),
    stop(1572.73, "It lives on for 35 years. In 1572 the Spanish storm it. The last emperor, Túpac Amaru, is brought to Cusco in chains, and beheaded in the square, before a weeping crowd.", V_CUS,
         [(B, -73.2, -12.9, "Vilcabamba"), ("city", -71.97, -13.52, "Cusco")]),
    stop(1579.0, "Millions die of new diseases, war and forced labour in the silver mines of Potosí. But the Incas' language, Quechua, is still spoken by some 7 million people.", V_ALL,
         [LIM, ("city", -71.97, -13.52, "Cusco"), ("city", -65.75, -19.58, "Potosí")]),
]
BRIEFS = """
Two brothers at war
Cajamarca
A room full of gold
Cusco is taken
Manco Inca's rising
Vilcabamba
The last emperor
After the empire
"""
MOMENTS = [s["y"] for s in STOPS]
RED, GOLD = "#ffc4b8", "#ffe2a8"
ROUTES = {
    "ata": arrow(GOLD, (-78.7, -2.6), (-78.4, -6.0), (-76.0, -10.6), (-72.6, -13.2), at=1531.9, name="Atahualpa's army"),
    "piz": arrow(RED, (-80.6, -4.6), (-79.9, -6.3), (-78.8, -7.05), at=1532.875), "cus": arrow(RED, (-78.3, -7.6), (-76.9, -10.2), (-74.6, -12.6), (-72.4, -13.4), at=1533.88),
    "man": arrow(GOLD, (-71.4, -12.4), (-71.6, -12.9), (-71.87, -13.35), at=1536.6), "lim": arrow(GOLD, (-75.6, -11.4), (-76.2, -11.6), (-76.8, -11.95), at=1536.6),
    "vil": arrow(GOLD, (-72.2, -13.3), (-72.6, -13.05), (-73.05, -12.9), at=1537.6), "tup": arrow(RED, (-72.1, -13.35), (-72.5, -13.0), (-73.05, -12.85), at=1572.73),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.02, tiny=0.01)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if 1532.5 < y < 1572.5], 1572.5), pairs=("si",), least=0.4, slim=0.01)
