"""The Angevin Empire, 1154–1214 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Angevin Empire and Kingdom of England (states 63, 721), with its Duchy of Brittany (294), which Henry II held from 1166, and its Kingdom of France as a whole (26) without them: the French king's
own land was only a part of it.

Facts: English Wikipedia, in my own words: "Angevin Empire" (a name from 1887; Normandy lost in 1204), "Henry II of England" (Becket, 1170; Ireland), "Duchy of Brittany" (1166),
"Battle of Bouvines" (27 July 1214), "John, King of England" (Magna Carta, 1215).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Angevin Empire, 1154–1214"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["angevin"]
MIN, MAX = 1154, 1217
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "angevin": {"n": "Angevin Empire", "short": "Angevin lands", "col": colour(63), "years": "1154–1214", "cap": "no fixed capital: Rouen, Angers, Westminster",
        "note": "Lands with one ruler, but not one state. People at the time had no name for them."},
    "france": {"n": "Kingdom of France", "short": "France", "col": "#8f9fd6", "cap": "Paris",
        "note": "For his French lands, the king of England had to do homage to the king of France."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    ci = tlkit.union(tlkit.country("T-831"), tlkit.country("T-832"))  # (Guernsey and Jersey: part of Normandy, and John's still when he lost the rest of it)
    henry = tlkit.union(cut(s(1172, 63), tlkit.box(-11, 51.3, -5.4, 56)), ci)  # (Ireland came in 1171)
    return cells([
        (1154, {"angevin": henry, "france": cut(s(1160, 26), s(1172, 63))}),
        (1166.6, {"angevin": tlkit.union(henry, s(1172, 294)), "france": cut(s(1172, 26), henry, s(1172, 294))}),
        (1171, {"angevin": tlkit.union(s(1180, 63, 294), ci), "france": cut(s(1180, 26), s(1180, 63, 294))}),
        (1189, {"angevin": tlkit.union(s(1190, 63), ci), "france": cut(s(1190, 26), s(1190, 63))}),
        (1204, {"angevin": tlkit.union(s(1207, 63), ci), "france": cut(s(1207, 26), s(1207, 63))}),
        (1214, {"angevin": tlkit.union(s(1212, 721), ci), "france": cut(s(1212, 26), s(1212, 721))}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-10.5, 42.5, 8, 57)
STOPS = [
    stop(1154, "Henry, a French count, has land from Normandy to the Pyrenees, half of it through his wife, Eleanor. In 1154 he's king of England too.", V_ALL,
         [("capital", 1.1, 49.44, "Rouen"), ("city", -0.13, 51.5, "Westminster")]),
    stop(1171, "In 1170 four of his knights kill Archbishop Thomas Becket in his own cathedral. In 1171 Henry goes to Ireland, and claims it.", V_ALL,
         [("star", 1.08, 51.28, "Canterbury"), ("city", -6.26, 53.35, "Dublin")]),
    stop(1189, "His sons and Eleanor rebel against him. Richard the Lionheart is king from 1189, but spends only about six months in England.", V_ALL,
         [("capital", 0.0, 47.18, "Chinon")]),
    stop(1204, "King John loses Normandy to France in 1204. The Channel is a border now, no longer a road between two halves.", V_ALL,
         [("battle", 1.4, 49.24, "Château Gaillard")]),
    stop(1214, "France beats John's allies at Bouvines, in 1214. A year later his own barons make him agree to Magna Carta.", V_ALL,
         [("battle", 3.19, 50.58, "Bouvines"), ("star", -0.56, 51.44, "Runnymede")]),
]
