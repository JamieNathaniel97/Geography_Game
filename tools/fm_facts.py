"""The Federated States of Micronesia's 4 states (Micronesia_plan.md): the config for tools/build_country.py and the Learning
card facts. Yap, Chuuk, Pohnpei and Kosrae, spread over 2,700 km of ocean; each state's main island (and some outer atolls) gets
an oval.
Card fact fields: see tools/at_facts.py; the batch's three for every small Pacific state: reef (atoll, lagoon or reef), history
(World War II or nuclear history, or an ancient site), life (island life or the threat from the sea). Written from general
knowledge and the downloaded Wikipedia articles (tools/downloads/fm/wiki/); facts not found are left out.
Shapes: Natural Earth's 4 (public domain; geoBoundaries' FSM ADM1 agrees).
Names: English.
Populations: the FSM Division of Statistics, the 2023 census (via citypopulation.de); they add up to 75,818 (the national
75,817 differs by rounding). Areas: the same source (hectares, as km²).
Games 5 and 6 use the 4 state flags (all on Commons).
"""

A3, A2 = "FSM", "FM"
WINDOW = (137.4, 0.4, 163.8, 10.6)
DETAIL = (137.8, 0.7, 163.4, 10.2)
POP_SOURCE, POP_YEAR, TOTAL = "FSM Division of Statistics, 2023 census", "2023", 75818
CONT = "Oceania"
DETAIL_LAND = "parts"
ISLES = [("YAP", (138.13, 9.52), 0.45), ("YAP", (139.75, 9.95), 0.35), ("TRK", (151.8, 7.4), 0.6), ("TRK", (149.6, 8.6), 0.35), ("PNI", (158.22, 6.88), 0.5),
         ("PNI", (154.78, 1.07), 0.3), ("PNI", (157.0, 3.85), 0.3), ("KSA", (162.97, 5.32), 0.4)]
CAP_LL = {"Colonia": [138.129, 9.514], "Weno": [151.860, 7.446], "Kolonia": [158.209, 6.964], "Tofol": [163.010, 5.326]}

K = "State"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} State"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "TRK": P("Chuuk", "Weno", 33885, 127.2, "Truk", capAlt=["Moen"]),
    "PNI": P("Pohnpei", "Kolonia", 26102, 345.2, "Ponape"),
    "YAP": P("Yap", "Colonia", 10739, 118.9, "Wa'ab"),
    "KSA": P("Kosrae", "Tofol", 5092, 109.6, "Kusaie", capAlt=["Lelu"]),
}

FACTS = {
    "PNI": dict(demonym="Micronesian", dialect="English (official); Pohnpeian, Chuukese, Yapese, Kosraean and others", dish="Breadfruit, taro and fish", drink="Sakau (kava), Pohnpei's ceremonial drink",
                landmark="The capitol at Palikir, the national capital", history="Nan Madol, a city of basalt islets built from about 1180 (UNESCO)", unesco="Nan Madol",
                historic="Independent in 1986, in free association with the United States", known="Kolonia and Palikir, the national capital, on Pohnpei", reef="Ant and Pakin atolls"),
    "TRK": dict(known="Weno and the Chuuk lagoon, the most populous state", history="Truk Lagoon, the Japanese naval base sunk in Operation Hailstone (1944): a famous wreck dive",
                reef="The lagoon's sunken fleet, over 50 ships", life="The outer islands' traditional navigators"),
    "YAP": dict(known="Colonia on Yap and the outer islands as far as Satawal", life="Rai stones, giant stone money discs quarried in Palau", reef="Manta rays in Yap's channels",
                history="Yap Day and traditional dress"),
    "KSA": dict(known="Tofol and Lelu on Kosrae, the 'Island of the Sleeping Lady'", history="The Lelu ruins, a basalt city of the 14th–19th centuries", reef="Kosrae's fringing reefs"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
