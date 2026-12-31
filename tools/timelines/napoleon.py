"""Napoleon's Europe, 1799–1815 (Timelines.md, "C. World stories", 22): a story on the time machine's map.

Shapes: France's, piece by piece, from its own timeline (tools/timelines/fr.py says how each line was drawn); Italy's states, the Confederation of the Rhine, Switzerland, the Netherlands, Spain, Portugal and
Denmark–Norway from today's provinces and countries; Austria, Russia, Hanover and the Duchy of Warsaw from Cliopatria; Prussia in 1807–1813 is what Cliopatria adds to the Confederation of the Rhine, and in 1815
the Prussia of Germany's story. States that France set up, held or had as allies have one colour. Spain and Portugal are striped while they were fought over (1808–1813), and in 1799 the parts of
Italy that Austria, Russia and Naples had just taken back. Checked against some 60 towns by year (December 2026). Not shown: Corfu, the last months of 1813 and Neuchâtel (the king of Prussia's until 1806).
What the source gets wrong is put right in tools/olderlands.py.

Facts: English Wikipedia, in my own words: "Napoleon" (first consul in November 1799; slavery brought back in May 1802; emperor in 1804; died 1821), "Napoleonic Wars", "Treaty of Amiens", "Battle of Trafalgar"
(21 October 1805), "Battle of Austerlitz" (2 December 1805), "Confederation of the Rhine", "Treaties of Tilsit" (Prussia lost about half its land), "Peninsular War", "French invasion of Russia" (over
450,000 men), "Battle of Leipzig", "Battle of Waterloo" (18 June 1815) and "Congress of Vienna"; for the map: "Italian Republic (1802–1805)", "Kingdom of Etruria" (1801–1807), "Ligurian Republic"
(France's in June 1805), "Kingdom of Naples (Napoleonic)" (without Sicily), "Electorate of Hanover" (occupied in 1803; Prussia's in 1806), "Confederation of the Rhine" (July 1806), "Treaty of Poznań" (Saxony, 11 December 1806),
"Free City of Danzig (Napoleonic)", "Denmark–Norway" and "Gunboat War" (France's ally from the autumn of 1807 to January 1814), "Treaty of Ried" (Bavaria changes sides, 8 October 1813).
"""
import functools

import shapely

import tlkit
from olderlands import VENETIAN, austria, habsburg, lombardy, russia, tyrol, venetia
from worldstory import cells, route, states, stop

TITLE = "Napoleon's Europe, 1799–1815"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", ["napoleon"]
MIN, MAX = 1799, 1816
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; approximate."
NOTE = "Borders are approximate."

HOLDERS = {
    "france": {"n": "France", "short": "France", "col": "#3f6fc8", "cap": "Paris", "note": "A republic, then Napoleon's empire (1804–1814 and 1815), then a kingdom again."},
    "client": {"n": "Under France's influence", "short": "Allies and states under France", "col": "#8fb4ea", "note": "States France had set up, some ruled by Napoleon's family, or allies that followed it."},
    "lost": {"n": "Taken back from France in 1799", "short": "Taken back in 1799", "col": "#d9b13a", "hatch": True, "years": "1799", "note": "Austrian, Russian and other troops drove the French out of most of Italy in 1799. Napoleon won the north back at Marengo, in June 1800."},
    "war": {"n": "Spain and Portugal, at war with France", "short": "Fought over", "col": "#c79a4a", "hatch": True, "years": "1808–1813", "note": "Napoleon's brother Joseph was king in Madrid, but much of Spain never obeyed him."},
    "britain": {"n": "Britain", "short": "Britain", "col": "#c8506e", "cap": "London", "note": "Great Britain until the end of 1800; then the United Kingdom, with Ireland."},
    "austria": {"n": "Austria", "short": "Austria", "col": "#d9b13a", "cap": "Vienna", "note": "The Habsburgs' lands; the Austrian Empire from 1804."},
    "prussia": {"n": "Prussia", "short": "Prussia", "col": "#9a7a5a", "cap": "Berlin"},
    "russia": {"n": "Russian Empire", "short": "Russia", "col": "#4f9a6a", "cap": "St Petersburg"},
}


