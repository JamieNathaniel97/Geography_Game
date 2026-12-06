"""Eswatini's 4 regions (Eswatini_plan.md): the config for tools/build_country.py and the Learning card facts. Few parts (as
Togo's and Uganda's, accepted by the user).
Card fact fields: see tools/at_facts.py; Eswatini's own three: ceremony, reserve (nature reserve), crop (sugar or forestry).
Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/sz/wiki/); facts not found are left out.
Shapes: Natural Earth's 4 (public domain; geoBoundaries' are ODbL, the same lines).
Names: English and siSwati.
Populations: the Central Statistical Office, the 2017 census (the last; via Wikidata); they add up to 1,093,238. (The regions
table's "2023" figures cite the 2017 census but don't match it: not used.) Areas: the regions table. No games 5 and 6.
"""

A3, A2 = "SWZ", "SZ"
WINDOW = (30.3, -27.8, 32.6, -25.3)   # Eswatini and its neighbours, with room for a tall phone screen
DETAIL = (30.7, -27.4, 32.2, -25.7)   # where the high-resolution shoreline (rivers and dams) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Central Statistical Office, 2017 census", "2017", 1093238
LANDLOCKED = True
FLAGS = "no-flags"
CAP_LL = {"Mbabane": [31.137, -26.317], "Manzini": [31.380, -26.495], "Siteki": [31.950, -26.450], "Nhlangano": [31.200, -27.117]}

K = "Region"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Region"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "HH": P("Hhohho", "Mbabane", 320651, 3625),
    "MA": P("Manzini", "Manzini", 355945, 4094),
    "LU": P("Lubombo", "Siteki", 212531, 5849, "Lebombo"),
    "SH": P("Shiselweni", "Nhlangano", 204111, 3787),
}

FACTS = {
    "HH": dict(demonym="Swazi (liSwati)", dialect="siSwati and English", dish="Sishwala (maize porridge) with meat stew", drink="Umcombotsi (sorghum beer) and marula beer",
               club="Mbabane Swallows and Mbabane Highlanders", landmark="Sibebe Rock, one of the world's largest granite domes", high="Emlembe (1,862 m), Eswatini's highest",
               festival="Incwala, the kingship ceremony (December–January)", known="Mbabane, the administrative capital, and Lobamba, the royal and legislative capital",
               ceremony="Umhlanga, the reed dance, at the royal village of Ludzidzini", reserve="Malolotja Nature Reserve", crop="Pine plantations round Piggs Peak"),
    "MA": dict(known="Manzini, the biggest town, and the factories of Matsapha", historic="The Ezulwini Valley, between the two capitals"),
    "LU": dict(known="Siteki and the lowveld", reserve="Hlane Royal National Park and Mlawula Nature Reserve", crop="Sugar cane round Big Bend and Mhlume"),
    "SH": dict(known="Nhlangano and the south", historic="Shiselweni, the first home of the Swazi kingdom (18th century)"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
