"""The Ilkhanate, 1256–1335 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Ilkhanate (state 576; its first shape, of 1294, stands for the years from 1258), Golden Horde, Mamluk Sultanate, Jalayirid
Sultanate, Chobanids and Muzaffarids.

Facts: English Wikipedia, in my own words: "Ilkhanate" (Hulegu; Maragheh's observatory; the last ilkhan died in 1335), "Hulegu Khan", "Siege of
Baghdad" (1258; the number killed is given from 90,000 to a million or more), "Ghazan" (Muslim from 1295).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Ilkhanate, 1256–1335"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["ilkhanate"]
MIN, MAX = 1256, 1345
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "ilkhan": {"n": "Ilkhanate", "short": "Ilkhanate", "col": colour(576), "years": "1256–1335", "cap": "Maragheh, Tabriz, Soltaniyeh",
        "note": "The Mongols of Persia. \"Ilkhan\" means a khan under the Great Khan."},
    "caliph": {"n": "Abbasid Caliphate", "short": "Caliphate", "col": "#6f97c9", "years": "750–1258", "cap": "Baghdad",
        "note": "By now the caliph ruled only today's Iraq."},
    "mamluk": {"n": "Mamluk Sultanate", "short": "Mamluks", "col": colour(912), "years": "1250–1517", "cap": "Cairo"},
    "horde": {"n": "Golden Horde", "short": "Golden Horde", "col": colour(486), "years": "1242–1502", "cap": "Sarai"},
    "heirs": {"n": "Rival states after the Ilkhans", "short": "Rival states", "col": colour(576), "light": True, "years": "after 1335",
        "note": "Families of generals and governors, such as the Jalayirids and the Chobanids."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    within = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    return cells([
        (1256, {"caliph": s(1250, 43), "ilkhan": cut(s(1296, 576), s(1250, 43)), "horde": cut(s(1296, 486), s(1296, 576))}),
        (1258, {"ilkhan": s(1296, 576), "mamluk": within(s(1262, 912), 19, 20, 35, 32), "horde": cut(s(1296, 486), s(1296, 576))}),
        (1260, {"ilkhan": s(1296, 576), "mamluk": s(1262, 912), "horde": cut(s(1296, 486), s(1296, 576))}),
        (1307, {"ilkhan": s(1307, 576), "mamluk": s(1307, 912), "horde": cut(s(1307, 486), s(1307, 576))}),
        (1335, {"heirs": s(1338, 576), "mamluk": s(1338, 912), "horde": cut(s(1338, 486), s(1338, 576))}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(27, 23, 71, 47)
V_W = V(30, 28, 56, 42)
STOPS = [
    stop(1256, "The Great Khan sends his brother Hulegu west. In 1256 he crosses into Persia, and takes the mountain castles of the Assassins.", V_ALL,
         [("battle", 50.59, 36.44, "Alamut")]),
    stop(1258, "In 1258 he takes Baghdad, kills the caliph, and lets his army loose. Hundreds of thousands of people may have died.", V_ALL,
         [battle("Siege of Baghdad", "Baghdad")]),
    stop(1260, "He takes Aleppo and Damascus. But the Mamluks of Egypt beat the army he leaves behind, at Ain Jalut.", V_W,
         [battle("Battle of Ain Jalut", "Ain Jalut")]),
    stop(1275, "At Maragheh he has a great observatory built. Chinese and Persian astronomers and doctors share what they know.", V_ALL,
         [("star", 46.21, 37.4, "Maragheh")]),
    stop(1295, "Khan Ghazan becomes a Muslim in 1295, and most Mongols here follow. He makes taxes fairer, and has a history of the whole known world written.", V_ALL,
         [("capital", 46.29, 38.08, "Tabriz")]),
    stop(1307, "A new capital rises at Soltaniyeh. The blue dome over Khan Öljaitü's tomb is one of the largest brick domes in the world.", V_ALL,
         [("capital", 48.8, 36.43, "Soltaniyeh")]),
    stop(1335, "The last strong khan dies without a son in 1335. His generals split the land, until Timur takes it all.", V_ALL,
         [("capital", 48.8, 36.43, "Soltaniyeh")]),
]
