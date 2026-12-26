"""Napoleon's Europe, 1799–1815 (Timelines.md, "C. World stories", 22): a story on the time machine's map.

Shapes: Cliopatria's, one reference year for each moment. Prussia, which it counts as France's in 1807–1813, is its 1806 shape without the land it lost at Tilsit; and
in 1815 the Prussia of Germany's story. States that France set up or that had to follow it have one colour. Spain and Portugal are striped while they were fought over (1808–1813).

Facts: English Wikipedia, in my own words: "Napoleon" (first consul in November 1799; slavery brought back in May 1802; emperor in 1804; died 1821), "Napoleonic Wars", "Treaty of Amiens", "Battle of Trafalgar"
(21 October 1805), "Battle of Austerlitz" (2 December 1805), "Confederation of the Rhine", "Treaties of Tilsit" (Prussia lost about half its land), "Peninsular War", "French invasion of Russia" (over
450,000 men), "Battle of Leipzig", "Battle of Waterloo" (18 June 1815) and "Congress of Vienna".
"""
import functools

import tlkit
from olderlands import austria, russia, tyrol, venetia
from worldstory import cells, route, states, stop

TITLE = "Napoleon's Europe, 1799–1815"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", ["napoleon"]
MIN, MAX = 1799, 1816
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; approximate."
NOTE = "Borders are approximate."

HOLDERS = {
    "france": {"n": "France", "short": "France", "col": "#3f6fc8", "cap": "Paris", "note": "A republic, then Napoleon's empire (1804–1814 and 1815), then a kingdom again."},
    "client": {"n": "Under France's influence", "short": "Allies and states under France", "col": "#8fb4ea", "note": "States France had set up, some ruled by Napoleon's family, or allies that followed it."},
    "war": {"n": "Spain and Portugal, at war with France", "short": "Fought over", "col": "#c79a4a", "hatch": True, "years": "1808–1813", "note": "Napoleon's brother Joseph was king in Madrid, but much of Spain never obeyed him."},
    "britain": {"n": "Britain", "short": "Britain", "col": "#c8506e", "cap": "London", "note": "Great Britain until the end of 1800; then the United Kingdom, with Ireland."},
    "austria": {"n": "Austria", "short": "Austria", "col": "#d9b13a", "cap": "Vienna", "note": "The Habsburgs' lands; the Austrian Empire from 1804."},
    "prussia": {"n": "Prussia", "short": "Prussia", "col": "#9a7a5a", "cap": "Berlin"},
    "russia": {"n": "Russian Empire", "short": "Russia", "col": "#4f9a6a", "cap": "St Petersburg"},
}


