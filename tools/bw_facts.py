"""Botswana's 10 districts (Botswana_plan.md): the config for tools/build_country.py and the Learning card facts. The town and
city councils are left in their districts (Gaborone and Lobatse in South-East, Francistown in North-East, Selebi-Phikwe,
Orapa and Sowa in Central, Jwaneng in Southern), as the plan says.
Card fact fields: see tools/at_facts.py; Botswana's own three: nature (delta, pan or desert), group (main group), trade
(diamonds or cattle). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/bw/wiki/); facts
not found are left out.
Shapes: geoBoundaries BWA ADM2 (RCMRD, public domain), the 25 sub-districts grouped into the 10 (Natural Earth lacks Chobe;
geoBoundaries' ADM1 is CC BY-SA, not used); the towns the sub-districts leave out are given to the district they touch most
when fitted to Natural Earth's outline (FILL_A3).
Names: English; Setswana names where they differ.
Populations: Statistics Botswana, the 2022 census (the districts and towns tables in "Districts of Botswana"), each town
added to its district; they add up to 2,359,609. Areas: the districts table. No games 5 and 6 (no flags).
"""

A3, A2 = "BWA", "BW"
WINDOW = (19.0, -27.6, 30.0, -17.0)   # Botswana and its neighbours, with room for a tall phone screen
DETAIL = (19.9, -26.9, 29.4, -17.7)   # where the high-resolution shoreline (the Okavango, the pans) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Botswana, 2022 census", "2022", 2359609
LANDLOCKED = True
FLAGS = "no-flags"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/BWA_ADM2.geojson", name="shapeName", groups={
    "CE": ["Bobonong", "Lethlakane", "Machaneng", "Mahalapye", "Palapye", "Serowe", "Tuli", "Tutume"], "CH": ["Chobe"], "GH": ["Ghanzi"],
    "KG": ["Gemsbok", "Hukunsti", "Tshabong"], "KL": ["Kgatleng"], "KW": ["Kweneng North", "Kweneng South"], "NE": ["Masungu"],
    "NW": ["Ngamiland East", "Ngamiland West"], "SE": ["Gaborone", "South East"], "SO": ["Barolong", "Ngwaketse Central", "Ngwaketse North", "Ngwaketse South"]})
CAP_LL = {"Serowe": [26.711, -22.388], "Kasane": [25.150, -17.817], "Ghanzi": [21.783, -21.700], "Tsabong": [22.400, -26.017], "Mochudi": [26.150, -24.383],
          "Molepolole": [25.495, -24.407], "Masunga": [27.448, -20.624], "Maun": [23.416, -19.983], "Ramotswa": [25.870, -24.871], "Kanye": [25.332, -24.982]}

K = "District"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} District"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "CE": P("Central", "Serowe", 652085 + 42488 + 8648 + 2914, 147730, "Central District"),
    "SE": P("South-East", "Ramotswa", 111440 + 246325 + 29772, 1780, "South East", "Southeast", notTypo=["North-East"]),
    "KW": P("Kweneng", "Molepolole", 387983, 31100),
    "SO": P("Southern", "Kanye", 221928 + 18784, 28470, "Southern District"),
    "NW": P("North-West", "Maun", 198436, 109130, "North West", "Northwest", "Ngamiland", notTypo=["North-East"]),
    "NE": P("North-East", "Masunga", 69352 + 103417, 5120, "North East", "Northeast", notTypo=["North-West", "South-East"]),
    "KL": P("Kgatleng", "Mochudi", 121882, 7960),
    "KG": P("Kgalagadi", "Tsabong", 58857, 105200, capAlt=["Tshabong"]),
    "GH": P("Ghanzi", "Ghanzi", 56555, 117910),
    "CH": P("Chobe", "Kasane", 28743, 20800),
}

FACTS = {
    "SE": dict(demonym="Motswana (plural Batswana)", dialect="Setswana and English", dish="Seswaa (pounded beef) with pap", drink="Chibuku (sorghum beer) and ginger beer",
               club="Township Rollers and Gaborone United", landmark="The Three Dikgosi Monument in Gaborone", known="Ramotswa, and Gaborone, the capital, with Lobatse",
               company="Debswana (diamonds) and Botswana Railways", group="Tswana (Balete and Batlokwa), with every group"),
    "CE": dict(nature="The Makgadikgadi Pans, among the largest salt flats on Earth", known="Serowe, the Bangwato capital, and Palapye",
               person="Seretse Khama, the first president, born at Serowe", wonder="The Khama Rhino Sanctuary", group="Tswana (Bangwato) and Kalanga",
               trade="Diamonds at Orapa and Letlhakane, and copper-nickel at Selebi-Phikwe"),
    "NW": dict(unesco="Okavango Delta; Tsodilo", nature="The Okavango Delta, the world's largest inland delta", known="Maun, the gateway to the Okavango",
               group="Tswana (Batawana), Bayei and Hambukushu", trade="Cattle and safari tourism"),
    "CH": dict(wonder="Chobe National Park's elephant herds", known="Kasane, near Kazungula, where four countries almost meet", nature="The Chobe river and its floodplains",
               group="Basubiya"),
    "GH": dict(nature="The Central Kalahari Game Reserve", known="Ghanzi, the cattle town of the Kalahari", group="San (Basarwa) and Bakgalagadi", trade="Cattle ranching"),
    "KG": dict(nature="The red dunes of the Kgalagadi Transfrontier Park", known="Tsabong and the southern Kalahari", group="Bakgalagadi and San"),
    "KW": dict(known="Molepolole, one of the largest villages in Africa", historic="Livingstone's mission at Kolobeng (1847)", group="Tswana (Bakwena)"),
    "KL": dict(known="Mochudi, the Bakgatla capital", group="Tswana (Bakgatla)", trade="Cattle"),
    "SO": dict(known="Kanye, the Bangwaketse capital", group="Tswana (Bangwaketse and Barolong)", trade="Diamonds at Jwaneng, the world's richest diamond mine by value"),
    "NE": dict(known="Masunga, and Francistown, the second city", group="Kalanga", trade="Gold, mined in the Tati district since the 1860s"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
