"""The fall of the Western Roman Empire, 376–476 (Timelines.md, "C. World stories", 12): a story on the time machine's map.

Shapes: Cliopatria (the Goths' and other peoples' land in the 5th century is very approximate; Italy under Odoacer is drawn as today's Italy). The two halves of the empire are drawn from the start,
though they were divided for good only in 395.

Facts: English Wikipedia, in my own words: "Fall of the Western Roman Empire", "Battle of Adrianople", "Theodosius I", "Crossing of the Rhine", "Sack of Rome (410)", "Vandal Kingdom",
"Battle of the Catalaunian Plains", "Attila", "Sack of Rome (455)", "Odoacer", "Romulus Augustulus".
"""
import functools

import tlkit
from worldstory import cells, discs, route, states, stop

TITLE = "The fall of Rome in the west, 376–476"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 376, 477
CREDIT = "Borders: Cliopatria (CC BY 4.0). Movements drawn by hand; approximate."
NOTE = "Borders are very approximate: peoples on the move had few fixed ones."

HOLDERS = {
    "west": {"n": "Western Roman Empire", "short": "Rome, west", "col": "#c0504a", "years": "to 476", "cap": "Milan, then Ravenna"},
    "east": {"n": "Eastern Roman Empire", "short": "Rome, east", "col": "#8e62b8", "years": "to 1453", "cap": "Constantinople"},
    "goths": {"n": "Visigoths", "short": "Visigoths", "col": "#4c9a5b"},
    "vandals": {"n": "Vandals", "short": "Vandals", "col": "#d9a53a", "years": "in Africa 429–534", "cap": "Carthage"},
    "suebi": {"n": "Suebi", "short": "Suebi", "col": "#7fae9a"},
    "burgundians": {"n": "Burgundians", "short": "Burgundians", "col": "#a8703a"},
    "franks": {"n": "Franks", "short": "Franks", "col": "#4d6fc4"},
    "huns": {"n": "Huns, and the peoples they ruled", "short": "Huns", "col": "#6b6f78"},
    "saxons": {"n": "Angles and Saxons", "short": "Angles and Saxons", "col": "#c98fb0"},
    "odoacer": {"n": "Italy under Odoacer", "short": "Odoacer's Italy", "col": "#5fa3b5", "years": "476–493"},
}


@functools.cache
def _c(*a3):
    return tlkit.union(*[tlkit.country(x) for x in a3])


def _s(y, *nos):
    """Cliopatria's states of year y, as one shape"""
    return states(*[(n, y) for n in nos])


def _cut(g, *q):
    return tlkit.polygonal(g.difference(tlkit.union(*q)))


# (Malta, near Sicily's coast: "History of Malta"; Vandals and then Goths may have held it from about 454)
ISLES = {"sets": "malta", "own": {"malta": [(376, 476.7, "west")]}}


@functools.cache
def pieces():
    box = tlkit.box(-15, 18, 62, 60)
    def at(y, **k):
        H = {}
        for h, nos in (("goths", (1521, 1522)), ("vandals", (1513, 1514)), ("suebi", (832,)), ("burgundians", (149,)), ("franks", (1280, 1253, 827)), ("huns", (565, 566)), ("saxons", (65,)), ("west", (1540,)), ("east", (362,))):
            g = tlkit.union(*[tlkit.polity(n, y) for n in nos])
            if not g.is_empty:
                H[h] = tlkit.polygonal(g.intersection(tlkit.box(-15, 43.6, 62, 60) if h == "huns" else box))  # (Cliopatria has the Huns' raids into Asia as their land)
        return {**H, **k}
    a, britain = at(396), _c("GBR", "IRL")
    east = _cut(tlkit.union(a["east"], _c("GRC")), a["west"])
    round_ = lambda *spots: tlkit.polygonal(tlkit.union(*[discs([(x, y)], r) for x, y, r in spots]).convex_hull.intersection(tlkit.land110()).difference(east))
    huns = round_((36, 48, 2.4), (42, 49, 3.4), (50, 48, 3))
    first = {"goths": _cut(round_((27.4, 46.8, 1.5), (30, 47.4, 1.8)), huns), "west": a["west"], "east": east, "huns": huns}
    inside = tlkit.polygonal(discs([(26.5, 42.6)], 1.3))
    y411 = at(411)
    y411["west"] = _cut(y411["west"], britain)
    end = at(477, odoacer=tlkit.union(_c("ITA", "SVN"), tlkit.admin1("HRV", ["Istarska"]), tlkit.admin1("AUT", ["Kärnten", "Tirol"])))  # (Dalmatia only from 480)
    end.pop("west", None)
    end["goths"] = _cut(end["goths"], _c("ITA"))
    return cells([(376, first), (378.5, {**first, "goths": tlkit.union(first["goths"], inside)}), (395, {"west": a["west"], "east": east, "huns": tlkit.union(huns, a["huns"])}), (406.99, {**at(407)}), (410.6, y411), (429.5, at(430)), (439.8, at(441)), (451.4, at(452)), (455.4, at(457)), (476.6, end)],
                 HOLDERS, tol=0.05, tiny=0.4)


