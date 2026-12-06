"""Mauritius's 9 districts and 3 outer islands (Mauritius_plan.md): the config for tools/build_country.py and the Learning card
facts. The 9 districts of the main island, Rodrigues (autonomous), Agaléga and Cargados Carajos (St Brandon), the outer
islands in framed insets. The Chagos Archipelago: the 2025 handover treaty was signed but isn't in force (checked
2026-12-06: the UK's bill fell, ratification pending), so it isn't drawn as part of Mauritius; Natural Earth's shapes for it
and for Tromelin (French, claimed by Mauritius) are 550 to 2,000 km away, beyond the insets the builder can make for grey
areas: both claims are a line on Port Louis's card (and on the world map's disputes layer).
Card fact fields: see tools/at_facts.py; Mauritius's own three: nature (mountain, lagoon or reef), heritage (heritage of the
people), trade (sugar, tourism or the dodo). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/mu/wiki/); facts not found are left out.
Shapes: geoBoundaries MUS ADM1 (from OpenStreetMap: ODbL, credited), the 12; not fitted to Natural Earth's outline (no land neighbours).
Names: English and French.
Populations: Statistics Mauritius, the 2022 census (via citypopulation.de; St Brandon has only a transient population: 0);
they add up to 1,233,427. Areas: the same source. No games 5 and 6 (no flags).
"""

A3, A2 = "MUS", "MU"
WINDOW = (56.55, -20.95, 58.75, -18.25)   # the main island and the three insets, with room for a tall phone screen
DETAIL = (57.25, -20.6, 57.85, -19.9)     # where the high-resolution shoreline was downloaded (the outer islands' own windows too)
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Mauritius, 2022 census", "2022", 1233427
FLAGS = "no-flags"
FILL_A3 = False   # (no land neighbours; fitting to Natural Earth's outline lost Agaléga and Cargados Carajos)
SHAPES = dict(file="geoboundaries/MUS_ADM1.geojson", name="shapeName", groups={"BL": ["Black River"], "FL": ["Flacq"], "GP": ["Grand Port"], "MO": ["Moka"],
              "PA": ["Pamplemousses"], "PW": ["Plaines Wilhems"], "PL": ["Port Louis"], "RR": ["Rivière du Rempart"], "SA": ["Savanne"], "RO": ["Rodrigues"],
              "AG": ["Agaléga"], "CC": ["St. Brandon"]})
INSETS = [dict(codes=["AG"], box=(56.55, -10.55, 56.75, -10.30), scale=2, to=(57.0, -18.75), part_box=True, pad=0.12),
          dict(codes=["CC"], box=(59.45, -16.90, 59.70, -16.60), scale=2, to=(58.25, -18.75), part_box=True, pad=0.12),
          dict(codes=["RO"], box=(63.30, -19.80, 63.53, -19.64), scale=2, to=(58.25, -20.30), part_box=True, pad=0.12)]
CAP_LL = {"Tamarin": [57.371, -20.326], "Centre de Flacq": [57.717, -20.190], "Mahébourg": [57.700, -20.408], "Moka": [57.496, -20.219], "Pamplemousses": [57.570, -20.104],
          "Beau Bassin-Rose Hill": [57.472, -20.237], "Port Louis": [57.504, -20.162], "Poudre d'Or": [57.682, -20.052], "Souillac": [57.517, -20.517],
          "Port Mathurin": [63.420, -19.683], "Vingt Cinq": [56.615, -10.375]}

K = "District"


