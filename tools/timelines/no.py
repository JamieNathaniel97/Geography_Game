"""How Norway's borders changed (Timelines.md priority 3, "Sweden & Norway", kind B; Sweden's own is se.py): like Russia's
timeline, on Norway's own map, the land of the Kingdom of Norway from 1640, under Denmark's king until 1814 and Sweden's
until 1905: Jämtland and Härjedalen lost (1645), and Bohuslän (1658), with Trøndelag for two years; inner Finnmark gained
when the border with Sweden was drawn (1751), and Sør-Varanger when the one with Russia was (1826).

Shapes: Norway's own map and the grey land round it, cut along today's municipalities: Trøndelag with Nordmøre and Romsdal
(lost with it), Kautokeino and Karasjok, and Sør-Varanger; in Sweden Bohuslän, and Jämtland and Härjedalen with Särna and
Idre (Swedish since the war of 1643–1645). Not drawn: Iceland, the Faroe Islands and Greenland, Norway's until 1814 (a
caption), and Svalbard and Norway's lands in the far south, which aren't on this map. In the far north the three countries shared
the Sámi inland; it's drawn as Norway's from the treaties that divided it.

Facts from English Wikipedia, in my own words: "Denmark–Norway", "Second Treaty of Brömsebro (1645)", "Treaty of Roskilde",
"Treaty of Copenhagen (1660)", "Norway–Sweden border", "Norway–Russia border", "Sør-Varanger", "Kautokeino", "Karasjok",
"Norway in 1814", "Union between Sweden and Norway", "Union mark of Norway and Sweden", "Dissolution of the union between
Norway and Sweden", "Svalbard Treaty", "Jan Mayen", "Erik the Red's Land", "German occupation of Norway" and "History of Norway", all
read 2026-12-26.
"""
import functools

import shapely
from shapely.geometry import box

import tlkit
from timelines.dk import BOHUSLAN, JAMTLAND, SARNA, TRONDELAG

TITLE = "How Norway's borders changed"
KIND = "land"
MAP = "no"
GROUP = "country"
SUBJECTS = ["NOR"]
MIN, MAX = 1640, 2024
INTRO = "Drag back through Norway's history"
WHO, WHOSE = "Norway", "Norway's"
NOTE = "Approximate: drawn along today's districts. Norway shared Denmark's king until 1814, and Sweden's from 1814 to 1905."
SPEED = 1100
TWO_LINE = True
CREDIT = "Borders: the map's own, Natural Earth and geoBoundaries; approximate. Flags: Wikimedia Commons."
HOLDERS = {}


@functools.cache
def _parts():
    return tlkit.map_parts("no")


@functools.cache
def lands():
    P = _parts()
    U = tlkit.units("no", "ADM2")
    find = lambda *starts: tlkit.union(*[g for n, g in U.items() if n.startswith(starts)])
    trond = tlkit.districts("no", "ADM2", TRONDELAG)
    own = tlkit.union(*[g for k, g in P.items() if k.startswith("NO-")])
    north = tlkit.split(P["NO-56"], {"inner": find("Guovdageaidnu", "Kárášjohka"), "varanger": find("Sør-Varanger"),
                                     "rest": tlkit.union(*[g for n, g in U.items() if not n.startswith(("Guovdageaidnu", "Kárášjohka", "Sør-Varanger"))])}, reach=0.2)
    mid = tlkit.split(tlkit.union(P["NO-50"], P["NO-15"]), {"trondelag": trond, "rest": tlkit.union(*[g for n, g in U.items() if n not in TRONDELAG.split(", ")])})
    out = {"trondelag": mid["trondelag"], "inner": north["inner"], "varanger": north["varanger"], "janmayen": own.intersection(box(-10, 70, -7, 72))}
    out["norway"] = own.difference(tlkit.union(*out.values()))
    out = {k: tlkit.polygonal(g) for k, g in out.items()}
    out = dict(zip(out, [tlkit.polygonal(g) for g in shapely.coverage_simplify(list(out.values()), 0.006)]))  # (shared borders stay shared: no seams)
    swe = tlkit.split(P["T-SWE"], {
        "bohuslan": tlkit.districts("se", "ADM2", BOHUSLAN),
        "jamtland": tlkit.union(tlkit.districts("se", "ADM2", JAMTLAND), tlkit.filled(tlkit.districts("se", "ADM2", "Älvdalen").intersection(SARNA))),
        "sweden": tlkit.districts("se", "ADM2", [n for n in tlkit.units("se", "ADM2") if n not in ", ".join((BOHUSLAN, JAMTLAND)).split(", ")])})
    out["bohuslan"], out["jamtland"] = swe["bohuslan"], swe["jamtland"]
    return {k: tlkit.polygonal(g) for k, g in out.items()}


