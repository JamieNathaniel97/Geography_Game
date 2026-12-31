"""France, 1789–1947 (Timelines.md priority 3, "France", kind C, beside its own map's borders, tools/timelines/fr.py; shelved in November 2026, built last and flagged): a story on the time machine's world map: the Revolution
(1789), Avignon (1791), the republic, Savoy and the king's death (1792–1793), the Terror and the war in the Vendée, the Rhine (1798), Napoleon crowned (1804) and at his height (1812), the kings' return (1815), the votes of 1848, Savoy
and Nice (1860), Sedan, the siege of Paris and the loss of Alsace (1870–1871), the Commune, the Marne and the trenches (1914), Alsace back (1919), the defeat and Vichy (1940), the deportation of the Jews and the occupation of
the south (1942), the landings and Paris free (1944), and Tende and La Brigue (1947).

Shapes: those of France's own timeline (its docstring says how each line was drawn), fitted to the world map's coast; Germany and Italy as their own stories have them, and Napoleon's allies as his has. The Western Front is Belgium's
story's. By hand, from the towns on either side: the rebel west of 1793, and what Germany still held on 1 October 1944 (the Moselle, the Vosges, Belfort, and the ports of Lorient, Saint-Nazaire, La Rochelle, Royan and Dunkirk).
Not shown: colonies and Algeria (they have their own stories; the note says that Algeria was run as part of France); Menton, under Italy from June 1940; Corsica's two years under Britain's king (1794–1796),
between two moments; the first months of 1871, when German troops held the north-east.

Facts from English and French Wikipedia, in my own words, read 2026-12-26: "French Revolution" (half of the state's income went on its debts by 1788; the Bastille, 14 July 1789), "Storming of the Bastille", "Avignon", "French First Republic", "Battle of Valmy",
"Execution of Louis XVI" (21 January 1793), "Reign of Terror" (16,594 death sentences), "War in the Vendée" (117,000 to 450,000 dead on both sides), "Battle of Fleurus (1794)", "Left Bank of the Rhine", "First French Empire" (130 departments and over
44 million people), "Napoleonic Code" (a commission drafted it for him), "Republic of Geneva" (it asked to join on 15 April 1798, under pressure), "Peninsular War", "July Revolution", "French Second Republic", "Napoleon III", "Battle of Solferino", "Annexion de la Savoie" (most polling stations had no 'no' papers), "Franco-Prussian War", "Paris Commune" (an estimated 10,000 to 15,000 killed), "First Battle
of the Marne", "World War I casualties" (1,397,800 French soldiers and sailors dead or missing), "Battle of France", "Vichy France", "The Holocaust in France" (about 75,000 deported and 73,500 of them murdered; "Vichy France" has 76,000), "Case Anton",
"Operation Dragoon", "Liberation of Paris", "Liberation of France", "Tende", "La Brigue" and "Saar Protectorate".
"""
import functools
import importlib
import json
import pathlib

import shapely
from shapely.geometry import shape

import tlkit
from olderlands import SCHLESWIG
from worldstory import cells, route, stop

TITLE = "France, 1789–1947"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["FRA"]
MIN, MAX = 1789, 1948
CREDIT = "Borders: the app's world map, geoBoundaries (ARCEP) and Cliopatria (CC BY 4.0); some by hand; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate. Colonies aren't shown, nor Algeria, which France ran as part of itself from 1848."

