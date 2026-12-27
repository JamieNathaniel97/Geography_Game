"""NATO enlargement, 1949–2024 (Timelines.md, "C. World stories", 20): a story on the time machine's map.

Shapes: today's countries (data/story-world.json); West and East Germany from the Germany story. The captions give both what new members say and what Russia says, and take no side.

Facts: English Wikipedia, in my own words: "NATO", "Member states of NATO", "Enlargement of NATO", "Warsaw Pact", "Finland–NATO relations", "Swedish accession to NATO".
"""
import functools

import shapely

import tlkit
from worldstory import WORLD, merge, stop, whole

TITLE = "NATO, 1949–2024"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1949, 2025
CREDIT = WORLD
NOTE = "Borders are today's, except Germany's."

HOLDERS = {
    "first": {"n": "Members from 1949", "short": "Members from 1949", "col": "#3a5fc0"},
    "coldwar": {"n": "Joined 1952–1982", "short": "Joined 1952–1982", "col": "#45b5a5"},
    "later": {"n": "Joined since 1990", "short": "Joined since 1990", "col": "#8fc6f0"},
    "pact": {"n": "Warsaw Pact", "short": "Warsaw Pact", "col": "#c0504a", "years": "1955–1991", "note": "The Soviet Union and its allies."},
}

ISO = merge(
    whole("first", "USA CAN GBR FRA BEL NLD LUX DNK T-304 T-234 NOR ISL ITA PRT T-831 T-832 T-833 T-060 T-666", 1949.26), whole("coldwar", "GRC TUR", 1952.13), whole("coldwar", "ESP", 1982.41),
    whole("pact", "RUS UKR BLR MDA GEO ARM AZE KAZ UZB TKM KGZ TJK", 1955.37, 1991.5), whole("pact", "ALB", 1955.37, 1968.7), whole("later", "ALB HRV", 2009.25),
    *[{c: [(1955.37, 1991.5, "pact"), (y, None, "later")]} for y, cs in ((1999.2, "POL CZE HUN"), (2004.24, "EST LVA LTU SVK ROU BGR")) for c in cs.split()],
    whole("later", "SVN", 2004.24), whole("later", "MNE", 2017.43), whole("later", "MKD", 2020.24), whole("later", "FIN T-248", 2023.26), whole("later", "SWE", 2024.18),
)


@functools.cache
def _germanies():
    import importlib
    from shapely.geometry import shape
    g = {f["id"]: tlkit.polygonal(shape(f["geometry"]).buffer(0)) for f in importlib.import_module("timelines.germany").pieces()}
    return tlkit.union(*[g[k] for k in ("saar", "z-uk", "z-us", "z-fr", "wberlin")]), tlkit.union(g["z-su"], g["eberlin"])


@functools.cache
def pieces():
    west, east = _germanies()
    return [tlkit.piece("west", "West Germany", west, [(1955.35, None, "coldwar")], clip="110", tol=0.02),
            tlkit.piece("east", "East Germany", east, [(1955.37, 1990.75, "pact"), (1990.75, None, "later")], clip="110", tol=0.02)]


V = tlkit.view
V_ATL = V(-120, 25, 40, 70)
V_E = V(-10, 35, 42, 68)
STOPS = [
    stop(1949.3, "On 4 April 1949, 12 countries form NATO: an attack on one is an attack on all. They fear the Soviet Union, whose army holds eastern Europe.", V_ATL,
         [("treaty", -77.04, 38.9, "Washington")]),
    stop(1952.2, "Greece and Turkey join in 1952.", V_E, [("capital", 32.85, 39.93, "Ankara"), ("capital", 23.73, 37.98, "Athens")]),
    stop(1955.4, "West Germany joins in May 1955. The Soviet Union answers with an alliance of its own, the Warsaw Pact.", V_E, [("treaty", 21.01, 52.23, "Warsaw")]),
    stop(1982.5, "Spain joins in 1982: 16 members. From 1955 to 1991 the two alliances face each other across Europe, but never fight there.", V_E, [("capital", -3.7, 40.42, "Madrid")]),
    stop(1991.6, "Germany unites in 1990, and all of it is in NATO. The Warsaw Pact ends in July 1991, and the Soviet Union in December.", V_E, [("capital", 13.4, 52.52, "Berlin")]),
    stop(1999.3, "Poland, Hungary and the Czech Republic, once in the Warsaw Pact, ask to join and do so in 1999.", V_E, [("capital", 21.01, 52.23, "Warsaw")]),
    stop(2001.75, "NATO's promise is used once, after the attacks on the United States on 11 September 2001. Its troops later serve in Afghanistan.", V_ATL, [("battle", -74.01, 40.71, "New York")]),
    stop(2004.4, "Seven more join in 2004, three of them once Soviet republics. They say it keeps them safe. Russia says NATO's growth threatens it.", V_E,
         [("capital", 24.75, 59.44, "Tallinn"), ("capital", 26.1, 44.43, "Bucharest")]),
    stop(2020.3, "Albania and Croatia join in 2009, Montenegro in 2017 and North Macedonia in 2020.", V_E, [("capital", 21.43, 42.0, "Skopje")]),
    stop(2024.2, "After Russia's full invasion of Ukraine in 2022, Finland and Sweden give up staying outside alliances. With Sweden, in March 2024, there are 32.", V_E,
         [("capital", 24.94, 60.17, "Helsinki"), ("capital", 18.07, 59.33, "Stockholm")]),
]
