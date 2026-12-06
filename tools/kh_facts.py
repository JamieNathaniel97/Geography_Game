"""Cambodia's 24 provinces and Phnom Penh (Cambodia_plan.md): the config for tools/build_country.py and the Learning card
facts. 25 parts (Tbong Khmum since 2013). The Preah Vihear temple's border area: a line on its card (the ICJ ruled for
Cambodia, 1962 and 2013).
Card fact fields: see tools/at_facts.py; Cambodia's own three: temple (Angkor and the rest), river (river or lake: the
Mekong, the Tonlé Sap), history (Khmer Empire or modern history site). Written from general knowledge and the
downloaded Wikipedia articles (tools/downloads/kh/wiki/); facts not found are left out.
Shapes: geoBoundaries KHM ADM1 (OpenStreetMap-derived, ODbL: credited), the only source with Tbong Khmum; fitted to
Natural Earth's outline (FILL_A3).
Names: English and the UNGEGN romanisations (Kratié / Kracheh, Takéo / Takev...); Khmer script on the cards (a new font
subset, fonts/gq-khmer.woff).
Populations and areas: the National Institute of Statistics, the Inter-censal Population Survey 2024 (the provinces'
table in "Provinces of Cambodia"; newer than the 2019 census, and Wikidata's 2019 figures repeat Kampong Cham's for
Kampong Chhnang); they add up to 17,280,543. No games 5 and 6 (the provinces have no flags).
"""

A3, A2 = "KHM", "KH"
WINDOW = (99.5, 7.0, 110.0, 17.0)     # Cambodia and its neighbours, with room for a tall phone screen
DETAIL = (102.3, 10.3, 107.7, 14.7)   # where the high-resolution shoreline (the Tonlé Sap, the coast) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "National Institute of Statistics, Inter-censal Population Survey 2024", "2024", 17280543
FLAGS = "no-flags"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/KHM_ADM1.geojson", name="shapeName", groups={
    "1": ["Bantey Meanchey"], "2": ["Battambang"], "3": ["Kampong Cham"], "4": ["Kampong Chhnang"], "5": ["Kampong Speu"], "6": ["Kampong Thom"],
    "7": ["Kampot"], "8": ["Kandal"], "9": ["Koh Kong"], "10": ["Kratie"], "11": ["Mondulkiri"], "12": ["Phnom Penh"], "13": ["Preah Vihear"],
    "14": ["Prey Veng"], "15": ["Pursat"], "16": ["Ratanakiri Province"], "17": ["Siem Reap"], "18": ["Preah Sihanouk"], "19": ["Stung Treng"],
    "20": ["Svay Rieng"], "21": ["Takeo"], "22": ["Oddar Meanchey"], "23": ["Kep"], "24": ["Pailin"], "25": ["Tbong Khmum"]})
CAP_LL = {"Serei Saophoan": [102.974, 13.585], "Battambang": [103.198, 13.095], "Kampong Cham": [105.465, 11.993], "Kampong Chhnang": [104.667, 12.250],
          "Chbar Mon": [104.531, 11.459], "Kampong Thom": [104.889, 12.712], "Kampot": [104.181, 10.610], "Ta Khmau": [104.944, 11.483], "Koh Kong": [102.983, 11.617],
          "Kratié": [106.017, 12.483], "Senmonorom": [107.200, 12.450], "Phnom Penh": [104.917, 11.550], "Tbeng Meanchey": [104.983, 13.817],
          "Prey Veng": [105.325, 11.486], "Pursat": [103.917, 12.533], "Banlung": [106.983, 13.733], "Siem Reap": [103.860, 13.362], "Sihanoukville": [103.523, 10.627],
          "Stung Treng": [105.967, 13.517], "Svay Rieng": [105.800, 11.083], "Takéo": [104.783, 10.983], "Samraong": [103.517, 14.183], "Kep": [104.317, 10.483],
          "Pailin": [102.617, 12.850], "Suong": [105.650, 11.917]}

K = "Province"
_ASCII = str.maketrans("éÉ", "eE")


def P(name, km, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Province", f"{plain} Province"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area,
                **{"kind": K, "_km": km, **kw})