HOLDERS = {
    "fr": {"n": "France", "short": "France", "col": "#3f86e0", "flags": [(MIN, "fr-1789"), (1790.8, "fr-1790"), (1794.4, "fr"), (1814.3, "fr-1814"), (1830.6, "fr")], "cap": "Paris",
           "note": "A kingdom until 1792 and again from 1814 to 1848, an empire in 1804–1814 and 1852–1870, and a republic in between and since."},
    "other": {"n": "Lands of other rulers inside France", "short": "Lands of other rulers", "col": "#e0a030", "inner": True, "years": "until the 1790s", "note": "Avignon and the land round it were the Popes'. Montbéliard, Salm and Saarwerden had German lords, and Mulhouse was a small republic."},
    "reb": {"n": "The rebel west", "short": "Rebels in the west", "col": "#c0423a", "hatch": True, "years": "1793", "note": "The Vendée and the land round it rose up against the republic's call for soldiers and its laws on the Church."},
    "ally": {"n": "States under Napoleon, and his allies", "short": "Under Napoleon, or allied", "col": "#9dbdf0", "light": True, "years": "1812"},
    "war": {"n": "Spain, at war with France", "short": "Spain, at war with France", "col": "#c79a4a", "hatch": True, "years": "1808–1814", "note": "Napoleon made his brother Joseph its king in 1808. Many of its people fought back, with Britain's help."},
    "vichy": {"n": "Run by Pétain's government at Vichy", "short": "Run from Vichy", "col": "#d08a3a", "years": "from July 1940", "cap": "Vichy", "note": "It worked with Germany. From November 1942 German and Italian troops held its land too."},
    "occ": {"n": "Occupied by Germany", "short": "Occupied by Germany", "col": "#6d6f7c", "hatch": True, "years": "1914–1918 and 1940–1945"},
    "iocc": {"n": "Occupied by Italy", "short": "Occupied by Italy", "col": "#2e9a6c", "hatch": True, "years": "November 1942 to September 1943", "note": "German troops took it over when Italy changed sides."},
    "saar": {"n": "The Saar, under French protection", "short": "The Saar, run by France", "col": "#3f86e0", "hatch": True, "years": "1947–1956", "note": "It joined West Germany on 1 January 1957."},
    "bel": {"n": "The Austrian Netherlands and Liège", "short": "Austrian Netherlands", "col": "#b98a5a", "light": True, "years": "until 1794", "note": "Most of today's Belgium and Luxembourg. The land of Liège had a bishop as its prince."},
    "ger": {"n": "The German states", "short": "German states", "col": "#c06fc0", "light": True, "years": "until 1871"},
    "de": {"n": "Germany", "short": "Germany", "col": "#c06fc0", "years": "since 1871", "cap": "Berlin"},
    "it": {"n": "The Kingdom of Sardinia", "short": "Kingdom of Sardinia", "col": "#2e9a6c", "light": True, "years": "until 1861", "note": "Its kings ruled Piedmont, Savoy and Nice too, from Turin. In 1861 it grew into the Kingdom of Italy."},
    "ita": {"n": "Italy", "short": "Italy", "col": "#2e9a6c", "light": True, "years": "since 1861"},
    "uk": {"n": "Britain", "short": "Britain", "col": "#c8506e", "light": True, "cap": "London"},
}

# the rebel west in the summer of 1793 (the "Vendée militaire"): south of the Loire, from the sea by Nantes and Saumur to Thouars, Fontenay and Luçon
VENDEE = shapely.Polygon([(-2.3, 47.15), (-1.75, 47.2), (-1.5, 47.19), (-1.2, 47.33), (-0.85, 47.37), (-0.5, 47.41), (-0.1, 47.27), (-0.12, 47.05), (-0.25, 46.9), (-0.45, 46.7), (-0.65, 46.53), (-0.85, 46.5), (-1.15, 46.47), (-1.45, 46.42), (-1.8, 46.48), (-2.3, 46.8)])
# what Germany still held on 1 October 1944, east of the front: Metz and Belfort inside it, Nancy, Épinal and Lure outside; and the ports
FRONT44 = shapely.Polygon([(6.2, 49.52), (6.03, 49.42), (5.98, 49.1), (6.08, 48.9), (6.4, 48.77), (6.62, 48.62), (6.68, 48.42), (6.68, 48.25), (6.64, 48.05), (6.7, 47.88), (6.62, 47.68), (6.7, 47.5), (6.85, 47.38), (7.1, 47.3), (8.5, 47.4), (8.5, 49.6)])
PORTS44 = [(-3.37, 47.74, 0.24), (-2.2, 47.33, 0.32), (-1.12, 46.18, 0.2), (-1.0, 45.6, 0.13), (2.36, 51.02, 0.11)]


