"""Zimbabwe's 8 provinces and the cities of Harare and Bulawayo (Zimbabwe_plan.md): the config for tools/build_country.py and
the Learning card facts. Victoria Falls and Lake Kariba are shared with Zambia.
Card fact fields: see tools/at_facts.py; Zimbabwe's own three: site (ancient site), lang (main language), mining (mining or
farming). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/zw/wiki/); facts not found
are left out.
Shapes: geoBoundaries ZWE ADM1 (CC BY 3.0 IGO, ZimStat: credited), the 10; fitted to Natural Earth's outline (FILL_A3).
Names: English, with Shona and Ndebele on the cards where found.
Populations and areas: ZimStat, the 2022 census (the provinces' table in "Provinces of Zimbabwe"); they add up to 15,178,957,
22 short of the national total, 15,178,979 (TOTAL_TOL). No games 5 and 6 (the provinces have no flags).
"""

A3, A2 = "ZWE", "ZW"
WINDOW = (23.5, -25.0, 35.0, -13.0)   # Zimbabwe and its neighbours, with room for a tall phone screen
DETAIL = (25.2, -22.5, 33.1, -15.6)   # where the high-resolution shoreline (Lake Kariba) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "ZimStat, 2022 census", "2022", 15178979
TOTAL_TOL = 22
LANDLOCKED = True
FLAGS = "no-flags"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/ZWE_ADM1.geojson", name="shapeName", groups={
    "BU": ["Bulawayo"], "HA": ["Harare"], "MA": ["Manicaland"], "MC": ["Mashonaland Central"], "ME": ["Mashonaland East"], "MW": ["Mashonaland West"],
    "MV": ["Masvingo"], "MN": ["Matabeleland North"], "MS": ["Matabeleland South"], "MI": ["Midlands"]})
CAP_LL = {"Harare": [31.053, -17.829], "Bulawayo": [28.583, -20.150], "Mutare": [32.670, -18.971], "Bindura": [31.330, -17.302], "Marondera": [31.551, -18.185],
          "Chinhoyi": [30.200, -17.367], "Masvingo": [30.833, -20.067], "Lupane": [27.808, -18.931], "Gwanda": [29.000, -20.933], "Gweru": [29.817, -19.450]}

K = "Province"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Province"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


C = "City with provincial status"
PARTS = {
    "HA": dict(name="Harare", names=["Harare Province", "Salisbury"], capital="Harare", capAlt=["Salisbury"], pop=2427231, area=872, kind=f"{C} (the capital)",
               notTypo=["Mashonaland East"]),
    "BU": dict(name="Bulawayo", names=["Bulawayo Province", "Bulawayo City"], capital="Bulawayo", pop=665952, area=900, kind=C),
    "MA": P("Manicaland", "Mutare", 2037703, 36459),
    "MC": P("Mashonaland Central", "Bindura", 1384891, 28347, notTypo=["Mashonaland East", "Mashonaland West"]),
    "ME": P("Mashonaland East", "Marondera", 1731173, 32230, notTypo=["Mashonaland Central", "Mashonaland West"]),
    "MW": P("Mashonaland West", "Chinhoyi", 1893584, 57441, notTypo=["Mashonaland Central", "Mashonaland East"]),
    "MV": P("Masvingo", "Masvingo", 1638528, 56566),
    "MN": P("Matabeleland North", "Lupane", 827645, 75025, notTypo=["Matabeleland South"]),
    "MS": P("Matabeleland South", "Gwanda", 760345, 54172, notTypo=["Matabeleland North"]),
    "MI": P("Midlands", "Gweru", 1811905, 49166),
}

FACTS = {
    "HA": dict(demonym="Zimbabwean", dish="Sadza (maize porridge) with nyama (meat) and muriwo (greens)", drink="Mazoe orange crush and Zambezi lager",
               festival="HIFA, the Harare International Festival of the Arts", club="Dynamos and CAPS United", landmark="The National Heroes' Acre and the Eastgate Centre",
               historic="Founded as Fort Salisbury (1890); renamed Harare in 1982", known="The capital, its jacaranda-lined avenues and Mbare market", company="Econet Wireless and Delta Corporation",
               lang="Shona", mining="Tobacco auctions, the world's biggest, at the Harare floors"),
    "BU": dict(landmark="Bulawayo's colonial city centre and the Natural History Museum", historic="Founded by King Lobengula as his royal town (1870s)", known="The second city, 'the City of Kings', and its railways",
               club="Highlanders FC", company="National Railways of Zimbabwe", lang="Ndebele", site="Khami Ruins (on the edge of the city)"),
    "MV": dict(landmark="Great Zimbabwe, the stone city that gave the country its name", unesco="Great Zimbabwe National Monument", historic="Great Zimbabwe, capital of a trading kingdom (11th-15th centuries)",
               wonder="Lake Mutirikwi and Gonarezhou National Park", known="Great Zimbabwe, Gonarezhou and the lowveld's sugar", lang="Shona (Karanga)", site="Great Zimbabwe",
               mining="Sugar cane at Chiredzi and Triangle", city="Masvingo"),
    "MN": dict(wonder="Victoria Falls and Hwange National Park", landmark="Victoria Falls and its bridge", unesco="Mosi-oa-Tunya / Victoria Falls (shared with Zambia)",
               known="Victoria Falls, Hwange's elephants and Lake Kariba's west", lang="Ndebele and Tonga", site="Victoria Falls' Mosi-oa-Tunya", mining="Hwange's coal"),
    "MS": dict(wonder="The Matobo Hills' granite boulders", unesco="Matobo Hills (with rock art and Cecil Rhodes's grave)", known="The Matobo Hills, Gwanda and gold mines", lang="Ndebele, Kalanga and Venda",
               site="The Matobo Hills' rock paintings", mining="Gold"),
    "MI": dict(known="Gweru, Kwekwe's gold and the Great Dyke's chrome and platinum", lang="Shona and Ndebele", mining="Gold (Kwekwe), chrome and platinum on the Great Dyke"),
    "MA": dict(high="Mount Nyangani (2,592 m), Zimbabwe's highest", wonder="The Eastern Highlands: Nyanga, Bvumba and Chimanimani", known="Mutare, the Eastern Highlands' tea, coffee and forests, and the Marange diamonds",
               lang="Shona (Manyika, Ndau)", mining="Diamonds at Marange, and tea and coffee in the highlands", site="Ziwa ruins in Nyanga"),
    "MC": dict(known="Bindura, tobacco and the Mavuradonha mountains", lang="Shona (Korekore)", mining="Tobacco, gold and the Great Dyke's platinum"),
    "ME": dict(known="Marondera, farms and the Imire wildlife reserve", lang="Shona (Zezuru)", mining="Tobacco and horticulture", site="Domboshava's rock paintings"),
    "MW": dict(wonder="Lake Kariba and Mana Pools National Park", unesco="Mana Pools National Park and the Sapi and Chewore safari areas", known="Kariba's dam and lake, Mana Pools and Chinhoyi Caves",
               lang="Shona", mining="Platinum (Ngezi) and tobacco", site="Chinhoyi Caves' blue pool"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