PARTS = {
    "12": dict(name="Phnom Penh", names=["Phnom Penh Capital", "Phnum Penh"], capital="Phnom Penh", pop=2352851, area=679, kind="Capital (autonomous municipality)", _km="ភ្នំពេញ"),
    "1": P("Banteay Meanchey", "បន្ទាយមានជ័យ", "Serei Saophoan", 898484, 6679, "Bantey Meanchey", "Banteay Mean Chey", capAlt=["Sisophon"]),
    "2": P("Battambang", "បាត់ដំបង", "Battambang", 1132017, 11702, "Batdambang"),
    "3": P("Kampong Cham", "កំពង់ចាម", "Kampong Cham", 1062914, 4549, "Kompong Cham", notTypo=["Kampong Chhnang"]),
    "4": P("Kampong Chhnang", "កំពង់ឆ្នាំង", "Kampong Chhnang", 604895, 5521, "Kompong Chhnang", notTypo=["Kampong Cham"]),
    "5": P("Kampong Speu", "កំពង់ស្ពឺ", "Chbar Mon", 924175, 7017, "Kompong Speu", capAlt=["Kampong Speu"]),
    "6": P("Kampong Thom", "កំពង់ធំ", "Kampong Thom", 807254, 13814, "Kompong Thom", capAlt=["Stueng Saen"]),
    "7": P("Kampot", "កំពត", "Kampot", 682987, 4873),
    "8": P("Kandal", "កណ្ដាល", "Ta Khmau", 1352198, 3179, capAlt=["Takhmao"]),
    "23": P("Kep", "កែប", "Kep", 48772, 336, "Kaeb"),
    "9": P("Koh Kong", "កោះកុង", "Koh Kong", 140962, 10090, "Kaoh Kong", capAlt=["Khemarak Phoumin"]),
    "10": P("Kratié", "ក្រចេះ", "Kratié", 441078, 11094, "Kracheh"),
    "11": P("Mondulkiri", "មណ្ឌលគិរី", "Senmonorom", 93657, 14288, "Mondul Kiri", capAlt=["Saen Monourom", "Sen Monorom"]),
    "22": P("Oddar Meanchey", "ឧត្ដរមានជ័យ", "Samraong", 267703, 6158, "Otdar Mean Chey"),
    "24": P("Pailin", "ប៉ៃលិន", "Pailin", 79445, 803, "Pailin Province"),
    "18": P("Preah Sihanouk", "ព្រះសីហនុ", "Sihanoukville", 234702, 1938, "Sihanoukville", "Kampong Saom", capAlt=["Kampong Som"]),
    "13": P("Preah Vihear", "ព្រះវិហារ", "Tbeng Meanchey", 249973, 13788, capAlt=["Preah Vihear", "Phnom Tbeng Meanchey"]),
    "14": P("Prey Veng", "ព្រៃវែង", "Prey Veng", 1277867, 4883),
    "15": P("Pursat", "ពោធិ៍សាត់", "Pursat", 516072, 12692, "Pouthisat"),
    "16": P("Ratanakiri", "រតនគិរី", "Banlung", 235852, 10782, "Ratanak Kiri", "Rotanak Kiri"),
    "17": P("Siem Reap", "សៀមរាប", "Siem Reap", 1099825, 10299, "Siemreab"),
    "19": P("Stung Treng", "ស្ទឹងត្រែង", "Stung Treng", 176488, 11092, "Stoeng Traeng"),
    "20": P("Svay Rieng", "ស្វាយរៀង", "Svay Rieng", 613159, 2966),
    "21": P("Takéo", "តាកែវ", "Takéo", 1097243, 3563, "Takev", "Takeo"),
    "25": P("Tbong Khmum", "ត្បូងឃ្មុំ", "Suong", 889970, 5250, "Tboung Khmum", "Tbaung Khmum"),
}
_KM = {k: v.pop("_km") for k, v in PARTS.items()}

