"""Srivijaya, about 671–1377 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Srivijaya (state 1360) and Majapahit (900).

Facts: English Wikipedia, in my own words: "Srivijaya", "Yijing (monk)" (in Palembang, 671), "Chola invasion of Srivijaya" (1025), "Borobudur". The Kedukan
Bukit inscription is of 682 or 683. Its last centuries are poorly known.
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "Srivijaya, about 671–1377"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["srivijaya"]
MIN, MAX = 671, 1378
CREDIT = _CREDIT
NOTE = "Borders are approximate. Srivijaya ruled ports and rivers, not all the land behind them."

HOLDERS = {
    "sri": {"n": "Srivijaya", "short": "Srivijaya", "col": colour(1360), "years": "about 671–1377", "cap": "Palembang, later Jambi",
            "note": "A Buddhist empire of ports and sailors, forgotten until historians put it together again from 1918."},
    "majapahit": {"n": "Majapahit", "short": "Majapahit", "col": "#a8343a", "years": "1293–about 1527", "cap": "Trowulan (Java)", "note": "A Hindu-Buddhist empire based on Java."},
}


@functools.cache
def pieces():
    s = lambda y: {"sri": states((1360, y))}
    south = {"sri": tlkit.polygonal(states((1360, 700)).intersection(tlkit.box(100, -7, 108, -1)))}
    return cells([(671, south), (700, s(700)), (775, s(800)), (1178, s(1200)), (1377, {"majapahit": states((900, 1377))})], HOLDERS, tol=0.03)


V = tlkit.view
V_ALL = V(94, -9, 117, 13)
V_SEA = V(76, -9, 117, 26)
PAL = (104.76, -2.99)
STOPS = [
    stop(671.5, "The Chinese monk Yijing stops at a port on Sumatra in 671, on his way to India. He finds over a thousand Buddhist monks: this is Srivijaya.", V_SEA,
         [("capital", *PAL, "Palembang"), ("ship", 113.3, 23.1, "Guangzhou")]),
    stop(700, "It controls the Strait of Malacca. Ships between China and India have to stop at its ports, and pay.", V_ALL,
         [("ship", 101.5, 2.6, "Strait of Malacca"), ("capital", *PAL, "Palembang")]),
    stop(825, "Its kings are linked with the Sailendra family of Java. They build Borobudur, the largest Buddhist temple in the world.", V_ALL,
         [("star", 110.2, -7.61, "Borobudur")]),
    stop(990, "Srivijaya sells camphor, spices, cloves and gold. Its kings pay for Buddhist temples and monasteries in India.", V_SEA,
         [("city", 85.44, 25.14, "Nalanda"), ("capital", *PAL, "Palembang")]),
    stop(1025.5, "In 1025 the fleet of the Chola king of southern India raids its ports, and captures its king.", V_SEA,
         [("battle", *PAL, "Palembang"), ("battle", 100.4, 5.7, "Kedah"), ("city", 79.13, 10.79, "Chola capital")]),
    stop(1178, "It never fully recovers. Power moves to Jambi, and ports go their own way.", V_ALL, [("capital", 103.61, -1.6, "Jambi")]),
    stop(1377.5, "Java's Majapahit empire crushes a last revolt at Palembang in about 1377. A prince from there later founds Malacca.", V_ALL,
         [("battle", *PAL, "Palembang"), ("city", 102.25, 2.2, "Malacca")]),
]
