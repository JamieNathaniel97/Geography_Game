"""Tuvalu's 9 islands (Tuvalu_plan.md): the config for tools/build_country.py and the Learning card facts.
Atolls and reef islands, each an oval. The islands have no official seats: no capital games (`noCaps`); Funafuti is the
capital. Sea-level rise: a line on Funafuti's card.
Card fact fields: see tools/at_facts.py; the batch's three for every small Pacific state: reef (atoll, lagoon or reef),
history (World War II or nuclear history, or an ancient site), life (island life or the threat from the sea). Written from
general knowledge and the downloaded Wikipedia articles (tools/downloads/tv/wiki/); facts not found are left out.
Shapes: geoBoundaries TUV ADM1 (ODbL: credited), 8 islands, and Niulakita from the high-resolution shoreline (missing in
geoBoundaries and Natural Earth), made into one file by tools/tv_islands.py.
Names: Tuvaluan (the English forms are the same).
Populations: the Central Statistics Division, the 2022 census (12 December; via citypopulation.de); they add up to 10,632, the
census total. Areas: the same source (hectares, as km²). No games 5 and 6 (no flags).
"""

A3, A2 = "TUV", "TV"
WINDOW = (175.6, -11.2, 180.3, -5.3)
DETAIL = (176.0, -10.9, 180.0, -5.5)
POP_SOURCE, POP_YEAR, TOTAL = "Central Statistics Division, 2022 census", "2022", 10632
FLAGS = "no-flags"
CONT = "Oceania"
FILL_A3 = False
NO_GREY = True
DETAIL_LAND = "parts"
SHAPES = dict(file="islands.geojson", name="name", groups={"FUN": ["Funafuti"], "NMA": ["Nanumanga"], "NMG": ["Nanumea"], "NLK": ["Niulakita"], "NIT": ["Niutao"],
              "NUI": ["Nui"], "NKF": ["Nukufetau"], "NKL": ["Nukulaelae"], "VAI": ["Vaitupu"]})
ISLES = [("FUN", (179.19, -8.5), 0.12), ("NMA", (176.32, -6.29), 0.1), ("NMG", (176.1, -5.67), 0.1), ("NLK", (179.51, -10.77), 0.1), ("NIT", (177.34, -6.1), 0.1),
         ("NUI", (177.16, -7.24), 0.1), ("NKF", (178.38, -8.05), 0.1), ("NKL", (179.84, -9.4), 0.1), ("VAI", (178.68, -7.48), 0.1)]
CAP_LL = {}

K = "Island"


def P(name, pop, area, *names, kind=K, **kw):
    return dict(name=name, names=list(names), capital="", capAlt=[], pop=pop, area=area, kind=kind, **kw)


PARTS = {
    "FUN": P("Funafuti", 6602, 2.79, kind="Atoll (the capital)"),
    "VAI": P("Vaitupu", 1007, 5.6),
    "NMG": P("Nanumea", 610, 3.87),
    "NKF": P("Nukufetau", 581, 2.99),
    "NIT": P("Niutao", 550, 2.53),
    "NUI": P("Nui", 514, 2.83),
    "NMA": P("Nanumanga", 391, 2.78, "Nanumaga"),
    "NKL": P("Nukulaelae", 341, 1.82),
    "NLK": P("Niulakita", 36, 0.42),
}

FACTS = {
    "FUN": dict(demonym="Tuvaluan", dialect="Tuvaluan and English", dish="Pulaka (swamp taro) and fish", drink="Kaleve (coconut sap toddy)", landmark="The airstrip, which doubles as the island's playground",
                historic="Independent from Britain in 1978 (the Ellice Islands)", known="Funafuti, the capital atoll", reef="The Funafuti Conservation Area in the lagoon",
                life="Its highest point is about 4.6 m above the sea: rising seas threaten the whole country, and Australia agreed in 2023 to take Tuvaluans as climate migrants",
                history="A US base in the Second World War"),
    "VAI": dict(known="Vaitupu, the largest island, with Motufoua school", reef="Vaitupu's lagoon"),
    "NMG": dict(known="Nanumea, the north-western atoll", history="The Second World War airstrip and a sunken landing craft"),
    "NKF": dict(known="Nukufetau atoll", history="A Second World War airfield on Motulalo"),
    "NIT": dict(known="Niutao, a reef island", life="Niutao's community also runs Niulakita"),
    "NUI": dict(known="Nui atoll, where Gilbertese (Kiribati) is spoken"),
    "NMA": dict(known="Nanumanga, a reef island with underwater caves", history="Possible ancient fire pits in caves under the sea"),
    "NKL": dict(known="Nukulaelae, the southernmost atoll"),
    "NLK": dict(known="Niulakita, the smallest and southernmost island, settled from Niutao", life="Home to a few dozen people"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
