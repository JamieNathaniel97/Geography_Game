"""Laos's 17 provinces and Vientiane Prefecture (Laos_plan.md): the config for tools/build_country.py and the Learning card
facts. 18 parts (Xaisomboun re-made in 2013). Unexploded bombs (Laos is the most bombed country per head): a plain line on
Xiangkhouang's card.
Card fact fields: see tools/at_facts.py; Laos's own three: temple (temple or stupa), river (river or waterfall), ethnic
(main ethnic group). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/la/wiki/);
facts not found are left out.
Shapes: geoBoundaries LAO ADM1 (OpenStreetMap-derived, ODbL: credited), the only source with Xaisomboun; fitted to Natural
Earth's outline (FILL_A3).
Names: English with the other romanisations (Xayabury / Sainyabuli, Xiengkhouang, Bolikhamsai...); Lao script on the cards
(a new font subset, fonts/gq-lao.woff).
Populations and areas: the Lao Statistics Bureau's mid-2023 estimates (the provinces' table in "Provinces of Laos"); they
add up to 7,543,900. No games 5 and 6 (the provinces have no flags).
"""

A3, A2 = "LAO", "LA"
WINDOW = (97.0, 12.0, 111.0, 24.5)    # Laos and its neighbours, with room for a tall phone screen
DETAIL = (100.0, 13.8, 107.7, 22.6)   # where the high-resolution shoreline (the Mekong, Nam Ngum) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Lao Statistics Bureau, mid-2023 estimates", "2023", 7543900
LANDLOCKED = True
FLAGS = "no-flags"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/LAO_ADM1.geojson", name="shapeName", groups={
    "AT": ["Attapeu"], "BK": ["Bokeo"], "BL": ["Bolikhamsai"], "CH": ["Champasak"], "HO": ["Houaphan"], "KH": ["Khammouane"], "LM": ["Luang Namtha"],
    "LP": ["Luang Prabang"], "OU": ["Oudomxay"], "PH": ["Phongsaly"], "SL": ["Salavan"], "SV": ["Savannakhet"], "VI": ["Vientiane"], "VT": ["Vientiane Capital"],
    "XA": ["Xaignabouli"], "XE": ["Xekong"], "XS": ["Xaisomboun"], "XI": ["Xiangkhouang"]})
CAP_LL = {"Samakkhixay": [106.833, 14.808], "Houayxay": [100.417, 20.267], "Pakxan": [103.659, 18.395], "Pakse": [105.783, 15.117], "Xam Neua": [104.050, 20.417],
          "Thakhek": [104.817, 17.400], "Luang Namtha": [101.400, 20.950], "Luang Prabang": [102.135, 19.886], "Xay": [101.983, 20.700], "Phongsaly": [102.100, 21.683],
          "Salavan": [106.417, 15.717], "Kaysone Phomvihane": [104.750, 16.550], "Phonhong": [102.410, 18.490], "Vientiane": [102.600, 17.967],
          "Xayabury": [101.750, 19.250], "Lamam": [106.717, 15.333], "Anouvong": [102.950, 18.900], "Phonsavan": [103.200, 19.450]}