@functools.cache
def pieces():
    fr = importlib.import_module("timelines.fr")
    L = fr.lands()
    c = tlkit.country
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    both = lambda g, h: tlkit.polygonal(g.intersection(h))
    own = lambda *ks: tlkit.union(*[L[k] for k in ks])
    # (without its small holes: hairline gaps between shapes from two maps, and an exclave or two)
    def plug(g):
        holes = [shapely.Polygon(r) for q in shapely.get_parts(tlkit.polygonal(g)) for r in q.interiors]
        return tlkit.union(g, *[h for h in holes if h.area < 0.05])

    data = pathlib.Path(__file__).resolve().parents[2] / "data" / "timelines"

    def taken(story, y, *who):
        """what these holders have at a moment of another story, as built"""
        import geopack
        fs = geopack.load(data / f"{story}.json")["pieces"]["features"]
        return tlkit.union(*[tlkit.polygonal(shape(f["geometry"]).buffer(0)) for f in fs if any(h[0] <= y and (h[1] is None or y < h[1]) and h[2] in who for h in f["properties"]["held"])])

    france = both(c("FRA"), tlkit.box(-6, 41, 10, 52))
    P = tlkit.split(france, {"other": own("avignon", "montb", "salm", "salme", "mulhouse", "saarwerden"), "savoyw": L["savoyw"], "savoye": L["savoye"], "nice": own("nice", "menton"), "tende": own("tende", "passes"), "alsace": L["alsace"],
                             "north": L["north"], "alps": L["alps"], "corsica": L["corsica"]}, reach=0.12)
    south = P.pop(None)
    small_east = both(P["other"], own("salme", "mulhouse", "saarwerden").buffer(0.02))  # (in Alsace and Moselle: Germany's in 1871–1918 and in 1940)
    vaucluse = both(P["other"], L["avignon"].buffer(0.05))
    bits = cut(P["other"], vaucluse)
    old = tlkit.union(P["alsace"], P["north"], P["alps"], P["corsica"], south, own("landau", "philippeville", "gex", "saarlouis"))
    savoy = tlkit.union(P["savoyw"], P["savoye"])
    nice = tlkit.union(P["nice"], P["tende"])
    fr91 = tlkit.union(old, vaucluse)
    fr92 = tlkit.union(fr91, savoy, nice)
    fr93 = tlkit.union(fr92, cut(bits, small_east), both(small_east, own("salme", "saarwerden").buffer(0.02)), own("basel", "queich", "monaco"))
    belgium = tlkit.union(c("BEL"), c("LUX"), own("belgium"))
    fr98 = plug(tlkit.union(fr93, bits, belgium, own("rhine", "saar", "saarbrucken", "hainaut", "geneva")))
    fr04 = plug(tlkit.union(fr98, own("piedmont", "elba")))
    fr12 = plug(tlkit.union(fr04, *[g.buffer(0.005 if k == "illyria" else 0.02) for k, g in L.items() if k in ("genoa", "parma", "tuscany", "rome", "illyria", "valais", "holland", "northsea")]))
    fr12 = cut(fr12, shapely.Point(15.97, 45.83).buffer(0.08))  # (Zagreb, on the Sava's north bank, stayed Austria's)
    sardinia = both(c("ITA"), tlkit.box(7.9, 38.7, 10, 41.4))  # (all its king had left while France held Piedmont)
    ally = plug(cut(taken("napoleon", 1812.3, "client"), fr12))
    spain = both(c("ESP"), taken("napoleon", 1812.3, "war").buffer(0.05))
    today = cut(france, P["tende"])
    fr15 = cut(today, savoy, P["nice"])
    alsace = tlkit.union(P["alsace"], small_east)
    fr71 = cut(today, alsace)
    # --- the neighbours ---
    ger = c("DEU")
    ger0 = cut(ger, SCHLESWIG)  # (Denmark's until 1864)
    west = own("rhine", "saar", "saarbrucken", "queich", "landau", "saarlouis").buffer(0.02)
    confed, reich, weimar, nazi = taken("germany", 1816, "prussia", "confed"), taken("germany", 1890, "reich"), taken("germany", 1919.6, "weimar"), taken("nazigermany", 1940.5, "nazi")
    sard15, sard60, ital71, ital19 = taken("italy", 1816, "sardinia"), taken("italy", 1860.4, "sardinia"), taken("italy", 1871, "italy"), taken("italy", 1930, "italy")
    mc = own("monaco").buffer(0.004)  # (its own prince's, under France's protection to 1793 and Sardinia's from 1815)
    kings, sard15 = cut(tlkit.union(sard15, savoy, nice), L["genoa"].buffer(0.02), mc), cut(tlkit.union(sard15, savoy, nice), mc)
    ci = tlkit.union(c("T-831"), c("T-832"))  # (Guernsey and Jersey, the British Crown's; Germany held them from June 1940 to May 1945)
    gb41 = tlkit.union(c("GBR"), c("T-833"))
    gb, isles = tlkit.union(gb41, ci), tlkit.union(gb41, ci, c("IRL"))
    # --- the two wars ---
    front = shapely.Polygon(importlib.import_module("timelines.belgiumluxembourg").FRONT + [(9.0, 47.5), (9.0, 52.5), (2.72, 52.5)])
    occ14 = tlkit.union(both(c("BEL"), front), c("LUX"), both(fr71, front))
    low = tlkit.union(c("BEL"), c("NLD"), c("LUX"))
    north = both(fr71, tlkit.union(P["north"], cut(bits, small_east)).buffer(0.02))
    vichy = cut(fr71, north)
    italian = plug(both(vichy, tlkit.union(P["alps"], savoy, P["nice"], P["corsica"]).buffer(0.02)))
    home = tlkit.union(nazi, alsace)
    held44 = tlkit.union(both(fr71, FRONT44), both(fr71, tlkit.union(*[shapely.Point(x, y).buffer(r) for x, y, r in PORTS44])), c("NLD"))
    return cells([
        (1789.0, {"other": P["other"], "fr": old, "bel": belgium, "it": kings, "ger": ger0, "uk": gb}),
        (1791.7, {"other": bits, "fr": fr91, "bel": belgium, "it": kings, "ger": ger0, "uk": gb}),
        (1793.06, {"other": bits, "fr": fr92, "bel": belgium, "it": cut(kings, savoy, nice), "ger": ger0, "uk": gb}),
        (1793.4, {"reb": both(fr93, VENDEE), "other": cut(bits, fr93), "fr": fr93, "bel": belgium, "it": cut(kings, savoy, nice), "ger": cut(ger0, own("queich").buffer(0.02)), "uk": gb}),
        (1798.3, {"fr": fr98, "it": cut(kings, savoy, nice), "ger": cut(ger0, west), "uk": gb}),
        (1804.9, {"fr": fr04, "it": sardinia, "ger": cut(ger0, west), "uk": isles}),
        (1812.2, {"fr": fr12, "war": spain, "it": sardinia, "ally": ally, "uk": isles}),
        (1815.9, {"fr": fr15, "it": sard15, "ger": confed, "uk": isles}),
        (1848.9, {"fr": fr15, "it": sard15, "ger": confed, "uk": isles}),
        (1860.45, {"fr": today, "it": tlkit.union(sard60, P["tende"]), "ger": confed, "uk": isles}),
        (1871.16, {"fr": fr71, "ita": tlkit.union(ital71, P["tende"]), "de": tlkit.union(reich, alsace), "uk": isles}),
        (1914.9, {"occ": occ14, "fr": fr71, "ita": tlkit.union(ital71, P["tende"]), "de": tlkit.union(reich, alsace), "uk": isles}),
        (1918.87, {"fr": today, "ita": tlkit.union(ital19, P["tende"]), "de": cut(weimar, today), "uk": isles}),
        (1940.55, {"vichy": vichy, "occ": tlkit.union(north, low, ci), "de": home, "ita": tlkit.union(ital19, P["tende"]), "uk": gb41}),
        (1942.88, {"iocc": italian, "occ": tlkit.union(cut(fr71, italian), low, ci), "de": home, "ita": tlkit.union(ital19, P["tende"]), "uk": gb41}),
        (1944.75, {"occ": tlkit.union(held44, ci), "fr": fr71, "de": home, "ita": tlkit.union(ital19, P["tende"]), "uk": gb41}),
        (1947.73, {"fr": france, "saar": both(ger, tlkit.admin1("DEU", ["Saarland"])), "de": cut(ger, tlkit.admin1("DEU", ["Saarland"])), "ita": c("ITA"), "uk": gb}),
    ], HOLDERS, tol=0.012, tiny=0.002, clip="50")


