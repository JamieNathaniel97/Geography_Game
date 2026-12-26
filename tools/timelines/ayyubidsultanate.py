"""The Ayyubid Sultanate, 1171–1260 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Ayyubid Sultanate (state 94; its shape of 1177, cut to Egypt, stands for 1171), Zengid Dynasty, the crusader states, Byzantine
Empire, Sultanate of Rum, Mamluk Sultanate and Ilkhanate.

Facts: English Wikipedia, in my own words: "Saladin" (Egypt, 1169–1171; Damascus, 1174; Hattin and Jerusalem, 1187; the truce of 1192), "Ayyubid
dynasty" (Jerusalem given to Frederick II in 1229; the last sultan of Egypt killed in 1250), "Battle of Hattin".
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Ayyubid Sultanate, 1171–1260"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["ayyubid"]
MIN, MAX = 1171, 1261
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "ayyubid": {"n": "Ayyubid Sultanate", "short": "Ayyubids", "col": colour(94), "years": "1171–1260", "cap": "Cairo, Damascus",
        "note": "A Kurdish family, named after Saladin's father, Ayyub. Its princes shared out the land among themselves."},
    "zengid": {"n": "Zengid lands", "short": "Zengids", "col": "#6f97c9", "years": "1127–1250", "cap": "Mosul, Aleppo",
        "note": "Turkish rulers of Syria and northern Iraq. Saladin had served them."},
    "crusader": {"n": "Crusader states", "short": "Crusaders", "col": "#c9c2a0", "years": "1098–1291", "cap": "Jerusalem, then Acre"},
    "mamluk": {"n": "Mamluk Sultanate", "short": "Mamluks", "col": "#8aa04e", "years": "1250–1517", "cap": "Cairo"},
    "mongol": {"n": "Ilkhanate", "short": "Mongols of Persia", "col": colour(576), "years": "1256–1335", "cap": "Maragheh"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    within = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    return cells([
        (1171, {"ayyubid": within(s(1177, 94), 19, 20, 34.95, 33), "zengid": within(s(1172, 1579), 34.95, 32, 46, 39), "crusader": s(1172, 749, 1082, 246)}),
        (1174, {"ayyubid": s(1178, 94), "zengid": s(1178, 1579), "crusader": s(1178, 749, 1082, 246)}),
        (1187, {"ayyubid": s(1190, 94), "zengid": s(1190, 1579), "crusader": s(1190, 749, 1082, 246)}),
        (1192, {"ayyubid": s(1194, 94), "zengid": s(1204, 1579), "crusader": s(1194, 749, 1082, 246)}),
        (1229, {"ayyubid": s(1238, 94), "crusader": s(1232, 749, 1082)}),
        (1250, {"mamluk": within(s(1252, 912), 19, 20, 34.95, 33), "ayyubid": within(s(1252, 912), 34.95, 29.3, 46, 39), "crusader": s(1252, 749, 1082)}),
        (1260, {"mamluk": s(1262, 912), "mongol": s(1296, 576), "crusader": s(1262, 749, 1082)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(19, 11, 50, 40)
V_J = V(30, 27, 43, 38.5)
STOPS = [
    stop(1171, "Saladin, a Kurdish general, ends the Fatimid caliphate in 1171 and rules Egypt, for the sultan of Syria.", V_ALL,
         [("capital", 31.25, 30.05, "Cairo")]),
    stop(1174, "When the sultan dies in 1174 Saladin takes Damascus. His family wins Yemen, and the holy cities of Mecca and Medina honour him.", V_ALL,
         [("capital", 36.31, 33.51, "Damascus")]),
    stop(1187, "He beats the crusaders at Hattin, in 1187, and takes Jerusalem. Most of its people buy their freedom and leave, but thousands become slaves.", V_J,
         [battle("Battle of Hattin", "Hattin"), ("city", 35.23, 31.78, "Jerusalem")]),
    stop(1192, "Richard the Lionheart leads a crusade against him. In 1192 they agree: the city stays Muslim, but Christian pilgrims may visit.", V_J,
         [("city", 35.08, 32.93, "Acre"), ("city", 35.23, 31.78, "Jerusalem")]),
    stop(1229, "Saladin dies in 1193, and his family quarrels. In 1229 his nephew al-Kamil gives Jerusalem to a German emperor, by treaty. It's lost again in 1244.", V_J,
         [("star", 35.23, 31.78, "Jerusalem")]),
    stop(1250, "In 1250 the family's own slave soldiers, the Mamluks, kill the sultan of Egypt. For a few weeks a woman, Shajar al-Durr, rules.", V_ALL,
         [("capital", 31.25, 30.05, "Cairo")]),
    stop(1260, "The Mongols end Ayyubid rule in Syria in 1260. Only one small branch, at Hama, lasts longer.", V_ALL,
         [("battle", 37.16, 36.2, "Aleppo")]),
]
