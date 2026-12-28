"""Belgium and Luxembourg, 1830–1925 (Timelines.md priority 3, "Belgium & Luxembourg", kind C): a story on the time machine's world map: one kingdom of the Low
Countries under a Dutch king; Belgium's revolt (1830) and first king (1831); Antwerp's citadel (1832); the Treaty of London (1839), which split Limburg and Luxembourg; the Luxembourg
crisis (1867); Luxembourg's own grand duke (1890); the German invasion and occupation (1914–1918); Eupen and Malmedy (1920); the economic union (1921–1922).

Shapes: today's countries (the app's world map), Belgium's province of Luxembourg and the Dutch province of Limburg (Natural Earth), and the East Cantons, eleven municipalities (geoBoundaries, CC BY 4.0). By hand from the towns on either side: the
Western Front of 1914 to 1917. Prussia's and the German Empire's far borders are Cliopatria's. Maastricht and Luxembourg's fortress city, which the Dutch king kept
from 1830 to 1839 while Belgium held the land round them, are drawn as small circles. Not shown: Antwerp's citadel (Dutch until December 1832; its marker says so); Neutral Moresnet, 3.5 km² run by Belgium and Prussia together from 1816 to 1920; the Belgian army's part of the occupied Rhineland.

Facts from English Wikipedia, in my own words, read 2026-12-26: "United Kingdom of the Netherlands", "Belgian Revolution" (the opera on 25 August 1830; four days of street fighting in Brussels, 23–26 September; the declaration of independence on 4 October), "London Conference of
1830", "Leopold I of Belgium" (his oath on 21 July 1831), "Ten Days' Campaign" (2–12 August 1831), "Siege of Antwerp (1832)" (15 November to 23 December), "Treaty of London (1839)", "Partitions of Luxembourg" (10,700 km² cut to 2,586 in three partitions), "Luxembourg Crisis", "Treaty
of London (1867)" (11 May), "History of Luxembourg", "German invasion of Belgium (1914)", "Rape of Belgium" (over 6,000 civilians murdered; 120,000 people sent to Germany to work), "Belgium in World War I" (over 95% of it occupied), "Yser Front", "1919 Luxembourg referendum" (28
September), "Belgium–Luxembourg Economic Union" (signed 25 July 1921, ratified 22 December 1922), "Eupen-Malmedy" (271 of nearly 34,000 voters protested in the register; part of Belgium from June 1925; annexed by Germany from 1940 to 1945) and "German-speaking Community of Belgium".
"""
import functools

import shapely

import interwar
import tlkit
from worldstory import cells, route, states, stop

TITLE = "Belgium and Luxembourg, 1830–1925"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["BEL", "LUX"]
MIN, MAX = 1830, 1926
CREDIT = "Borders: the app's world map, geoBoundaries and Cliopatria (CC BY 4.0); approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

HOLDERS = {
    "be": {"n": "Belgium", "short": "Belgium", "col": "#d9b93a", "flags": [(MIN, None), (1831.06, "be")], "years": "since 1830", "cap": "Brussels", "note": "Most people in the north speak Dutch, and most in the south speak French."},
    "nl": {"n": "The Netherlands", "short": "Netherlands", "col": "#cf6a33", "flags": [(MIN, "nl")], "years": "a kingdom since 1815", "cap": "Amsterdam", "note": "From 1815 to 1830 its kingdom included today's Belgium."},
    "lu_nl": {"n": "Luxembourg, a grand duchy that belongs to the Dutch king", "short": "Luxembourg", "col": "#3fa39b", "hatch": True, "inner": True, "flags": [(MIN, None), (1848, "lu")], "years": "1815–1890",
              "note": "It was also one of the states of the German Confederation, and Prussian soldiers held its fortress until 1867."},
    "lu": {"n": "Luxembourg", "short": "Luxembourg", "col": "#3fa39b", "flags": [(MIN, "lu")], "years": "with its own grand dukes since 1890", "cap": "Luxembourg"},
    "eupen": {"n": "Eupen and Malmedy, taken from Germany", "short": "Eupen and Malmedy", "col": "#d9b93a", "hatch": True, "inner": True, "years": "1920–1925",
              "note": "With them came Neutral Moresnet, 3.5 square kilometres round a zinc mine, which Belgium and Prussia had run together since 1816."},
    "occ": {"n": "Held by Germany in the First World War", "short": "Held by Germany", "col": "#6d6f7c", "hatch": True, "inner": True, "years": "1914–1918"},
    "ger": {"n": "The German states, Prussia the strongest", "short": "German states", "col": "#c06fc0", "light": True, "years": "until 1871"},
    "de": {"n": "Germany", "short": "Germany", "col": "#c06fc0", "light": True, "flags": [(MIN, "de-bwr"), (1919.6, "de")], "years": "since 1871", "cap": "Berlin"},
    "fr": {"n": "France", "short": "France", "col": "#3f86e0", "light": True, "flags": [(MIN, None), (1830.6, "fr")], "cap": "Paris"},
}