BASE = ("norway", "trondelag", "inner", "varanger", "janmayen")


def pieces():
    L = lands()

    def P(pid, name, held, fr, **k):
        base = {"base": 1} if pid in BASE else {}
        return tlkit.piece(pid, name, L[pid], held, clip=False, tol=0 if base else 0.006, **base, **{"from": fr}, **k)

    return [
        P("norway", "The old Kingdom of Norway", [(MIN, None)], "the medieval kingdom, which shared Denmark's king from 1380 to 1814, and Sweden's from 1814 to 1905"),
        P("trondelag", "Trøndelag, Nordmøre and Romsdal", [(MIN, 1658), (1660, None)],
          "the medieval kingdom; ceded to Sweden by the Treaty of Roskilde (1658), and returned by the Treaty of Copenhagen (1660)"),
        P("inner", "Inner Finnmark: Kautokeino and Karasjok", [(1751, None)], "Sámi lands that Sweden had ruled; Norway's by the border treaty of 1751"),
        P("varanger", "Sør-Varanger", [(1826, None)], "a district of the Skolt Sámi, shared with Russia until the border treaty of 1826"),
        P("janmayen", "Jan Mayen", [(1930, None)], "no country: Norway ran a weather station there from 1921, and made it part of the kingdom in 1930"),
        P("jamtland", "Jämtland and Härjedalen", [(MIN, 1645)], "the medieval kingdom; ceded to Sweden by the Treaty of Brömsebro (1645)"),
        P("bohuslan", "Bohuslän", [(MIN, 1658)], "the medieval kingdom; ceded to Sweden by the Treaty of Roskilde (1658)"),
    ]


def today():
    """Today's border of Norway, drawn dashed to compare with."""
    return tlkit.outline(tlkit.union(*[v for k, v in _parts().items() if k.startswith("NO-")]))


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1640, "Norway has shared Denmark's king since 1380, and is ruled from Copenhagen"),
    (1645, "Sweden wins a war, and takes Jämtland and Härjedalen"),
    (1658, "Sweden takes Bohuslän and Trøndelag too, and cuts Norway in two"),
    (1660, "Trøndelag comes back, after two years"),
    (1718, "Charles XII of Sweden invades, and is shot dead at Fredriksten fortress"),
    (1751, "The first full border with Sweden is drawn; inner Finnmark is Norway's"),
    (1814, "Norway writes a constitution, but after a short war must share Sweden's king", F(("no-1814", "Norway, 1814–1821"))),
    (1826, "Norway and Russia divide the land they had shared in the far north"),
    (1844, "Norway's flag gets a mark of the union with Sweden", F(("no-1844", "Norway, 1844–1899"))),
    (1905, "Norwegians vote to leave the union, 368,208 to 184; Sweden agrees", F(("no", "Norway"))),
    (1925, "Svalbard, far to the north, becomes Norway's by treaty"),
    (1933, "A court in The Hague says East Greenland is Denmark's, not Norway's"),
    (1940, "Germany invades, and occupies Norway until May 1945", F(("de-1935", "Nazi Germany, 1935–1945"))),
    (1944, "German troops burn Finnmark's towns as the Soviet army advances"),
    (1949, "Norway helps to found NATO", F(("no", "Norway"))),
    (1972, "Norwegians vote not to join the European Community, and again in 1994"),
]
