"""The Comoros' 3 islands (Comoros_plan.md): the config for tools/build_country.py and the Learning card facts. The 3
autonomous islands of the Union (Grande Comore, Anjouan, Mohéli). Mayotte (French, claimed by the Comoros, on the disputes
layer): grey with its dispute card. All 3 island flags are on Commons: games 5 and 6 with flags.
Card fact fields: see tools/at_facts.py; the Comoros' own three: volcano, spice (spice or perfume crop), town (old town or
sultanate). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/km/wiki/); facts not
found are left out.
Shapes: Natural Earth's 3 (public domain; geoBoundaries' agree).
Names: French and English, and the Comorian names; Comorian and Arabic on the cards.
Populations: INSEED, the 2017 census (Grande Comore's via Wikidata; Anjouan's and Mohéli's as the 2017 densities in
"Demographics of Comoros" give them); they add up to the census total, 758,316. Areas: the islands' official areas (the
same densities' basis).
"""

A3, A2 = "COM", "KM"
WINDOW = (42.7, -13.4, 45.7, -11.0)   # the islands and Mayotte, with room for a tall phone screen
DETAIL = (43.1, -12.6, 44.6, -11.3)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INSEED, 2017 census", "2017", 758316
DISPUTED = [dict(dispute="D-53", grey="T-MYT", name="Mayotte")]
CAP_LL = {"Moroni": [43.256, -11.703], "Mutsamudu": [44.399, -12.167], "Fomboni": [43.743, -12.280]}

K = "Autonomous island"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "G": P("Grande Comore", "Moroni", 379367, 1148, "Ngazidja", "Grand Comoro", "Njazidja", "Great Comoro"),
    "A": P("Anjouan", "Mutsamudu", 327382, 424, "Ndzuwani", "Nzwani", "Johanna"),
    "M": P("Mohéli", "Fomboni", 51567, 290, "Moheli", "Mwali"),
}

FACTS = {
    "G": dict(local="Ngazidja / القمر الكبرى", demonym="Comorian", dialect="Shingazidja (Comorian), with French and Arabic", dish="Langouste à la vanille, and mataba (cassava leaves)",
              drink="Coconut water and spiced tea", landmark="The Old Friday Mosque on Moroni's harbour", historic="The sultanates of Ngazidja, among them Itsandra and Bambao",
              known="Moroni, the capital", volcano="Mount Karthala (2,361 m), one of the world's largest active volcanoes", spice="Ylang-ylang and vanilla",
              town="Moroni's old medina"),
    "A": dict(local="Ndzuwani / أنجوان", known="Mutsamudu; Anjouan broke away in 1997 and was brought back in 2008", volcano="Mount Ntringui (1,595 m)",
              spice="Ylang-ylang: Anjouan is the 'perfume island'", town="Mutsamudu's medina and its citadel"),
    "M": dict(local="Mwali / موهيلي", wonder="Mohéli Marine Park, where green turtles nest", known="Fomboni, on the smallest of the three islands",
              town="Fomboni and the old sultanate of Mwali", spice="Vanilla and cloves"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
