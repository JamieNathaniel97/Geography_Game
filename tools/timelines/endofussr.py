"""The end of the USSR and of Yugoslavia, 1989–2008 (Timelines.md, "C. World stories", 3): a story on the time machine's map.

Shapes: today's countries (data/story-world.json); East and West Germany from the Germany story. A republic changes colour on the day it declared
independence, or (the Baltic states, declared earlier) was recognised. The occupied and breakaway areas (Transnistria, Abkhazia, South Ossetia,
Nagorno-Karabakh, the Serb Republic of Krajina) are left out. Kosovo is drawn as its own country from 2008; its status is disputed (NOTE).

Facts: English Wikipedia, in my own words: "Baltic Way", "Fall of the Berlin Wall", "Revolutions of 1989", "German reunification", "Dissolution of the
Soviet Union", "Belovezha Accords", "Breakup of Yugoslavia", "Yugoslav Wars", "Bosnian War", "Srebrenica massacre", "Siege of Sarajevo", "Croatian War of
Independence", "Kosovo War" and "Dissolution of Czechoslovakia".
"""
import functools

import shapely

import tlkit
from worldstory import WORLD, merge, route, stop

TITLE = "The end of the USSR and Yugoslavia"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1989, 2009
CREDIT = WORLD
NOTE = "A republic changes colour when it declared independence. Kosovo's status is disputed."

HOLDERS = {
    "ussr": {"n": "Soviet Union", "short": "Soviet Union", "col": "#c0504a", "years": "1922–1991", "cap": "Moscow"},
    "bloc": {"n": "Other communist states of eastern Europe", "short": "Communist states", "col": "#e0a08a", "years": "until 1989–1991"},
    "yugoslavia": {"n": "Yugoslavia", "short": "Yugoslavia", "col": "#8e62b8", "years": "until 1992, then Serbia and Montenegro until 2006", "cap": "Belgrade"},
    "changed": {"n": "No longer one-party states", "short": "Communist rule ended", "col": "#7fb7de"},
    "new": {"n": "Newly independent countries", "short": "New countries", "col": "#4caf6a"},
    "russia": {"n": "Russia", "short": "Russia", "col": "#7d93a8", "years": "since December 1991", "cap": "Moscow"},
    "serbia": {"n": "Serbia", "short": "Serbia", "col": "#b79ad6", "years": "on its own since 2006", "cap": "Belgrade"},
    "germany": {"n": "Germany", "short": "Germany", "col": "#d9b53a", "years": "two states until 3 October 1990"},
}


def _from(before, after, **when):
    return {c: [(1989, y, before), (y, None, after)] for c, y in when.items()}


ISO = merge(
    _from("ussr", "new", LTU=1991.68, LVA=1991.68, EST=1991.68, UKR=1991.65, BLR=1991.65, MDA=1991.66, AZE=1991.66, UZB=1991.67, KGZ=1991.67, TJK=1991.69, ARM=1991.73, GEO=1991.27,
          TKM=1991.82, KAZ=1991.96),
    _from("ussr", "russia", RUS=1991.98),
    _from("bloc", "changed", POL=1989.45, HUN=1989.81, BGR=1990.04, ROU=1989.98, ALB=1991.25),
    {c: [(1989, 1989.91, "bloc"), (1989.91, 1993, "changed"), (1993, None, "new")] for c in ("CZE", "SVK")},
    _from("yugoslavia", "new", SVN=1991.48, HRV=1991.48, MKD=1991.69, BIH=1992.26, MNE=2006.42, XKX=2008.13),
    _from("yugoslavia", "serbia", SRB=2006.42),
)


@functools.cache
def pieces():
    import importlib
    from shapely.geometry import shape
    g = {f["id"]: tlkit.polygonal(shape(f["geometry"]).buffer(0)) for f in importlib.import_module("timelines.germany").pieces()}
    east, west = tlkit.union(g["z-su"], g["eberlin"]), tlkit.union(*[g[k] for k in ("saar", "z-uk", "z-us", "z-fr", "wberlin")])
    return [tlkit.piece("east", "East Germany", east, [(1989, 1989.92, "bloc"), (1989.92, 1990.75, "changed"), (1990.75, None, "germany")], clip="110", tol=0.02),
            tlkit.piece("west", "West Germany", west, [(1989, None, "germany")], clip="110", tol=0.02)]