EAST = "Eupen, Kelmis, Lontzen, Raeren, Amel, Büllingen, Burg-Reuland, Bütgenbach, Sankt Vith, Malmedy, Waimes"
FRONT = [(2.72, 51.16), (2.85, 51.04), (2.87, 50.95), (2.98, 50.88), (2.94, 50.79), (2.9, 50.7), (2.82, 50.6), (2.77, 50.45), (2.82, 50.3), (2.75, 50.1), (2.72, 49.85), (2.8, 49.7), (2.98, 49.56), (3.3, 49.42), (3.75, 49.38), (4.1, 49.28),
         (4.7, 49.2), (5.1, 49.25), (5.4, 49.3), (5.6, 49.15), (5.65, 48.95), (5.55, 48.87), (5.9, 48.9), (6.2, 48.87), (6.55, 48.65), (6.85, 48.4), (7.0, 48.1), (7.05, 47.8), (7.15, 47.5)]  # (the Yser to the Swiss border)


@functools.cache
def pieces():
    c = tlkit.country
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    both = lambda g, h: tlkit.polygonal(g.intersection(h))
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    be, nl, lu, fr, de = (c(k) for k in ("BEL", "NLD", "LUX", "FRA", "DEU"))
    east = both(be, tlkit.districts("be", "ADM4", EAST).buffer(0.01))
    old = cut(be, east)
    west_lux = both(old, tlkit.admin1("BEL", ["Luxembourg"]))
    limburg = both(nl, tlkit.admin1("NLD", ["Limburg"]))
    alsace = both(fr, tlkit.admin1("FRA", ["Bas-Rhin", "Haute-Rhin", "Moselle"]))
    maas, fort = both(nl, shapely.Point(5.7, 50.86).buffer(0.075)), both(lu, shapely.Point(6.13, 49.61).buffer(0.075))  # (Maastricht and Luxembourg's fortress: the Dutch king's all through)
    low = tlkit.union(be, nl, lu)
    far = tlkit.box(11.5, 45, 25, 57)
    states30 = cut(tlkit.union(de, east), old, nl, lu)
    empire = cut(tlkit.union(de, east, alsace, both(s(1905, 472), far)), old, nl, lu)
    weimar = cut(tlkit.union(cut(de, tlkit.admin1("DEU", ["Saarland"])), both(interwar.germany(), far)), low)
    front = shapely.Polygon(FRONT + [(9.0, 47.5), (9.0, 52.5), (2.72, 52.5)])
    fr71 = cut(fr, alsace)
    occ = tlkit.union(both(old, front), lu, both(fr71, front))
    return cells([
        (1830.0, {"lu_nl": tlkit.union(lu, west_lux), "nl": tlkit.union(nl, old), "ger": states30, "fr": fr}),
        (1830.74, {"lu_nl": fort, "be": cut(tlkit.union(old, lu, limburg), maas), "nl": nl, "ger": states30, "fr": fr}),
        (1839.3, {"be": old, "lu_nl": lu, "nl": nl, "ger": states30, "fr": fr}),
        (1871.05, {"be": old, "lu_nl": lu, "nl": nl, "de": empire, "fr": fr71}),
        (1890.89, {"be": old, "lu": lu, "nl": nl, "de": empire, "fr": fr71}),
        (1914.85, {"occ": occ, "be": old, "nl": nl, "de": empire, "fr": fr71}),
        (1918.87, {"be": old, "lu": lu, "nl": nl, "de": cut(empire, alsace), "fr": fr}),
        (1920.03, {"be": old, "eupen": east, "lu": lu, "nl": nl, "de": weimar, "fr": fr}),
        (1925.43, {"be": be, "lu": lu, "nl": nl, "de": weimar, "fr": fr}),
    ], HOLDERS, tol=0.012, tiny=0.01, clip="50")