# islands that changed hands apart from the mainland near them, and Ceuta and Melilla: tools/isles.py
ISLES = {"sets": "plazas dalmatia ionian", "ragusa": [("client", 1806.4, 1808.1)], "spain": [("client", None, 1808.35), ("war", 1808.35, 1814)], "austria": "austria", "italy": "client", "france": "france", "britain": "britain"}


@functools.cache
def pieces():
    import importlib
    from shapely.geometry import shape
    L = importlib.import_module("timelines.fr").lands()
    c, A = tlkit.country, tlkit.admin1
    frame = tlkit.box(-12, 34, 60, 71)
    s = lambda y, *nos: tlkit.polygonal(states(*[(n, y) for n in nos]).intersection(frame))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    both = lambda g, h: tlkit.polygonal(g.intersection(h))
    own = lambda *ks: tlkit.union(*[L[k].buffer(0.02) for k in ks])
    ASIA = cut(russia(1806), frame)  # (the rest of Russia, the same all through)
    ru = lambda y: tlkit.union(both(russia(y), frame), ASIA)
    ru07 = tlkit.union(ru(1807), both(russia(1810), tlkit.box(21.5, 52, 24.5, 54.5)))  # (with Białystok)
    krakow = shapely.Point(19.9, 50.1).buffer(0.2)  # (a free city from 1815 to 1846)
    towns = tlkit.union(shapely.Point(11.12, 49.44).buffer(0.17), shapely.Point(8.75, 53.12).buffer(0.13))  # (Nuremberg and Bremen: free cities)
    pr = lambda y: cut(s(y, 797), towns)
    au = lambda y: both(austria(y) if y > 1805 else habsburg(y), frame)
    # --- France (first in every moment: the pieces of its own timeline) ---
    today = both(c("FRA"), tlkit.box(-6, 41, 10, 52))
    fr98 = tlkit.union(today, c("BEL"), c("LUX"), own("belgium", "philippeville", "hainaut", "rhine", "saar", "saarbrucken", "saarlouis", "landau", "queich", "basel", "geneva", "gex", "monaco"))
    fr02 = tlkit.union(fr98, own("piedmont", "elba"))
    fr05 = tlkit.union(fr02, own("genoa"))
    fr08 = tlkit.union(fr05, own("parma", "tuscany"))
    dalmatia = tlkit.union(A("HRV", ["Istarska", "Zadarska", "Šibensko-Kninska", "Splitsko-Dalmatinska", "Dubrovacko-Neretvanska"]), A("MNE", ["Herceg Novi", "Kotor", "Tivat"]))
    fr12 = cut(tlkit.union(fr08, own("rome", "illyria", "valais", "holland", "northsea"), dalmatia), shapely.Point(15.97, 45.83).buffer(0.08))  # (Zagreb, on the Sava's north bank, stayed Austria's)
    fr15 = cut(today, own("savoyw", "savoye", "nice", "menton", "tende", "passes"))
    fr14 = tlkit.union(fr15, own("savoyw", "landau", "queich", "philippeville", "hainaut", "gex", "saarlouis", "saarbrucken"))
    # --- Italy ---
    it = lambda *names: A("ITA", list(names))
    adige = cut(it("Verona"), shapely.Polygon(tlkit.river10("Adige", 10.6, 45.05, 11.6, 45.8) + [(11.9, 45.1), (11.9, 45.9), (10.98, 45.9)]).buffer(0))  # (Verona's side west of the river)
    middle = tlkit.union(lombardy(), it("Novara", "Verbano-Cusio-Ossola", "Vercelli", "Modena", "Reggio Emilia", "Bologna", "Ferrara", "Ravenna", "Forlì-Cesena", "Rimini", "Massa-Carrara"))
    italy02 = tlkit.union(middle, it("Rovigo"), adige)  # (the republic: Austria kept Venetia east of the Adige until 1805)
    lucca = tlkit.union(it("Lucca"), L["parma"].buffer(0.02))
    veneto = A("ITA", VENETIAN)
    marche = it("Pesaro e Urbino", "Ancona", "Macerata", "Fermo", "Ascoli Piceno")
    naples = cut(it("L'Aquila", "Teramo", "Pescara", "Chieti", "Campobasso", "Isernia", "Caserta", "Benevento", "Napoli", "Avellino", "Salerno", "Foggia", "Barletta-Andria Trani", "Bari", "Brindisi", "Lecce", "Taranto", "Potenza", "Matera",
                    "Cosenza", "Crotene", "Catanzaro", "Vibo Valentia", "Reggio Calabria", "Frosinone", "Latina", "Rieti"), L["rome"])  # (not Sicily: its king lived there, under Britain's guard)
    trent = it("Trento", "Bozen")
    lost99 = tlkit.union(own("piedmont", "tuscany", "elba", "rome"), middle, adige, it("Rovigo"), lucca, marche)
    # --- Switzerland, the Dutch, Germany, Poland, Denmark ---
    swiss, dutch, spain, portugal = cut(c("CHE"), A("CHE", ["Neuchâtel"])), c("NLD"), both(c("ESP"), frame), c("PRT")  # (Neuchâtel: the king of Prussia's until 1806)
    hanover = s(1802, 370)
    prussia07 = cut(s(1810, 211), s(1810, 331), tlkit.box(14.05, 51.6, 14.6, 51.95))  # (without Cottbus)
    warsaw07, warsaw = tlkit.union(s(1810, 331), s(1810, 433)), tlkit.union(s(1812, 331), s(1810, 433))  # (with Danzig, a free city with a French garrison)
    holstein = cut(A("DEU", ["Schleswig-Holstein"]), L["northsea"].buffer(0.01))
    rugen = both(A("DEU", ["Mecklenburg-Vorpommern"]), shapely.Polygon([(12.3, 54.6), (12.5, 54.2), (12.75, 54.0), (13.1, 53.9), (13.6, 53.93), (13.75, 54.1), (14.2, 54.3), (13.9, 54.9), (12.3, 54.9)]))  # (Swedish Pomerania)
    south = tlkit.union(A("DEU", ["Bayern", "Baden-Württemberg"]))
    rhine06 = tlkit.union(south, s(1806, 495, 315, 500, 1111), tyrol())  # (the Confederation of the Rhine as it was founded; its northern members joined from December 1806)
    rhine07 = tlkit.union(cut(c("DEU"), prussia07, holstein, rugen), cut(s(1810, 803), c("DEU")), tyrol())
    rhine10 = tlkit.union(rhine07, s(1812, 693), A("AUT", ["Salzburg"]), rugen)
    denmark = cut(tlkit.union(c("DNK"), c("NOR"), holstein), tlkit.box(-12, 73.5, 40, 82), tlkit.box(-12, 70, -5, 72))  # (Svalbard and Jan Mayen were nobody's)
    # --- Austria after 1809 ---
    austria12 = cut(tlkit.union(au(1812), A("AUT", ["Kärnten", "Steiermark", "Niederösterreich", "Burgenland", "Wien"]), both(c("SVN"), tlkit.box(14.3, 45.9, 16.7, 47.0)), both(c("HRV"), tlkit.box(15.7, 45.79, 17.2, 46.6))), rhine10)
    austria14 = cut(au(1814), A("AUT", ["Salzburg"]), s(1812, 693))
    holds = lambda f, y: next((h[2] for h in f["properties"]["held"] if h[0] <= y and (h[1] is None or y < h[1])), None)
    prussia15 = tlkit.union(*[tlkit.polygonal(shape(f["geometry"]).buffer(0)) for f in importlib.import_module("timelines.germany").pieces() if holds(f, 1820) == "prussia"])
    russia12 = cut(ru(1811), c("ROU"))  # (its 1812 shape leaves out the road to Moscow, which the source gives France)
    U = tlkit.union
    malta = c("MLT")  # (France's from June 1798; its people rose, and Britain took it in September 1800 and kept it)
    crown = cut(U(s(1806, 1499), *map(tlkit.country, ("T-831", "T-832", "T-833"))), malta)  # (with Guernsey, Jersey and the Isle of Man)
    britain = {"britain": U(crown, malta)}
    return cells([
        (1799, {"britain": crown, "france": U(fr98, malta), "client": U(dutch, swiss, L["genoa"].buffer(0.02), spain), "lost": lost99, "austria": au(1798), "prussia": pr(1799), "russia": ru(1799)}),
        (1802.3, {**britain, "france": fr02, "client": U(dutch, swiss, L["genoa"].buffer(0.02), L["tuscany"].buffer(0.02), italy02, lucca, spain), "austria": au(1802), "prussia": pr(1802), "russia": ru(1803)}),
        (1803.5, {**britain, "france": fr02, "client": U(dutch, swiss, L["genoa"].buffer(0.02), L["tuscany"].buffer(0.02), italy02, lucca, spain, hanover), "austria": au(1802), "prussia": pr(1802), "russia": ru(1803)}),
        (1805.7, {**britain, "france": fr05, "austria": au(1802), "client": U(dutch, swiss, L["tuscany"].buffer(0.02), italy02, lucca, spain, hanover, cut(south, pr(1802))), "prussia": pr(1802), "russia": ru(1803)}),
        (1806.6, {**britain, "france": fr05, "client": U(dutch, c("CHE"), L["tuscany"].buffer(0.02), italy02, venetia(), lucca, naples, spain, rhine06), "austria": au(1806), "prussia": pr(1806), "russia": ru(1806)}),
        (1807.55, {**britain, "france": fr05, "prussia": prussia07, "client": U(dutch, c("CHE"), L["tuscany"].buffer(0.02), italy02, veneto, dalmatia, lucca, naples, spain, rhine07, warsaw07), "austria": au(1808), "russia": ru07}),
        (1808.4, {**britain, "france": fr08, "prussia": prussia07, "war": U(spain, portugal), "client": U(dutch, c("CHE"), italy02, veneto, dalmatia, it("Lucca"), marche, naples, rhine07, rugen, warsaw07, denmark), "austria": au(1808), "russia": ru07}),
        (1812.3, {**britain, "france": fr12, "prussia": prussia07, "war": U(spain, portugal), "client": U(c("CHE"), middle, it("Lucca"), veneto, trent, marche, naples, rhine10, warsaw, denmark), "austria": austria12, "russia": russia12}),
        (1813.78, {**britain, "france": fr12, "prussia": prussia07, "war": U(spain, portugal), "client": U(c("CHE"), middle, it("Lucca"), veneto, trent, marche, naples, cut(rhine10, s(1812, 693), A("AUT", ["Salzburg"]), tyrol()), s(1810, 433), denmark), "austria": austria12, "russia": U(russia12, cut(warsaw, s(1810, 433)))}),
        (1814.2, {**britain, "france": fr14, "prussia": prussia07, "austria": austria14, "russia": cut(ru(1814), prussia07)}),
        (1815.44, {**britain, "france": fr14, "prussia": prussia15, "austria": cut(au(1816), A("AUT", ["Salzburg"]), krakow), "russia": cut(ru(1816), prussia15, krakow)}),
        (1815.88, {**britain, "france": fr15, "prussia": prussia15, "austria": cut(au(1816), A("AUT", ["Salzburg"]), krakow), "russia": cut(ru(1816), prussia15, krakow)}),
    ], HOLDERS)


