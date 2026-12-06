"""Lesotho's 10 districts (Lesotho_plan.md): the config for tools/build_country.py and the Learning card facts. South Africa
surrounds it (South Africa's map has it as an enclave).
Card fact fields: see tools/at_facts.py; Lesotho's own three: mountain (mountain, pass or waterfall), heritage (Basotho
heritage), water (water or wool). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ls/wiki/); facts not found are left out.
Shapes: Natural Earth's 10 (public domain; geoBoundaries' agree).
Names: English; Sesotho on the cards.
Populations and areas: the Bureau of Statistics, the 2016 census (the districts table in "Districts of Lesotho"); they add
up to 2,007,201. No games 5 and 6 (no flags).
"""

A3, A2 = "LSO", "LS"
WINDOW = (26.4, -31.2, 29.8, -28.0)   # Lesotho and South Africa round it, with room for a tall phone screen
DETAIL = (26.9, -30.8, 29.6, -28.5)   # where the high-resolution shoreline (rivers and dams) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Bureau of Statistics, 2016 census", "2016", 2007201
LANDLOCKED = True
FLAGS = "no-flags"
CAP_LL = {"Teyateyaneng": [27.749, -29.147], "Butha-Buthe": [28.250, -28.767], "Hlotse": [28.047, -28.878], "Mafeteng": [27.237, -29.823], "Maseru": [27.483, -29.317],
          "Mohale's Hoek": [27.477, -30.151], "Mokhotlong": [29.067, -29.289], "Qacha's Nek": [28.683, -30.117], "Moyeni": [27.700, -30.400], "Thaba-Tseka": [28.608, -29.522]}

K = "District"


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} District"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), local


_P = {
    "A": P("Maseru", "Maseru", 519186, 4279, "Setereke sa Maseru"),
    "B": P("Butha-Buthe", "Butha-Buthe", 118242, 1767, "Setereke sa Botha-Bothe", "Botha-Bothe", "Butha Buthe", capAlt=["Botha-Bothe"]),
    "C": P("Leribe", "Hlotse", 337521, 2828, "Setereke sa Leribe", capAlt=["Leribe"]),
    "D": P("Berea", "Teyateyaneng", 262616, 2222, "Setereke sa Berea", capAlt=["TY"]),
    "E": P("Mafeteng", "Mafeteng", 178222, 2119, "Setereke sa Mafeteng"),
    "F": P("Mohale's Hoek", "Mohale's Hoek", 165590, 3530, "Setereke sa Mohale's Hoek", "Mohales Hoek", capAlt=["Mohales Hoek"]),
    "G": P("Quthing", "Moyeni", 115469, 2916, "Setereke sa Quthing", capAlt=["Quthing"]),
    "H": P("Qacha's Nek", "Qacha's Nek", 74566, 2349, "Setereke sa Qacha's Nek", "Qachas Nek", capAlt=["Qachas Nek"]),
    "J": P("Mokhotlong", "Mokhotlong", 100442, 4075, "Setereke sa Mokhotlong"),
    "K": P("Thaba-Tseka", "Thaba-Tseka", 135347, 4270, "Setereke sa Thaba-Tseka", "Thaba Tseka", capAlt=["Thaba Tseka"]),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "A": dict(demonym="Mosotho (plural Basotho)", dialect="Sesotho and English", dish="Papa (maize porridge) with moroho (greens)", drink="Maluti beer and joala (sorghum beer)",
              club="Matlama FC", landmark="The Basotho Hat building in Maseru", known="Maseru, the capital, on the Caledon", river="Caledon (Mohokare)",
              heritage="Thaba Bosiu, Moshoeshoe I's mountain fortress and the birthplace of the Basotho nation (1824)",
              mountain="The Maletsunyane Falls at Semonkong, a single drop of about 190 m"),
    "J": dict(high="Thabana Ntlenyana (3,482 m), the highest point in southern Africa", mountain="Sani Pass, the road down the Drakensberg to South Africa",
              known="Mokhotlong, the mountain district", water="The sources of the Orange (Senqu)"),
    "B": dict(known="Butha-Buthe and the Afriski slopes", mountain="The Maloti mountains", water="The Muela hydropower station of the Lesotho Highlands Water Project"),
    "C": dict(known="Hlotse and Maputsoe, the textile town", wonder="Dinosaur footprints at Subeng"),
    "K": dict(known="Thaba-Tseka and the Katse Dam", mountain="The Maloti mountains", water="Katse Dam, which sends water to Gauteng"),
    "D": dict(known="Teyateyaneng, the weaving and craft town", heritage="Mohair tapestries woven at Teyateyaneng", water="Mohair and wool"),
    "E": dict(known="Mafeteng, on the western lowlands", club="Bantu FC"),
    "F": dict(known="Mohale's Hoek, named after Mohale, Moshoeshoe's brother", water="Wool and mohair from the mountain sheep and goats"),
    "G": dict(known="Moyeni (Quthing town) and its dinosaur footprints", heritage="San rock art at Masitise", river="Orange (Senqu)"),
    "H": dict(known="Qacha's Nek, on the South African border", unesco="Maloti-Drakensberg Park (Sehlabathebe National Park)", wonder="Sehlabathebe National Park's rock pools and arches"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
