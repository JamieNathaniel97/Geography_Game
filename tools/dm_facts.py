"""Dominica's 10 parishes (Dominica_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Dominica's own three: nature (lake, falls or rainforest), people (the Kalinago and
Creole culture), heritage (historic site). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/dm/wiki/); facts not found are left out.
Shapes: Natural Earth's 10 (public domain; geoBoundaries' DMA ADM1 agrees).
Names: English, with the French; "Saint" and "St." both accepted.
Populations: the Central Statistics Office, the 2011 census (preliminary; via citypopulation.de: the latest by parish); they
add up to 71,293, the census total. Areas: the same source (hectares, as km²).
Seats: St Andrew, St David and St Paul have no single main town in the sources: they sit out the capitals games.
No games 5 and 6 (no flags).
"""

A3, A2 = "DMA", "DM"
WINDOW = (-61.65, 15.15, -61.1, 15.68)
DETAIL = (-61.55, 15.18, -61.2, 15.65)
POP_SOURCE, POP_YEAR, TOTAL = "Central Statistics Office, 2011 census", "2011", 71293
FLAGS = "no-flags"
CONT = "North America"
CAP_LL = {"Roseau": [-61.387, 15.301], "Portsmouth": [-61.457, 15.578], "Saint Joseph": [-61.415, 15.403], "Pointe Michel": [-61.370, 15.256],
          "Soufrière": [-61.358, 15.234], "Grand Bay": [-61.315, 15.247], "Colihaut": [-61.463, 15.487]}

K = "Parish"


def P(name, seat, pop, area, fr, *names, capAlt=(), **kw):
    alt = [name.replace("Saint ", "St. "), name.replace("Saint ", "St ")] if name.startswith("Saint ") else []
    return dict(name=name, names=alt + [f"{name} Parish", fr] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), fr


_P = {
    "04": P("Saint George", "Roseau", 21241, 53.5, "Saint-Georges"),
    "10": P("Saint Paul", "", 9786, 67.4, "Saint-Paul"),
    "02": P("Saint Andrew", "", 9471, 179.6, "Saint-André"),
    "09": P("Saint Patrick", "Grand Bay", 7622, 84.4, "Saint-Patrick", capAlt=["Berekua"]),
    "05": P("Saint John", "Portsmouth", 6561, 58.5, "Saint-Jean"),
    "03": P("Saint David", "", 6043, 126.8, "Saint-David"),
    "06": P("Saint Joseph", "Saint Joseph", 5637, 120.1, "Saint-Joseph", capAlt=["St. Joseph", "St Joseph"]),
    "08": P("Saint Mark", "Soufrière", 1834, 9.9, "Saint-Marc", capAlt=["Soufriere"]),
    "07": P("Saint Luke", "Pointe Michel", 1668, 11.1, "Saint-Luc"),
    "11": P("Saint Peter", "Colihaut", 1430, 27.7, "Saint-Pierre"),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "04": dict(demonym="Dominican", dialect="English (official); Dominican Creole French (Kwéyòl)", dish="Callaloo soup and mountain chicken (a giant frog, now protected)", drink="Sea moss and bush rum",
               club="Dublanc FC", landmark="The Roseau Cathedral and the Botanic Gardens", nature="The Boiling Lake, the world's second-largest hot lake, in the Morne Trois Pitons park",
               unesco="Morne Trois Pitons National Park", historic="Independence from Britain in 1978", known="Roseau, the capital", heritage="Fort Young (1770), now a hotel"),
    "02": dict(known="The north-east, with Douglas–Charles Airport", people="Marigot and Wesley, villages of the windward coast", nature="Calibishie's beaches"),
    "03": dict(known="The east coast", people="The Kalinago Territory, home of the Caribbean's last Indigenous Kalinago (Carib) community", nature="Castle Bruce and the Rosalie river"),
    "05": dict(known="Portsmouth, the second town", heritage="Fort Shirley in the Cabrits National Park", nature="The Indian River, rowed through mangrove swamp"),
    "06": dict(known="St Joseph and the Layou valley", nature="The Layou river, the longest"),
    "10": dict(known="The hills above Roseau", nature="Trafalgar Falls and the Emerald Pool"),
    "09": dict(known="Grand Bay (Berekua), in the south-east", people="Grand Bay's Creole culture and the bèlè dance"),
    "08": dict(known="Soufrière, the smallest parish", nature="Champagne Reef, with bubbles from volcanic vents, and the Scotts Head marine reserve"),
    "07": dict(known="Pointe Michel, south of Roseau", nature="The coral reefs of the south-west"),
    "11": dict(known="Colihaut, on the west coast", high="Morne Diablotins, 1,447 m, the highest peak, on its border", nature="The habitat of the Sisserou parrot, the national bird"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "French"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
