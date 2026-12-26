"""The Almohad Caliphate, 1121–1269 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Almohad Caliphate (state 59; it begins in 1139, so its first years are a spot round Tinmel), Almoravid Dynasty, the Christian
kingdoms of Spain, Marinid Sultanate and Hafsid Dynasty.

Facts: English Wikipedia, in my own words: "Almohad Caliphate" (Ibn Tumart; Marrakesh, 1147; the end of protected status for Jews and Christians;
Averroes; Las Navas de Tolosa, 1212; the last ruler killed in 1269), "Ibn Tumart".
"""
import functools

import shapely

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


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (1121, {"almohad": shapely.Point(-8.2, 31.0).buffer(0.5), "almoravid": s(1121, 60), "christian": s(1121, 706, 687, 219)}),
        (1147, {"almohad": s(1149, 59), "almoravid": s(1149, 60), "christian": s(1149, 706, 687, 219, 793, 779)}),
        (1160, {"almohad": s(1172, 59), "christian": s(1172, 762, 706, 252, 793, 779)}),
        (1212, {"almohad": s(1212, 59), "christian": s(1212, 706, 252, 762)}),
        (1238, {"almohad": s(1238, 59), "hafsid": s(1238, 526), "christian": s(1238, 253, 252, 793)}),
        (1250, {"marinid": s(1252, 916), "hafsid": s(1252, 526), "christian": s(1252, 253, 252, 793)}),
        (1269, {"marinid": s(1272, 916), "hafsid": s(1272, 526), "christian": s(1272, 253, 252, 793)}),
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
         [("battle", -4.78, 37.89, "Córdoba"), ("battle", -5.99, 37.39, "Seville")]),
    stop(1269, "The Marinids, another Berber family, take Morocco piece by piece. In 1269 they take Marrakesh, and it's over.", V_ALL,
         [("battle", -7.99, 31.63, "Marrakesh")]),
]
