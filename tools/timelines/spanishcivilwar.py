"""The Spanish Civil War, 1936–1939 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: Spain on the world map, and Spanish Morocco from Cliopatria. The front lines are by hand, from the towns each ran by on its date (approximate, within some 20 km).

Facts: English Wikipedia, in my own words, read 2026-12-29: "Spanish Civil War" (about 500,000 dead; estimates vary), "Spanish coup of July 1936", "White Terror (Spain)" (fewer than 50,000 to 200,000 killed behind the Nationalists' lines), "Red Terror (Spain)" (38,000 to about
111,000 behind the Republic's), "International Brigades" (some 32,000), "Siege of Madrid" (fell 28 March 1939), "Bombing of Guernica" (26 April 1937; from about 150 to 1,654 dead by different counts), "Battle of Teruel", "Battle of the Ebro", "Catalonia Offensive", "Non-intervention in the
Spanish Civil War", "Spanish Republican exile".
"""
import functools


import tlkit
from warstory import War, blob, both, c, clio, cut, route, spans, spot, stop, zone

TITLE = "The Spanish Civil War, 1936–1939"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "spanish-civil"
MIN, MAX = 1936, 1940
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "The front lines are approximate."
OFF_FRONT = {"Barcelona", "Guernica", "Badajoz"}

W = War(
    a={"n": "The Republic", "by": "the Republic", "short": "Republic", "col": "#c9605a", "taken": False, "note": "Spain's elected government and those who fought for it: liberals, socialists, communists, anarchists, and Basques and Catalans who wanted to rule themselves."},
    b={"n": "The Nationalists", "by": "the Nationalists", "short": "Nationalists", "col": "#5b78b8", "taken": False, "note": "The generals who rose against the government, led by Francisco Franco from October 1936, with monarchists, the fascist Falange, and most of the Catholic Church."})
HOLDERS = W.HOLDERS
P = blob

# what the Nationalists held, as the land inside each line; the rest of Spain was the Republic's
N36 = P([(-9.6, 44.2), (-7.0, 43.9), (-6.95, 43.3), (-6.3, 43.02), (-5.0, 42.98), (-4.0, 42.95), (-3.3, 42.9), (-2.7, 42.98), (-2.3, 43.05), (-1.95, 43.2), (-1.6, 43.35), (-1.0, 43.2), (-0.55, 42.85), (-0.4, 42.35), (-0.35, 41.9), (-0.7, 41.45), (-0.95, 41.1), (-1.05, 40.7), (-1.0, 40.35), (-1.25, 40.35), (-1.45, 40.7), (-2.2, 41.0),
         (-2.9, 41.05), (-3.6, 41.05), (-4.2, 40.75), (-4.75, 40.4), (-5.2, 40.15), (-5.4, 39.75), (-6.0, 39.4), (-6.3, 39.1), (-7.2, 39.15), (-7.8, 39.2), (-9.6, 41.5)])
S36 = P([(-6.6, 36.3), (-6.5, 37.4), (-6.2, 37.7), (-5.7, 37.75), (-5.2, 37.95), (-4.75, 38.0), (-4.55, 37.75), (-4.9, 37.3), (-5.1, 37.05), (-5.5, 36.8), (-5.45, 36.45), (-5.2, 36.0), (-5.9, 35.8)])
GRAN = spot(-3.6, 37.2, 0.28)
MAIN = [(-0.2, 43.1), (-0.35, 42.7), (-0.35, 42.2), (-0.35, 41.9), (-0.65, 41.45), (-0.95, 41.15), (-1.05, 40.75), (-1.0, 40.3), (-1.25, 40.3), (-1.45, 40.7), (-2.2, 40.95), (-2.8, 41.0), (-3.5, 41.0), (-4.1, 40.75), (-4.1, 40.55), (-3.85, 40.44), (-3.72, 40.42), (-3.68, 40.25), (-3.7, 40.05), (-4.0, 39.88), (-4.6, 39.8), (-5.2, 39.72), (-5.3, 39.2),
        (-5.5, 38.8), (-5.6, 38.35), (-5.1, 38.15), (-4.4, 37.98), (-4.1, 37.7), (-3.75, 37.5), (-3.4, 37.3)]
