"""Vanuatu's 6 provinces (Vanuatu_plan.md): the config for tools/build_country.py and the Learning card facts.
Named from their islands' initials (Torba: Torres and Banks; Sanma: Santo and Malo; Penama: Pentecost, Ambae, Maewo; Malampa:
Malakula, Ambrym, Paama; Shefa: the Shepherds and Efate; Tafea: Tanna, Aniwa, Futuna, Erromango, Aneityum). The window
reaches Matthew and Hunter islands (held by France's New Caledonia, claimed by Vanuatu), drawn by the disputes layer with their
card.
Card fact fields: see tools/at_facts.py; Vanuatu's own three: volcano, kastom (custom or ceremony), dive (beach, reef or dive
site). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/vu/wiki/); facts not found are
left out.
Shapes: Natural Earth's 6 (public domain; geoBoundaries' VUT ADM1 agrees).
Names: English, with the French and Bislama where they differ.
Populations: the Vanuatu National Statistics Office, the 2020 census (16 November; via citypopulation.de); they add up to
300,021 (the census total, 300,019, differs by 2 on the page itself). Areas: measured from the shapes.
Games 5 and 6 use the 6 province flags (all on Commons).
"""

A3, A2 = "VUT", "VU"
WINDOW = (165.6, -22.9, 172.5, -12.8)   # Torres to Aneityum, and Matthew and Hunter to the east
DETAIL = (166.4, -20.4, 170.4, -13.0)
POP_SOURCE, POP_YEAR, TOTAL = "Vanuatu National Statistics Office, 2020 census", "2020", 300021
CONT = "Oceania"
CAP_LL = {"Sola": [167.548, -13.870], "Luganville": [167.168, -15.512], "Saratamata": [167.980, -15.290], "Lakatoro": [167.408, -16.108], "Port Vila": [168.321, -17.734],
          "Isangel": [169.272, -19.540]}

K = "Province"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Province", f"Province de {name}"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "SEE": P("Shefa", "Port Vila", 103987, 1464),
    "SAM": P("Sanma", "Luganville", 60884, 4328),
    "TAE": P("Tafea", "Isangel", 45714, 1627),
    "MAP": P("Malampa", "Lakatoro", 42499, 2852),
    "PAM": P("Penama", "Saratamata", 35607, 1214),
    "TOB": P("Torba", "Sola", 11330, 812),
}

FACTS = {
    "SEE": dict(demonym="Ni-Vanuatu", dialect="Bislama, English and French (all official); over 100 local languages", dish="Lap lap (grated root vegetables baked in banana leaves)", drink="Kava, drunk at nakamals at dusk",
                club="Amicale FC and Galaxy FC", landmark="The Port Vila market and the National Museum", historic="The Anglo-French Condominium of the New Hebrides until independence in 1980",
                known="Port Vila, the capital, on Efate", dive="The Mele Cascades and Hideaway Island's underwater post office", unesco="Chief Roi Mata's Domain (UNESCO)"),
    "TAE": dict(known="Tanna and the southern islands", volcano="Mount Yasur, one of the most accessible active volcanoes", kastom="The John Frum cargo cult and kastom villages of Tanna",
                dive="Aneityum's Mystery Island"),
    "PAM": dict(known="Pentecost, Ambae and Maewo", kastom="The Nagol land dive of Pentecost, the forerunner of bungee jumping", volcano="Ambae's Manaro Voui, which forced the island's evacuation in 2018"),
    "MAP": dict(known="Malakula, Ambrym and Paama", volcano="Ambrym's lava lakes, Marum and Benbow", kastom="The Small Nambas and Big Nambas of Malakula, and Ambrym's rom dance"),
    "SAM": dict(known="Luganville on Espiritu Santo, the largest island", dive="The SS President Coolidge wreck and Million Dollar Point, where the US dumped equipment in 1946", high="Mount Tabwemasana, 1,879 m",
                historic="A major US base in the Second World War"),
    "TOB": dict(known="The Torres and Banks islands, the far north", volcano="Gaua's Mount Garet and its crater lake", kastom="The water music of the Banks islands' women"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
