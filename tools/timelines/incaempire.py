"""The Inca Empire, 1438–1572 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's. It adds the south (Bolivia, Chile, Argentina) only in 1497, but Topa Inca (1471–1493) is credited with the
conquests down to the Maule: his empire is the full shape here. The coast of Chimor, by about 1470, is its shape of 1490 south of 3 S.

Spain took it piece by piece: Peru in 1532–1533, Ecuador in 1534 (Quito), the far north in 1537 (Pasto), Bolivia's highlands in 1538 (Sucre), Chile from 1541
(Santiago) and Argentina's north-west from 1553 (Santiago del Estero); after Manco's revolt the south is left blank until then.

Facts: English Wikipedia, in my own words: "Inca Empire" (the expansion from 1438; most estimates of the people 6–14 million; the
Maule), "Pachacuti" (the Chanka war; Machu Picchu; reigned to 1471; radiocarbon dates suggest earlier dates), "Topa Inca Yupanqui"
(Chimor; Quito; 1471–1493), "Huayna Capac" (died 1527, perhaps of a disease brought by the Spanish), "Battle of Cajamarca" (thousands
killed), "Spanish conquest of the Inca Empire" and "Neo-Inca State" (Vilcabamba 1537–1572; Túpac Amaru);
"Sebastián de Belalcázar", "Sucre", "Conquest of Chile", "Santiago del Estero".
"""
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Inca Empire, 1438–1572"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["inca"]
MIN, MAX = 1438, 1572
CREDIT = _CREDIT
NOTE = "Borders are approximate, and the dates before 1500 are the traditional ones: radiocarbon dates suggest an earlier start."

HOLDERS = {
    "inca": {"n": "Inca Empire (Tawantinsuyu)", "short": "Inca Empire", "col": colour(580), "years": "1438–1533; at Vilcabamba until 1572", "cap": "Cusco",
             "note": "Its people called it Tawantinsuyu, the four parts together. It ran on roads, storehouses and knotted-string records, "
                     "without wheels or writing."},
    "spain": {"n": "Spanish conquest", "short": "Spain", "col": "#c9a227", "light": True, "years": "from 1532",
              "note": "Spain claimed all the empire from 1533. It took decades to control it."},
}


def pieces():
    full = states((580, 1520))
    south = tlkit.polygonal(states((580, 1490)).intersection(tlkit.box(-85, -40, -58, -3)))
    neo = states((580, 1550))
    part = lambda *a3: tlkit.inside(full, *a3)
    return cells([
        (1438, {"inca": states((580, 1440))}), (1463, {"inca": states((580, 1460))}), (1470, {"inca": tlkit.union(south, states((580, 1460)))}),
        (1493, {"inca": full}), (1533.9, {"spain": part("PER"), "inca": full}), (1534.9, {"spain": part("PER", "ECU"), "inca": full}),
        (1537.5, {"inca": neo, "spain": part("PER", "ECU", "COL")}), (1538.9, {"inca": neo, "spain": part("PER", "ECU", "COL", "BOL")}),
        (1541.2, {"inca": neo, "spain": part("PER", "ECU", "COL", "BOL", "CHL")}), (1553.6, {"inca": neo, "spain": full}), (1572.0, {"spain": full}),
    ], HOLDERS, tol=0.03)


V = tlkit.view
V_CUSCO = V(-78, -17, -67, -9)
V_PERU = V(-83, -18, -66, -2)
V_ALL = V(-84, -38, -60, 3)
CUSCO = (-71.98, -13.52)
STOPS = [
    stop(1438.5, "Cusco is a small state in the Andes. About 1438 a prince, Pachacuti, beats off its rivals the Chanka and becomes ruler.", V_CUSCO,
         [("capital", *CUSCO, "Cusco")]),
    stop(1463, "Pachacuti turns Cusco into the heart of an empire. Machu Picchu was probably built as his estate.", V_CUSCO,
         [("capital", *CUSCO, "Cusco"), ("star", -72.55, -13.16, "Machu Picchu")]),
    stop(1470, "His son Topa Inca conquers Chimor, the rich kingdom of Peru's northern coast and the Incas' greatest rival.", V_PERU,
         [("battle", -79.07, -8.11, "Chan Chan"), ("capital", *CUSCO, "Cusco")]),
    stop(1493, "By Topa Inca's death (1493) the empire stretches from Quito to the Maule River in Chile, tied together by thousands of km "
               "of roads.", V_ALL, [("capital", *CUSCO, "Cusco"), ("city", -78.5, -0.2, "Quito")]),
    stop(1527, "Perhaps 6 to 14 million people live in the empire. About 1527 its ruler Huayna Capac dies, perhaps of a disease the Spanish "
               "brought, and two sons fight to succeed him.", V_ALL, [("capital", *CUSCO, "Cusco")]),
    stop(1532.9, "Francisco Pizarro captures Atahualpa, the winner, at Cajamarca (November 1532). Spanish guns and horses kill thousands of his "
                 "unarmed followers.", V_PERU, [battle("Battle of Cajamarca", "Cajamarca")]),
    stop(1533.9, "Atahualpa fills a room with gold as his ransom, but the Spanish kill him (1533) and take Cusco.", V_PERU,
         [("battle", *CUSCO, "Cusco")]),
    stop(1537.5, "Manco Inca rebels and besieges Cusco. Beaten, he keeps a small free Inca state at Vilcabamba, in the mountains.", V_CUSCO,
         [("capital", -73.2, -12.9, "Vilcabamba"), ("city", *CUSCO, "Cusco")]),
    stop(1572.0, "Spain conquers Vilcabamba in 1572 and executes Túpac Amaru, the last Inca ruler. Millions of people still speak the Incas' "
                 "language, Quechua.", V_ALL, [("city", *CUSCO, "Cusco")]),
]
