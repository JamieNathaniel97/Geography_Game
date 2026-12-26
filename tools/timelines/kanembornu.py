"""Kanem–Bornu, about 800–1893 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Empire of Kanem and Bornu Empire (states 392, 133), Sokoto Caliphate, and Wadai Empire. Its Kanem is only a small spot, so a
rough area round the old capital is drawn here instead.

Facts: English Wikipedia, in my own words: "Kanem–Bornu Empire" (Njimi; Islam in the 11th century; the move west of Lake Chad in the late 14th
century; Rabih, 1893), "Idris Alooma" (about 1570–1603), "Rabih az-Zubayr" (killed on 22 April 1900).
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "Kanem–Bornu, about 800–1893"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["kanem-bornu"]
MIN, MAX = 800, 1901
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "old": {"n": "Kanem", "short": "Kanem", "col": colour(133), "soft": True, "years": "about 800–1390", "cap": "Njimi",
        "note": "How far it reached is uncertain."},
    "rabih": {"n": "Rabih's lands", "short": "Rabih", "col": "#b98a5a", "years": "1893–1900", "cap": "Dikwa"},
    "europe": {"n": "Shared by Britain, France and Germany", "short": "Shared out", "col": "#8fa7c9", "hatch": True, "years": "from 1900"},
    "kanem": {"n": "Bornu", "short": "Bornu", "col": colour(133), "years": "about 1390–1893", "cap": "Ngazargamu, later Kukawa",
        "note": "Kings of one family, the Sayfawa, ruled it for about 800 years."},
    "sokoto": {"n": "Sokoto Caliphate", "short": "Sokoto", "col": colour(1338), "years": "1804–1903", "cap": "Sokoto"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    KANEM = tlkit.polygonal(shapely.Polygon([(13.7, 13.7), (14.1, 15.4), (15.8, 16.6), (17.8, 16.2), (18.3, 14.4), (17, 12.9), (15.2, 12.6)]).buffer(0.4).simplify(0.05))
    return cells([
        (800, {"old": KANEM}),
        (1390, {"kanem": s(1390, 133)}),
        (1487, {"kanem": s(1490, 133)}),
        (1580, {"kanem": s(1585, 133)}),
        (1810, {"kanem": s(1815, 133), "sokoto": s(1815, 1338)}),
        (1893, {"sokoto": s(1893, 1338), "rabih": s(1885, 133)}),
        (1900, {"sokoto": s(1893, 1338), "europe": s(1885, 133)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(3, 8, 23, 24)
V_K = V(8, 9, 20, 19)
STOPS = [
    stop(800, "By the 800s horsemen north-east of Lake Chad rule a kingdom, Kanem. Caravans cross the Sahara with salt, ivory and slaves.", V_ALL,
         [("capital", 15.4, 14.0, "Njimi")]),
    stop(1085, "In about 1085 its king is a Muslim. Pilgrims from Kanem have a hostel of their own in Cairo by the 1240s.", V_ALL,
         [("capital", 15.4, 14.0, "Njimi")]),
    stop(1390, "Rebels drive the kings out of Kanem in the late 1300s. They start again west of the lake, in Bornu.", V_K,
         [("city", 12.5, 13.1, "Bornu")]),
    stop(1487, "In the 1480s they build a new walled capital, Ngazargamu. Later they win Kanem back.", V_K,
         [("capital", 12.3, 13.0, "Ngazargamu")]),
    stop(1580, "King Idris Alooma has muskets, Turkish instructors and camel riders. Bornu is the strongest power for 1,500 km around.", V_ALL,
         [("capital", 12.3, 13.0, "Ngazargamu")]),
    stop(1810, "In 1808 holy warriors of Sokoto burn the capital. A scholar, al-Kanemi, saves Bornu, and his family takes over.", V_ALL,
         [("battle", 12.3, 13.0, "Ngazargamu"), ("capital", 13.57, 12.93, "Kukawa")]),
    stop(1893, "In 1893 Rabih, a warlord and slave trader from Sudan, conquers it.", V_K,
         [("battle", 13.57, 12.93, "Kukawa")]),
    stop(1900, "France kills Rabih in 1900. Britain, France and Germany share out Bornu, but its kings, the shehus, still have their thrones.", V_ALL,
         [("battle", 14.9, 12.1, "Kousséri"), ("city", 13.15, 11.83, "Maiduguri")]),
]
