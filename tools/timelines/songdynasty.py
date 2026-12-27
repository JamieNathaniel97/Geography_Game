"""The Song dynasty, 960–1279 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Northern and Southern Song (states 1012, 1351), Liao Dynasty, Western Xia, Great Jin, Kingdom of Dali and Mongol Empire.
What the source gets wrong is put right in tools/chinalands.py.

Facts: English Wikipedia, in my own words: "Song dynasty" (960–1279; paper money, printing, the compass, gunpowder; the population doubled), "Chanyuan
Treaty" (1005), "Jingkang incident" (1127), "Battle of Yamen" (19 March 1279).
"""
import functools

import chinalands
import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Song dynasty, 960–1279"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["song"]
MIN, MAX = 960, 1280
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "song": {"n": "Song dynasty", "short": "Song China", "col": colour(1012), "years": "960–1279", "cap": "Kaifeng, then Hangzhou"},
    "liao": {"n": "Liao dynasty", "short": "Liao", "col": colour(869), "years": "907–1125", "cap": "Shangjing",
        "note": "Ruled by the Khitans, a people of the northern steppe."},
    "xia": {"n": "Western Xia", "short": "Western Xia", "col": colour(1543), "years": "1038–1227", "cap": "Yinchuan",
        "note": "A kingdom of the Tangut people."},
    "jin": {"n": "Jin dynasty", "short": "Jin", "col": colour(503), "years": "1115–1234", "cap": "Shangjing, then Beijing",
        "note": "Ruled by the Jurchens of Manchuria, ancestors of the Manchus."},
    "dali": {"n": "Kingdom of Dali", "short": "Dali", "col": "#5b8def", "years": "937–1253", "cap": "Dali"},
    "mongol": {"n": "Mongols", "short": "Mongols", "col": colour(943), "years": "1206–1368", "cap": "Karakorum, then Beijing"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    F = chinalands.fengzhou()
    liao, jin = (lambda y: tlkit.union(F, s(y, 869))), tlkit.union(F, s(1141, 503))
    LINGWU = chinalands.lingwu()  # (the Song's until the Tanguts took it in 1002)
    NORTHERN_HAN = tlkit.admin1("CHN", ["Shanxi"]).intersection(tlkit.box(110.5, 36.7, 114.2, 39.2))  # (Taiyuan and the country round it: a kingdom of its own until 979)
    return cells([
        (960, {"liao": liao(963), "song": cut(tlkit.union(s(963, 1012), LINGWU), NORTHERN_HAN)}),
        (979, {"song": tlkit.union(s(985, 1012), LINGWU), "liao": liao(985), "dali": s(985, 711)}),
        (1002.3, {"liao": liao(1005), "xia": tlkit.union(s(1005, 1543), LINGWU), "song": s(1005, 1012), "dali": s(1005, 711)}),
        (1050, {"liao": liao(1050), "song": s(1050, 1012), "xia": chinalands.xia(1050), "dali": s(1050, 711)}),
        (1127, {"song": s(1141, 1351), "jin": jin, "xia": chinalands.xia(1141), "dali": s(1141, 711)}),
        (1235, {"song": s(1238, 1351), "mongol": cut(chinalands.mongol(1235), s(1238, 1351), s(1238, 711)), "dali": s(1238, 711)}),
        (1279, {"mongol": chinalands.mongol(1280)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(96, 18, 134, 48)
V_S = V(98, 19, 124, 42)
STOPS = [
    stop(960, "After 50 years of short-lived kingdoms, a general is made emperor by his own soldiers in 960. He pays his generals to retire.", V_ALL,
         [("capital", 114.35, 34.8, "Kaifeng")]),
    stop(979, "By 979 he and his brother have put China together again, all but the north, around today's Beijing.", V_ALL,
         [("capital", 114.35, 34.8, "Kaifeng")]),
    stop(1005, "It can't beat the Khitans of the north. From 1005 it pays them silver and silk every year, and there's peace for over a century.", V_ALL,
         [("star", 115.03, 35.76, "Chanyuan")]),
    stop(1050, "Printed books, paper money, the compass and gunpowder: China leads the world. It has about 100 million people, twice as many as before.", V_ALL,
         [("capital", 114.35, 34.8, "Kaifeng")]),
    stop(1127, "The Jurchens of Manchuria take Kaifeng in 1127, and carry off the emperor and his father. A prince escapes and starts again in the south.", V_ALL,
         [("battle", 114.35, 34.8, "Kaifeng"), ("capital", 120.16, 30.25, "Hangzhou")]),
    stop(1235, "The Mongols finish the Jurchens in 1234, then attack the Song. It holds them off, city by city, for more than 40 years.", V_ALL,
         [("battle", 112.14, 32.02, "Xiangyang"), ("capital", 120.16, 30.25, "Hangzhou")]),
    stop(1279, "In 1279 the last Song fleet is trapped. A minister jumps into the sea with the emperor, a boy of about seven, in his arms.", V_ALL,
         [("battle", 113.03, 22.2, "Yamen")]),
]
