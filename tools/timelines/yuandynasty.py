"""The Yuan dynasty, 1271–1368 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Yuan Dynasty (state 1567; its first shape, of 1294, stands for the years from 1271, less the Song's land), Southern Song, Goryeo,
Ming Dynasty and Northern Yuan. What the source gets wrong is put right in tools/chinalands.py.

Facts: English Wikipedia, in my own words: "Yuan dynasty" (1271–1368), "Kublai Khan" (Dadu, now Beijing; Xanadu), "Mongol invasions of Japan" (1274
and 1281; how much the storms did is debated), "Red Turban Rebellions" (1351–1368). Whether Marco Polo really reached China was once doubted; most
historians now think he did.
"""
import functools

import chinalands
import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Yuan dynasty, 1271–1368"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["yuan"]
MIN, MAX = 1271, 1370
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "yuan": {"n": "Yuan dynasty", "short": "Yuan China", "col": colour(1567), "years": "1271–1368", "cap": "Beijing (Dadu)",
        "note": "The Mongol khans who ruled China. The other Mongol khanates followed them only in name."},
    "song": {"n": "Southern Song", "short": "Song", "col": colour(1351), "years": "to 1279", "cap": "Hangzhou"},
    "goryeo": {"n": "Goryeo", "short": "Goryeo", "col": colour(488), "years": "918–1392", "cap": "Kaesong",
        "note": "Korea, whose kings had to obey the Mongols."},
    "ming": {"n": "Ming dynasty", "short": "Ming China", "col": colour(937), "years": "1368–1644", "cap": "Nanjing"},
    "north": {"n": "Northern Yuan", "short": "Northern Yuan", "col": colour(1567), "light": True, "years": "from 1368", "cap": "Karakorum and others",
        "note": "The Mongol khans, back on the steppe. Their generals held the north-west until 1369, and a prince held Yunnan until 1382."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    WEST = tlkit.polygonal(s(1365, 1567).intersection(tlkit.admin1("CHN", ["Shaanxi", "Ningxia", "Gansu", "Yunnan"])))  # (held by Yuan generals until 1369, and Yunnan by a Yuan prince until 1382)
    return cells([
        (1271, {"yuan": cut(s(1296, 1567), s(1262, 1351)), "song": s(1262, 1351)}),
        (1279, {"yuan": s(1296, 1567)}),
        (1360, {"yuan": s(1365, 1567), "goryeo": s(1365, 488)}),
        (1368, {"ming": chinalands.ming(1368), "north": cut(tlkit.union(s(1378, 1015), WEST), chinalands.ming(1368)), "goryeo": s(1378, 488)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(76, 17, 142, 58)
V_J = V(104, 18, 141, 46)
STOPS = [
    stop(1271, "Kublai, a grandson of Genghis Khan, rules Mongolia and northern China. In 1271 he gives his empire a Chinese name: Yuan, \"the origin\".", V_ALL,
         [("capital", 116.4, 39.9, "Dadu (Beijing)")]),
    stop(1279, "By 1279 he has beaten the Song. For the first time, people from outside rule all of China.", V_ALL,
         [("battle", 113.03, 22.2, "Yamen")]),
    stop(1281, "In 1274 and 1281 he sends fleets to Japan. The Japanese fight hard, and storms wreck many of his ships.", V_J,
         [("battle", 130.35, 33.62, "Hakata Bay")]),
    stop(1292, "Marco Polo of Venice says he spent 17 years here. Europe can hardly believe his tales of paper money and huge cities.", V_ALL,
         [("capital", 116.4, 39.9, "Dadu"), ("city", 120.16, 30.25, "Hangzhou")]),
    stop(1330, "Mongols come first in law and for top jobs, then Central Asians. The Chinese, by far the most people, come last.", V_ALL,
         [("capital", 116.4, 39.9, "Dadu")]),
    stop(1351, "Floods, plague and worthless paper money bring misery. In 1351 workers on the Yellow River dykes rise up, in red headscarves.", V_J,
         [("battle", 115.8, 32.9, "Yingzhou")]),
    stop(1368, "One rebel, a poor farmer's son, takes Beijing in 1368 and founds the Ming dynasty. The Mongols ride back to the steppe.", V_ALL,
         [("battle", 116.4, 39.9, "Beijing"), ("capital", 118.8, 32.06, "Nanjing")]),
]
