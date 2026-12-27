"""Poland–Lithuania, 1386–1795 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Kingdom of Poland, Grand Duchy of Lithuania and Polish-Lithuanian Commonwealth (states 790, 497, 1070; its shape of 1653 is used
without its small colonies), Teutonic Order, Swedish Empire, Tsardom of Russia, Russian Empire, Prussia and Habsburg Monarchy; Russia and the
commonwealth put right by tools/olderlands.py (Courland, Ukraine east of the Dnieper). In 1569 Livonia is split as in "Livonian War": the north-west
with Reval (Tallinn) to Sweden, Dorpat and Narva to Russia, the rest to Poland-Lithuania.

Facts: English Wikipedia, in my own words: "Polish–Lithuanian Commonwealth" (1569–1795; about 12 million people in 1618), "Union of Lublin", "Deluge
(history)" (about a third of the people lost), "Battle of Vienna" (12 September 1683), "Partitions of Poland" (1772, 1793, 1795), "Constitution of 3
May 1791" (the first modern one in Europe).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop
from olderlands import habsburg, poland, russia

TITLE = "Poland–Lithuania, 1386–1795"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["poland-lithuania"]
MIN, MAX = 1386, 1796
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "union": {"n": "Poland–Lithuania", "short": "Poland–Lithuania", "col": colour(1070), "years": "1386–1795", "cap": "Kraków and Vilnius, then Warsaw",
        "note": "Two countries under one king from 1386, and one state from 1569. Its lands are now in Poland, Lithuania, Belarus, Ukraine and Latvia."},
    "order": {"n": "Teutonic Order", "short": "Teutonic Order", "col": "#d9c24a", "years": "to 1525", "cap": "Marienburg",
        "note": "German knights, who had conquered the Baltic coast."},
    "sweden": {"n": "Sweden", "short": "Sweden", "col": colour(1407), "cap": "Stockholm"},
    "russia": {"n": "Russia", "short": "Russia", "col": "#7fae6a", "cap": "Moscow, then St Petersburg"},
    "prussia": {"n": "Prussia", "short": "Prussia", "col": colour(797), "cap": "Berlin"},
    "austria": {"n": "Austria", "short": "Austria", "col": colour(524), "cap": "Vienna"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "baltic dalmatia", "order": "order", "sweden": [("sweden", None, 1700)], "russia": "russia", "prussia": "prussia", "austria": "austria"}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    A = tlkit.admin1
    reval = A("EST", ["Harju", "Rapla", "Lääne", "Järva", "Hiiu"])
    livonia = tlkit.union(tlkit.country("LVA"), A("EST", ["Pärnu"]))
    pl69 = cut(tlkit.union(s(1580, 1070), livonia), reval)
    sw69 = tlkit.union(cut(s(1616, 1407), tlkit.country("EST"), tlkit.country("RUS")), reval)
    sw55 = tlkit.polygonal(s(1650, 1407).intersection(tlkit.box(0, 45, 60, 75)))
    return cells([
        (1386, {"union": s(1387, 790, 497), "order": s(1387, 1452)}),
        (1410, {"union": s(1420, 790, 497), "order": s(1420, 1452)}),
        (1569, {"union": pl69, "sweden": sw69, "russia": cut(s(1580, 1475), pl69, sw69)}),
        (1618, {"union": s(1618, 1070), "russia": cut(s(1618, 1475), s(1618, 1070), s(1620, 1407)), "sweden": cut(s(1620, 1407), s(1618, 1070))}),  # (Ingria was Sweden's from 1617)
        # (Sweden as it was before the war of 1655–1660: with Estonia, Livonia and Ingria, but not yet the south of today's Sweden)
        (1655, {"union": s(1660, 1070), "sweden": cut(sw55, s(1660, 1070)), "russia": cut(s(1660, 1475), s(1660, 1070), sw55)}),
        (1667, {"union": poland(1675), "sweden": cut(s(1675, 1407), poland(1675)), "russia": cut(russia(1675), poland(1675))}),
        (1772, {"union": poland(1775), "prussia": s(1775, 797), "russia": cut(russia(1775), poland(1775)), "austria": cut(habsburg(1775), poland(1775))}),
        (1793, {"union": poland(1793), "prussia": s(1794, 797), "russia": cut(russia(1794), poland(1793)), "austria": cut(habsburg(1794), poland(1793))}),
        (1795, {"prussia": s(1797, 797), "russia": cut(russia(1797), s(1797, 797)), "austria": cut(habsburg(1795), s(1797, 797))}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(12, 45, 39.5, 60)
STOPS = [
    stop(1386, "Lithuania is the largest country in Europe. In 1386 its duke, Jogaila, marries Poland's queen, Jadwiga, and becomes a Christian.", V_ALL,
         [("capital", 19.94, 50.05, "Kraków"), ("capital", 25.28, 54.69, "Vilnius")]),
    stop(1410, "In 1410 they beat the Teutonic Knights at Grunwald, one of the biggest battles of the Middle Ages.", V_ALL,
         [battle("Battle of Grunwald", "Grunwald")]),
    stop(1569, "At Lublin, in 1569, they become one state. Nobles, about one person in ten, elect the king. In 1573 they promise peace between religions.", V_ALL,
         [("star", 22.57, 51.25, "Lublin")]),
    stop(1618, "It's at its largest, with about 12 million people: Poles, Lithuanians, Ukrainians, Belarusians, Germans, and more Jews than anywhere else.", V_ALL,
         [("capital", 21.01, 52.23, "Warsaw")]),
    stop(1655, "Cossacks in Ukraine rebel in 1648, then Russia and Sweden invade. In \"the Deluge\", war, hunger and plague cost a third of the people.", V_ALL,
         [("battle", 19.12, 50.81, "Częstochowa"), ("battle", 21.01, 52.23, "Warsaw")]),
    stop(1683, "King Jan Sobieski leads the army that saves Vienna from the Ottomans in 1683. At home, one noble's \"no\" can stop any law.", V_ALL,
         [battle("Battle of Vienna", "Vienna")]),
    stop(1772, "Russia, Prussia and Austria pay deputies to block every reform. In 1772 they each cut a piece off.", V_ALL,
         [("capital", 21.01, 52.23, "Warsaw")]),
    stop(1793, "In 1791 it adopts Europe's first modern constitution. Russia sends an army, and in 1793 there's a second partition.", V_ALL,
         [("star", 21.01, 52.23, "Warsaw")]),
    stop(1795, "Tadeusz Kościuszko's revolt fails, and in 1795 the neighbours take the rest. Poland and Lithuania are off the map until 1918.", V_ALL,
         [("battle", 21.05, 52.25, "Praga")]),
]
