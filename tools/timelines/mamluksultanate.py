"""The Mamluk Sultanate, 1250–1517 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Mamluk Sultanate (state 912), Ilkhanate, Timurid Empire and Ottoman Empire; until 1291 tools/medieval.py's Mamluks, Ayyubids and crusader states.

Facts: English Wikipedia, in my own words: "Mamluk Sultanate" (1250–1517; bought as boys, mostly Turks, later Circassians), "Battle of Ain Jalut" (3
September 1260), "Baybars" (Antioch, 1268), "Ottoman–Mamluk War (1516–1517)" (Marj Dabiq). Acre fell in 1291; Timur took Damascus in 1400 and 1401.
"""
import functools

import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Mamluk Sultanate, 1250–1517"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["mamluk"]
MIN, MAX = 1250, 1518
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "mamluk": {"n": "Mamluk Sultanate", "short": "Mamluks", "col": colour(912), "years": "1250–1517", "cap": "Cairo",
        "note": "\"Mamluk\" means \"owned\". Boys from the steppe and the Caucasus were bought, taught to fight, and freed."},
    "mongol": {"n": "Ilkhanate", "short": "Mongols of Persia", "col": colour(576), "years": "1256–1335", "cap": "Maragheh, Tabriz, Soltaniyeh"},
    "ayyubid": {"n": "Ayyubid princes of Syria", "short": "Ayyubids", "col": "#8aa04e", "years": "to 1260", "cap": "Aleppo, Damascus",
        "note": "Saladin's family."},
    "crusader": {"n": "Crusader states", "short": "Crusaders", "col": "#c9c2a0", "years": "1098–1291", "cap": "Acre"},
    "timur": {"n": "Timur's empire", "short": "Timur", "col": "#6f8fd0", "years": "1370–1507", "cap": "Samarkand"},
    "ottoman": {"n": "Ottoman Empire", "short": "Ottomans", "col": colour(1030), "years": "1299–1922", "cap": "Constantinople"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean", "ottoman": "ottoman"}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    now = lambda y: {"crusader": medieval.crusader(y), "mamluk": medieval.mamluk(y), "ayyubid": medieval.ayyubid(y)}
    persia = {"mongol": s(1296, 576)}
    return cells([
        (1250, now(1250.5)), (1260, {**now(1260.8), **persia}), (1268, {**now(1268.5), **persia}), (1271.4, {**now(1271.4), **persia}), (1289.4, {**now(1289.4), **persia}),
        (1291, {"mamluk": s(1296, 912), **persia}),
        (1347, {"mamluk": s(1347, 912), "ottoman": medieval.ottoman(1347)}),
        (1400, {"mamluk": s(1401, 912), "timur": cut(medieval.timur(1400), s(1401, 912)), "ottoman": medieval.ottoman(1401)}),  # (he raided Syria, but didn't keep it)
        (1500, {"mamluk": s(1500, 912), "ottoman": s(1500, 1030)}),
        (1517, {"ottoman": s(1519, 1030)}),
    ], HOLDERS, tiny=0.02)


V = tlkit.view
V_ALL = V(19, 15, 50, 40)
V_J = V(30, 28, 43, 38.5)
STOPS = [
    stop(1250, "The sultans of Egypt buy boys, mostly Turks from the steppe, and train them as soldiers. In 1250 these Mamluks take the throne.", V_ALL,
         [("capital", 31.25, 30.05, "Cairo")]),
    stop(1260, "The Mongols have never lost for long. At Ain Jalut, in 1260, the Mamluks beat them and save Egypt.", V_J,
         [battle("Battle of Ain Jalut", "Ain Jalut")]),
    stop(1268, "Sultan Baybars takes castle after castle from the crusaders. In 1268 he destroys Antioch, and thousands are killed or enslaved.", V_J,
         [("battle", 36.16, 36.2, "Antioch")]),
    stop(1291, "Acre, the crusaders' last big city, falls in 1291. The crusades in the Holy Land are over.", V_J,
         [("battle", 35.08, 32.93, "Acre")]),
    stop(1320, "Pepper and spices from India pass through Egypt to Venice. Cairo is one of the largest cities in the world.", V_ALL,
         [("capital", 31.25, 30.05, "Cairo")]),
    stop(1348, "The Black Death comes in 1347. It kills perhaps a third of the people or more, and comes back again and again.", V_ALL,
         [("capital", 31.25, 30.05, "Cairo")]),
    stop(1400, "Timur burns Aleppo and Damascus in 1400 and 1401, then turns back.", V_J,
         [("battle", 37.16, 36.2, "Aleppo"), ("battle", 36.31, 33.51, "Damascus")]),
    stop(1500, "Portuguese ships find the way round Africa in 1498, and start to take the spice trade.", V_ALL,
         [("city", 39.18, 21.49, "Jeddah")]),
    stop(1517, "Ottoman cannon beat the proud Mamluk horsemen near Aleppo in 1516, and in 1517 at Cairo. Egypt is Ottoman now.", V_ALL,
         [("battle", 37.2, 36.55, "Marj Dabiq"), ("battle", 31.25, 30.05, "Cairo")]),
]
