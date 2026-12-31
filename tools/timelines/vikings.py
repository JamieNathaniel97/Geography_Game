"""The Vikings, 793–1066 (Timelines.md, "C. World stories", 13): a story on the time machine's map.

Shapes: Cliopatria (the Danelaw, Normandy, Kievan Rus', Cnut's North Sea Empire); the Norse homelands as the settled south and coasts of today's Denmark, Norway and Sweden; the islands
as today; Greenland's two settlements and L'Anse aux Meadows as spots. Rus' was a state of mostly Slavic people whose first rulers were, by most accounts, Norse.

Facts: English Wikipedia, in my own words: "Vikings", "Viking expansion", "Lindisfarne", "Great Heathen Army", "Danelaw", "Siege of Paris (845)", "Rollo", "Settlement of Iceland", "Rurik",
"Varangians", "Norse colonization of North America" (L'Anse aux Meadows, about 1021), "North Sea Empire", "Battle of Stamford Bridge", "Hastein" and "Björn Ironside" (the Mediterranean, 859-861),
"Volga trade route", "Oleg the Wise" (Kyiv, 882), "Eric Bloodaxe" (York, 954), "Althing".

One thing at a time: each voyage sails, and each land changes hands, in a step of its own, with the map on it (the user, 2026-12-28: two things went on in one step, and one of them was off the screen).
"""
import functools

import isles as _isles
import tlkit
from worldstory import cells, discs, route, states, stop

TITLE = "The Vikings, 793–1066"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 793, 1067
CREDIT = "Borders: Cliopatria (CC BY 4.0). Homelands and routes drawn by hand; approximate."
NOTE = "Settlements and routes are approximate."

HOLDERS = {
    "home": {"n": "The Vikings' homelands", "short": "Homelands", "col": "#4d6fc4", "note": "Today's Denmark, Norway and Sweden, in many small kingdoms at first. Most people were farmers."},
    "norse": {"n": "Settled or ruled by Norse people", "short": "Norse settlements", "col": "#5fb3d9"},
    "rus": {"n": "Kyivan Rus'", "short": "Rus'", "col": "#c07a3a", "cap": "Kyiv", "note": "A state of mostly Slavic people. Its first rulers were probably Norse."},
}


@functools.cache
def _c(*a3):
    return tlkit.union(*[tlkit.country(x) for x in a3])


def _s(y, *nos):
    """Cliopatria's states of year y, as one shape"""
    return states(*[(n, y) for n in nos])


def _cut(g, *q):
    return tlkit.polygonal(g.difference(tlkit.union(*q)))


