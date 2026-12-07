"""Samoa's 11 districts (Samoa_plan.md): the config for tools/build_country.py and the Learning card facts.
Five on Upolu (with Manono and Apolima) and six on Savai'i; Gaga'emauga has exclaves on Upolu (Salamumu, Le'auva'a).
Card fact fields: see tools/at_facts.py; Samoa's own three: nature (beach, trench or waterfall), faa (fa'a Samoa: the matai,
the fale, tattoo), village (historic house or village). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ws/wiki/); facts not found are left out.
Shapes: Natural Earth's 11 (public domain; geoBoundaries' are CC BY-SA: not used).
Names: Samoan, with and without the ʻokina; English forms where they exist.
Populations: the Samoa Bureau of Statistics, the 2016 census by district (as listed in "Districts of Samoa"; the 2021 census
is published by electoral constituency, whose boundaries don't match the districts); they add up to 195,979, the 2016 total.
Areas: the same table. No games 5 and 6 (no flags).
"""

A3, A2 = "WSM", "WS"
WINDOW = (-172.9, -14.15, -171.3, -13.35)
DETAIL = (-172.85, -14.1, -171.38, -13.4)
POP_SOURCE, POP_YEAR, TOTAL = "Samoa Bureau of Statistics, 2016 census", "2016", 195979
FLAGS = "no-flags"
CONT = "Oceania"
CAP_LL = {"Afega": [-171.820, -13.814], "Leulumoega": [-171.950, -13.817], "Mulifanua": [-172.015, -13.839], "Lufilufi": [-171.605, -13.880], "Samamea": [-171.568, -13.929],
          "Safotulafai": [-172.200, -13.667], "Saleaula": [-172.336, -13.467], "Aopo": [-172.500, -13.487], "Asau": [-172.642, -13.525], "Satupa'itea": [-172.333, -13.767],
          "Vailoa": [-172.367, -13.750]}

K = "District"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.replace("'", "").replace("ʻ", "")
    nm = [n for n in dict.fromkeys([plain, name.replace("'", "ʻ"), f"{name} District"] + list(names)) if n != name]
    return dict(name=name, names=nm, capital=seat, capAlt=[c for c in [seat.replace("'", "")] + list(capAlt) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "TU": P("Tuamasaga", "Afega", 95907, 479),
    "AA": P("A'ana", "Leulumoega", 23265, 193),
    "AT": P("Atua", "Lufilufi", 22769, 413),
    "FA": P("Fa'asaleleaga", "Safotulafai", 13566, 266),
    "PA": P("Palauli", "Vailoa", 9300, 523),
    "GE": P("Gaga'emauga", "Saleaula", 7840, 223),
    "VS": P("Vaisigano", "Asau", 6543, 178),
    "SA": P("Satupa'itea", "Satupa'itea", 5261, 127),
    "AL": P("Aiga-i-le-Tai", "Mulifanua", 5029, 27, "Aiga i le Tai"),
    "GI": P("Gaga'ifomauga", "Aopo", 4878, 365),
    "VF": P("Va'a-o-Fonoti", "Samamea", 1621, 38, "Vaa o Fonoti"),
}

FACTS = {
    "TU": dict(demonym="Samoan", dialect="Samoan and English", dish="Palusami (taro leaves in coconut cream) and oka (raw fish)", drink="Koko Samoa (local cocoa) and Vailima beer",
               club="Lupe ole Soaga", landmark="The Immaculate Conception Cathedral and the government buildings in Apia", village="The Robert Louis Stevenson Museum at Vailima, his last home (1890–1894)",
               historic="The first Pacific island nation to regain independence (1962), from New Zealand", known="Apia, the capital, in Tuamasaga", faa="The fono (council) of matai, the chiefs, in every village",
               festival="The Teuila Festival (September)"),
    "AT": dict(known="The east of Upolu", nature="To Sua Ocean Trench, a swimming hole joined to the sea, and the Lalomanu beach", village="Lufilufi, the seat of the Atua district's high chiefs"),
    "AA": dict(known="Leulumoega and the west of Upolu", faa="The traditional fale, open-sided houses"),
    "AL": dict(known="Mulifanua, the ferry to Savai'i, and the islands of Manono and Apolima", village="Manono, an island with no cars or dogs"),
    "VF": dict(known="The smallest district, on Upolu's north coast", nature="Fagaloa Bay, a drowned volcanic crater"),
    "FA": dict(known="Salelologa, Savai'i's ferry port", nature="The Afu Aau waterfall"),
    "GE": dict(known="Saleaula and the lava fields of 1905–1911", nature="The lava-buried church at Mauga", village="The Saleaula lava field"),
    "GI": dict(known="The north of Savai'i", nature="Mount Silisili, 1,858 m, the highest point", high="Mount Silisili, 1,858 m"),
    "VS": dict(known="Asau and the north-west of Savai'i", nature="Falealupo, the westernmost point, and its rainforest canopy walk"),
    "SA": dict(known="The south of Savai'i", nature="The Alofaaga blowholes at Taga"),
    "PA": dict(known="Vailoa and the south-west", village="Pulemelei Mound, the largest ancient stone structure in Polynesia", faa="The tatau, traditional tattoo"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