V = tlkit.view
V_F = V(-4.9, 42.3, 8.3, 51.1)
V_REV = V(-2.6, 43.2, 7.9, 50.6)
V_EMP = V(-4.5, 41.4, 15.5, 54.4)
V_ALPS = V(4.4, 43.2, 10.9, 46.8)
V_NE = V(1.2, 47.2, 8.4, 51.0)
V_MID = V(-4.9, 42.3, 9.6, 53.2)
PARIS = (2.35, 48.86)
RED, LINE, GO = "#ff6a5c", "#ffe066", "#ffffff"
ROUTES = {
    "sedan": route([(8.0, 49.1), (7.2, 48.92), (6.3, 48.8), (5.4, 49.2), (4.94, 49.7)], [(1870.6, 1), (1870.67, 4)], RED, "Germany's armies, 1870", kind="arrow", slim=True, sea=False),
    "paris70": route([(4.6, 49.55), (4.03, 49.25), (3.3, 48.95), (2.65, 48.86)], [(1870.68, 1), (1870.72, 3)], RED, kind="arrow", slim=True, sea=False),
    "marne": route([(5.9, 50.7), (4.5, 50.5), (3.7, 50.0), (3.35, 49.4), (3.35, 48.98)], [(1914.6, 1), (1914.68, 4)], RED, "Germany's armies, August 1914", kind="arrow", slim=True, sea=False),
    "front": route(importlib.import_module("timelines.belgiumluxembourg").FRONT, [(1914.9, 28)], LINE, "The front", kind="line", to=1918.8, sea=False),
    "ardennes": route([(6.4, 50.1), (5.5, 49.9), (4.94, 49.7), (3.6, 49.85), (2.3, 50.05), (1.75, 50.2), (1.65, 50.7), (2.1, 50.95)], [(1940.36, 2), (1940.4, 7)], RED, "Germany's tanks, May 1940", kind="arrow", slim=True, sea=False),
    "normandy": route([(-1.2, 50.55), (-0.8, 49.75), (-0.75, 49.3), (-0.2, 48.6), (1.2, 48.5), (2.2, 48.75)], [(1944.44, 2), (1944.65, 5)], GO, "The Allies, 1944", kind="arrow", slim=True, over=True),
    "provence": route([(7.8, 42.6), (6.65, 43.3), (5.3, 43.65), (4.85, 44.5), (4.85, 45.6), (5.0, 47.2)], [(1944.62, 1), (1944.7, 5)], GO, kind="arrow", slim=True, over=True),
}
STOPS = [
    stop(1789.54, "In 1789 half of what France's king collects goes on old debts, and bread is dear. On 14 July a crowd takes the Bastille, his fortress in Paris. A revolution begins.", V_REV,
         [("battle", *PARIS, "Paris"), ("city", 4.81, 43.95, "Avignon")]),
    stop(1791.72, "Nobles and priests lose their old rights over the land. A declaration says that men are born free and equal. The Popes' land round Avignon votes to join France.", V_REV,
         [("star", 4.81, 43.95, "Avignon"), ("capital", *PARIS, "Paris")]),
    stop(1793.09, "War begins with Austria and Prussia. In September 1792 France becomes a republic. It takes Savoy and Nice, and on 21 January 1793 it executes its king, Louis XVI.", V_F,
         [("battle", 4.77, 49.08, "Valmy"), ("capital", *PARIS, "Paris"), ("city", 5.92, 45.57, "Chambéry"), ("city", 7.26, 43.7, "Nice")]),
    stop(1793.8, "The west rebels, and enemies close in. In the Terror, courts send over 16,000 people to their deaths. The war in the west kills more than 100,000, on both sides.", V_REV,
         [("battle", -0.88, 47.06, "Cholet"), ("city", *PARIS, "Paris"), ("city", -1.55, 47.22, "Nantes")]),
    stop(1798.35, "But France's armies win. By 1798 Belgium and all the land west of the Rhine are part of France, and so are Geneva and Mulhouse, two small republics.", V_MID,
         [("battle", 4.55, 50.48, "Fleurus"), ("city", 6.96, 50.94, "Cologne"), ("city", 6.14, 46.2, "Geneva"), ("capital", *PARIS, "Paris")]),
    stop(1804.93, "In 1799 a young general, Napoleon Bonaparte, takes power. In December 1804 he crowns himself emperor. The code of laws he orders still shapes those of many countries.", V_MID,
         [("crown", *PARIS, "Paris"), ("city", 7.69, 45.07, "Turin")]),
    stop(1812.3, "By 1812 Rome, Amsterdam and Hamburg are cities of the French Empire. Over 44 million people live in it. Most of its neighbours obey Napoleon, but Spain fights back.", V_EMP,
         [("capital", *PARIS, "Paris"), ("city", 12.5, 41.9, "Rome"), ("city", 4.9, 52.37, "Amsterdam"), ("city", 10.0, 53.55, "Hamburg")]),
    stop(1815.95, "Napoleon loses his army in Russia, and his last battle at Waterloo in 1815. Kings rule France again, with nearly the same borders as before the Revolution.", V_MID,
         [("battle", 4.41, 50.68, "Waterloo"), ("treaty", *PARIS, "Paris")]),
    stop(1848.95, "Revolutions in 1830 and 1848 drive out two more kings. Now all men can vote. In December 1848 they choose a president: Louis-Napoleon, the emperor's nephew.", V_F,
         [("star", *PARIS, "Paris")]),
    stop(1860.5, "He soon makes himself emperor, as Napoleon III. He helps Italy beat Austria, and gets Savoy and Nice. Both vote to join, but in Savoy few places offer a 'no' paper.", V_ALPS,
         [("battle", 10.57, 45.37, "Solferino"), ("star", 5.92, 45.57, "Chambéry"), ("star", 7.26, 43.7, "Nice")]),
    stop(1871.18, "In 1870 he goes to war with Prussia, and is captured at Sedan. Paris, surrounded, holds out for four months. The new Germany takes Alsace and part of Lorraine.", V_NE,
         [("battle", 4.94, 49.7, "Sedan"), ("battle", *PARIS, "Paris"), ("city", 7.75, 48.58, "Strasbourg"), ("city", 6.18, 49.12, "Metz")]),
    stop(1871.4, "That spring Paris rebels, and runs itself for two months: the Commune. The army takes the city back in a week, and kills an estimated 10,000 to 15,000 people.", V_NE,
         [("battle", *PARIS, "Paris")]),
    stop(1914.95, "In August 1914 Germany invades through Belgium. It's stopped on the river Marne, near Paris. Both sides dig trenches, and for years the front hardly moves.", V_NE,
         [("battle", 3.35, 48.95, "The Marne"), ("capital", *PARIS, "Paris"), ("city", 5.38, 49.16, "Verdun")]),
    stop(1919.5, "Germany gives up in November 1918, and Alsace and Lorraine are French again. About 1.4 million French soldiers and sailors are dead or missing.", V_F,
         [("treaty", 2.12, 48.8, "Versailles"), ("star", 7.75, 48.58, "Strasbourg")]),
    stop(1940.6, "In May 1940 Germany attacks again, and wins in six weeks. It occupies the north and west. Marshal Pétain runs the rest from Vichy, and works with Hitler.", V_F,
         [("battle", 4.94, 49.7, "Sedan"), ("whiteflag", 2.9, 49.43, "Compiègne"), ("capital", 3.43, 46.13, "Vichy")]),
    stop(1942.92, "From 1942 some 76,000 Jews are sent to death camps, many arrested by French police. Very few live. In November Germany and Italy occupy the south as well.", V_F,
         [("city", 2.45, 48.92, "Drancy"), ("city", 3.43, 46.13, "Vichy"), ("city", 5.37, 43.3, "Marseille")]),
    stop(1944.8, "On 6 June 1944 the Allies land in Normandy, and in August in the south. The Resistance and Free French soldiers fight too. Paris is free on 25 August.", V_F,
         [("battle", -0.8, 49.34, "Normandy"), ("star", *PARIS, "Paris"), ("battle", 6.65, 43.3, "Provence")]),
    stop(1947.8, "The war ends in May 1945. By the peace of 1947 Italy hands over Tende and La Brigue, whose people then vote for France. Its borders in Europe have hardly moved since.", V_F,
         [("star", 7.59, 44.09, "Tende"), ("capital", *PARIS, "Paris")]),
]