V = tlkit.view
V_LOW = V(2.0, 49.2, 7.6, 53.7)
V_B = V(2.2, 49.2, 6.8, 51.7)
V_FAR = V(-2.5, 47.5, 9.5, 54.0)
V_LUX = V(4.6, 48.9, 7.4, 51.1)
BRUSSELS, ANTWERP, LUX, AMSTERDAM = (4.35, 50.85), (4.4, 51.22), (6.13, 49.61), (4.9, 52.37)
RED = "#ff6a5c"
ROUTES = {
    "liege": route([(6.35, 50.85), (5.57, 50.64), (4.75, 50.88), (3.95, 50.45), (3.3, 50.0)], [(1914.59, 1), (1914.62, 4)], RED, "Germany's armies, August 1914", kind="arrow", slim=True, sea=False),
    "lux": route([(6.6, 49.75), (6.13, 49.61), (5.4, 49.75), (4.94, 49.7)], [(1914.59, 1), (1914.62, 3)], RED, kind="arrow", slim=True, sea=False),
    "front": route(FRONT, [(1914.85, len(FRONT) - 1)], "#ffe066", "The Western Front", kind="line", to=1918.8, sea=False),
}
STOPS = [
    stop(1830.4, "Since 1815 the Low Countries have been one kingdom, under a Dutch king. The south is mostly Catholic, and many there feel that the north runs everything.", V_LOW,
         [("capital", 4.31, 52.08, "The Hague"), ("city", *BRUSSELS, "Brussels")]),
    stop(1830.77, "In August 1830 an opera about a revolt sets off riots in Brussels. After four days of street fighting the Dutch army leaves. In October Belgium declares independence.", V_LOW,
         [("battle", *BRUSSELS, "Brussels")]),
    stop(1831.56, "The Belgians choose a German prince as king, Leopold I. He takes his oath on 21 July 1831. Days later a Dutch army invades. A French army makes it turn back.", V_B,
         [("crown", *BRUSSELS, "Brussels"), ("battle", 4.7, 50.88, "Leuven")]),
    stop(1832.95, "Dutch soldiers still hold Antwerp's citadel, and shell the town. In December 1832 a French army takes it for Belgium. The Dutch king won't accept defeat.", V_B,
         [("battle", *ANTWERP, "Antwerp"), ("capital", *BRUSSELS, "Brussels")]),
    stop(1839.3, "In 1839 he does. A treaty in London splits Limburg and Luxembourg in two. Europe's powers promise to protect Belgium, as long as it stays neutral.", V_LOW,
         [("capital", *BRUSSELS, "Brussels"), ("city", *LUX, "Luxembourg"), ("city", 5.69, 50.85, "Maastricht")]),
    stop(1867.36, "In 1867 the Dutch king tries to sell Luxembourg to France, and France and Prussia nearly go to war. A treaty makes it neutral, and its fortress is pulled down.", V_LUX,
         [("star", *LUX, "Luxembourg")]),
    stop(1890.92, "The Dutch king dies in 1890, leaving only a daughter. She can be queen of the Netherlands, but Luxembourg's rules want a man. It gets its own grand duke.", V_LOW,
         [("crown", *LUX, "Luxembourg"), ("crown", 4.31, 52.08, "The Hague")]),
    stop(1914.62, "In August 1914 Germany wants to cross Belgium to attack France. Belgium refuses, and Germany invades it, and Luxembourg too. Britain goes to war.", V_FAR,
         [("battle", 5.57, 50.64, "Liège"), ("capital", *BRUSSELS, "Brussels"), ("city", *LUX, "Luxembourg"), ("capital", -0.12, 51.5, "London")]),
    stop(1915.0, "Germany holds nearly all of Belgium. Its soldiers kill over 6,000 civilians. Behind the flooded river Yser, King Albert's army keeps one corner free.", V_B,
         [("battle", 2.88, 50.85, "Ypres"), ("city", 4.91, 50.26, "Dinant"), ("city", 4.7, 50.88, "Leuven")]),
    stop(1919.74, "Germany loses, and both are free from November 1918. In 1919 Luxembourg votes on its future: it keeps its grand duchess, Charlotte, and its independence.", V_LOW,
         [("star", *LUX, "Luxembourg"), ("capital", *BRUSSELS, "Brussels")]),
    stop(1920.7, "Germany has to give up Eupen and Malmedy, where most people speak German. To object, they must sign a public list. Only 271 of nearly 34,000 do.", V_LUX,
         [("city", 6.04, 50.63, "Eupen"), ("city", 6.03, 50.43, "Malmedy")]),
    stop(1922.97, "Luxembourg wants an economic union with France, but France says no. It makes one with Belgium instead. In 1944 the Netherlands joins them: Benelux.", V_LOW,
         [("capital", *LUX, "Luxembourg"), ("capital", *BRUSSELS, "Brussels"), ("capital", *AMSTERDAM, "Amsterdam")]),
    stop(1925.5, "In 1925 Eupen and Malmedy become part of Belgium. Hitler takes them back in 1940, and Belgium regains them in 1945. German is its third official language.", V_LOW,
         [("city", 6.04, 50.63, "Eupen"), ("capital", *BRUSSELS, "Brussels")]),
]
