"""The Qin dynasty, 356–206 BC (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Qin (state 1153; its shape of 337 BC stands for 356), Qin Dynasty (1154), and the Warring States as one (42), without Qin's land.

Facts: English Wikipedia, in my own words: "Qin dynasty" (221–206 BC), "Qin Shi Huang" (king at 13 in 246 BC; died 210 BC), "Battle of Changping" (260
BC), "Burning of books and burying of scholars" (213 and 212 BC; doubted in part), "Terracotta Army" (more than 8,000 soldiers; found in 1974), "Great
Wall of China".
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Qin dynasty, 356–206 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["qin"]
MIN, MAX = -356, -206
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "qin": {"n": "Qin", "short": "Qin", "col": colour(1154), "years": "221–206 BC (a kingdom before)", "cap": "Xianyang",
        "note": "Pronounced \"chin\": our word China probably comes from it."},
    "states": {"n": "The other Warring States", "short": "Other Warring States", "col": "#b9a27a", "years": "about 475–221 BC",
        "note": "Six large kingdoms, Qi, Chu, Yan, Han, Zhao and Wei, and some small ones."},
    "han": {"n": "Han dynasty", "short": "Han", "col": "#5fa36b", "years": "from 206 BC", "cap": "Chang'an"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    # Qin's heartland, the Wei valley with its capital, which the source leaves out until 315 BC: from the shape of that year, drawn by hand, roughly
    WEI = tlkit.polygonal(s(-315, 1153).intersection(shapely.Polygon([(104.9, 34.9), (105.3, 34.35), (106.2, 34.3), (106.9, 34.0), (107.7, 33.9), (108.6, 33.95), (109.5, 34.1), (110.35, 34.45), (110.6, 35.2), (110, 36), (108.2, 35.9), (106.6, 35.7), (105.6, 35.4)])))
    return cells([
        (-356, {"qin": tlkit.union(s(-350, 1153), WEI), "states": s(-350, 42)}),
        (-316, {"qin": s(-315, 1153), "states": s(-315, 42)}),
        (-260, {"qin": s(-277, 1153), "states": s(-277, 42)}),
        (-221, {"qin": s(-218, 1154)}),
        (-214, {"qin": s(-210, 1154)}),
        (-206, {"han": s(-200, 531)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(98, 21, 126, 43)
V_N = V(101, 28, 123, 42)
STOPS = [
    stop(-356, "China is seven big kingdoms at war. In the 350s BC, in Qin, the minister Shang Yang rewards soldiers and farmers, and punishes harshly.", V_N,
         [("capital", 108.7, 34.33, "Xianyang")]),
    stop(-316, "In 316 BC Qin takes the rich plain of Sichuan. The river works it builds there still water the fields today.", V_N,
         [("city", 104.07, 30.66, "Chengdu")]),
    stop(-260, "At Changping, in 260 BC, Qin beats Zhao. Its general is said to have had hundreds of thousands of prisoners killed.", V_N,
         [battle("Battle of Changping", "Changping")]),
    stop(-221, "By 221 BC Qin's king has conquered all the others. He calls himself Shi Huangdi, First Emperor.", V_N,
         [("capital", 108.7, 34.33, "Xianyang")]),
    stop(-214, "One script, one kind of coin, one set of weights. His armies go south to the sea, and workers join up walls in the north. Many die.", V_ALL,
         [("city", 113.26, 23.13, "Panyu"), ("star", 110, 41, "Great Wall")]),
    stop(-210, "He has books burnt, and wants to live for ever. He dies in 210 BC. Thousands of clay soldiers guard his tomb.", V_N,
         [("star", 109.27, 34.38, "Terracotta Army")]),
    stop(-206, "People rebel within a year, and Qin falls in 206 BC. After a civil war Liu Bang founds the Han dynasty, which keeps much of its system.", V_ALL,
         [battle("Battle of Gaixia", "Gaixia")]),
]
