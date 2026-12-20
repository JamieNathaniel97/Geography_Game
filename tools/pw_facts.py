"""Palau's 16 states (Palau_plan.md): the config for tools/build_country.py and the Learning card facts.
Ten on Babeldaob, Koror, Peleliu, Angaur and Kayangel, and the far southwest islands (Sonsorol and Hatohobei, 300–600 km away)
in a scaled-down inset. No capital games (`noCaps`): the state seats are small villages not reliably named in the sources.
Card fact fields: see tools/at_facts.py; the batch's three for every small Pacific state: reef (atoll, lagoon or reef), history
(World War II or nuclear history, or an ancient site), life (island life or the threat from the sea). Written from general
knowledge and the downloaded Wikipedia articles (tools/downloads/pw/wiki/); facts not found are left out.
Shapes: Natural Earth's 16 (public domain; geoBoundaries' PLW ADM1 agrees).
Names: English (the Palauan spellings).
Populations: the Bureau of Budget and Planning, the 2020 census (13 April; via citypopulation.de); they add up to 17,413 (the
census total, 17,614, also counts 173 people abroad and 28 of unknown residence). Areas: the same source.
Flags: all 16 from Commons. Ngiwal's (added 2026-12-20) is "Flag of Ngiwal.png" by Meeepmep, CC BY-SA 4.0, drawn from the
Palau government's state page; credited on the map (js/app.js) and in CREDITS.md.
"""

A3, A2 = "PLW", "PW"
WINDOW = (133.3, 6.75, 135.0, 8.3)
DETAIL = (134.0, 6.8, 134.8, 8.25)
POP_SOURCE, POP_YEAR, TOTAL = "Bureau of Budget and Planning, 2020 census", "2020", 17413
CONT = "Oceania"
SIMPLIFY, DECIMALS, DETAIL_TOL = 0.0003, 4, 0.0003   # (small, narrow states: finer lines)
INSETS = [dict(codes=["050", "370"], box=(130.9, 2.75, 132.4, 5.5), scale=0.22, to=(133.65, 7.35), part_box=True, pad=0.06)]
ISLES = [("010", (134.15, 6.905), 0.04), ("100", (134.72, 8.07), 0.05)]
CAP_LL = {}

K = "State"


def P(name, pop, area, *names, kind=K, **kw):
    return dict(name=name, names=[f"{name} State"] + list(names), capital="", capAlt=[], pop=pop, area=area, kind=kind, **kw)


PARTS = {
    "150": P("Koror", 11199, 65, "Oreor", kind="State (the old capital)"),
    "004": P("Airai", 2529, 44),
    "350": P("Peleliu", 470, 13, "Beliliou"),
    "214": P("Ngaraard", 396, 36),
    "218": P("Ngarchelong", 384, 41),
    "002": P("Aimeliik", 363, 52),
    "227": P("Ngeremlengui", 349, 47, "Ngaremlengui"),
    "226": P("Ngchesar", 319, 47),
    "212": P("Melekeok", 318, 28, kind="State (the capital)"),
    "228": P("Ngiwal", 312, 26),
    "224": P("Ngatpang", 289, 65),
    "222": P("Ngardmau", 238, 10),
    "010": P("Angaur", 114, 8, "Ngeaur"),
    "370": P("Sonsorol", 53, 3),
    "100": P("Kayangel", 41, 3, "Ngcheangel"),
    "050": P("Hatohobei", 39, 3, "Hatobohei", "Tobi"),
}

FACTS = {
    "150": dict(demonym="Palauan", dialect="Palauan and English (Sonsorolese and Tobian in the southwest)", dish="Taro and fish; fruit bat soup is a delicacy", drink="Red Rooster beer, brewed in Koror",
                landmark="The Belau National Museum", reef="The Rock Islands Southern Lagoon (UNESCO), with Jellyfish Lake", unesco="Rock Islands Southern Lagoon",
                historic="Independent since 1994, in free association with the United States", known="Koror, the largest town and the capital until 2006"),
    "212": dict(known="Melekeok, home of the capital, Ngerulmud, since 2006", landmark="The Capitol at Ngerulmud, modelled on Washington's"),
    "350": dict(known="Peleliu", history="The Battle of Peleliu (1944), among the costliest of the Pacific war", reef="Peleliu's reef walls"),
    "010": dict(known="Angaur", history="The Battle of Angaur (1944) and the old phosphate mines", life="The only place in Micronesia with wild macaques"),
    "218": dict(known="Ngarchelong at the north tip of Babeldaob", history="The Badrulchau stone monoliths, an ancient site"),
    "004": dict(known="Airai, with the airport and the Koror–Babeldaob Bridge", history="The Airai bai, a traditional men's meeting house over a century old"),
    "100": dict(known="Kayangel, the northernmost atoll", reef="Kayangel's lagoon and beaches"),
    "370": dict(known="Sonsorol, Fana, Pulo Anna and Merir, far to the south-west", life="Sonsorolese, a language of the Carolines"),
    "050": dict(known="Hatohobei (Tobi), the southernmost state, and Helen Reef", reef="Helen Reef, a remote marine reserve", life="Fewer than 40 people"),
    "214": dict(known="Ngaraard on Babeldaob's east coast"),
    "002": dict(known="Aimeliik on Babeldaob's west coast"),
    "227": dict(known="Ngeremlengui, the largest state on Babeldaob", reef="The Ngermeskang river, the longest"),
    "226": dict(known="Ngchesar on Babeldaob's east coast"),
    "228": dict(known="Ngiwal on Babeldaob's east coast"),
    "224": dict(known="Ngatpang and its mangrove bay"),
    "222": dict(known="Ngardmau and its waterfall, the highest in Palau", high="Mount Ngerchelchuus, 242 m, the highest point"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