def P(name, seat, pop, area, *names, capAlt=(), kind=K, **kw):
    return dict(name=name, names=[n for n in dict.fromkeys([f"{name} District"] + list(names)) if n != name], capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": kind, **kw})


OUT = "Outer island"
PARTS = {
    "PW": P("Plaines Wilhems", "Beau Bassin-Rose Hill", 340780, 196.2, "Plaines Wilhems District", capAlt=["Rose Hill", "Beau Bassin"]),
    "PA": P("Pamplemousses", "Pamplemousses", 140856, 179.6, capAlt=["Triolet"]),
    "FL": P("Flacq", "Centre de Flacq", 138529, 298.8),
    "RR": P("Rivière du Rempart", "Poudre d'Or", 111195, 154.3, "Riviere du Rempart"),
    "GP": P("Grand Port", "Mahébourg", 110783, 261.3, capAlt=["Mahebourg"]),
    "PL": P("Port Louis", "Port Louis", 106332, 40.4, kind="District (the capital)"),
    "BL": P("Black River", "Tamarin", 87701, 257.2, "Rivière Noire", "Riviere Noire"),
    "MO": P("Moka", "Moka", 85538, 234.4),
    "SA": P("Savanne", "Souillac", 67779, 246.2),
    "RO": P("Rodrigues", "Port Mathurin", 43604, 110.1, "Rodrigues Island", kind="Autonomous island"),
    "AG": P("Agaléga", "Vingt Cinq", 330, 27.4, "Agalega", capAlt=["Vingt-Cinq"], kind=OUT),
    "CC": P("Cargados Carajos", "", 0, 1.3, "St. Brandon", "Saint Brandon", "St Brandon", kind=OUT + " (no permanent population)"),
}

FACTS = {
    "PL": dict(demonym="Mauritian", dialect="Mauritian Creole (Kreol), with English and French; Bhojpuri", dish="Dholl puri and rougaille", drink="Alouda and Phoenix beer",
               landmark="The Citadel (Fort Adelaide) and the Caudan Waterfront", unesco="Aapravasi Ghat, where half a million indentured labourers landed (1849–1923)",
               historic="Founded by the French governor Mahé de La Bourdonnais (1735)",
               known="Port Louis, the capital and port. Mauritius also claims the Chagos Archipelago (the 2025 handover treaty isn't yet in force) and Tromelin (French)",
               heritage="Chinatown and the Jummah Mosque"),
    "BL": dict(unesco="Le Morne Cultural Landscape, a refuge of escaped slaves", high="Piton de la Petite Rivière Noire (828 m), Mauritius's highest",
               nature="Black River Gorges National Park", wonder="Chamarel's seven-coloured earth", known="Tamarin and the resorts of the west coast"),
    "PW": dict(known="Curepipe, Vacoas-Phoenix, Quatre Bornes and Rose Hill, the towns of the central plateau", nature="Trou aux Cerfs, a dormant crater in Curepipe"),
    "PA": dict(landmark="The Sir Seewoosagur Ramgoolam Botanical Garden, with its giant water lilies", known="Pamplemousses and Triolet, the largest village",
               heritage="The Maheswarnath temple at Triolet"),
    "RR": dict(known="Grand Baie and Poudre d'Or", nature="Grand Baie's lagoon and the northern islets (Coin de Mire)", trade="Tourism at Grand Baie"),
    "FL": dict(known="Centre de Flacq's market and the east coast", nature="Île aux Cerfs, an island in the lagoon", trade="Sugar cane"),
    "GP": dict(historic="The Battle of Grand Port (1810), the French navy's only victory over the British in the Napoleonic Wars", known="Mahébourg and the international airport",
               nature="Île aux Aigrettes nature reserve", trade="The dodo: its bones were dug up at the Mare aux Songes"),
    "MO": dict(known="Moka and Le Réduit, seat of the President and the university", nature="Le Pouce and Pieter Both mountains", heritage="Eureka, a Creole colonial house"),
    "SA": dict(known="Souillac and the wild south coast", nature="The Rochester Falls", heritage="Grand Bassin (Ganga Talao), the sacred lake of the Maha Shivaratri pilgrimage",
               trade="Sugar estates"),
    "RO": dict(known="Port Mathurin; autonomous since 2002", nature="The lagoon, about twice the size of the island", wonder="The François Leguat giant tortoise and cave reserve",
               heritage="Rodriguan Creoles, mostly Catholic", trade="Octopus fishing"),
    "AG": dict(known="Two islands 1,100 km to the north, with an airstrip and jetty built with India", trade="Coconuts (copra)"),
    "CC": dict(known="St Brandon's reefs and islets, visited by a few fishermen", nature="The coral shoals of the Cargados Carajos", trade="Fishing"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
