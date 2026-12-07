"""Nauru's 14 districts (Nauru_plan.md): the config for tools/build_country.py and the Learning card facts.
One 21 km² island: a close-up map. The districts have no seats (Yaren holds the government, as a line on its card): no capital
games (`noCaps`).
Card fact fields: see tools/at_facts.py; the batch's three for every small Pacific state: reef (atoll, lagoon or reef),
history (World War II or nuclear history, or an ancient site), life (island life or the threat from the sea). Written from
general knowledge and the downloaded Wikipedia articles (tools/downloads/nr/wiki/); facts not found are left out.
Shapes: geoBoundaries NRU ADM1 (public domain), the 14 (Natural Earth's are drawn with 92 points in all: too coarse here).
Names: English, with the Nauruan where they differ.
Populations: the Nauru Bureau of Statistics, the 2021 census (30 October; via citypopulation.de); they add up to 11,680, the
census total. Areas: the same source (hectares, as km²). No games 5 and 6 (no flags).
"""

A3, A2 = "NRU", "NR"
WINDOW = (166.885, -0.565, 166.97, -0.49)
DETAIL = (166.89, -0.56, 166.965, -0.495)
POP_SOURCE, POP_YEAR, TOTAL = "Nauru Bureau of Statistics, 2021 census", "2021", 11680
FLAGS = "no-flags"
CONT = "Oceania"
SIMPLIFY, DECIMALS = 0.00003, 4      # (a 21 km² island: fine lines)
DETAIL_LAND, DETAIL_TOL = "parts", 0.00003
NO_GREY = True
FILL_A3 = False
SHAPES = dict(file="geoboundaries/NRU_ADM1.geojson", name="shapeName", groups={n[:3].upper() if n != "Anibare" else "ANB": [n] for n in
              ["Meneng", "Buada", "Anibare", "Ijuw", "Anabar", "Anetan", "Ewa", "Baiti", "Uaboe", "Nibok", "Denigomodu", "Aiwo", "Yaren", "Boe"]})
CAP_LL = {}

K = "District"


def P(name, pop, area, *names, **kw):
    return dict(name=name, names=[f"{name} District"] + list(names), capital="", capAlt=[], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "DEN": P("Denigomodu", 1874, 0.9, "Denig"),
    "MEN": P("Meneng", 1797, 3.1),
    "AIW": P("Aiwo", 1258, 1.1, "Aiwa"),
    "BUA": P("Buada", 969, 2.6),
    "BOE": P("Boe", 845, 0.5),
    "YAR": P("Yaren", 803, 1.5, "Moqua", kind="District (the seat of government)"),
    "ANE": P("Anetan", 795, 1.0),
    "NIB": P("Nibok", 724, 1.6),
    "ANA": P("Anabar", 565, 1.5),
    "EWA": P("Ewa", 537, 1.2),
    "BAI": P("Baiti", 523, 1.2, "Baitsi"),
    "ANB": P("Anibare", 373, 3.1),
    "UAB": P("Uaboe", 341, 0.8),
    "IJU": P("Ijuw", 276, 1.1, "Ijuh"),
}

FACTS = {
    "YAR": dict(demonym="Nauruan", dialect="Nauruan and English", dish="Coconut fish and fried rice", drink="Toddy (coconut sap)", landmark="The Parliament House and government offices",
                historic="Independent since 1968, the world's smallest republic", known="Yaren, where the government sits (Nauru has no official capital)", life="Nauru International Airport's runway"),
    "AIW": dict(known="Aiwo and the phosphate works", history="The phosphate mining that stripped the island's interior (Topside) from 1906", life="The cantilever jetty that loaded phosphate ships"),
    "DEN": dict(known="Denigomodu and the Location, the workers' settlement", life="The most crowded district"),
    "BUA": dict(known="Buada, the only district without a coast", reef="Buada Lagoon, a freshwater lake inland"),
    "ANB": dict(known="Anibare Bay, the best beach", reef="Anibare Bay's reef"),
    "MEN": dict(known="Meneng, the largest district", life="The Menen Hotel"),
    "BOE": dict(known="Boe, the smallest district", history="Japanese wartime guns on Command Ridge (1942–45) are nearby"),
    "ANE": dict(known="Anetan in the north", reef="The fringing reef of the north coast"),
    "ANA": dict(known="Anabar on the north-east coast"),
    "EWA": dict(known="Ewa in the north"),
    "BAI": dict(known="Baiti on the west coast"),
    "IJU": dict(known="Ijuw, the least populated district"),
    "NIB": dict(known="Nibok on the west coast"),
    "UAB": dict(known="Uaboe on the north-west coast"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