FACTS = {
    "12": dict(demonym="Khmer (Cambodian)", dish="Fish amok (curried fish steamed in banana leaf) and kuy teav noodle soup", drink="Angkor and Cambodia beers, and sugar-palm juice",
               festival="Bon Om Touk, the Water Festival's boat races on the Tonlé Sap (November)", club="Phnom Penh Crown and Visakha",
               landmark="The Royal Palace with its Silver Pagoda, Wat Phnom and the Independence Monument", historic="The capital since 1434; emptied by the Khmer Rouge in 1975",
               known="The capital where the Mekong meets the Tonlé Sap, its riverside and its markets", company="ACLEDA Bank and Cambodia Angkor Air",
               temple="The Silver Pagoda, with its floor of 5,000 silver tiles", river="The Mekong and the Tonlé Sap meeting at the Chaktomuk",
               history="Tuol Sleng (S-21) prison museum and the Choeung Ek Killing Fields, memorials to the Khmer Rouge years"),
    "17": dict(wonder="The Tonlé Sap lake's floating villages", landmark="Angkor Wat, Bayon and Ta Prohm", unesco="Angkor",
               historic="Angkor, capital of the Khmer Empire (9th-15th centuries)", known="Angkor Wat, the largest religious monument in the world, and Siem Reap's tourism",
               temple="Angkor Wat, Bayon's smiling faces and Ta Prohm's jungle roots", river="The Tonlé Sap", history="The Khmer Empire at Angkor"),
    "13": dict(landmark="The Preah Vihear temple on its cliff", unesco="Temple of Preah Vihear and the Koh Ker temples", historic="Koh Ker, the Khmer capital (928-944)",
               known="Preah Vihear and Koh Ker; the temple's border area, ruled Cambodia's by the ICJ (1962, 2013)", temple="Preah Vihear and Koh Ker's Prasat Thom pyramid",
               history="The ICJ rulings on Preah Vihear (1962 and 2013)"),
    "6": dict(unesco="Sambor Prei Kuk, the pre-Angkorian capital of Isanapura", known="Sambor Prei Kuk and the Tonlé Sap's east shore", temple="Sambor Prei Kuk's brick temples",
              river="The Stung Sen and the Tonlé Sap", history="Isanapura, capital of the Chenla kingdom (7th century)"),
    "2": dict(landmark="The bamboo train and Wat Banan", known="Battambang, the rice bowl, its colonial houses and the Phare circus", temple="Wat Banan and Phnom Sampov",
              river="The Sangkae river", history="Phnom Sampov's Killing Caves", city="Battambang"),
    "18": dict(known="Sihanoukville, the deep-water port, beaches and the Koh Rong islands", wonder="The Koh Rong islands", company="Sihanoukville Autonomous Port",
               river="The Gulf of Thailand coast", history="Ream National Park"),
    "7": dict(wonder="Bokor National Park and its abandoned hill station", known="Kampot pepper, salt pans and the Bokor hill station", temple="The caves of Phnom Chhnork",
              river="The Kampong Bay river", history="The French Bokor hill station (1920s)", drink="Kampot pepper (a protected origin) with crab at Kep"),
    "23": dict(known="Kep's crab market and old seaside villas", wonder="Rabbit Island (Koh Tonsay)", river="The Gulf of Thailand", history="Kep-sur-Mer, the French resort"),
    "8": dict(known="The province round Phnom Penh, Ta Khmau and silk-weaving islands", river="The Mekong and the Bassac"),
    "14": dict(known="Prey Veng's rice fields on the Mekong's east bank", river="The Mekong", history="Ba Phnom, cradle of Funan"),
    "3": dict(known="Kampong Cham on the Mekong and the bamboo bridge to Koh Paen", temple="Wat Nokor", river="The Mekong"),
    "25": dict(known="The newest province (2013, split from Kampong Cham), rubber and cashew", river="The Mekong's east bank", history="Split from Kampong Cham in 2013"),
    "4": dict(known="Pottery and the Tonlé Sap's floating villages", river="The Tonlé Sap river"),
    "5": dict(known="Chbar Mon, palm sugar, Kirirom and Oudong, the old royal capital (1618-1866)", wonder="Kirirom National Park's pine forest", river="The Prek Thnot"),
    "21": dict(known="Takéo and Angkor Borei, an early capital of Funan", temple="Phnom Chisor and Ta Prohm of Tonle Bati", river="The Bassac's floodplain", history="Angkor Borei, Funan's capital"),
    "20": dict(known="Svay Rieng, rice and the Bavet border casinos with Vietnam", river="The Vaico"),
    "1": dict(known="The Poipet border crossing to Thailand and Banteay Chhmar", temple="Banteay Chhmar's carved temple", history="Banteay Chhmar, Jayavarman VII's temple"),
    "22": dict(known="The Dângrêk mountains on the Thai border and Anlong Veng", history="Anlong Veng, the Khmer Rouge's last stronghold and Pol Pot's grave"),
    "24": dict(known="Gem mines and a former Khmer Rouge zone", history="A Khmer Rouge stronghold until 1996"),
    "15": dict(known="The Cardamom Mountains and marble carving", wonder="The Cardamom Mountains, one of Asia's last great forests", river="The Pursat river and the Tonlé Sap"),
    "9": dict(wonder="The Cardamom Mountains and the Koh Kong coast's mangroves", known="The Cardamoms, Koh Kong island and the Thai border", river="The Tatai river's waterfall"),
    "10": dict(known="Irrawaddy dolphins in the Mekong at Kampi", wonder="The Mekong's Irrawaddy dolphins", river="The Mekong", temple="Wat Sasar Muoy Roy (the 100-pillar pagoda)"),
    "19": dict(known="The Mekong's rapids, the Laos border and the Sekong", river="The Mekong, the Sekong and the Sesan"),
    "16": dict(dialect="Tampuan, Jarai and other highland languages", wonder="Yeak Laom crater lake", known="Banlung, Yeak Laom lake and Virachey National Park", river="The Sesan and Srepok"),
    "11": dict(dialect="Bunong (Phnong), the main highland people", wonder="Bou Sra waterfall", known="The highland province of the Bunong, elephants and waterfalls", river="The Srepok"),
}
for _c, _f in FACTS.items():
    _f["local"] = f"{_KM[_c]} ({PARTS[_c]['name']})"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
