"""The Golden Horde, 1242–1502 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Golden Horde (state 486; its first shape, of 1294, stands for the years from 1242), Ilkhanate, Grand Principality of Moscow,
Timurid Empire, Lithuania, Crimean Khanate, Khanate of Kazan and Nogai Horde.
What the source gets wrong is put right in tools/chinalands.py and tools/medieval.py.

Facts: English Wikipedia, in my own words: "Golden Horde" (Sarai; Öz Beg, 1312–1341; the Great Troubles, 1359–1381; Timur; broken up by 1502), "Batu
Khan", "Great Stand on the Ugra River" (1480).
"""
import functools

import chinalands
import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Golden Horde, 1242–1502"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["golden-horde"]
MIN, MAX = 1242, 1503
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "horde": {"n": "Golden Horde", "short": "Golden Horde", "col": colour(486), "years": "1242–1502", "cap": "Sarai",
        "note": "The western part of the Mongol Empire. Most of its people spoke Turkic languages, and were called Tatars."},
    "rus": {"n": "Principalities of Rus'", "short": "Rus' princes", "col": colour(486), "light": True, "years": "under the Horde from about 1240 to 1480",
        "note": "They kept their princes and their church, but paid the khan tribute. Lithuania took the west, with Kyiv, in the 1360s."},
    "ilkhan": {"n": "Ilkhanate", "short": "Mongols of Persia", "col": colour(576), "years": "1256–1335", "cap": "Tabriz, Soltaniyeh"},
    "moscow": {"n": "Moscow", "short": "Moscow", "col": colour(501), "cap": "Moscow"},
    "timur": {"n": "Timur's empire", "short": "Timur", "col": colour(1466), "years": "1370–1507", "cap": "Samarkand"},
    "heirs": {"n": "Khanates of Crimea and Kazan, and the Nogai", "short": "Crimea, Kazan, Nogai", "col": "#e0b34e", "years": "from the 1430s", "cap": "Bakhchysarai, Kazan",
        "note": "Tatar states that broke away. Crimea's lasted until 1783."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    rus = chinalands.rus
    return cells([
        (1242, {"rus": rus(1242), "horde": s(1296, 486)}),
        (1262, {"rus": rus(1262), "horde": s(1296, 486), "ilkhan": cut(s(1296, 576), s(1296, 486))}),
        (1380, {"moscow": s(1387, 501), "rus": rus(1380), "horde": s(1387, 486)}),
        (1395, {"moscow": s(1404, 501), "rus": rus(1395), "horde": tlkit.union(s(1397, 486), tlkit.polygonal(s(1397, 1466).intersection(tlkit.box(40, 42.2, 50, 60)))), "timur": cut(medieval.timur(1395), s(1397, 486))}),
        (1402, {"moscow": s(1404, 501), "rus": rus(1402), "horde": s(1404, 486)}),
        (1450, {"moscow": s(1452, 501), "rus": rus(1450), "horde": s(1452, 486), "heirs": s(1452, 251, 666, 1000)}),
        (1480, {"horde": s(1470, 486), "moscow": s(1484, 501), "heirs": s(1470, 251, 666, 1000, 85)}),
        (1502, {"moscow": s(1505, 501), "heirs": s(1505, 251, 666, 1000, 85)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(26, 37, 86, 60)
V_W = V(24, 38, 64, 61)
STOPS = [
    stop(1242, "Batu, a grandson of Genghis Khan, conquers the steppe, and the cities of Rus'. In 1242 he turns back from Hungary, and settles by the Volga.", V_ALL,
         [("capital", 47.2, 47.2, "Sarai")]),
    stop(1262, "It fights the Mongols of Persia, its own cousins, over the Caucasus. The princes of Rus' pay tribute, but keep their thrones and church.", V_ALL,
         [("battle", 46.7, 43.7, "Terek river")]),
    stop(1313, "Öz Beg is khan from 1313, and Islam is the state religion. Sarai is one of the biggest cities in the world, on a road of the Silk Roads.", V_ALL,
         [("capital", 45.4, 48.5, "New Sarai")]),
    stop(1346, "The Black Death reaches the Horde in 1346, and sails on from its Black Sea ports to Europe. From 1359 khans murder khans.", V_ALL,
         [("city", 35.38, 45.03, "Caffa")]),
    stop(1380, "Moscow beats an army of the Horde at Kulikovo in 1380. Two years later Khan Tokhtamysh burns Moscow, and the tribute goes on.", V_W,
         [battle("Battle of Kulikovo", "Kulikovo"), ("battle", 37.62, 55.75, "Moscow")]),
    stop(1395, "Timur beats Tokhtamysh in 1395, and burns Sarai and the trading cities. The Horde never recovers.", V_ALL,
         [("battle", 45.4, 48.5, "New Sarai")]),
    stop(1450, "It breaks into pieces: Crimea, Kazan, Astrakhan and more.", V_W,
         [("city", 49.11, 55.8, "Kazan"), ("city", 33.86, 44.75, "Bakhchysarai")]),
    stop(1480, "In 1480 the khan faces Moscow's army across the river Ugra. After weeks he goes home without a battle, and Moscow is free.", V_W,
         [("star", 35.9, 54.7, "Ugra river")]),
    stop(1502, "The Crimean Tatars destroy what's left of the Horde in 1502.", V_W,
         [("battle", 47.2, 47.2, "Sarai")]),
]
