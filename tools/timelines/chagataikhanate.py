"""The Chagatai Khanate, 1227–1680s (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Chagatai Khanate (state 175; its first shape, of 1294, stands for the years from 1227), Moghulistan and its two halves (941,
1538, 361), Timurid Empire, Yuan Dynasty and Dzungar Khanate. What the source gets wrong is put right in tools/medieval.py.

Facts: English Wikipedia, in my own words: "Chagatai Khanate" (Almaliq; split in two in the 1340s; the west lost to Timur; the last land lost to the
Dzungars in 1680), "Tughlugh Timur" (Muslim khan of the east from about 1347).
"""
import functools

import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Chagatai Khanate, 1227–1680s"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["chagatai"]
MIN, MAX = 1227, 1700
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "chagatai": {"n": "Chagatai Khanate", "short": "Chagatai Khanate", "col": colour(175), "years": "1227–1680s", "cap": "Almaliq",
        "note": "Named after Chagatai, the second son of Genghis Khan. The language of Timur and Babur, Chagatai Turkic, is called after it too."},
    "west": {"n": "The western half", "short": "The west", "col": colour(175), "light": True, "years": "1340s–1370", "cap": "Samarkand and others",
        "note": "Also called Transoxiana: the land beyond the river Oxus."},
    "timur": {"n": "Timur's empire", "short": "Timur", "col": colour(1466), "years": "1370–1507", "cap": "Samarkand"},
    "yuan": {"n": "Yuan dynasty", "short": "Yuan China", "col": colour(1567), "years": "1271–1368", "cap": "Beijing"},
    "dzungar": {"n": "Dzungar Khanate", "short": "Dzungars", "col": colour(342), "years": "1634–1758", "cap": "Ghulja",
        "note": "The last great nomad empire of the steppe, of the Oirat Mongols."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    return cells([
        (1227, {"chagatai": s(1296, 175)}),
        (1300, {"chagatai": s(1296, 175), "yuan": cut(s(1296, 1567), s(1296, 175))}),
        (1347, {"chagatai": s(1355, 175), "west": cut(s(1296, 175), s(1355, 175))}),
        (1370, {"chagatai": s(1378, 175), "timur": s(1378, 1466)}),
        (1402, {"timur": medieval.timur(1402), "chagatai": s(1404, 175)}),
        (1465, {"chagatai": s(1465, 941), "timur": s(1465, 1466)}),
        (1520, {"chagatai": s(1522, 1538, 361)}),
        (1680, {"dzungar": s(1684, 342), "chagatai": cut(s(1684, 361), s(1684, 342))}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(56, 28, 102, 51)
STOPS = [
    stop(1227, "When Genghis Khan dies, in 1227, his son Chagatai has the middle of Asia: grassland, deserts and Silk Road cities.", V_ALL,
         [("capital", 80.7, 44.1, "Almaliq")]),
    stop(1300, "For over 30 years they fight their cousin Kublai and his heir, and raid India. In 1304 the Mongol khans make peace, and trade picks up.", V_ALL,
         [("capital", 80.7, 44.1, "Almaliq")]),
    stop(1347, "In the 1340s it splits. The west has towns and farms, and is Muslim. In the east, herders keep to Mongol ways.", V_ALL,
         [("city", 66.98, 39.65, "Samarkand"), ("capital", 80.7, 44.1, "Almaliq")]),
    stop(1370, "In 1370 Timur takes over the west. He keeps a khan of Chagatai's family on the throne, but rules himself.", V_ALL,
         [("capital", 66.98, 39.65, "Samarkand")]),
    stop(1465, "The eastern part lives on as Moghulistan. \"Mughal\", the name of India's emperors, comes from the same word: Mongol.", V_ALL,
         [("city", 75.99, 39.47, "Kashgar")]),
    stop(1520, "The khans lose the grassland to Kazakhs and Kyrgyz, and rule from the oasis towns.", V_ALL,
         [("capital", 77.24, 38.42, "Yarkand")]),
    stop(1680, "In about 1680 the Dzungars, Mongols from the north, take the last towns. The family had ruled there for 450 years.", V_ALL,
         [("battle", 77.24, 38.42, "Yarkand")]),
]
