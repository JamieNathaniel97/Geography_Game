"""The Timurid Empire, 1370–1526 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Timurid Empire (state 1466; in Timur's own time as tools/medieval.py has it, without the arms drawn along his raids), Shaybanids (1317) and Mughal Empire (951, its shape of 1529).

Facts: English Wikipedia, in my own words: "Timurid Empire", "Timur" (Balkh 1370; Isfahan 1387: 100,000 or more killed, it says; other accounts have 70,000; Delhi 1398; Ankara 1402; died February
1405), "Shah Rukh" (Herat), "Ulugh Beg" (the observatory; killed 1449), "Babur".
"""
import functools

import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Timurid Empire, 1370–1526"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["timurid"]
MIN, MAX = 1370, 1527
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "timurid": {"n": "Timurid Empire", "short": "Timurids", "col": colour(1466), "years": "1370–1507", "cap": "Samarkand, then Herat",
                "note": "Founded by Timur, a Turkic-Mongol Muslim. He claimed to rebuild Genghis Khan's empire, and ruled through puppet khans of Genghis's family."},
    "uzbek": {"n": "Uzbeks (Shaybanids)", "short": "Uzbeks", "col": "#3e6fb0", "years": "from 1500", "cap": "Samarkand, Bukhara", "note": "Descendants of Genghis Khan's grandson Shiban, and their followers."},
    "mughal": {"n": "Mughal Empire", "short": "Mughals", "col": "#a8343a", "years": "1526–1857", "cap": "Agra, Delhi", "note": "Babur's family called itself Timurid. 'Mughal' comes from 'Mongol'."},
}


@functools.cache
def pieces():
    t = lambda y: {"timurid": medieval.timur(y)}
    return cells([(1370, t(1380)), (1387.9, t(1390)), (1398.9, t(1398.9)), (1402.6, t(1402.6)), (1420, t(1430)), (1469, t(1490)),
                  (1507.4, {"uzbek": tlkit.union(states((1317, 1508)), tlkit.polygonal(states((1466, 1505)).difference(states((1466, 1510))).intersection(tlkit.box(60, 33, 72, 45)))),
                            "timurid": states((1466, 1510))}), (1526.3, {"mughal": states((951, 1529))})], HOLDERS, tol=0.05)


V = tlkit.view
V_ALL = V(26, 20, 82, 48)
SAM, HER = (66.97, 39.65), (62.2, 34.35)
STOPS = [
    stop(1370.5, "Timur, also called Tamerlane, wins power in Central Asia in 1370, and makes Samarkand his capital.", V_ALL, [("capital", *SAM, "Samarkand")]),
    stop(1387.9, "He conquers Persia. When Isfahan rebels in 1387, his soldiers kill tens of thousands of people, and build towers of their skulls.", V_ALL,
         [("battle", 51.67, 32.66, "Isfahan"), ("capital", *SAM, "Samarkand")]),
    stop(1398.97, "In December 1398 he loots Delhi. Before the battle he has 100,000 prisoners killed, his own chroniclers say.", V_ALL, [("battle", 77.21, 28.65, "Delhi")]),
    stop(1402.6, "He beats the Ottoman sultan at Ankara in 1402, and takes him prisoner. He brings craftsmen from every conquest to Samarkand.", V_ALL,
         [battle("Battle of Ankara", "Ankara"), ("capital", *SAM, "Samarkand")]),
    stop(1405.2, "Timur dies in 1405 on his way to attack China. His wars may have killed millions.", V_ALL, [("city", 68.25, 42.85, "Otrar")]),
    stop(1420, "His son Shah Rukh rules from Herat. His grandson Ulugh Beg builds an observatory in Samarkand, and maps over 1,000 stars.", V_ALL,
         [("capital", *HER, "Herat"), ("city", *SAM, "Samarkand")]),
    stop(1449.8, "Ulugh Beg is killed in 1449 on his own son's orders, and the family fights over the empire.", V_ALL, [("city", *SAM, "Samarkand"), ("capital", *HER, "Herat")]),
    stop(1480, "The west is lost by 1469. But Herat, under Sultan Husayn Bayqara, is a great centre of poetry and painting.", V_ALL, [("capital", *HER, "Herat")]),
    stop(1507.4, "The Uzbeks take Samarkand in 1500 and Herat in 1507. Babur, a Timurid prince, holds on in Kabul.", V_ALL,
         [("battle", *HER, "Herat"), ("capital", 69.18, 34.53, "Kabul")]),
    stop(1526.3, "In 1526 Babur conquers Delhi, and founds a new empire: the Mughals.", V_ALL, [battle("Battle of Panipat", "Panipat")]),
]
