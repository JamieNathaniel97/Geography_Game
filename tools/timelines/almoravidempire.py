"""The Almoravid Empire, 1054–1147 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Almoravid Dynasty (state 60; its first shape, of 1056, stands for 1054), Almohad Caliphate, the taifas (small Muslim states) and
the Christian kingdoms of Spain.

Facts: English Wikipedia, in my own words: "Almoravid dynasty" (Ibn Yasin; Marrakesh, about 1070; Sagrajas, 1086; ended by the Almohads in 1147),
"Yusuf ibn Tashfin". Whether they conquered Ghana is debated.
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Almoravid Empire, 1054–1147"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["almoravid"]
MIN, MAX = 1054, 1148
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "almoravid": {"n": "Almoravid Empire", "short": "Almoravids", "col": colour(60), "years": "about 1054–1147", "cap": "Marrakesh",
        "note": "Berbers from the Sahara. The men covered their faces, as Tuareg men still do."},
    "taifa": {"n": "Muslim taifas of Spain", "short": "Taifas", "col": "#b9a27a", "years": "from 1031",
        "note": "Small states left when the caliphate of Córdoba broke up."},
    "christian": {"n": "Christian kingdoms of Spain", "short": "Christian kingdoms", "col": "#8fa7c9",
        "note": "León, Castile, Navarre, Aragon and later Portugal."},
    "almohad": {"n": "Almohad Caliphate", "short": "Almohads", "col": colour(59), "years": "about 1121–1269", "cap": "Marrakesh"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (1054, {"almoravid": s(1058, 60), "taifa": s(1058, 40), "christian": s(1058, 706)}),
        (1070, {"almoravid": s(1070, 60), "taifa": s(1070, 40), "christian": s(1070, 762, 706, 687)}),
        (1086, {"almoravid": s(1086, 60), "taifa": s(1086, 40), "christian": s(1086, 706, 687, 219)}),
        (1110, {"almoravid": s(1115, 60), "christian": s(1115, 706, 687, 219)}),
        (1140, {"almoravid": s(1141, 60), "almohad": s(1141, 59), "christian": s(1141, 706, 687, 219, 779)}),
        (1147, {"almohad": s(1149, 59), "christian": s(1149, 706, 687, 219, 793, 779), "almoravid": s(1149, 60)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-18, 15, 6, 44)
V_N = V(-13, 28, 5, 44)
STOPS = [
    stop(1054, "In the Sahara a strict preacher, Ibn Yasin, joins with Berber camel herders. In the 1050s they take both ends of a desert gold road.", V_ALL,
         [("city", -4.28, 31.28, "Sijilmasa"), ("city", -10.4, 17.43, "Awdaghust")]),
    stop(1070, "They cross the Atlas mountains, and in about 1070 found Marrakesh. The name Morocco comes from it.", V_ALL,
         [("capital", -7.99, 31.63, "Marrakesh")]),
    stop(1086, "Spain's Muslim rulers ask for help against the Christian kings. In 1086 Yusuf ibn Tashfin crosses the sea, and wins at Sagrajas.", V_N,
         [battle("Battle of Sagrajas", "Sagrajas")]),
    stop(1110, "Then he takes the Muslim states for himself. By 1110 the empire reaches from the southern Sahara almost to the Pyrenees.", V_ALL,
         [("capital", -7.99, 31.63, "Marrakesh"), ("city", -0.89, 41.65, "Zaragoza")]),
    stop(1140, "Zaragoza is lost to Aragon in 1118. In the Atlas, a new movement, the Almohads, says that the Almoravids aren't true Muslims.", V_ALL,
         [("battle", -0.89, 41.65, "Zaragoza"), ("city", -8.23, 30.98, "Tinmel")]),
    stop(1147, "In 1147 the Almohads take Marrakesh and kill the last ruler. Only the Balearic Islands hold out.", V_ALL,
         [("battle", -7.99, 31.63, "Marrakesh")]),
]
