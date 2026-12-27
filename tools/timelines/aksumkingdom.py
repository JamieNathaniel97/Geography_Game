"""The Kingdom of Aksum, about 100–960 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Kingdom of Axum (state 691; its first shape stands for 100), Himyarite Kingdom, Sasanian Empire, and Rashidun and Umayyad
Caliphates. What the source gets wrong is put right in tools/medieval.py.

Facts: English Wikipedia, in my own words: "Kingdom of Aksum" (one of the four great powers of the 3rd century for Mani; coins from Endybis on, about
270; Muslims given refuge in 615), "Ezana of Axum", "Obelisk of Axum" (24 metres; taken to Italy in 1937, given back in 2005).
"""
import functools

import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Kingdom of Aksum, about 100–960"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["aksum"]
MIN, MAX = 100, 960
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "aksum": {"n": "Kingdom of Aksum", "short": "Aksum", "col": colour(691), "years": "about 100–960", "cap": "Aksum",
        "note": "A kingdom of today's Eritrea and northern Ethiopia, rich from the Red Sea trade."},
    "himyar": {"n": "Himyar", "short": "Himyar", "col": "#d9c24a", "years": "about 110 BC to AD 525", "cap": "Zafar",
        "note": "A kingdom in today's Yemen. Its kings became Jews in the 380s or so."},
    "persia": {"n": "Sasanian Persian Empire", "short": "Persia", "col": colour(1286), "years": "224–651", "cap": "Ctesiphon"},
    "caliph": {"n": "The caliphs' empire", "short": "Caliphate", "col": colour(1491), "cap": "Damascus, then Baghdad"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "dahlak", "aksum": "aksum"}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (100, {"aksum": s(100, 691), "himyar": s(110, 539)}),
        (270, {"aksum": s(240, 691), "himyar": s(285, 539), "persia": s(290, 1286)}),
        (330, {"aksum": s(330, 691), "himyar": s(330, 539), "persia": s(330, 1286)}),
        (525, {"aksum": s(536, 691), "persia": s(536, 1286)}),
        (575, {"aksum": s(580, 691), "persia": s(580, 1286)}),
        (614, {"aksum": s(614, 691), "persia": s(618, 1286)}),
        (629, {"aksum": s(629, 691), "persia": s(631, 1286)}),
        (642, {"aksum": s(642, 691), "caliph": s(650, 1159)}),
        (700, {"aksum": s(700, 691), "caliph": medieval.umayyad(700)}),
        (960, {"aksum": s(940, 691)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(31, 8, 56, 29)
V_A = V(33, 9, 50, 22)
STOPS = [
    stop(100, "Aksum grows rich from its port, Adulis. Ships carry ivory, gold and tortoiseshell away, and bring back cloth, glass and wine.", V_A,
         [("capital", 38.72, 14.13, "Aksum"), ("city", 39.66, 15.26, "Adulis")]),
    stop(270, "In about 270 it makes its own coins, some of gold. The prophet Mani ranks it with Rome, Persia and China: the world's four great powers.", V_ALL,
         [("capital", 38.72, 14.13, "Aksum")]),
    stop(330, "In about 330 King Ezana becomes a Christian, one of the first rulers in the world to do so.", V_A,
         [("star", 38.72, 14.13, "Aksum")]),
    stop(350, "Kings are buried under giant carved stones. One is 24 metres tall. Italy took it to Rome in 1937, and gave it back in 2005.", V_A,
         [("star", 38.72, 14.13, "Aksum")]),
    stop(525, "In the 520s King Kaleb sends a fleet to Yemen, whose Jewish king has been killing Christians. Aksum rules both sides of the sea.", V_ALL,
         [("battle", 44.4, 14.21, "Zafar")]),
    stop(575, "In the 570s Persia drives Aksum out of Yemen.", V_ALL,
         [("battle", 44.2, 15.35, "Sanaa")]),
    stop(615, "In about 615 its Christian king gives a home to some of Muhammad's first followers, who are fleeing from Mecca.", V_ALL,
         [("city", 39.83, 21.42, "Mecca"), ("capital", 38.72, 14.13, "Aksum")]),
    stop(700, "Muslim ships now rule the Red Sea trade. Aksum stops making coins, and its people move to the hills inland.", V_ALL,
         [("city", 39.66, 15.26, "Adulis")]),
    stop(960, "The kingdom ends in about 960. Tradition says a queen called Gudit burnt its churches. Ethiopia is still mostly Christian today.", V_A,
         [("city", 38.72, 14.13, "Aksum")]),
]
