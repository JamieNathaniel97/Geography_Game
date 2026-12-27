"""The Ayyubid Sultanate, 1171–1260 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: tools/medieval.py, from Cliopatria's Ayyubid Sultanate (state 94), Zengid Dynasty, crusader states and Mamluk Sultanate; and its Ilkhanate.

Facts: English Wikipedia, in my own words: "Saladin" (Egypt, 1169–1171; Damascus, 1174; Hattin and Jerusalem, 1187; the truce of 1192), "Ayyubid
dynasty" (Jerusalem given to Frederick II in 1229; the last sultan of Egypt killed in 1250), "Battle of Hattin".
"""
import functools

import medieval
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
    now = lambda y: {"crusader": medieval.crusader(y), "mamluk": medieval.mamluk(y), "ayyubid": medieval.ayyubid(y), "zengid": medieval.zengid(y)}
    return cells([(1171, now(1171.8)), (1174, now(1174.9)), (1183.5, now(1183.5)), (1187, now(1187.85)), (1189.3, now(1189.3)), (1192, now(1192.75)), (1197.8, now(1197.8)),
                  (1229, now(1229.3)), (1244.7, now(1244.7)), (1250, now(1250.5)), (1260, {**now(1260.8), "mongol": states((576, 1296))})], HOLDERS, tiny=0.02)


V = tlkit.view
V_ALL = V(19, 11, 50, 40)
V_J = V(30, 27, 43, 38.5)
STOPS = [
    stop(1171, "Saladin, a Kurdish general, ends the Fatimid caliphate in 1171 and rules Egypt, for Syria's ruler, Nur ad-Din.", V_ALL,
         [("capital", 31.25, 30.05, "Cairo")]),
    stop(1174, "When Nur ad-Din dies in 1174 Saladin takes Damascus. His family wins Yemen, and the holy cities of Mecca and Medina honour him.", V_ALL,
         [("capital", 36.31, 33.51, "Damascus")]),
    stop(1187, "He beats the crusaders at Hattin, in 1187, and takes Jerusalem. Most of its people buy their freedom and leave, but thousands become slaves.", V_J,
         [battle("Battle of Hattin", "Hattin"), ("city", 35.23, 31.78, "Jerusalem")]),
    stop(1192, "Richard the Lionheart leads a crusade against him. In 1192 they agree: the city stays Muslim, but Christian pilgrims may visit.", V_J,
         [("city", 35.08, 32.93, "Acre"), ("city", 35.23, 31.78, "Jerusalem")]),
    stop(1229, "Saladin dies in 1193, and his family quarrels. In 1229 his nephew al-Kamil gives Jerusalem to the emperor Frederick II, by treaty. It's lost again in 1244.", V_J,
         [("star", 35.23, 31.78, "Jerusalem")]),
    stop(1250, "In 1250 the family's own slave soldiers, the Mamluks, kill the sultan of Egypt. For about three months a woman, Shajar al-Durr, rules.", V_ALL,
         [("capital", 31.25, 30.05, "Cairo")]),
    stop(1260, "The Mongols end Ayyubid rule in Syria in 1260. Only small branches last longer, such as the one at Hama.", V_ALL,
         [("battle", 37.16, 36.2, "Aleppo")]),
]
