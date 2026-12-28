"""European integration, 1951–2020 (Timelines.md, "C. World stories", 19): a story on the time machine's map.

Shapes: today's countries (data/story-world.json); West and East Germany from the Germany story. Not shown: French Algeria (in the EEC until 1962), overseas parts of member countries but Greenland.

Facts: English Wikipedia, in my own words: "European Coal and Steel Community", "Treaty of Rome", "Maastricht Treaty", "Enlargement of the European Union", "Member state of the European Union",
"Schengen Area", "Brexit".
"""
import functools

import shapely

import tlkit
from worldstory import WORLD, merge, stop

TITLE = "The European Union, 1951–2024"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1951, 2025
CREDIT = WORLD
NOTE = "Overseas parts of member countries aren't shown, except Greenland."

HOLDERS = {
    "member": {"n": "Members of the European Communities, then the EU", "short": "Members", "col": "#3f6fc4", "note": "The Coal and Steel Community from 1952, the Economic Community (EEC) from 1958, the European Union from 1993."},
    "euro": {"n": "Members that use the euro", "short": "Members with the euro", "col": "#e0b23a", "years": "notes and coins from 2002"},
    "left": {"n": "Left", "short": "Left", "col": "#c0605a", "note": "Greenland, part of Denmark, left in 1985. The United Kingdom left in 2020."},
}


def _in(y, codes, euro=None):
    return {c: [(y, euro, "member")] + ([(euro, None, "euro")] if euro else []) for c in codes.split()}


ISO = merge(
    _in(1952.56, "FRA ITA BEL NLD LUX", 2002), _in(1973, "IRL", 2002), _in(1973, "DNK"), {"GBR": [(1973, 2020.085, "member"), (2020.085, None, "left")], "T-304": [(1973, 1985.08, "member"), (1985.08, None, "left")]},
    _in(1981, "GRC", 2002), _in(1986, "ESP PRT", 2002), _in(1995, "AUT FIN T-248", 2002), _in(1995, "SWE"),
    _in(2004.33, "POL CZE HUN"), _in(2004.33, "SVN", 2007), _in(2004.33, "CYP MLT", 2008), _in(2004.33, "SVK", 2009), _in(2004.33, "EST", 2011), _in(2004.33, "LVA", 2014), _in(2004.33, "LTU", 2015),
    _in(2007, "ROU BGR"), _in(2013.5, "HRV", 2023),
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
    return [tlkit.piece("west", "West Germany", west, [(1952.56, 2002, "member"), (2002, None, "euro")], clip="110", tol=0.02),
            tlkit.piece("east", "The former East Germany", east, [(1990.75, 2002, "member"), (2002, None, "euro")], clip="110", tol=0.02)]


V = tlkit.view
V_W = V(-11, 36, 20, 57)
V_ALL = V(-11, 34, 35, 66)
STOPS = [
    stop(1951.3, "After two world wars, six countries agree to share control of their coal and steel, what weapons are made of, so that war is unthinkable.", V_W, [("treaty", 2.35, 48.86, "Paris")]),
    stop(1958, "The six (France, West Germany, Italy, Belgium, the Netherlands and Luxembourg) sign the Treaty of Rome in 1957: a common market, the EEC.", V_W, [("treaty", 12.5, 41.9, "Rome"), ("capital", 4.35, 50.85, "Brussels")]),
    stop(1973.1, "Britain, Ireland and Denmark join in 1973. In 1975 two thirds of British voters choose to stay.", V_ALL),
    stop(1981.1, "Greece joins in 1981, a few years after its dictatorship ended.", V_ALL, [("capital", 23.73, 37.98, "Athens")]),
    stop(1985.1, "Greenland, part of Denmark, leaves in 1985. It wants to be in charge of its own fishing.", V(-74, 56, -12, 84), [("capital", -51.72, 64.18, "Nuuk")]),
    stop(1986.1, "Spain and Portugal join in 1986. They too were dictatorships until the 1970s.", V(-15, 34, 20, 57), [("capital", -3.7, 40.42, "Madrid"), ("capital", -9.14, 38.72, "Lisbon")]),
    stop(1993.9, "When Germany unites in 1990, the east is in too. In 1993, by the Maastricht Treaty, the community becomes the European Union.", V_ALL, [("treaty", 5.69, 50.85, "Maastricht")]),
    stop(1995.3, "Austria, Finland and Sweden join in 1995. The same year, seven countries stop checking passports at their shared borders.", V_ALL, [("treaty", 6.37, 49.47, "Schengen")]),
    stop(2002.1, "Twelve countries start using euro notes and coins on 1 January 2002.", V_ALL, [("city", 8.68, 50.11, "European Central Bank")]),
    stop(2004.4, "On 1 May 2004 ten countries join at once, eight of them under communist rule only 15 years before.", V_ALL),
    stop(2013.6, "Bulgaria and Romania join in 2007, and Croatia in 2013: 28 members.", V_ALL),
    stop(2020.1, "In 2016, 52% of British voters choose to leave. The UK leaves on 31 January 2020, the first member country to do so.", V_ALL, [("capital", -0.12, 51.5, "London")]),
    stop(2024.4, "The EU has 27 members, about 450 million people. Others wait to join, among them Ukraine, Moldova, Albania and Serbia.", V_ALL, [("capital", 4.35, 50.85, "Brussels")]),
]
