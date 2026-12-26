"""The Liao dynasty, 907–1125 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Liao Dynasty (state 869; its first shape, of 911, stands for 907), Later Jin, Northern Song, Great Jin and Kara-Khitans.

Facts: English Wikipedia, in my own words: "Liao dynasty" (Abaoji, khagan 907 and emperor 916; two ways of government; Cathay from "Khitan"; destroyed
in 1125), "Chanyuan Treaty" (1005).
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Liao dynasty, 907–1125"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["liao"]
MIN, MAX = 907, 1140
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "liao": {"n": "Liao dynasty", "short": "Liao", "col": colour(869), "years": "907–1125", "cap": "Shangjing",
        "note": "The Khitans were herders from the north-east. Europe's old name for China, Cathay, comes from theirs."},
    "song": {"n": "Song dynasty", "short": "Song China", "col": colour(1012), "years": "960–1279", "cap": "Kaifeng"},
    "jin": {"n": "Jin dynasty", "short": "Jin", "col": colour(503), "years": "1115–1234", "cap": "Shangjing",
        "note": "Ruled by the Jurchens, once subjects of the Liao."},
    "west": {"n": "Western Liao", "short": "Western Liao", "col": colour(869), "light": True, "years": "about 1124–1218", "cap": "Balasagun",
        "note": "Also called the Kara-Khitans."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    EAST = shapely.Polygon([(124.4, 43.3), (125, 45.6), (126.3, 47.6), (129, 50), (133, 53), (143, 53), (143, 44), (134, 43.4), (131, 42.1), (128, 42.7), (126, 42.4)])  # the Jurchens' own country, roughly
    return cells([
        (907, {"liao": s(912, 869)}),
        (926, {"liao": s(928, 869)}),
        (938, {"liao": s(940, 869)}),
        (1005, {"liao": s(1005, 869), "song": s(1005, 1012)}),
        (1115, {"liao": s(1115, 869), "song": s(1115, 1012), "jin": tlkit.polygonal(s(1128, 503).intersection(EAST))}),
        (1125, {"jin": s(1128, 503), "song": s(1128, 1012)}),
        (1132, {"jin": s(1141, 503), "song": s(1141, 1351), "west": s(1141, 646)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(100, 27, 137, 52)
V_W = V(66, 24, 140, 53)
STOPS = [
    stop(907, "Abaoji unites the Khitans, herders and horsemen of the north-east, in 907. He soon calls himself emperor, like China's.", V_ALL,
         [("capital", 119.36, 43.99, "Shangjing")]),
    stop(926, "In 926 he destroys the kingdom of Balhae, in today's Manchuria and North Korea.", V_ALL,
         [("battle", 129.15, 44.11, "Balhae's capital")]),
    stop(938, "A Chinese emperor needs Khitan help. In 938 he pays with land, including today's Beijing. China wants it back for centuries.", V_ALL,
         [("city", 116.4, 39.9, "Beijing")]),
    stop(960, "It has two governments: one for herders who live in tents, and one, with Chinese laws, for farmers and towns.", V_ALL,
         [("capital", 119.36, 43.99, "Shangjing")]),
    stop(1005, "In 1005 the Liao and China's Song dynasty make peace as equals. China pays silver and silk every year.", V_ALL,
         [("star", 115.03, 35.76, "Chanyuan")]),
    stop(1115, "The Jurchens, hunters and farmers of the far north-east, rebel. In 1115 their leader Aguda founds his own dynasty, the Jin.", V_ALL,
         [("capital", 126.99, 45.48, "Jin capital")]),
    stop(1125, "The Jurchens and the Song join forces. The last Liao emperor is caught in 1125.", V_ALL,
         [("battle", 113.3, 40.08, "Datong")]),
    stop(1132, "A Khitan prince leads his people far to the west, and founds a new empire in Central Asia. It lasts until 1218.", V_W,
         [("capital", 75.25, 42.75, "Balasagun")]),
]
