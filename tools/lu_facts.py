"""Luxembourg's 12 cantons (Luxembourg_plan.md): the config for tools/build_country.py and the Learning card facts.
(The 3 districts were abolished in 2015; the 100 communes are for later.)
Card fact fields: see tools/at_facts.py; Luxembourg's own three: castle, valley (valley or forest), wine (wine or banking).
Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/lu/wiki/); facts not found are left out.
Shapes: geoBoundaries LUX ADM1 (from OpenStreetMap: ODbL, credited), the 12; fitted to Natural Earth's outline (FILL_A3).
Names: English (the French forms), with the German and Luxembourgish ones; Luxembourgish on the cards.
Populations: STATEC, 1 January 2026 (as on Wikidata); they add up to 690,959, the national total. Areas: measured from the
shapes. No games 5 and 6 (one canton coat of arms on Commons).
"""

A3, A2 = "LUX", "LU"
WINDOW = (5.55, 49.35, 6.65, 50.25)   # Luxembourg and its neighbours, with room for a tall phone screen
DETAIL = (5.7, 49.42, 6.55, 50.2)     # where the high-resolution data was downloaded (rivers and lakes: landlocked)
POP_SOURCE, POP_YEAR, TOTAL = "STATEC, 1 January 2026", "2026", 690959
FLAGS = "no-flags"
LANDLOCKED = True
FILL_A3 = True
SHAPES = dict(file="geoboundaries/LUX_ADM1.geojson", name="shapeName", groups={
    "CA": ["Canton Capellen"], "CL": ["Canton Clervaux"], "DI": ["Canton Diekirch"], "EC": ["Canton Echternach"], "ES": ["Canton Esch-sur-Alzette"],
    "GR": ["Canton Grevenmacher"], "LU": ["Canton Luxembourg"], "ME": ["Canton Mersch"], "RD": ["Canton Redange"], "RM": ["Canton Remich"],
    "VD": ["Canton Vianden"], "WI": ["Canton Wiltz"]})
CAP_LL = {"Capellen": [5.988, 49.645], "Clervaux": [6.031, 50.055], "Diekirch": [6.160, 49.868], "Echternach": [6.422, 49.802], "Esch-sur-Alzette": [5.981, 49.496],
          "Grevenmacher": [6.441, 49.680], "Luxembourg": [6.130, 49.611], "Mersch": [6.107, 49.749], "Redange": [5.889, 49.765], "Remich": [6.348, 49.545],
          "Vianden": [6.194, 49.926], "Wiltz": [5.932, 49.966]}

K = "Canton"


def P(name, seat, pop, area, lb, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"Canton of {name}", f"Canton {name}", f"Kanton {lb}", lb] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw}), f"Kanton {lb}"


_P = {
    "LU": P("Luxembourg", "Luxembourg", 213766, 239, "Lëtzebuerg", "Luxemburg", capAlt=["Luxembourg City", "Lëtzebuerg", "Luxemburg"]),
    "ES": P("Esch-sur-Alzette", "Esch-sur-Alzette", 197314, 244, "Esch-Uelzecht", "Esch", "Esch an der Alzette", capAlt=["Esch", "Esch-Uelzecht"]),
    "CA": P("Capellen", "Capellen", 56562, 200, "Capellen", "Kapellen"),
    "ME": P("Mersch", "Mersch", 37191, 224, "Miersch", capAlt=["Miersch"]),
    "DI": P("Diekirch", "Diekirch", 36530, 205, "Dikrech", capAlt=["Dikrech"]),
    "GR": P("Grevenmacher", "Grevenmacher", 34007, 211, "Gréiwemaacher", capAlt=["Gréiwemaacher"]),
    "RM": P("Remich", "Remich", 24827, 127, "Réimech", capAlt=["Réimech"]),
    "CL": P("Clervaux", "Clervaux", 22179, 343, "Clierf", "Clerf", capAlt=["Clerf", "Clierf"]),
    "RD": P("Redange", "Redange", 21701, 270, "Réiden", "Redingen", "Redange-sur-Attert", capAlt=["Redange-sur-Attert", "Réiden"]),
    "EC": P("Echternach", "Echternach", 20683, 185, "Iechternach", capAlt=["Iechternach"]),
    "WI": P("Wiltz", "Wiltz", 20391, 266, "Wolz", capAlt=["Wolz"]),
    "VD": P("Vianden", "Vianden", 5808, 78, "Veianen", capAlt=["Veianen"]),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "LU": dict(demonym="Luxembourger", dialect="Luxembourgish, with French and German (all three official)", dish="Judd mat Gaardebounen (smoked pork with broad beans)",
               drink="Moselle Crémant and Luxembourg beer (Bofferding, Diekirch)", club="F91 Dudelange (in Esch canton) and Racing FC Union", landmark="The Grand Ducal Palace and the Adolphe Bridge",
               historic="The old town and fortifications, the 'Gibraltar of the North' (UNESCO)", unesco="City of Luxembourg: its Old Quarters and Fortifications",
               known="Luxembourg City, a seat of EU institutions (the Court of Justice, the European Investment Bank)", wine="One of the world's leading fund and banking centres",
               castle="The Bock casemates, tunnels in the rock under the old town", festival="Schueberfouer, a funfair since 1340"),
    "ES": dict(known="Esch-sur-Alzette, the second city, and the 'Minett' iron-ore basin", company="ArcelorMittal, the steel company, based in Luxembourg City",
               historic="The red rocks of the Minett, mined for iron since the 19th century (a UNESCO biosphere reserve since 2020)", club="Jeunesse Esch"),
    "CL": dict(known="Clervaux and the Ardennes of the north (the Éislek)", castle="Clervaux Castle, home of Edward Steichen's 'The Family of Man' (UNESCO Memory of the World)",
               valley="The Luxembourg Ardennes"),
    "VD": dict(known="Vianden, the smallest canton, on the Our", castle="Vianden Castle, one of the largest fortified castles west of the Rhine",
               person="Victor Hugo, who lived in Vianden in 1871", company="The Vianden pumped-storage power station"),
    "EC": dict(known="Echternach, the oldest town, and its abbey founded by St Willibrord (698)", valley="The Müllerthal, 'Little Switzerland', with its sandstone gorges",
               festival="The hopping procession of Echternach (UNESCO intangible heritage)"),
    "RM": dict(known="Remich and the Moselle wine villages", wine="Moselle wines: Riesling, Pinot gris and Crémant", historic="Schengen, where the Schengen Agreement was signed (1985)"),
    "GR": dict(known="Grevenmacher on the Moselle", wine="The Moselle's wine cellars and the Bernard-Massard Crémant house", valley="The Moselle valley"),
    "DI": dict(known="Diekirch and Ettelbruck in the 'Nordstad'", historic="The National Museum of Military History (the Battle of the Bulge, 1944–45)", drink="Diekirch beer"),
    "WI": dict(known="Wiltz and the Upper Sûre", valley="The Upper Sûre lake and nature park", historic="The general strike of 1942 against the German occupation"),
    "ME": dict(known="Mersch, the centre of the country", castle="The Valley of the Seven Castles (Mersch to Koerich)"),
    "RD": dict(known="Redange and the Attert valley in the west", valley="The Attert valley"),
    "CA": dict(known="Capellen and the western suburbs of the capital", company="The Mamer and Strassen business parks"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Luxembourgish"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
