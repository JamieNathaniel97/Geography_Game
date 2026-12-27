"""The Almohad Caliphate, 1121–1269 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Almohad Caliphate (state 59; it begins in 1139, so its first years are a spot round Tinmel), Almoravid Dynasty, the Christian
kingdoms of Spain, Marinid Sultanate and Hafsid Dynasty; for 1147 as tools/medieval.py puts it right (Granada, Almería).

Facts: English Wikipedia, in my own words: "Almohad Caliphate" (Ibn Tumart; Marrakesh, 1147; the end of protected status for Jews and Christians;
Averroes; Las Navas de Tolosa, 1212; the last ruler killed in 1269), "Ibn Tumart".
"""
import functools

import shapely

import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Almohad Caliphate, 1121–1269"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["almohad"]
MIN, MAX = 1121, 1270
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "almohad": {"n": "Almohad Caliphate", "short": "Almohads", "col": colour(59), "years": "1121–1269", "cap": "Tinmel, then Marrakesh",
        "note": "Berbers of the Atlas mountains. The name means \"those who say that God is one\"."},
    "almoravid": {"n": "Almoravid Empire", "short": "Almoravids", "col": colour(60), "years": "about 1054–1147", "cap": "Marrakesh"},
    "christian": {"n": "Christian kingdoms of Spain", "short": "Christian kingdoms", "col": "#8fa7c9"},
    "marinid": {"n": "Marinids", "short": "Marinids", "col": "#c98a4a", "years": "1244–1465", "cap": "Fez",
        "note": "A Berber dynasty that ruled Morocco."},
    "hafsid": {"n": "Hafsids", "short": "Hafsids", "col": "#c07ab8", "years": "1229–1574", "cap": "Tunis",
        "note": "Once the Almohads' governors of Tunisia."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "balearics ceuta", "almoravid": "almoravid", "almohad": "almohad", "hafsid": "hafsid", "aragon": "christian"}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    MALAGA = tlkit.polygonal(s(1149, 60).intersection(tlkit.box(-6, 36, -3.4, 38)))  # (a small Muslim state of its own, 1145–1153)
    morocco = tlkit.polygonal(s(1238, 59).difference(tlkit.box(-11, 36, 5, 45)))  # (they left Spain in 1228–1229: small Muslim states until the Christians came)
    # (the Marinids had the north by 1248; the Almohads kept Marrakesh and the south until 1269; the line between them is approximate)
    south = tlkit.polygonal(morocco.intersection(shapely.Polygon([(-10.5, 33.5), (-8.35, 33.35), (-7.6, 32.75), (-6.9, 32.6), (-6.2, 32.55), (-5.6, 32.3), (-6.0, 31.5), (-6.3, 30.4), (-6.5, 26), (-14, 26), (-12, 30)])))
    return cells([
        (1121, {"almohad": shapely.Point(-8.2, 31.0).buffer(0.5), "almoravid": s(1121, 60), "christian": medieval.christian(1121)}),
        (1147, {"almohad": medieval.almohad(1149), "almoravid": tlkit.polygonal(medieval.almoravid(1149).difference(MALAGA)), "christian": medieval.christian(1149)}),
        (1160, {"almohad": s(1172, 59), "christian": medieval.christian(1172)}),
        (1212, {"almohad": s(1212, 59), "christian": medieval.christian(1212)}),
        (1229, {"almohad": morocco, "hafsid": s(1238, 526), "christian": medieval.christian(1230)}),
        (1236.5, {"almohad": morocco, "hafsid": s(1238, 526), "christian": medieval.christian(1238)}),
        (1248.9, {"almohad": south, "marinid": s(1252, 916), "hafsid": s(1252, 526), "christian": medieval.christian(1252)}),
        (1269, {"marinid": s(1272, 916), "hafsid": s(1272, 526), "christian": medieval.christian(1272)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-13, 27.5, 19, 44)
V_M = V(-13, 28.5, 3, 44)
STOPS = [
    stop(1121, "In the Atlas mountains, in about 1121, Ibn Tumart says that he's the Mahdi: a guide sent by God, to make Islam pure again.", V_M,
         [("capital", -8.23, 30.98, "Tinmel")]),
    stop(1147, "His follower Abd al-Mu'min takes Marrakesh in 1147, then Muslim Spain. Christians and Jews have to convert, leave or die.", V_M,
         [("battle", -7.99, 31.63, "Marrakesh")]),
    stop(1160, "By 1160 he rules all the coast as far as Libya. It's the first time that the whole Maghreb has one Berber ruler.", V_ALL,
         [("capital", -7.99, 31.63, "Marrakesh"), ("city", 10.18, 36.8, "Tunis")]),
    stop(1182, "At their court the philosopher Averroes explains Aristotle, and Europe will learn from him. The Giralda tower in Seville is theirs.", V_M,
         [("city", -5.99, 37.39, "Seville"), ("capital", -7.99, 31.63, "Marrakesh")]),
    stop(1212, "Castile, Aragon and Navarre fight side by side for once. At Las Navas de Tolosa, in 1212, they crush the Almohads.", V_M,
         [battle("Battle of Las Navas de Tolosa", "Las Navas de Tolosa")]),
    stop(1238, "Córdoba falls to Castile in 1236, and Seville in 1248. Tunisia goes its own way, under the Hafsids.", V_ALL,
         [("battle", -4.78, 37.89, "Córdoba"), ("capital", 10.17, 36.8, "Tunis")]),
    stop(1269, "The Marinids, another Berber family, take Morocco piece by piece. In 1269 they take Marrakesh, and it's over.", V_ALL,
         [("battle", -7.99, 31.63, "Marrakesh")]),
]