ROUTES = {"balticway": route([(24.75, 59.44), (25.6, 58.36), (24.9, 57.6), (24.11, 56.95), (24.35, 55.73), (24.75, 55.3), (25.28, 54.69)], 1989.64, "#f2b705", "The Baltic Way", kind="line", to=1989.8, w=3)}

V = tlkit.view
V_E = V(9, 38, 42, 61)
V_ALL = V(9, 35, 88, 62)
V_Y = V(12.5, 40.5, 24, 47.2)
STOPS = [
    stop(1989.3, "In 1989 communist parties rule the Soviet Union and eastern Europe, as they have since the 1940s. Mikhail Gorbachev is loosening Moscow's grip.", V_ALL,
         [("capital", 37.62, 55.75, "Moscow")]),
    stop(1989.65, "Poland votes a non-communist government in. On 23 August about two million people link hands across the three Baltic republics.", V_E,
         [("city", 24.75, 59.44, "Tallinn"), ("city", 24.11, 56.95, "Riga"), ("city", 25.28, 54.69, "Vilnius")]),
    stop(1989.87, "On 9 November 1989 the Berlin Wall opens. Bulgaria's leader falls the next day, and Czechoslovakia's government gives way within weeks.", V_E,
         [("star", 13.4, 52.5, "Berlin")]),
    stop(1989.99, "Romania's change is the violent one: over 1,000 people are killed, and the dictator Ceaușescu is shot on 25 December.", V_E, [("battle", 26.1, 44.43, "Bucharest")]),
    stop(1990.76, "Lithuania declares independence in March 1990, the first Soviet republic to do so. East and West Germany become one country on 3 October.", V_E,
         [("star", 25.28, 54.69, "Vilnius"), ("capital", 13.4, 52.5, "Berlin")]),
    stop(1991.5, "Slovenia and Croatia leave Yugoslavia on 25 June 1991. Slovenia's war lasts ten days. Croatia's lasts four years.", V_Y,
         [("star", 14.51, 46.05, "Ljubljana"), ("battle", 19.0, 45.35, "Vukovar")]),
    stop(1991.75, "In August 1991 a coup against Gorbachev fails. One Soviet republic after another declares independence.", V_ALL, [("capital", 37.62, 55.75, "Moscow")]),
    stop(1991.99, "The Soviet Union ends on 26 December 1991. In its place are 15 countries.", V_ALL, [("capital", 37.62, 55.75, "Moscow"), ("capital", 30.52, 50.45, "Kyiv"), ("capital", 69.24, 41.3, "Tashkent")]),
    stop(1992.4, "Bosnia votes for independence in 1992, and war begins. Bosnian Serb forces besiege Sarajevo for nearly four years.", V_Y, [("battle", 18.41, 43.86, "Sarajevo")]),
    stop(1993.1, "Czechoslovakia splits into two countries on 1 January 1993, without fighting: the 'Velvet Divorce'.", V_E, [("capital", 14.42, 50.09, "Prague"), ("capital", 17.11, 48.15, "Bratislava")]),
    stop(1995.95, "In July 1995 Bosnian Serb forces murder more than 8,000 Bosniak men and boys at Srebrenica: a genocide. Peace is agreed at Dayton. About 100,000 have died in Bosnia.", V_Y,
         [("battle", 19.3, 44.1, "Srebrenica")]),
    stop(1999.5, "War in Kosovo, 1998–1999: over 13,000 people are killed or missing. NATO bombs Yugoslavia, and Serbian forces leave Kosovo.", V_Y, [("battle", 21.17, 42.66, "Pristina")]),
    stop(2008.2, "Montenegro leaves in 2006. Kosovo declares independence in 2008. About half the world's countries recognise it. Serbia doesn't.", V_Y,
         [("capital", 19.26, 42.44, "Podgorica"), ("capital", 21.17, 42.66, "Pristina")]),
]