ROUTES = {
    "alaric": route([(26.5, 42.0), (23.7, 38.0), (21.5, 39.6), (16.0, 46.0), (12.5, 45.6), (12.4, 42.0), (16.3, 39.3)], [(409.9, 1), (410.65, 7)], "#8fe3a1", "The Visigoths", kind="arrow", slim=True),
    "goths2": route([(16.3, 39.3), (11.0, 43.8), (5.0, 43.8), (1.4, 43.6)], [(411, 1), (418, 4)], "#8fe3a1", "The Visigoths", kind="arrow", slim=True),
    "vandals1": route([(8.2, 50.0), (3.0, 48.8), (0.0, 44.0), (-3.0, 42.5), (-5.6, 37.5)], [(406.99, 2), (410, 4), (428, 5)], "#ffd166", "The Vandals", kind="arrow", slim=True),
    "vandals2": route([(-5.6, 36.1), (-4.0, 35.2), (2.0, 36.2), (7.7, 36.8), (10.2, 36.8)], [(428, 1), (430, 4), (439.8, 5)], "#ffd166", "The Vandals", kind="arrow", slim=True, dot=True),
    "vandals3": route([(10.4, 37.1), (12.2, 41.6)], [(455.3, 1), (455.41, 2)], "#ffd166", "The Vandals", kind="arrow", slim=True, dot=True, sea=True),
    "attila": route([(20.0, 47.0), (12.0, 48.6), (8.2, 50.0), (6.2, 49.1), (4.2, 48.6)], [(451.0, 1), (451.45, 5)], "#e8e8e8", "Attila's Huns", kind="arrow", slim=True),
    "attila2": route([(20.0, 47.0), (15.0, 46.0), (13.3, 45.8), (9.2, 45.5)], [(452.0, 1), (452.5, 4)], "#e8e8e8", "Attila's Huns", kind="arrow", slim=True),
}

V = tlkit.view
V_ALL = V(-10, 29, 44, 56)
V_W = V(-10, 33, 22, 54)
V_BALK = V(12, 36, 42, 50)
STOPS = [
    stop(376.5, "In 376 thousands of Goths, fleeing the Huns, ask to cross the Danube into the Roman Empire. They're let in, then starved and cheated.", V_BALK, [("city", 28.95, 41.01, "Constantinople")]),
    stop(378.65, "They rebel. In 378, near Adrianople, they destroy a Roman army and kill the emperor Valens.", V_BALK, [("battle", 26.55, 41.68, "Adrianople")]),
    stop(395.1, "When Theodosius dies in 395, his two sons share the empire. East and west are never ruled together again.", V_ALL,
         [("capital", 28.95, 41.01, "Constantinople"), ("capital", 9.19, 45.46, "Milan")]),
    stop(407, "At the end of 406 Vandals, Alans and Suebi cross the Rhine and spread through Gaul. The west never gets its border back.", V_W, [("battle", 8.27, 50.0, "The Rhine")]),
    stop(410.7, "In August 410 Alaric's Visigoths sack Rome, for the first time in almost 800 years. About now Roman rule in Britain ends.", V_ALL, [("battle", 12.5, 41.9, "Rome")]),
    stop(430, "The Visigoths settle in southwest Gaul. In 429 about 80,000 Vandals cross to North Africa, which feeds Rome.", V_W, [("city", 1.44, 43.6, "Toulouse")]),
    stop(439.85, "In 439 the Vandals take Carthage. Rome loses its grain and its richest taxes, so it can't pay for soldiers.", V_W, [("battle", 10.32, 36.85, "Carthage")]),
    stop(452.6, "Attila's Huns raid Gaul. In 451 Romans and Visigoths stop them together. He raids Italy, and dies in 453.", V_ALL, [("battle", 4.2, 48.6, "Catalaunian Plains")]),
    stop(455.5, "In 455 the Vandals sail to Rome and strip it of its treasures for two weeks. Emperors now change every few years.", V_W, [("battle", 12.5, 41.9, "Rome")]),
    stop(476.7, "In 476 Odoacer, a general of foreign soldiers, removes the boy emperor Romulus Augustulus. The west has no emperor after him. The east lasts to 1453.", V_ALL,
         [("capital", 12.2, 44.42, "Ravenna"), ("capital", 28.95, 41.01, "Constantinople")]),
]
