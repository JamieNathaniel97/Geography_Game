"""The Haudenosaunee Confederacy, 1450 to today (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Haudenosaunee (state 535), blurred at the edge; New France, the English and British colonies and the United States.

Facts: English Wikipedia, in my own words: "Iroquois" (the English article's title; the people call themselves Haudenosaunee; the League dates from
between 1142 and 1660, most scholars think about 1450; the Tuscarora joined in 1722), "Great Peace of Montreal" (4 August 1701, about 40 nations),
"Sullivan Expedition" (40 villages razed).
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, states, stop
from usalands import canada_south, lands

TITLE = "The Haudenosaunee Confederacy, 1450 to today"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["haudenosaunee"]
MIN, MAX = 1450, 2024
CREDIT = _CREDIT
NOTE = "Areas are approximate. Today's reserves are drawn larger than they are."

HOLDERS = {
    "haud": {"n": "Haudenosaunee Confederacy", "short": "Haudenosaunee", "col": "#8f7bd0", "soft": True, "cap": "Onondaga, where the council fire burns",
        "note": "Mohawk, Oneida, Onondaga, Cayuga and Seneca; from 1722 also Tuscarora. Others called them the Iroquois."},
    "france": {"n": "New France", "short": "France", "col": "#4fb8c0", "years": "1534–1763", "cap": "Quebec"},
    "britain": {"n": "English, then British, colonies", "short": "Britain", "col": "#d08aa0"},
    "usa": {"n": "United States", "short": "United States", "col": "#7fae6a", "years": "from 1776", "cap": "Philadelphia, then Washington"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    within = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    near = lambda y, no: within(s(y, no), -95, 24, -60, 52)
    US = s(1790, 1503)
    US94, CANADA = lands()["orig"], canada_south()
    ACADIA = tlkit.admin1("CAN", ["Nova Scotia", "Prince Edward Island"])  # (France's, but for 1654-1670, until 1710)
    # today's largest reserves and reservations, drawn larger than they are
    MONTREAL = tlkit.union(shapely.Point(-73.55, 45.5).buffer(0.25), shapely.Point(-72.55, 46.35).buffer(0.25))  # (and Trois-Rivières)
    SMALL = tlkit.union(*[shapely.Point(x, y).buffer(0.13 if x == -73.68 else 0.2) for x, y in ((-80.1, 43.05), (-76.15, 42.93), (-74.65, 45.0), (-73.68, 45.4), (-78.9, 42.55), (-79.0, 42.05), (-77.1, 44.2), (-78.95, 43.17))])
    return cells([
        (1450, {"haud": s(1500, 535)}),
        (1609, {"haud": s(1600, 535), "france": shapely.Point(-71.2, 46.8).buffer(0.5)}),
        (1650, {"haud": s(1655, 535), "france": cut(tlkit.union(near(1655, 985), MONTREAL, ACADIA), s(1655, 535)), "britain": cut(near(1655, 395), s(1655, 535))}),
        (1680, {"haud": s(1684, 535), "france": cut(tlkit.union(near(1684, 985), ACADIA), s(1684, 535)), "britain": cut(near(1684, 395), s(1684, 535))}),
        (1701, {"haud": s(1705, 535), "france": cut(tlkit.union(near(1705, 985), ACADIA), s(1705, 535)), "britain": cut(near(1705, 395), s(1705, 535))}),
        (1722, {"haud": s(1725, 535), "france": cut(near(1725, 985), s(1725, 535)), "britain": cut(near(1725, 142), s(1725, 535))}),
        (1779, {"haud": s(1765, 535), "britain": cut(near(1790, 142), s(1765, 535)), "usa": cut(US, s(1765, 535), near(1790, 142))}),
        (1794, {"haud": SMALL, "britain": cut(CANADA, SMALL), "usa": cut(US94, SMALL, CANADA)}),
        (2024, {"haud": SMALL}),
    ], HOLDERS, tiny=0.02)


V = tlkit.view
V_ALL = V(-91, 37.5, -66, 49)
V_NY = V(-81, 40, -70.5, 46.8)
STOPS = [
    stop(1450, "Five nations keep killing each other in revenge. Then a Peacemaker, they say, teaches them to live as one longhouse, perhaps in about 1450.", V_NY,
         [("capital", -76.15, 42.95, "Onondaga")]),
    stop(1609, "Fifty chiefs meet in council, and have to agree. Clan mothers choose them, and can remove them. In 1609 French guns kill three Mohawk chiefs.", V_NY,
         [("battle", -73.4, 43.85, "Ticonderoga"), ("city", -71.21, 46.81, "Quebec")]),
    stop(1650, "For beaver furs they get guns from Dutch traders. In about 1650 they destroy the Huron nation, and take in many of its people.", V_ALL,
         [("battle", -79.9, 44.7, "Huronia"), ("city", -73.76, 42.65, "Fort Orange")]),
    stop(1680, "By 1680 they hunt and raid as far as Illinois. Smallpox kills many of them, so they adopt captives as their own.", V_ALL,
         [("battle", -89, 41.3, "Illinois")]),
    stop(1701, "In 1701 some 1,300 people from about 40 nations make peace at Montreal. The League stays neutral between France and England.", V_ALL,
         [("treaty", -73.55, 45.51, "Montreal")]),
    stop(1722, "The Tuscarora, driven from Carolina, join in 1722. Now they're the Six Nations.", V_NY,
         [("city", -75.9, 43.0, "Tuscarora")]),
    stop(1779, "The American Revolution splits them. In 1779 George Washington's army burns 40 of their towns, and their crops.", V_NY,
         [("battle", -77.02, 42.88, "Seneca towns")]),
    stop(1794, "They lose almost all their land. Many move to the Grand River, in Canada. A treaty of 1794 promises the rest peace, and still holds.", V_NY,
         [("treaty", -77.28, 42.89, "Canandaigua"), ("city", -80.1, 43.07, "Grand River")]),
    stop(2024, "The council still meets at Onondaga. The Haudenosaunee use passports of their own, and play lacrosse, their old game, as a nation.", V_NY,
         [("capital", -76.15, 42.95, "Onondaga"), ("city", -80.1, 43.07, "Six Nations")]),
]