K = "Province"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Province", f"Khoueng {name}"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "VT": dict(name="Vientiane Prefecture", names=["Vientiane Capital", "Vientiane City", "Nakhonluang Vientiane", "Kampheng Nakhon Vientiane"], capital="Vientiane",
               capAlt=["Viangchan"], pop=1009300, area=3920, kind="Prefecture (the capital)", notTypo=["Vientiane Province"]),
    "VI": dict(name="Vientiane Province", names=["Khoueng Vientiane", "Vientiane (province)"], capital="Phonhong", capAlt=["Phon Hong"], pop=479400, area=15610,
               kind=K, notTypo=["Vientiane Prefecture"]),
    "AT": P("Attapeu", "Samakkhixay", 167000, 10320, "Attapu", capAlt=["Attapeu"]),
    "BK": P("Bokeo", "Houayxay", 213300, 6196, capAlt=["Huay Xai", "Ban Houayxay"]),
    "BL": P("Bolikhamsai", "Pakxan", 330700, 14863, "Bolikhamxai", "Borikhamxay", capAlt=["Paksan"]),
    "CH": P("Champasak", "Pakse", 781200, 15415, "Champassak", capAlt=["Pakxe"]),
    "HO": P("Houaphanh", "Xam Neua", 317100, 16500, "Houaphan", "Hua Phan", capAlt=["Sam Neua"]),
    "KH": P("Khammouane", "Thakhek", 451300, 16315, "Khammuan", capAlt=["Thakhaek"]),
    "LM": P("Luang Namtha", "Luang Namtha", 208900, 9325, capAlt=["Namtha"]),
    "LP": P("Luang Prabang", "Luang Prabang", 477700, 16875, "Louangphabang"),
    "OU": P("Oudomxay", "Xay", 360800, 15370, "Oudomxai", "Udomxay", capAlt=["Muang Xay"]),
    "PH": P("Phongsaly", "Phongsaly", 197600, 16270, "Phongsali"),
    "SL": P("Salavan", "Salavan", 464800, 10691, "Saravane"),
    "SV": P("Savannakhet", "Kaysone Phomvihane", 1117500, 21774, capAlt=["Savannakhet"]),
    "XA": P("Sainyabuli", "Xayabury", 439400, 16389, "Xayabury", "Xaignabouli", "Sayaboury", capAlt=["Sainyabuli", "Xaignabouli"]),
    "XE": P("Sekong", "Lamam", 136700, 7665, "Xekong", capAlt=["Sekong"]),
    "XS": P("Xaisomboun", "Anouvong", 116800, 8551, "Saysomboun", capAlt=["Long Chaeng"]),
    "XI": P("Xiangkhouang", "Phonsavan", 274400, 14751, "Xiengkhouang", "Xieng Khouang"),
}
LOC = {"VT": "ນະຄອນຫຼວງວຽງຈັນ", "VI": "ແຂວງວຽງຈັນ", "AT": "ແຂວງອັດຕະປື", "BK": "ແຂວງບໍ່ແກ້ວ", "BL": "ແຂວງບໍລິຄຳໄຊ", "CH": "ແຂວງຈຳປາສັກ", "HO": "ແຂວງຫົວພັນ",
       "KH": "ແຂວງຄຳມ່ວນ", "LM": "ແຂວງຫຼວງນໍ້າທາ", "LP": "ແຂວງຫຼວງພະບາງ", "OU": "ແຂວງອຸດົມໄຊ", "PH": "ແຂວງຜົ້ງສາລີ", "SL": "ແຂວງສາລະວັນ", "SV": "ແຂວງສະຫວັນນະເຂດ",
       "XA": "ແຂວງໄຊຍະບູລີ", "XE": "ແຂວງເຊກອງ", "XS": "ແຂວງໄຊສົມບູນ", "XI": "ແຂວງຊຽງຂວາງ"}

