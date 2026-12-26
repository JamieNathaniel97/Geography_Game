"""Prussia and the German Empire, 1701–1918 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Kingdom of Prussia, North German Confederation and German Empire (states 797, 1005, 472), Habsburg Monarchy, Austria and Austria-Hungary, Poland-Lithuania
and the Russian Empire (in Europe only); Prussia in 1807 and 1815 as in the stories of Napoleon and of Germany; in 1740 without the north of Bohemia, which Cliopatria gives it
with Prague. The colonies are today's countries and provinces, in the years when Germany held them (tools/colonies.py).

Facts: English Wikipedia, in my own words: "Kingdom of Prussia", "Prussia" (abolished in 1947), "German Empire" (18 January 1871), "German colonial
empire" (third largest; the Herero and Nama genocide, 1904–1908; Maji Maji), "Herero and Nama genocide" (deaths: 40,000 to 80,000 Herero and 10,000
Nama; Germany called it genocide in 2021).
"""
import functools

import shapely

import tlkit
from colonies import held
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop
from olderlands import austria, poland, russia

TITLE = "Prussia and the German Empire, 1701–1918"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["german-empire"]
MIN, MAX = 1701, 1919
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "prussia": {"n": "Prussia", "short": "Prussia", "col": "#7d6bb0", "years": "1701–1871", "cap": "Berlin"},
    "germany": {"n": "German Empire", "short": "German Empire", "col": "#7d6bb0", "years": "1871–1918", "cap": "Berlin",
        "note": "Led by Prussia: its king was the German emperor."},
    "north": {"n": "North German Confederation", "short": "North Germany", "col": "#7d6bb0", "years": "1867–1871", "cap": "Berlin",
        "note": "German states joined under Prussia."},
    "austria": {"n": "Austria", "short": "Austria", "col": "#d9b13a", "cap": "Vienna",
        "note": "The Habsburgs' lands; Austria-Hungary from 1867."},
    "poland": {"n": "Poland–Lithuania", "short": "Poland–Lithuania", "col": colour(1070), "years": "1569–1795", "cap": "Warsaw",
        "note": "For most of the years from 1697 to 1763 its king ruled Saxony, in Germany, too."},
    "russia": {"n": "Russian Empire", "short": "Russia", "col": "#4f9a6a", "cap": "St Petersburg"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    within = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    import importlib
    from shapely.geometry import shape
    holds = lambda f, y: next((h[2] for h in f["properties"]["held"] if h[0] <= y and (h[1] is None or y < h[1])), None)
    old = lambda y: tlkit.union(*[tlkit.polygonal(shape(f["geometry"]).buffer(0)) for f in importlib.import_module("timelines.napoleon").pieces() if holds(f, y) == "prussia"])
    P07, P15 = old(1808), old(1815.9)
    LATE = within(s(1913, 472), 5, 46, 24, 56)
    east = lambda y: within(russia(y), 15, 35, 66, 72)
    silesian = tlkit.union(cut(s(1746, 797), tlkit.country("CZE")))
    colonies = lambda y: held("germany", y)
    return cells([
        (1701, {"prussia": s(1703, 797), "austria": s(1703, 524), "poland": cut(poland(1703), s(1703, 797))}),
        (1740, {"prussia": silesian, "austria": tlkit.union(cut(s(1746, 524), silesian), within(cut(tlkit.country("CZE"), silesian), 12, 48.4, 19, 51.2)), "poland": cut(poland(1746), silesian)}),
        (1795, {"prussia": s(1796, 797), "austria": cut(s(1796, 524), s(1796, 797)), "russia": cut(east(1796), s(1796, 797))}),
        (1807, {"prussia": P07, "austria": cut(austria(1808), P07), "russia": cut(east(1807), P07)}),
        (1815, {"prussia": P15, "austria": cut(s(1816, 90), P15), "russia": cut(east(1816), P15)}),
        (1866, {"north": s(1868, 1005), "austria": cut(s(1868, 89), s(1868, 1005)), "russia": cut(east(1868), s(1868, 1005))}),
        (1871, {"germany": s(1873, 472), "austria": cut(s(1873, 89), s(1873, 472)), "russia": cut(east(1873), s(1873, 472))}),
        (1884.6, {"germany": tlkit.union(s(1885, 472), colonies(1884.9)), "austria": cut(s(1885, 89), s(1885, 472)), "russia": cut(east(1885), s(1885, 472))}),
        (1890.85, {"germany": tlkit.union(s(1895, 472), colonies(1891)), "austria": cut(s(1895, 89), s(1895, 472)), "russia": cut(east(1895), s(1895, 472))}),
        (1904, {"germany": tlkit.union(s(1905, 472), colonies(1904.5)), "austria": cut(s(1905, 89), s(1905, 472)), "russia": cut(east(1905), s(1905, 472))}),
        (1914, {"germany": tlkit.union(s(1913, 472), colonies(1914.5)), "austria": cut(s(1913, 89), s(1913, 472)), "russia": cut(east(1913), s(1913, 472))}),
        (1918.86, {"germany": LATE}),
    ], HOLDERS, clip="110+")


V = tlkit.view
V_ALL = V(3, 44, 27, 58)
V_AF = V(-22, -32, 54, 58)
STOPS = [
    stop(1701, "In 1701 the ruler of Brandenburg crowns himself king at Königsberg. His kingdom, Prussia, is a string of scattered lands.", V_ALL,
         [("star", 20.51, 54.71, "Königsberg"), ("capital", 13.4, 52.52, "Berlin")]),
    stop(1740, "In 1740 Frederick the Great, king for a few months, takes rich Silesia from Austria. Prussia is a great power now.", V_ALL,
         [("battle", 17.03, 51.11, "Silesia")]),
    stop(1795, "Prussia, Russia and Austria share out all of Poland between them, in 1772, 1793 and 1795.", V_ALL,
         [("city", 21.01, 52.23, "Warsaw")]),
    stop(1807, "Napoleon beats Prussia in 1806, and takes half of it in 1807. It frees its peasants, and makes a new army.", V_ALL,
         [battle("Battle of Jena–Auerstedt", "Jena")]),
    stop(1815, "At the peace of 1815 it gets land on the Rhine. Soon it has coal, steel and railways there.", V_ALL,
         [("city", 6.96, 50.94, "Cologne")]),
    stop(1866, "Its minister Bismarck wants a Germany led by Prussia. In 1866 it beats Austria in seven weeks, and joins the north together.", V_ALL,
         [("battle", 15.75, 50.25, "Königgrätz")]),
    stop(1871, "Then it beats France. In January 1871, in the palace of Versailles, King Wilhelm becomes German emperor.", V_ALL,
         [battle("Battle of Sedan", "Sedan"), ("capital", 13.4, 52.52, "Berlin")]),
    stop(1890.9, "From 1884 Germany takes colonies in Africa and the Pacific. It soon has the third-largest colonial empire.", V_AF,
         [("city", 9.7, 4.05, "Douala"), ("city", 15.16, -26.65, "Lüderitz"), ("city", 39.28, -6.82, "Dar es Salaam")]),
    stop(1904, "The Herero rise up in South West Africa in 1904. German troops drive them into the desert, and kill most of them. In 2021 Germany called it genocide.", V_AF,
         [("battle", 17.25, -20.5, "Waterberg")]),
    stop(1914, "In 1914 it backs Austria-Hungary against Serbia, and invades Belgium and France. The First World War has begun.", V_ALL,
         [("battle", 4.35, 50.85, "Brussels")]),
    stop(1918.86, "Two million German soldiers die. In November 1918 sailors and workers rebel, the emperor flees, and Germany is a republic.", V_ALL,
         [("capital", 13.4, 52.52, "Berlin")]),
]
