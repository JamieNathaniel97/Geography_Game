"""The Xiongnu, 209 BC to AD 91 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Xiongnu (state 1555) and Southern Xiongnu (1354), Qin Dynasty and Han Dynasty. Steppe peoples moved with their herds: the borders
are rough. What the source gets wrong is put right in tools/chinalands.py.

Facts: English Wikipedia, in my own words: "Xiongnu", "Modu Chanyu" (the whistling arrows are a tale told by the Chinese historian Sima Qian), "Battle
of Baideng" (200 BC), "Han–Xiongnu War" (from 133 BC; Mobei, 119 BC; the north beaten in AD 89 and 91). A link with the Huns is debated.
"""
import functools

import chinalands
import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Xiongnu, 209 BC to AD 91"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["xiongnu"]
MIN, MAX = -209, 100
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "xiongnu": {"n": "Xiongnu", "short": "Xiongnu", "col": colour(1555), "years": "209 BC to AD 91", "cap": "a moving court, at Longcheng in summer",
        "note": "Herders and horse archers of the steppe, led by a chanyu. Nobody knows for sure what language they spoke."},
    "south": {"n": "Southern Xiongnu", "short": "Southern Xiongnu", "col": colour(1555), "light": True, "years": "from AD 48",
        "note": "They lived inside the Han empire's borders, and fought for it."},
    "qin": {"n": "Qin dynasty", "short": "Qin China", "col": colour(1154), "years": "221–206 BC", "cap": "Xianyang"},
    "han": {"n": "Han dynasty", "short": "Han China", "col": colour(531), "years": "202 BC to AD 220", "cap": "Chang'an, then Luoyang"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    han = chinalands.han
    return cells([
        # (China first: the source's Xiongnu overlap it, as far as Beijing and Shenyang)
        (-209, {"qin": chinalands.qin(), "xiongnu": s(-208, 1555)}),
        (-200, {"han": han(-200), "xiongnu": s(-203, 1555)}),
        (-176, {"han": han(-170), "xiongnu": s(-170, 1555)}),
        (-119, {"han": han(-119), "xiongnu": s(-110, 1555)}),
        (-108, {"han": han(-91), "xiongnu": s(-91, 1555)}),
        (-51, {"han": han(-50), "xiongnu": s(-60, 1555)}),
        (48, {"south": s(51, 1354), "xiongnu": s(51, 1555), "han": han(51)}),
        (91, {"xiongnu": s(91, 1555), "south": s(91, 1354), "han": han(91)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(74, 28, 130, 55)
V_E = V(95, 30, 125, 50)
STOPS = [
    stop(-209, "In 209 BC Modu kills his father and leads the Xiongnu. A Chinese tale says he trained his men to shoot wherever he shot.", V_ALL,
         [("capital", 102.8, 47.2, "Longcheng")]),
    stop(-200, "In 200 BC his horsemen trap the emperor of China for seven days. After that China sends silk, wine, grain and brides to buy peace.", V_E,
         [("battle", 113.3, 40.08, "Baideng")]),
    stop(-176, "The Xiongnu beat their rivals, the Yuezhi, and rule the steppe from Manchuria to Central Asia.", V_ALL,
         [("capital", 102.8, 47.2, "Longcheng")]),
    stop(-119, "Emperor Wu of China fights back. In 119 BC his generals cross the Gobi desert and drive the Xiongnu north.", V_ALL,
         [("battle", 103, 45.5, "Mobei")]),
    stop(-51, "Rival leaders fight each other. In 51 BC one of them, Huhanye, bows to the Han emperor in return for help.", V_ALL,
         [("capital", 108.95, 34.3, "Chang'an")]),
    stop(48, "In AD 48 the Xiongnu split for good. The southern half moves inside China's borders.", V_ALL,
         [("city", 110, 40.6, "Ordos")]),
    stop(91, "China and the southern Xiongnu beat the northern ones in 89 and 91. Some historians think that the Huns were descended from them.", V_ALL),
]