@functools.cache
def pieces():
    land = tlkit.land110()
    # Denmark, Sweden without its far north and Norway without its own (the Sámi's land), along today's counties
    a1 = lambda c, *less: tlkit.admin1(c, [n for n in tlkit.admin1_names(c) if n not in less])
    home = tlkit.union(_c("DNK"), a1("SWE", "Norrbotten", "Västerbotten", "Jämtland", "Västernorrland"), a1("NOR", "Finnmark", "Troms", "Svalbard", "Bouvet Island"))
    A = tlkit._admin1()
    england = tlkit.polygonal(tlkit.union(*A[A["geonunit"] == "England"].geometry).buffer(0.06))
    isles = tlkit.union(_isles.shape("orkney shetland hebrides"), _c("T-234"))
    man, channel = _c("T-833"), _c("T-831", "T-832")  # (Man: Norse kings from the 800s; the Channel Islands: Normandy's from 933)
    dublin = discs([(-6.4, 53.4)], 0.5)
    danelaw, normandy = _s(890, 265), _s(925, 316)
    iceland = _c("ISL")
    green = discs([(-45.6, 61.0), (-51.0, 64.4)], 0.8)
    vinland = discs([(-55.5, 51.6)], 0.8)
    novgorod = discs([(31.3, 58.5), (32.3, 60.0)], 1.2)  # (and Ladoga)
    rus = lambda y: _s(y, 680)
    I = tlkit.union
    # cells() cuts to the map's coarse land, which lacks the small isles: those are pieces of their own
    main = cells([
        (793, {"home": home}), (841, {"home": home, "norse": dublin}), (862, {"home": home, "norse": I(dublin, novgorod)}),
        (874, {"home": home, "norse": I(dublin, novgorod, iceland)}), (878, {"home": home, "norse": I(dublin, novgorod, iceland, danelaw)}),
        (882, {"home": home, "norse": I(dublin, iceland, danelaw), "rus": rus(884)}), (911, {"home": home, "norse": I(dublin, danelaw, iceland, normandy), "rus": rus(915)}),
        (954, {"home": home, "norse": I(dublin, iceland, normandy), "rus": rus(960)}), (986, {"home": home, "norse": I(dublin, iceland, normandy, green), "rus": rus(990)}),
        (1000, {"home": home, "norse": I(dublin, iceland, normandy, green, vinland), "rus": rus(990)}),
        (1016, {"home": home, "norse": I(dublin, iceland, normandy, green, vinland, england), "rus": rus(1025)}),
        (1042.5, {"home": home, "norse": I(dublin, iceland, normandy, green), "rus": rus(1050)}),
    ], HOLDERS, tol=0.05, tiny=0.3)
    for f in main:  # (England's own isles, Scilly, need no ring when the whole of England changes)
        if any(h[0] == 1016 for h in f["properties"]["held"]):
            f["properties"]["quiet"] = True
    return main + [tlkit.piece("isles", "Shetland, Orkney, the Hebrides and the Faroes", isles, [(800, None, "norse")], clip=False, tol=0.01),
                   tlkit.piece("man", "The Isle of Man", man, [(850, None, "norse")], clip="50", tol=0.01, quiet=True),
                   tlkit.piece("channel", "The Channel Islands", channel, [(933, None, "norse")], clip="50", tol=0.01, quiet=True)]


# (a voyage goes once it's over, as the arrows do; the settlers' way to Greenland stays on, faded, in the step after, as Vinland is reached from there)
ROUTES = {
    "lindisfarne": route([(5.3, 60.4), (0.5, 57.5), (-1.6, 55.7)], [(793.0, 1), (793.45, 3)], "#f0b429", "Raids and voyages", to=794),
    "ireland": route([(5.3, 60.4), (-1.0, 60.6), (-5.6, 58.8), (-7.6, 57.0), (-5.8, 54.6), (-5.9, 53.4)], [(794, 1), (841, 6)], "#f0b429", "Raids and voyages", to=853),
    "paris": route([(9.0, 55.4), (4.0, 53.6), (1.6, 51.0), (0.0, 49.5), (1.1, 49.4), (2.35, 48.86)], [(840, 1), (845.2, 6)], "#f0b429", "Raids and voyages", to=846),
    "med": route([(0.0, 49.6), (-6.0, 48.6), (-10.0, 43.4), (-9.6, 38.5), (-6.4, 36.4), (-5.4, 36.0), (2.0, 38.6), (5.0, 43.2), (10.0, 43.6)], [(859, 1), (861, 9)], "#f0b429", "Raids and voyages", to=862),
    "rus1": route([(17.6, 59.6), (22.0, 59.6), (28.5, 59.9), (31.3, 58.5), (30.8, 55.4), (30.5, 50.45), (32.0, 46.6), (30.0, 43.8), (29.0, 41.1)], [(850, 1), (862, 4), (882, 6), (907, 9)], "#e0703a", "River routes", kind="arrow", slim=True, over=True, to=1035),
    "volga": route([(17.6, 59.6), (22.0, 59.6), (28.5, 59.9), (32.3, 60.0), (38.0, 58.4), (44.0, 56.3), (49.0, 55.2), (47.8, 46.3)], [(846, 1), (862, 8)], "#e0703a", "River routes", kind="arrow", slim=True, over=True, to=1000),
    "iceland": route([(5.0, 61.0), (-7.0, 62.2), (-18.0, 63.2), (-22.2, 64.2)], [(870, 1), (874, 4)], "#f0b429", "Raids and voyages", to=875),
    "greenland": route([(-23.6, 65.0), (-38.0, 63.6), (-43.0, 59.4), (-46.0, 60.8)], [(983, 1), (986, 4)], "#f0b429", "Raids and voyages", to=1001),
    "vinland": route([(-46.0, 60.6), (-53.0, 65.0), (-61.0, 65.4), (-59.0, 56.0), (-55.4, 51.8)], [(999, 1), (1000, 5)], "#f0b429", "Raids and voyages", to=1022),
}

