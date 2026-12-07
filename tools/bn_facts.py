"""Brunei's 4 districts (Brunei_plan.md): the config for tools/build_country.py and the Learning card facts.
Temburong is an exclave, cut off by Malaysia's Limbang (drawn; linked since 2020 by the Temburong Bridge).
Card fact fields: see tools/at_facts.py; Brunei's own three: mosque (mosque or palace), forest (rainforest), oil (oil or
water village). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/bn/wiki/); facts not
found are left out.
Shapes: Natural Earth's 4 (public domain; geoBoundaries' BRN ADM1 agrees).
Names: Malay (the English forms are the same); Malay in Jawi (Arabic script) on the cards.
Populations: the Department of Economic Planning and Statistics, the 2021 census (via citypopulation.de); they add up to
440,715, the census total. Areas: measured from the shapes. No games 5 and 6 (no flags).
"""

A3, A2 = "BRN", "BN"
WINDOW = (113.9, 4.0, 115.5, 5.1)     # Brunei and Sarawak around it, with room for a tall phone screen
DETAIL = (114.0, 4.0, 115.4, 5.1)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Department of Economic Planning and Statistics, 2021 census", "2021", 440715
FLAGS = "no-flags"
CONT = "Asia"
CAP_LL = {"Bandar Seri Begawan": [114.940, 4.890], "Kuala Belait": [114.183, 4.583], "Tutong": [114.651, 4.803], "Bangar": [115.073, 4.708]}

K = "District"


def P(name, seat, pop, area, jawi, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} District", f"Daerah {name}"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), jawi


_P = {
    "BM": P("Brunei-Muara", "Bandar Seri Begawan", 318530, 566, "داءيره بروني موارا", "Brunei Muara", "Brunei and Muara", capAlt=["BSB", "Bandar"]),
    "BE": P("Belait", "Kuala Belait", 65531, 2770, "داءيره بلايت"),
    "TU": P("Tutong", "Tutong", 47210, 1082, "داءيره توتوڠ"),
    "TE": P("Temburong", "Bangar", 9444, 1299, "داءيره تمبوروڠ"),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "BM": dict(demonym="Bruneian", dialect="Malay (Brunei Malay); English widely used", dish="Ambuyat (sago starch eaten with bamboo forks)", drink="Teh tarik and air batu campur",
               club="DPMM FC", landmark="The Sultan Omar Ali Saifuddien Mosque, above its lagoon", mosque="Istana Nurul Iman, the Sultan's palace, the largest residential palace in the world",
               oil="Kampong Ayer, the water village of stilt houses on the Brunei River", known="Bandar Seri Begawan, the capital", historic="A British protectorate until independence in 1984"),
    "BE": dict(known="Kuala Belait and Seria, the oil towns", oil="The Seria oil field (1929) and the Billionth Barrel Monument", company="Brunei Shell Petroleum"),
    "TU": dict(known="Tutong and its beaches", forest="Tasek Merimbun, Brunei's largest lake, in peat swamp forest"),
    "TE": dict(known="Bangar and the Temburong exclave, joined by the 30-km Temburong Bridge (2020)", forest="Ulu Temburong National Park, with its canopy walkway above the rainforest"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Malay (Jawi)"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
