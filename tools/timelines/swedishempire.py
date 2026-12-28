"""The Swedish Empire, 1611–1721 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Swedish Empire and Kingdom of Sweden (states 1407, 814), Denmark-Norway, Russia and Poland-Lithuania, the last two put right by
tools/olderlands.py; for 1709 its shape of 1700, less Ingria, Narva and Dorpat (Russia took those in 1703-1704, and Riga and Reval only in 1710). New Sweden, in
America, as a dot.

Facts: English Wikipedia, in my own words: "Swedish Empire" (1611–1721; New Sweden, 1638–1655), "Gustavus Adolphus" (landed in Germany in 1630, killed
in 1632), "Treaty of Roskilde" (1658), "Battle of Poltava" (8 July 1709), "Treaty of Nystad" (1721).
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop
from olderlands import STETTIN, poland, russia

TITLE = "The Swedish Empire, 1611–1721"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["sweden-empire"]
MIN, MAX = 1611, 1722
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "sweden": {"n": "Swedish Empire", "short": "Sweden", "col": colour(1407), "years": "1611–1721", "cap": "Stockholm"},
    "denmark": {"n": "Denmark–Norway", "short": "Denmark–Norway", "col": colour(277), "cap": "Copenhagen"},
    "russia": {"n": "Russia", "short": "Russia", "col": "#7fae6a", "cap": "Moscow, then St Petersburg"},
    "poland": {"n": "Poland–Lithuania", "short": "Poland–Lithuania", "col": colour(1070), "years": "1569–1795", "cap": "Warsaw",
        "note": "For most of the years from 1697 to 1763 its king ruled Saxony, in Germany, too."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "baltic neringa kurils skurils", "sweden": "sweden", "pomerania": [("sweden", 1630.5, 1648.8)], "denmark": "denmark", "russia": "russia"}


# (the Commander Islands weren't known to Russia before 1741)
ISLANDS = {(165.5, 54.3, 168.3, 55.6): None}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    NS = shapely.Point(-75.5, 39.7).buffer(0.35)
    ingria = tlkit.union(tlkit.admin1("RUS", ["Leningrad", "City of St. Petersburg"]).intersection(s(1700, 1407)), tlkit.admin1("EST", ["Ida-Viru", "Tartu"]))
    sw00 = tlkit.union(s(1700, 1407), STETTIN)
    sw09 = cut(sw00, ingria)
    pl32 = tlkit.union(s(1633, 1070), tlkit.polygonal(s(1640, 1070).intersection(tlkit.box(28, 50, 36, 57))))  # (with Smolensk, which Russia besieged in vain in 1632–1634)
    return cells([
        (1611, {"sweden": s(1614, 1407), "denmark": s(1614, 277), "poland": cut(s(1614, 1070), s(1614, 1407)), "russia": cut(s(1614, 1475), s(1614, 1407), s(1614, 1070))}),
        (1632, {"sweden": s(1633, 1407), "denmark": s(1633, 277), "poland": cut(pl32, s(1633, 1407)), "russia": cut(s(1633, 1475), s(1633, 1407), pl32)}),
        (1638.3, {"sweden": tlkit.union(s(1633, 1407), NS), "denmark": s(1633, 277), "poland": cut(pl32, s(1633, 1407)), "russia": cut(s(1633, 1475), s(1633, 1407), pl32)}),
        (1648, {"sweden": tlkit.union(s(1650, 1407), STETTIN, NS), "denmark": s(1650, 277), "poland": cut(s(1654, 1070), s(1654, 1407), tlkit.box(-90, 0, 0, 40)), "russia": cut(s(1650, 1475), s(1650, 1407), s(1654, 1070))}),
        # (with Kexholm, Narva and Tartu, which Cliopatria leaves out in 1659–1661)
        (1658, {"sweden": tlkit.union(s(1660, 1407), STETTIN, tlkit.polygonal(s(1665, 1407).intersection(tlkit.box(20.5, 56.3, 36, 64)))), "denmark": s(1660, 277), "poland": cut(poland(1675), s(1660, 1407)), "russia": cut(russia(1675), s(1660, 1407), poland(1675))}),
        (1700, {"sweden": sw00, "denmark": s(1700, 277), "poland": cut(poland(1700), sw00), "russia": cut(russia(1700), sw00, poland(1700))}),
        (1709, {"sweden": sw09, "denmark": s(1700, 277), "poland": cut(poland(1700), sw09), "russia": cut(tlkit.union(russia(1714), ingria), sw09, poland(1700))}),
        (1721, {"sweden": s(1725, 814), "denmark": s(1750, 277), "poland": cut(poland(1725), s(1725, 814)), "russia": cut(russia(1725), s(1725, 814), poland(1725))}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(4, 50, 38, 70)
V_S = V(4, 48, 36, 62)
STOPS = [
    stop(1611, "Gustavus Adolphus is king at 16, in 1611, with three wars to fight. Copper and iron pay for a new kind of army.", V_ALL,
         [("capital", 18.07, 59.33, "Stockholm")]),
    stop(1632, "In 1630 he lands in Germany, to help the Protestants in the Thirty Years' War. He wins fame, and is killed at Lützen in 1632.", V_S,
         [("battle", 12.14, 51.26, "Lützen")]),
    stop(1638.3, "Sweden even has a colony in America, by the Delaware river, from 1638 until the Dutch take it in 1655.", V(-81, 36, -69, 44),
         [("city", -75.54, 39.74, "Fort Christina")]),
    stop(1648, "The peace of 1648 gives Sweden ports in Germany, on the Baltic and the North Sea.", V_S,
         [("city", 13.4, 54.09, "Pomerania"), ("city", 8.8, 53.2, "Bremen")]),
    stop(1658, "In the icy winter of 1658 Karl X's army walks over the frozen sea to attack Copenhagen. Denmark gives up a third of its land.", V_S,
         [("star", 10.9, 55.2, "Great Belt")]),
    stop(1700, "Denmark, Poland and Russia attack together in 1700. Karl XII, just 18, beats a far bigger Russian army at Narva.", V_ALL,
         [("battle", 28.19, 59.38, "Narva")]),
    stop(1709, "He marches deep into Russia, in the coldest winter for centuries. At Poltava, in 1709, Peter the Great destroys his army.", V_ALL,
         [battle("Battle of Poltava", "Poltava")]),
    stop(1721, "By 1721 it has lost Estonia, Livonia and most of its German land. Russia is the great power of the Baltic now.", V_ALL,
         [("star", 21.41, 60.8, "Nystad"), ("city", 30.32, 59.94, "St Petersburg")]),
]