@functools.cache
def pieces():
    import importlib
    from shapely.geometry import shape
    frame = tlkit.box(-12, 34, 60, 71)
    s = lambda y, *nos: tlkit.polygonal(states(*[(n, y) for n in nos]).intersection(frame))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    ASIA = cut(russia(1806), frame)  # (the rest of Russia, the same all through)
    ru = lambda y: tlkit.union(tlkit.polygonal(russia(y).intersection(frame)), ASIA)
    au = lambda y: tlkit.polygonal(austria(y).intersection(frame))
    lost05 = tlkit.union(venetia(), tyrol())  # (Austria's until the peace of December 1805; the source still gives it them)
    hanover = s(1802, 370)
    north_sava = tlkit.polygonal(tlkit.country("HRV").intersection(tlkit.box(15.7, 45.79, 17.2, 46.3)))
    def german(y):
        got = [n for n in (211, 331, 493, 494, 495, 498, 500, 311, 315, 317, 693, 803, 823, 824, 1111, 1112, 1288) if not tlkit.polity(n, y).is_empty]
        return s(y, *got)
    holds = lambda f, y: next((h[2] for h in f["properties"]["held"] if h[0] <= y and (h[1] is None or y < h[1])), None)
    prussia15 = tlkit.union(*[tlkit.polygonal(shape(f["geometry"]).buffer(0)) for f in importlib.import_module("timelines.germany").pieces() if holds(f, 1820) == "prussia"])
    warsaw = s(1810, 331)
    prussia07 = cut(s(1806, 797), s(1812, 331), s(1810, 823), s(1802, 370), s(1812, 416).intersection(tlkit.box(5, 51, 10.8, 54.5)))
    britain = {"britain": s(1806, 1499)}
    italy = s(1806, 747)
    russia12 = cut(ru(1811), tlkit.country("ROU"))  # (its 1812 shape leaves out the road to Moscow, which the source gives France)
    f12 = cut(s(1812, 416), prussia07, tlkit.box(-10, 35, 5, 42.4), s(1812, 331), russia12, north_sava, tyrol())
    bavaria10 = tlkit.union(tyrol(), tlkit.admin1("AUT", ["Salzburg"]))  # (and Salzburg, from 1810)
    iberia = tlkit.polygonal(tlkit.union(s(1802, 812), s(1802, 793)).intersection(tlkit.box(-10, 35, 5, 44)))  # (without Etruria, in Italy, which the source counts as Spain's)
    west = lambda y: s(y, 135)
    return cells([
        (1799, {**britain, "france": s(1799, 446), "client": s(1799, 110, 537, 196, 872, 1248, 812), "austria": s(1799, 524), "prussia": s(1799, 797), "russia": ru(1799)}),
        (1802.3, {**britain, "france": s(1802, 445), "client": tlkit.union(s(1802, 110, 537, 812), italy), "austria": cut(s(1802, 524), italy), "prussia": s(1802, 797), "russia": ru(1803)}),
        (1806.6, {**britain, "france": s(1806, 416), "client": tlkit.union(s(1806, 110, 537, 747, 778, 812, 723), german(1806), lost05), "austria": au(1806), "prussia": s(1806, 797), "russia": ru(1806)}),
        (1807.55, {**britain, "prussia": prussia07, "france": s(1806, 416), "client": tlkit.union(s(1808, 110, 537, 747, 778, 812), german(1810), s(1810, 823, 331), s(1806, 723), lost05, hanover), "austria": au(1808), "russia": ru(1807)}),
        (1808.4, {**britain, "prussia": prussia07, "war": iberia, "france": s(1806, 416), "client": tlkit.union(s(1808, 110, 537, 747, 778), german(1810), s(1810, 823, 331), s(1806, 723), lost05, hanover), "austria": au(1808), "russia": ru(1807)}),
        (1812.3, {**britain, "prussia": prussia07, "war": iberia, "client": tlkit.union(s(1812, 537, 747, 778, 331), german(1812), bavaria10), "austria": tlkit.union(au(1812), north_sava), "france": f12, "russia": russia12}),
        (1814.2, {**britain, "france": s(1816, 135), "prussia": prussia07, "austria": s(1814, 90), "russia": cut(ru(1814), prussia07)}),
        (1815.44, {**britain, "france": s(1816, 135), "prussia": prussia15, "austria": s(1816, 90), "russia": cut(ru(1816), prussia15)}),
    ], HOLDERS)


ROUTES = {
    "russia": route([(23.9, 54.9), (25.3, 54.7), (30.2, 55.2), (32.0, 54.8), (35.8, 55.5), (37.6, 55.75)], [(1812.48, 1), (1812.63, 4), (1812.71, 6)], "#ffffff", "To Moscow, June to September 1812", kind="arrow", w=5, to=1813.5),
    "retreat": route([(37.6, 55.55), (36.4, 55.0), (32.1, 54.5), (28.5, 54.2), (25.5, 54.4), (23.9, 54.6)], [(1812.8, 1), (1812.87, 3), (1812.95, 6)], "#ff9d5c", "The retreat, October to December 1812", kind="arrow", w=2.4, to=1813.5),
    "elba": route([(10.3, 42.8), (7.05, 43.55), (5.72, 45.19), (4.84, 45.76), (2.35, 48.86)], [(1815.16, 1), (1815.17, 2), (1815.22, 5)], "#ffffff", "Back from Elba, March 1815", kind="arrow", sea=False, to=1815.6),
}