MALAGA0 = [(-3.45, 37.05), (-4.1, 37.0), (-4.7, 36.95), (-5.0, 36.75), (-5.0, 36.3)]
MALAGA1 = [(-3.3, 37.0), (-3.38, 36.5)]
_W = [(-5.6, 35.7), (-10.0, 36.0), (-10.0, 44.5), (-1.5, 44.5)]
NORTH = {"nov": P([(-2.4, 43.6), (-2.45, 43.25), (-2.65, 43.0), (-3.3, 42.95), (-4.0, 42.93), (-4.9, 42.98), (-5.6, 43.03), (-6.1, 43.1), (-6.05, 43.28), (-5.9, 43.33), (-5.9, 43.42), (-6.1, 43.42), (-6.25, 43.75), (-3.0, 43.9)]),
         "jun": P([(-3.12, 43.6), (-3.1, 43.3), (-3.2, 43.05), (-3.6, 42.95), (-4.0, 42.93), (-4.9, 42.98), (-5.6, 43.03), (-6.1, 43.1), (-6.05, 43.28), (-5.9, 43.33), (-5.9, 43.42), (-6.1, 43.42), (-6.25, 43.75), (-3.2, 43.9)])}
CATA = [(0.85, 43.1), (0.95, 42.6), (0.9, 42.15), (0.82, 41.8), (0.6, 41.6), (0.38, 41.35), (0.3, 41.2), (0.52, 41.05), (0.52, 40.85), (0.85, 40.65)]
LEVANT = [(0.6, 40.3), (0.02, 39.88), (-0.6, 39.92), (-1.05, 40.05), (-1.35, 40.25)]
SOUTH = MAIN[8:23] + [(-4.9, 39.1), (-4.95, 38.75), (-5.2, 38.45), (-5.1, 38.15)] + MAIN[26:] + MALAGA1
EBRO = P([(0.3, 41.35), (0.28, 41.1), (0.45, 41.0), (0.6, 41.05), (0.62, 41.3), (0.45, 41.42)])


@functools.cache
def war():
    es = c("ESP")
    main = both(es, tlkit.box(-10, 35.95, 3.5, 44))
    isl = both(es, tlkit.box(1.0, 38.5, 4.5, 40.2))
    main = cut(main, isl)
    menorca, mallorca, ibiza = both(isl, tlkit.box(3.6, 39.7, 4.5, 40.2)), both(isl, tlkit.box(2.2, 39.1, 3.6, 40.1)), both(isl, tlkit.box(1.0, 38.5, 1.8, 39.3))
    W.home("a", es)
    W.home("b", both(clio(1939, 431), tlkit.box(-6.5, 34.2, -1.5, 35.95)))
    for g, a, b in ((mallorca, None, None), (ibiza, 1936.75, None), (menorca, 1939.11, None)):
        W.take("b", g, a, b)
    U = tlkit.union
    z = lambda line: zone(line, *_W)
    for g, a, b in ((U(N36, S36, GRAN), None, 1936.63), (U(N36, S36, GRAN, P([(-7.8, 39.4), (-5.4, 39.75), (-5.6, 38.9), (-6.0, 38.2), (-6.3, 37.6), (-7.7, 37.0)])), 1936.63, 1936.8), (cut(z(MAIN + MALAGA0), NORTH["nov"]), 1936.8, 1937.1), (cut(z(MAIN + MALAGA1), NORTH["nov"]), 1937.1, 1937.4),
                    (cut(z(MAIN + MALAGA1), NORTH["jun"]), 1937.4, 1937.8), (z(MAIN + MALAGA1), 1937.8, 1938.2)):
        W.take("b", both(main, g), a, b)
    # from April 1938 the Republic is in two parts: Catalonia, and the centre and south-east
    cata = zone(CATA, (3.6, 40.8), (3.6, 42.6), (1.5, 43.1))
    centre0, centre1 = (zone(l, (1.0, 36.0), (1.0, y)) for l, y in ((([(0.6, 40.42), (0.1, 40.45), (-0.5, 40.4), (-0.95, 40.3)] + MAIN[7:] + MALAGA1), 40.42), ((LEVANT + SOUTH[1:]), 40.3)))
    W.take("b", cut(main, cata, centre0), 1938.2, 1938.45)
    W.take("b", cut(main, cata, centre1, EBRO), 1938.45, 1938.88)
    W.take("b", cut(main, cata, centre1), 1938.88, 1938.98)
    W.take("b", cut(main, centre1), 1938.98, 1939.235)
    W.take("b", main, 1939.235)
    return W


