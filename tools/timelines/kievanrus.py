"""Kyivan Rus', 862–1240 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Kievan Rus' (state 680; its first shape, of 882, stands from then on), the principalities it broke into, the Republic of
Novgorod, Khazaria, Byzantine Empire and Mongol Empire. What the source gets wrong is put right in tools/chinalands.py.

Facts: English Wikipedia, in my own words: "Kievan Rus'" (Rurik, 862, from the Primary Chronicle, written in the 1110s; Oleg, 882; Khazaria beaten in
the 960s), "Vladimir the Great" (baptised in about 988), "Yaroslav the Wise", "Siege of Kiev (1240)". Ukraine, Russia and Belarus all trace their
history back to it.
"""
import functools

import chinalands
import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "Kyivan Rus', 862–1240"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["kievan-rus"]
MIN, MAX = 862, 1242
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "rus": {"n": "Kyivan Rus'", "short": "Kyivan Rus'", "col": colour(680), "years": "882–1240", "cap": "Kyiv",
        "note": "Also spelt Kievan Rus'. A union of Slavic, Finnic and other peoples under a family of Norse origin."},
    "princes": {"n": "Principalities of Rus'", "short": "Princes of Rus'", "col": colour(680), "light": True, "years": "from about 1132",
        "note": "Members of one family, who ruled their own lands and fought over Kyiv."},
    "khazars": {"n": "Khazaria", "short": "Khazars", "col": colour(672), "years": "about 650–969", "cap": "Atil"},
    "byzantium": {"n": "Byzantine Empire", "short": "Byzantium", "col": "#b07ac8", "cap": "Constantinople"},
    "mongol": {"n": "Mongol Empire", "short": "Mongols", "col": colour(943), "years": "1206–1368", "cap": "Karakorum"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian", "byz": [("byzantium", None, 1204.35)]}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    # (Cliopatria gives Volhynia the whole steppe as far as the Danube and the Don, which was the Cumans')
    volhynia = tlkit.polygonal(s(1160, 1130).intersection(tlkit.box(20, 49.6, 31, 55)))
    return cells([
        (862, {"khazars": s(862, 672), "byzantium": s(862, 154)}),
        (882, {"rus": s(883, 680), "khazars": s(883, 672), "byzantium": s(883, 154)}),
        (965, {"rus": s(966, 680), "byzantium": s(966, 154)}),
        (988, {"rus": s(992, 680), "byzantium": s(992, 154)}),
        (1037, {"rus": s(1037, 680), "byzantium": s(1037, 154)}),
        (1132, {"princes": tlkit.union(volhynia, s(1160, 1086, 1113, 1095, 1117, 1108, 1114, 1017, 1090, 1101, 1128, 1087)), "byzantium": s(1160, 154)}),
        (1240, {"princes": chinalands.free_rus(1240), "mongol": chinalands.mongol(1241)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(20, 40, 52, 61.5)
V_K = V(22, 44, 45, 61)
STOPS = [
    stop(862, "An old chronicle says that quarrelling tribes invited Rurik, a Viking, to rule them in 862. He settles at Novgorod.", V_ALL,
         [("city", 31.27, 58.52, "Novgorod")]),
    stop(882, "His kinsman Oleg takes Kyiv in 882, and makes it the capital. Boats carry furs, honey and slaves down the Dnipro to Constantinople.", V_ALL,
         [("capital", 30.52, 50.45, "Kyiv")]),
    stop(965, "In the 960s Prince Sviatoslav destroys the empire of the Khazars, on the lower Volga and Don.", V_ALL,
         [("battle", 42.1, 47.77, "Sarkel")]),
    stop(988, "Prince Volodymyr (Vladimir) becomes a Christian in about 988, and has the people of Kyiv baptised in the river.", V_ALL,
         [("star", 30.52, 50.45, "Kyiv")]),
    stop(1037, "Yaroslav the Wise builds St Sophia's cathedral in Kyiv. His daughters marry the kings of France, Norway and Hungary.", V_ALL,
         [("capital", 30.52, 50.45, "Kyiv")]),
    stop(1132, "After 1132 it breaks up, in time into about a dozen principalities. The princes are one family, but they fight over Kyiv.", V_K,
         [("city", 30.52, 50.45, "Kyiv"), ("city", 31.27, 58.52, "Novgorod"), ("city", 40.41, 56.13, "Vladimir")]),
    stop(1240, "In December 1240 the Mongols storm Kyiv, and kill most of its people. Ukraine, Russia and Belarus all look back to Rus' as their beginning.", V_ALL,
         [("battle", 30.52, 50.45, "Kyiv")]),
]