FACTS = {
    "VT": dict(demonym="Lao", dish="Larb (minced meat salad), sticky rice and tam mak hoong (papaya salad)", drink="Beerlao and lao-lao rice whisky",
               festival="Boun That Luang (November) and Pi Mai, the Lao New Year (April)", club="Ezra FC and Young Elephants", landmark="Pha That Luang, Patuxai and the Buddha Park",
               historic="Vientiane, capital of the Lan Xang kingdom from 1563", known="The quiet capital on the Mekong", company="Lao Brewery (Beerlao) and Électricité du Laos",
               temple="Pha That Luang, the golden stupa and national symbol", river="The Mekong, across from Thailand (the Friendship Bridge)", ethnic="Lao"),
    "LP": dict(landmark="Wat Xieng Thong and the morning alms-giving", unesco="Town of Luang Prabang", historic="Luang Prabang, the royal capital of Lan Xang and of the kingdom until 1975",
               known="Luang Prabang's temples and saffron-robed monks, and the Kuang Si falls", temple="Wat Xieng Thong (1560)", river="The Mekong and the Kuang Si waterfalls",
               ethnic="Lao, Khmu and Hmong"),
    "XI": dict(landmark="The Plain of Jars", unesco="Megalithic Jar Sites in Xiengkhuang – Plain of Jars", historic="The Plain of Jars, over 2,000 stone jars made 1,500-2,500 years ago",
               known="The Plain of Jars and the bombing of the 'Secret War' (1964-1973): unexploded bombs still lie in the fields", temple="Muang Khoun's ruined Wat Phia Wat",
               river="The Nam Ngum's upper reaches", ethnic="Hmong, Lao and Khmu"),
    "CH": dict(landmark="Vat Phou, a pre-Angkorian Khmer temple", unesco="Vat Phou and Associated Ancient Settlements", known="Vat Phou, the 4,000 Islands and Khone Phapheng",
               temple="Vat Phou", river="Khone Phapheng, the largest waterfall in Southeast Asia by volume, and the Si Phan Don ('4,000 Islands')", ethnic="Lao",
               wonder="Irrawaddy dolphins near the Cambodian border", city="Pakse"),
    "SV": dict(known="The most populous province, Savannakhet's colonial quarter and the bridge to Thailand", temple="That Inghang stupa", river="The Mekong",
               ethnic="Lao, Phu Thai and Katang", city="Savannakhet", person="Kaysone Phomvihane (Lao revolutionary leader, born here)"),
    "KH": dict(wonder="The Kong Lor cave, a 7 km river cave", known="Thakhek's 'Loop' road through karst hills and Kong Lor", temple="That Sikhottabong", river="The Nam Hinboun through Kong Lor", ethnic="Lao"),
    "VI": dict(wonder="Vang Vieng's karst hills", known="Vang Vieng, the Nam Ngum reservoir and the high-speed railway to China", river="The Nam Song and the Nam Ngum dam", ethnic="Lao and Khmu"),
    "BL": dict(known="The Annamite range and Nakai-Nam Theun's forests", river="The Nam Kading", ethnic="Lao"),
    "HO": dict(landmark="The Vieng Xay caves, the Pathet Lao's wartime headquarters", known="The Vieng Xay caves and the remote northeast", ethnic="Hmong, Lao and Tai Daeng"),
    "LM": dict(wonder="Nam Ha National Protected Area", known="Trekking in Nam Ha and the Boten border town with China", ethnic="Akha, Khmu and Tai Lue"),
    "OU": dict(known="Muang Xay, the northern crossroads", temple="Phou That stupa", ethnic="Khmu"),
    "PH": dict(known="The far north, its tea and Akha villages", ethnic="Akha, Phunoi and Khmu", river="The Nam Ou"),
    "BK": dict(known="The Golden Triangle, the Gibbon Experience and the Thai border at Houayxay", river="The Mekong at the Golden Triangle", ethnic="Lao, Tai Lue and Akha"),
    "XA": dict(known="Sainyabuli's elephant festival and the Xayaburi dam on the Mekong", festival="The Lao Elephant Festival", river="The Mekong (the Xayaburi dam)", ethnic="Lao and Khmu"),
    "SL": dict(known="The Bolaven Plateau's coffee and waterfalls", drink="Bolaven Plateau coffee", river="The Xe Don and the Bolaven falls", ethnic="Lao and Mon-Khmer peoples"),
    "XE": dict(known="The Bolaven Plateau's east and the Xe Kong river", river="The Xe Kong", ethnic="Mon-Khmer peoples (Alak, Katu...)"),
    "AT": dict(known="The far southeast, the Ho Chi Minh Trail's remnants and the 2018 dam collapse", river="The Xe Kong and Xe Kaman", ethnic="Lao and Mon-Khmer peoples"),
    "XS": dict(known="Re-made in 2013 from Vientiane and Xiangkhouang provinces; Long Tieng, the CIA's secret wartime base", ethnic="Hmong"),
}
for _c, _f in FACTS.items():
    _f["local"] = f"{LOC[_c]} ({PARTS[_c]['name']})"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