V = tlkit.view
V_N = V(-14, 47, 26, 66)
V_ENG = V(-12, 48, 14, 62)
V_EAST = V(8, 39, 52, 64)
V_GREEN = V(-66, 47, -12, 70)
STOPS = [
    stop(793.5, "In 793 raiders from the north attack the monastery on Lindisfarne, in England. People call them Vikings. Their ships are fast, and can sail up rivers.", V_N,
         [("battle", -1.8, 55.68, "Lindisfarne")]),
    stop(845.3, "They raid and trade round Europe's coasts, and take people as slaves. They found Dublin, and in 845 make Paris pay them to leave.", V_N, [("city", -6.26, 53.35, "Dublin"), ("battle", 2.35, 48.86, "Paris")]),
    stop(861.5, "Some go much further. From 859 to about 861 a fleet raids its way round Spain and into the Mediterranean, as far as Italy.", V(-13, 34.5, 14, 52), [("battle", 10.4, 43.72, "Pisa")]),
    stop(862.5, "Swedish Vikings go east along the rivers, as far as the Caspian Sea, for furs, silver and slaves. The story goes that Novgorod asks one, Rurik, to be its prince in 862.", V_EAST, [("city", 31.28, 58.52, "Novgorod")]),
    stop(874.5, "Iceland is settled from about 874, by Norse men and many women from Ireland and Britain. In 930 they set up a parliament, the Althing.", V(-25, 52, 12, 67.5), [("city", -21.1, 64.25, "Althing")]),
    stop(878.8, "The Great Heathen Army, as the English call it, lands in 865 and conquers most of England. Alfred of Wessex stops it in 878. The Danes keep the north and east: the Danelaw.", V_ENG,
         [("city", -1.08, 53.96, "York"), ("battle", -2.1, 51.25, "Edington")]),
    stop(907.5, "The rulers of Kyiv, in the state called Rus', send ships against Constantinople. Later, Vikings serve as the emperor's guards there.", V_EAST,
         [("capital", 30.52, 50.45, "Kyiv"), ("city", 28.95, 41.01, "Constantinople")]),
    stop(911.8, "In 911 the king of France gives the Viking Rollo land by the Seine, to keep other Vikings out. It becomes Normandy, the land of the Northmen.", V(-9, 43.5, 13, 58.5), [("city", 1.1, 49.44, "Rouen")]),
    stop(954.8, "England's kings win back the Danelaw, bit by bit. In 954 the last Viking king of York, Erik, is driven out.", V_ENG, [("city", -1.08, 53.96, "York")]),
    stop(986.6, "Erik the Red leads settlers from Iceland to Greenland in about 986.", V_GREEN, [("city", -45.4, 61.15, "Brattahlíð")]),
    stop(1000.5, "From Greenland they reach North America in about 1000, and call it Vinland. By the rings in the wood they cut, they're at L'Anse aux Meadows in 1021.", V_GREEN, [("star", -55.53, 51.6, "L'Anse aux Meadows")]),
    stop(1028.7, "By 1028 Cnut, a Danish king, rules England, Denmark and Norway. The Norse are mostly Christians by now.", V_N, [("capital", -1.31, 51.06, "Winchester")]),
    stop(1066.8, "In 1066 England beats Norway's Harald Hardrada at Stamford Bridge. Weeks later William of Normandy, Rollo's descendant, conquers it. The Viking age is over.", V_N,
         [("battle", -0.91, 53.99, "Stamford Bridge"), ("battle", 0.49, 50.91, "Hastings")]),
]
