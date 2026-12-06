"""The Seychelles' 4 island groups (Seychelles_plan.md): the config for tools/build_country.py and the Learning card facts.
The plan's default: island groups, not the 27 districts (almost all tiny, on Mahé; downloaded for later). Built as the 4
groups the 2022 census reports: Mahé, Praslin, La Digue and the Inner Islands, and the Outer Islands (one part, its far
groups in insets: the Amirantes and Alphonse, the southern coral islands, Farquhar, and the Aldabra group; Bird and Denis
in place). The Outer Islands sit out the capitals games (no capital).
Card fact fields: see tools/at_facts.py; the Seychelles' own three: beach (beach or reef), wildlife, history (the island
group's history). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/sc/wiki/); facts not
found are left out.
Shapes: tools/sc_groups.py's groups4.geojson, from geoBoundaries SYC ADM2 (CC BY 4.0: credited); not fitted to Natural
Earth's outline (no land neighbours).
Names: English and French.
Populations: the National Statistics Bureau, the 2022 census by island group (via citypopulation.de); they add up to 119,878.
Areas: measured from the shapes. No games 5 and 6 (no flags).
"""

A3, A2 = "SYC", "SC"
WINDOW = (54.6, -5.75, 56.4, -3.4)    # the granitic islands and the outer groups' insets, with room for a tall phone screen
DETAIL = (55.1, -4.9, 56.0, -3.6)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "National Statistics Bureau, 2022 census", "2022", 119878
FLAGS = "no-flags"
SHAPES = dict(file="groups4.geojson", name="code", groups={c: [c] for c in ["MA", "PR", "LD", "OU"]})
INSETS = [dict(codes=["OU"], box=(46.1, -10.5, 48.0, -9.3), scale=0.25, to=(55.0, -5.45), part_box=True, pad=0.05),
          dict(codes=["OU"], box=(50.5, -10.4, 51.4, -9.1), scale=0.3, to=(55.55, -5.45), part_box=True, pad=0.05),
          dict(codes=["OU"], box=(52.6, -7.3, 54.3, -4.7), scale=0.15, to=(54.85, -4.1), part_box=True, pad=0.05),
          dict(codes=["OU"], box=(55.2, -7.3, 56.5, -5.6), scale=0.2, to=(56.05, -5.35), part_box=True, pad=0.05)]
CAP_LL = {"Victoria": [55.452, -4.620], "Baie Sainte Anne": [55.763, -4.328], "La Passe": [55.829, -4.356]}

K = "Island group"


def P(name, seat, pop, area, *names, capAlt=(), kind=K, **kw):
    return dict(name=name, names=list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": kind, **kw})


PARTS = {
    "MA": P("Mahé", "Victoria", 105505, 159, "Mahe", "Mahé Island", kind="Island (the capital)"),
    "PR": P("Praslin", "Baie Sainte Anne", 9407, 41, "Praslin Island", capAlt=["Grand'Anse"]),
    "LD": P("La Digue and Inner Islands", "La Passe", 3934, 41, "La Digue", "Inner Islands"),
    "OU": P("Outer Islands", "", 1032, 207, "Outer Islands of Seychelles", "Aldabra", "Amirantes"),
}

FACTS = {
    "MA": dict(demonym="Seychellois", dialect="Seychellois Creole (Kreol), English and French", dish="Fish curry with rice, and ladob (plantain in coconut milk)",
               drink="SeyBrew beer and bacca (cane spirit)", club="St Michel United", landmark="Victoria's Clock Tower (1903), modelled on London's 'Little Ben'",
               high="Morne Seychellois (905 m), the highest point", known="Victoria, one of the world's smallest capitals, and nine in ten Seychellois",
               beach="Beau Vallon and Anse Intendance", wildlife="Morne Seychellois National Park's mist forest", history="Settled by the French from 1770; British from 1814"),
    "PR": dict(unesco="Vallée de Mai Nature Reserve", wildlife="The coco de mer palm and the black parrot of the Vallée de Mai", beach="Anse Lazio",
               known="Baie Sainte Anne and Grand'Anse; Curieuse island's giant tortoises"),
    "LD": dict(beach="Anse Source d'Argent's granite boulders", wildlife="The paradise flycatcher of La Digue's Veuve Reserve",
               known="La Passe, ox carts and bicycles on La Digue; Silhouette, North and Frégate islands"),
    "OU": dict(unesco="Aldabra Atoll", wildlife="Aldabra's 100,000 giant tortoises", known="Coral islands and atolls from the Amirantes to Aldabra, 1,100 km from Mahé; Bird and Denis to the north",
               history="Old coconut plantations on Coëtivy and Alphonse", beach="Alphonse's flats and Desroches' beaches"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