V = tlkit.view
V_ALL = V(-10, 36, 32, 59)
V_MID = V(-2, 42, 24, 56)
V_IB = V(-10, 35.8, 8, 47)
V_RU = V(8, 46, 42, 60)
STOPS = [
    stop(1799.86, "In November 1799 Napoleon Bonaparte, a general aged 30, seizes power in France. It's ten years after the Revolution, and Europe is at war.", V_ALL, [("capital", 2.35, 48.86, "Paris")]),
    stop(1802.4, "In 1802 even Britain makes peace, for a year. In May, Napoleon brings slavery back in France's colonies. France had ended it in 1794.", V_ALL, [("treaty", 2.3, 49.9, "Amiens")]),
    stop(1804.93, "In December 1804 he crowns himself emperor. His new laws treat all men alike, but put wives under their husbands. Many countries copy them.", V_MID, [("capital", 2.35, 48.86, "Paris")]),
    stop(1805.8, "On 21 October 1805 the British fleet, under Nelson, beats the French and Spanish. Now Napoleon can't invade Britain.", V_ALL, [("battle", -6.26, 36.18, "Trafalgar")]),
    stop(1806.79, "On land he wins. He beats Austria and Russia in 1805 and Prussia in 1806. The Holy Roman Empire ends, and many German states follow him.", V_MID, [("battle", 16.76, 49.13, "Austerlitz"), ("battle", 11.59, 50.93, "Jena")]),
    stop(1807.55, "In July 1807 Russia makes peace with him. Prussia loses about half its land, some of it to a new Polish state, the Duchy of Warsaw.", V_MID, [("treaty", 21.88, 55.08, "Tilsit"), ("capital", 21.01, 52.23, "Warsaw")]),
    stop(1808.4, "In 1808 he makes his brother Joseph king of Spain. The Spanish rise up. With Britain and Portugal, they fight for six years.", V_IB, [("capital", -3.7, 40.42, "Madrid")]),
    stop(1812.3, "By early 1812 his empire is at its largest, from Spain to the Baltic. He bans trade with Britain, but Russia no longer obeys.", V_ALL, [("capital", 2.35, 48.86, "Paris")]),
    stop(1812.72, "In June 1812 he invades Russia with more than 450,000 men. In September he reaches Moscow. It burns, and the tsar won't make peace.", V_RU, [("city", 37.62, 55.75, "Moscow")]),
    stop(1812.95, "He turns back in October. Hunger, disease, cold and Russian attacks destroy his army. Most of the men never come home.", V_RU, [("city", 37.62, 55.75, "Moscow")]),
    stop(1813.8, "Now Russia, Prussia, Austria and Sweden join against him. In October 1813 they win the biggest battle of these wars, at Leipzig.", V_MID, [("battle", 12.39, 51.33, "Leipzig")]),
    stop(1814.27, "They take Paris on 31 March 1814. Napoleon gives up his throne in April and is sent to the island of Elba. A king rules France again.", V_ALL, [("battle", 2.35, 48.86, "Paris"), ("star", 10.3, 42.8, "Elba")]),
    stop(1815.46, "In March 1815 he comes back and rules for about 100 days. On 18 June the British, Dutch and Prussians beat him. He dies on St Helena in 1821.", V_MID, [("battle", 4.41, 50.68, "Waterloo")]),
    stop(1815.9, "At Vienna the winners have drawn a new map. Russia gets most of Poland, and Prussia land on the Rhine. The great powers keep the peace for almost 40 years.", V_ALL, [("treaty", 16.37, 48.21, "Vienna")]),
]
