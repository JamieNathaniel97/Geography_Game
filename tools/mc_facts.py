"""Monaco's wards (Monaco_plan.md): the config for tools/build_country.py and the Learning card facts.
The 2 km² city-state has no level of government below the commune; the official map has wards (quartiers, 2013) (decided by
the user 2026-12-04: the wards, as a close-up map). OpenStreetMap draws 9; the census counts the tiny Ravin de Sainte-Dévote
with Les Moneghetti, so they're one part here (8). No capitals (the wards have no seats: games 3 and 4 off, `noCaps`).
Card fact fields: see tools/at_facts.py; Monaco's own three: icon (landmark), prix (the Grand Prix: which part of the
circuit), port (port or beach). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/mc/wiki/); facts not found are left out.
Shapes: OpenStreetMap's admin level 10 (osm/admin10.geojson, ODbL: credited), the 9 made 8. They take in Port Hercule's water
(kept: the high-resolution shoreline is older than Fontvieille's reclaimed land, so cutting to it loses Fontvieille).
Names: French (the official language).
Populations: the government's statistics office (IMSEE), the 2016 census by ward (via citypopulation.de; the latest by
ward); they add up to 37,309 (the census total, 37,308, differs by rounding). Areas: the same source (hectares, as km²).
No games 5 and 6 (no flags).
"""

A3, A2 = "MCO", "MC"
WINDOW = (7.395, 43.715, 7.45, 43.755)   # Monaco and its French neighbours, with room for a tall phone screen
DETAIL = (7.40, 43.72, 7.445, 43.752)    # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "IMSEE, 2016 census", "2016", 37309
FLAGS = "no-flags"
FILL_A3 = False   # (Natural Earth's outline is too coarse for a 2 km² map; OpenStreetMap's own coast is kept)
SIMPLIFY, DECIMALS = 0.00005, 4   # (a 2 km² map: fine lines)
DETAIL_LAND, DETAIL_TOL = "parts", 0.00005   # (the shoreline file is older than Fontvieille: the wards are the land)
NO_GREY = True     # (Natural Earth's France is a coarse triangle lying over the sea at this scale: no grey neighbour)
SHAPES = dict(file="osm/admin10.geojson", name="name", groups={"CO": ["La Condamine"], "FO": ["Fontvieille"], "JE": ["Jardin Exotique"], "LA": ["Larvotto"],
              "MC": ["Monte-Carlo"], "MG": ["Les Monegetti", "Ravin de Sainte-Dévote"], "MV": ["Monaco-Ville"], "LR": ["La Rousse"]})
CAP_LL = {}

K = "Ward"


def P(name, pop, area, *names, **kw):
    return dict(name=name, names=[f"{name} ward"] + list(names), capital="", capAlt=[], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "MC": P("Monte-Carlo", 8259, 0.437, "Monte Carlo"),
    "LR": P("La Rousse", 7087, 0.177, "Saint-Roman", "La Rousse-Saint-Roman"),
    "CO": P("La Condamine", 5141, 0.296, "Condamine"),
    "JE": P("Jardin Exotique", 5117, 0.235, "Exotic Garden"),
    "FO": P("Fontvieille", 4420, 0.330),
    "MG": P("Les Moneghetti", 4195, 0.139, "Moneghetti", "Les Monegetti", "Ravin de Sainte-Dévote"),
    "LA": P("Larvotto", 2026, 0.218),
    "MV": P("Monaco-Ville", 1064, 0.196, "Monaco Ville", "The Rock", "Le Rocher", kind="Ward (the old town)"),
}

FACTS = {
    "MV": dict(demonym="Monégasque (Monacan)", dialect="French; Monégasque, the old local language", dish="Barbajuan (fried pastry with chard and cheese)", drink="Wine from nearby Provence",
               club="AS Monaco", icon="The Prince's Palace and its changing of the guard", historic="Taken by François Grimaldi, disguised as a monk, in 1297; the Grimaldis rule still",
               known="Monaco-Ville on the Rock, the old town", prix="Above the circuit: the cars pass below on the harbour front", landmark="The Oceanographic Museum (1910) and the cathedral, where Grace Kelly is buried"),
    "MC": dict(known="Monte-Carlo and its casino", icon="The Casino de Monte-Carlo (1863) and the Hôtel de Paris", prix="Casino Square and the Fairmont hairpin, the slowest corner in Formula 1",
               festival="The Monte-Carlo Rally and the Monte-Carlo Masters (tennis)", company="Société des Bains de Mer"),
    "CO": dict(known="La Condamine, the harbour quarter", port="Port Hercule, full of superyachts", prix="The start line, Sainte-Dévote corner and the harbour chicane"),
    "FO": dict(known="Fontvieille, built on land reclaimed from the sea (1970s)", icon="The Stade Louis II (AS Monaco's ground) and the Princess Grace Rose Garden", port="Fontvieille's marina"),
    "LA": dict(known="Larvotto, the beach quarter", port="Larvotto Beach", icon="The Grimaldi Forum", prix="The tunnel and the Portier corner nearby"),
    "LR": dict(known="La Rousse, with Monaco's tallest tower, the Tour Odéon (170 m)", icon="The Tour Odéon"),
    "JE": dict(known="Jardin Exotique, on the cliffs above the city", icon="The Exotic Garden, with cacti and an observatory cave"),
    "MG": dict(known="Les Moneghetti, the residential quarter on the hillside", icon="The Sainte-Dévote chapel in its ravine"),
}
for _c, _f in FACTS.items():
    _f["local"] = PARTS[_c]["name"]
    _f["lang"] = "French"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