V = tlkit.view
V_ES, V_N, V_NE, V_MA = V(-9.6, 35.4, 3.6, 44), V(-7.2, 41.4, -0.6, 44), V(-2.2, 39.2, 3.4, 43), V(-7.8, 37.0, -1.0, 42.2)
B = "battle"
MAD, BAR = ("capital", -3.7, 40.42, "Madrid"), ("city", 2.17, 41.38, "Barcelona")
STOPS = [
    stop(1936.56, "In July 1936 a group of generals tries to overthrow Spain's elected left-wing government. In Madrid and Barcelona, workers with guns stop them. Spain is split, and at war with itself.", V_ES,
         [MAD, (B, 2.17, 41.38, "Barcelona"), ("city", -5.98, 37.39, "Seville"), ("flag", -1.6, 38.6, "es-1931"), ("flag", -4.6, 41.9, "es-1938")]),
    stop(1936.66, "Hitler and Mussolini send aircraft, and fly general Franco's army over from Morocco. Later the Soviet Union sends the Republic tanks and aircraft. Britain and France stay out.", V(-8.8, 34.8, -1.2, 41.2),
         [(B, -6.97, 38.88, "Badajoz"), ("city", -5.37, 35.57, "Tetuán"), MAD]),
    stop(1936.76, "Behind both lines people are murdered for what they believe. By the war's end the Nationalists have killed some 100,000 to 200,000, the Republic's side 38,000 to 110,000.", V_ES,
         [MAD, BAR, ("city", -5.98, 37.39, "Seville"), ("city", -3.6, 37.18, "Granada")]),
    stop(1936.87, "In November 1936 Franco's army gets to the edge of Madrid, and is stopped in its streets and parks. Some 32,000 volunteers from other countries will come to fight for the Republic.", V_MA,
         [(B, -3.7, 40.42, "Madrid"), ("city", -4.02, 39.86, "Toledo")]),
    stop(1937.5, "In 1937 Franco turns north, to the Basque Country with its iron and factories. On 26 April German and Italian aircraft bomb the town of Guernica on its market day. In June Bilbao falls.", V_N,
         [("city", -2.68, 43.32, "Guernica"), (B, -3.1, 43.2, "Bilbao"), ("city", -5.66, 43.53, "Gijón")]),
    stop(1938.3, "After a winter battle at Teruel, Franco's army breaks through in Aragon. On 15 April 1938 it reaches the sea at Vinaròs, and cuts the Republic in two.", V_NE,
         [(B, 0.47, 40.47, "Vinaròs"), ("city", -1.11, 40.34, "Teruel"), BAR]),
    stop(1938.65, "In July 1938 the Republic crosses the river Ebro with everything it has left, hoping to join its two halves again. The war's longest battle lasts four months, and ruins its army.", V_NE,
         [(B, 0.44, 41.08, "Ebro"), BAR, ("city", -0.38, 39.47, "Valencia")]),
    stop(1939.1, "Barcelona falls on 26 January 1939. Hundreds of thousands of people walk over the mountains into France, where most of them are put in camps.", V_NE,
         [BAR, ("city", 2.88, 42.45, "Le Perthus"), ("city", -0.38, 39.47, "Valencia")]),
    stop(1939.3, "On 28 March 1939 Madrid gives up, and on 1 April Franco says he has won. About half a million people have died. He puts tens of thousands more to death, and rules Spain until he dies in 1975.", V_ES,
         [MAD, BAR, ("flag", -4.6, 38.7, "es-1938")]),
]
BRIEFS = """
The generals rise; Spain is split
Franco's army comes from Africa
Murder behind both lines
Madrid holds
Guernica; the north falls
The Republic is cut in two
The Battle of the Ebro
Barcelona falls; flight to France
Franco has won
"""
MOMENTS = [s["y"] for s in STOPS]
AR = lambda col, *p, at, name=None: route(list(p), at, col, name, kind="arrow", slim=True, sea=False)
BLUE, RED, SAND = "#bcd0ff", "#ffc1bb", "#ffe3a3"
ROUTES = {
    "afr": AR(BLUE, (-5.4, 35.6), (-5.7, 36.5), (-5.95, 37.25), at=1936.66), "bad": AR(BLUE, (-6.1, 37.6), (-6.3, 38.3), (-6.75, 38.8), at=1936.66),
    "mad": AR(BLUE, (-5.6, 39.7), (-4.6, 40.0), (-3.85, 40.36), at=1936.87),
    "bil": AR(BLUE, (-2.3, 42.95), (-2.6, 43.12), (-2.95, 43.2), at=1937.5),
    "vin": AR(BLUE, (-0.9, 41.2), (-0.2, 40.9), (0.35, 40.52), at=1938.3), "lle": AR(BLUE, (-0.4, 42.0), (0.1, 41.9), (0.55, 41.68), at=1938.3),
    "ebr": AR(RED, (0.85, 41.3), (0.65, 41.2), (0.45, 41.12), at=1938.65),
    "cat": AR(BLUE, (0.7, 41.6), (1.3, 41.5), (2.0, 41.42), at=1939.1), "ret": AR(SAND, (2.3, 41.6), (2.75, 42.05), (2.88, 42.6), at=1939.1, name="People fleeing"),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.01)


NO_LINES = True  # (on trial, 2026-12-31: the colours alone show the front)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if y < 1939.25], 1939.25), least=0.5, within=cut(tlkit.box(-7.6, 36.4, 1.2, 43.7), tlkit.box(1.0, 38, 5, 40.3)))