ROUTES = {
    "russia": route([(23.9, 54.9), (25.3, 54.7), (27.7, 55.15), (30.2, 55.2), (32.0, 54.8), (33.3, 54.95), (34.3, 55.2), (35.0, 55.5), (35.8, 55.5), (37.6, 55.75)], [(1812.48, 1), (1812.63, 5), (1812.71, 10)], "#ffffff", "To Moscow, June to September 1812", kind="arrow", slim=True, land=(), dot=True),
    "retreat": route([(37.62, 55.7), (36.5, 55.2), (36.4, 55.0), (35.7, 55.3), (34.3, 55.15), (32.05, 54.75), (30.4, 54.5), (28.4, 54.3), (26.6, 54.4), (25.3, 54.63), (23.9, 54.82)], [(1812.8, 1), (1812.87, 6), (1812.95, 11)], "#ff9d5c", "The retreat, October to December 1812", kind="arrow", slim=True, land=(), dot=True),
    "elba": route([(10.3, 42.8), (7.03, 43.6), (6.5, 43.85), (6.2, 44.1), (6.0, 44.5), (5.72, 45.19), (4.84, 45.76), (4.8, 46.3), (4.3, 46.95), (3.6, 47.8), (2.7, 48.4), (2.35, 48.86)], [(1815.16, 1), (1815.17, 2), (1815.22, 12)], "#ffffff", "Back from Elba, March 1815", kind="arrow", slim=True, land=(1,), dot=True, sea=False),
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
