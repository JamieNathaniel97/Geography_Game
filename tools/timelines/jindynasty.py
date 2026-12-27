"""The Jin dynasty, 1115–1234 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Great Jin (state 503; its first years are the eastern part of its shape of 1126), Liao Dynasty, Northern and Southern Song,
Western Xia and Mongol Empire. What the source gets wrong is put right in tools/chinalands.py.

Facts: English Wikipedia, in my own words: "Jin dynasty (1115–1234)" (Aguda, 1115; Kaifeng, January 1127; the capital moved to Beijing in 1153;
Beijing lost on 31 May 1215; the end in 1234), "Jingkang incident", "Song dynasty".
"""
import functools

import shapely

import chinalands
import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Jin dynasty, 1115–1234"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["jin-jurchen"]
MIN, MAX = 1115, 1235
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "jin": {"n": "Jin dynasty", "short": "Jin", "col": colour(503), "years": "1115–1234", "cap": "Shangjing, Beijing, Kaifeng",
        "note": "Ruled by the Jurchens of Manchuria, whose descendants, the Manchus, ruled China again from 1644. There were other dynasties called Jin."},
    "liao": {"n": "Liao dynasty", "short": "Liao", "col": colour(869), "years": "907–1125", "cap": "Shangjing"},
    "song": {"n": "Song dynasty", "short": "Song China", "col": colour(1012), "years": "960–1279", "cap": "Kaifeng, then Hangzhou"},
    "xia": {"n": "Western Xia", "short": "Western Xia", "col": colour(1543), "years": "1038–1227", "cap": "Yinchuan"},
    "mongol": {"n": "Mongol Empire", "short": "Mongols", "col": colour(943), "years": "1206–1368", "cap": "Karakorum"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    EAST = shapely.Polygon([(124.4, 43.3), (125, 45.6), (126.3, 47.6), (129, 50), (133, 53), (143, 53), (143, 44), (134, 43.4), (131, 42.1), (128, 42.7), (126, 42.4)])  # the Jurchens' own country, roughly
    F, xia = chinalands.fengzhou(), chinalands.xia  # (the plain of Hohhot)
    return cells([
        (1115, {"jin": tlkit.polygonal(s(1128, 503).intersection(EAST)), "liao": tlkit.union(s(1115, 869), F), "song": s(1115, 1012), "xia": xia(1115)}),
        (1125, {"jin": tlkit.union(s(1128, 503), F), "song": s(1128, 1012), "xia": xia(1128)}),
        (1127, {"jin": tlkit.union(s(1141, 503), F), "song": s(1141, 1351), "xia": xia(1141)}),
        (1215, {"jin": s(1217, 503), "song": s(1217, 1351), "xia": xia(1217), "mongol": cut(chinalands.mongol(1217), s(1217, 503), s(1217, 1351))}),
        (1234, {"mongol": cut(chinalands.mongol(1234), s(1238, 1351)), "song": s(1238, 1351)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(98, 25, 138, 52)
STOPS = [
    stop(1115, "The Jurchens hunt and farm in Manchuria, and have to give the Liao falcons and pearls. In 1115 Aguda leads them to freedom.", V_ALL,
         [("capital", 126.99, 45.48, "Shangjing")]),
    stop(1125, "In ten years they conquer the whole Liao empire, with China's Song dynasty as their ally.", V_ALL,
         [("battle", 116.4, 39.9, "Beijing")]),
    stop(1127, "Then they turn on their ally. In 1127 they sack Kaifeng, and take over 14,000 people north as prisoners, the Song emperor among them.", V_ALL,
         [("battle", 114.35, 34.8, "Kaifeng")]),
    stop(1153, "In 1153 their capital moves to today's Beijing. It's the first time that the city is the main capital of an empire.", V_ALL,
         [("capital", 116.4, 39.9, "Beijing")]),
    stop(1215, "Genghis Khan attacks from 1211. In 1215 Beijing falls, and is burnt. The emperor has fled south, to Kaifeng.", V_ALL,
         [("battle", 116.4, 39.9, "Beijing"), ("capital", 114.35, 34.8, "Kaifeng")]),
    stop(1234, "They defend Kaifeng with gunpowder bombs, but the Mongols and the Song finish them in 1234. The Mongols are next door to the Song now.", V_ALL,
         [("battle", 114.35, 32.98, "Caizhou")]),
]
