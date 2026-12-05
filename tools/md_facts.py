"""Moldova's 32 districts, 3 municipalities and Gagauzia (Moldova_plan.md): the config for tools/build_country.py and the
Learning card facts. Card fact fields: see tools/at_facts.py; Moldova's own three: wine (wine or cellar), monastery,
mix (ethnic or language mix). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/md/wiki/); facts not found are left out.
Transnistria (decided 2026-12-02, the default) is disputed grey, untappable as a part, its edges dotted: the
Administrative-Territorial Units of the Left Bank of the Dniester, governed by the unrecognised Pridnestrovian
Moldavian Republic since 1992. It is grey from geoBoundaries' own unit (DISPUTED `shape`, new: Natural Earth doesn't list
it), and the disputes layer's card for Transnistria opens on a tap in Learning mode. Bender (Tighina), on the right bank
but governed by Transnistria too, stays a part, and its card says so.
Shapes: geoBoundaries MDA ADM1 (CC BY 3.0 IGO, UNHCR/OCHA): the 36 parts and the left bank.
Names: Romanian, with and without the diacritics, "Raionul ..." / "Municipiul ...", and Russian for the cities.
Populations: the 2024 census (National Bureau of Statistics, the districts' table in "Districts of Moldova"), which
doesn't cover Transnistria or Bender: 2,409,207; Bender's figure is the Transnistrian authorities' estimate for 2023
(83,919, from its article), so the total here is 2,493,126. Areas: the same table.
No flag games: 34 of the 36 flags are on Commons (Briceni's and Bender's missing), shown on their cards.
"""

A3, A2 = "MDA", "MD"
WINDOW = (22.0, 42.5, 34.5, 51.5)     # Moldova and its neighbours, with room for a tall phone screen
DETAIL = (26.6, 45.4, 30.2, 48.5)     # where the high-resolution shoreline (rivers and lakes) was downloaded
POP_SOURCE, POP_YEAR = "National Bureau of Statistics, 2024 census (Bender: Transnistrian estimate, 2023)", "2024"
TOTAL = 2409207 + 83919
LANDLOCKED = True
FLAGS = "flags"
CAP_LL = {"Cocieri": [29.120, 47.300], "Comrat": [28.656, 46.297], "Bender": [29.479, 46.832], "Bălți": [27.929, 47.762],
          "Chișinău": [28.835, 47.010], "Anenii Noi": [29.231, 46.880], "Basarabeasca": [28.963, 46.333], "Briceni": [27.081, 48.362],
          "Cahul": [28.194, 45.904], "Cantemir": [28.201, 46.278], "Călărași": [28.307, 47.256], "Căușeni": [29.405, 46.637],
          "Cimișlia": [28.784, 46.520], "Criuleni": [29.040, 47.214], "Dondușeni": [27.585, 48.224], "Drochia": [27.813, 48.035],
          "Edineț": [27.304, 48.169], "Fălești": [27.712, 47.573], "Florești": [28.299, 47.894], "Glodeni": [27.515, 47.771],
          "Hîncești": [28.590, 46.829], "Ialoveni": [28.782, 46.944], "Leova": [28.256, 46.479], "Nisporeni": [28.175, 47.082],
          "Ocnița": [27.483, 48.413], "Orhei": [28.824, 47.384], "Rezina": [28.963, 47.747], "Rîșcani": [27.554, 47.957],
          "Sîngerei": [28.142, 47.637], "Soroca": [28.296, 48.158], "Strășeni": [28.611, 47.142], "Șoldănești": [28.797, 47.816],
          "Ștefan Vodă": [29.663, 46.513], "Taraclia": [28.669, 45.900], "Telenești": [28.365, 47.500], "Ungheni": [27.798, 47.211]}

SHAPES = dict(file="geoboundaries/MDA_ADM1.geojson", name="shapeName", skip=["Transnistria"], groups={
    "AN": ["Anenii Noi"], "BA": ["Balti"], "BD": ["Bender"], "BR": ["Briceni"], "BS": ["Basarabeasca"], "CA": ["Cahul"],
    "CL": ["Calarasi"], "CM": ["Cimislia"], "CR": ["Criuleni"], "CS": ["Causeni"], "CT": ["Cantemir"], "CU": ["Chisinau"],
    "DO": ["Donduseni"], "DR": ["Drochia"], "DU": ["Dubasari"], "ED": ["Edinet"], "FA": ["Falesti"], "FL": ["Floresti"],
    "GA": ["Gagauzia"], "GL": ["Glodeni"], "HI": ["Hincesti"], "IA": ["Ialoveni"], "LE": ["Leova"], "NI": ["Nisporeni"],
    "OC": ["Ocnita"], "OR": ["Orhei"], "RE": ["Rezina"], "RI": ["RIscani"], "SD": ["Soldanesti"], "SI": ["SIngerei"],
    "SO": ["Soroca"], "ST": ["Straseni"], "SV": ["Stefan Voda"], "TA": ["Taraclia"], "TE": ["Telenesti"], "UN": ["Ungheni"]})
DISPUTED = [dict(shape="Transnistria", grey="T-PMR", name="Transnistria")]

K = "District"
_ASCII = str.maketrans("ăâîșțşţĂÂÎȘȚŞŢ", "aaistst" "AAISTST")


def P(ro, seat, pop, area, *names, capAlt=(), **kw):
    plain = ro.translate(_ASCII)
    return dict(name=f"{ro} District", names=list(dict.fromkeys([ro, plain, f"{plain} District", f"Raionul {ro}", f"Raionul {plain}"] + list(names))),
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat],
                pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "CU": dict(name="Chișinău", names=["Chisinau", "Chișinău Municipality", "Municipiul Chișinău", "Kishinev", "Кишинёв", "Кишинев"], capital="Chișinău",
               capAlt=["Chisinau", "Kishinev"], pop=720128, area=572, kind="Municipality (the capital)"),
    "BA": dict(name="Bălți", names=["Balti", "Bălți Municipality", "Municipiul Bălți", "Beltsy", "Бельцы"], capital="Bălți", capAlt=["Balti", "Beltsy"],
               pop=94546, area=78, kind="Municipality"),
    "BD": dict(name="Bender", names=["Tighina", "Bender Municipality", "Municipiul Bender", "Bendery", "Бендеры", "Tighina Municipality"],
               capital="Bender", capAlt=["Tighina", "Bendery"], pop=83919, popYear="2023", area=97,
               kind="Municipality (governed by Transnistria)"),
    "GA": dict(name="Gagauzia", names=["Găgăuzia", "Gagauz Yeri", "Gagauz Autonomy", "UTA Găgăuzia", "Гагаузия"], capital="Comrat",
               capAlt=["Komrat", "Комрат"], pop=103668, area=1849, kind="Autonomous territorial unit"),
    "AN": P("Anenii Noi", "Anenii Noi", 57687, 888),
    "BS": P("Basarabeasca", "Basarabeasca", 14914, 295),
    "BR": P("Briceni", "Briceni", 46894, 814),
    "CA": P("Cahul", "Cahul", 72775, 1545),
    "CT": P("Cantemir", "Cantemir", 33181, 869),
    "CL": P("Călărași", "Călărași", 43864, 754),
    "CS": P("Căușeni", "Căușeni", 57261, 1185),
    "CM": P("Cimișlia", "Cimișlia", 30986, 924),
    "CR": P("Criuleni", "Criuleni", 52926, 688),
    "DO": P("Dondușeni", "Dondușeni", 28108, 644),
    "DR": P("Drochia", "Drochia", 53738, 1000),
    "DU": P("Dubăsari", "Cocieri", 21781, 309, capNote="Cocieri (the town of Dubăsari is on the left bank, governed by Transnistria)"),
    "ED": P("Edineț", "Edineț", 50429, 933),
    "FA": P("Fălești", "Fălești", 56039, 1073),
    "FL": P("Florești", "Florești", 53264, 1108),
    "GL": P("Glodeni", "Glodeni", 35829, 754),
    "HI": P("Hîncești", "Hîncești", 69462, 1472, "Hincesti", "Hânceşti", "Hâncești"),
    "IA": P("Ialoveni", "Ialoveni", 74458, 784),
    "LE": P("Leova", "Leova", 28835, 765),
    "NI": P("Nisporeni", "Nisporeni", 36413, 629),
    "OC": P("Ocnița", "Ocnița", 31610, 599),
    "OR": P("Orhei", "Orhei", 79242, 1228),
    "RE": P("Rezina", "Rezina", 30243, 622),
    "RI": P("Rîșcani", "Rîșcani", 43652, 936, "Râșcani"),
    "SI": P("Sîngerei", "Sîngerei", 55933, 1034, "Sângerei"),
    "SO": P("Soroca", "Soroca", 58609, 1040),
    "ST": P("Strășeni", "Strășeni", 61362, 729),
    "SD": P("Șoldănești", "Șoldănești", 25394, 598),
    "SV": P("Ștefan Vodă", "Ștefan Vodă", 42285, 998),
    "TA": P("Taraclia", "Taraclia", 26435, 674),
    "TE": P("Telenești", "Telenești", 41452, 849),
    "UN": P("Ungheni", "Ungheni", 75804, 1083),
}

FACTS = {
    "CU": dict(local="Municipiul Chișinău", demonym="Chișinăuian", dish="Mămăligă with brânză and smântână; plăcinte", drink="Cricova sparkling wine and Divin brandy",
               festival="National Wine Day (first weekend of October)", club="Zimbru Chișinău", river="Bîc",
               landmark="The Arch of Triumph, the Nativity Cathedral and Stephen the Great's monument",
               historic="Bessarabia, Russian from 1812, Romanian 1918-1940", person="Dan Bălan (singer of O-Zone's 'Dragostea din tei', born in Chișinău)",
               known="The capital, its parks and Cricova's underground wine city", company="Moldtelecom, Orange Moldova and Cricova",
               wine="Cricova, with 120 km of underground cellars", monastery="Condrița Monastery", mix="Romanians/Moldovans, Russians, Ukrainians and others"),
    "BA": dict(local="Municipiul Bălți", dialect="Russian, widely spoken", river="Răut", known="The 'northern capital', Moldova's second city, and its sugar and food industries",
               club="FC Bălți (formerly Zaria and Olimpia)", landmark="The Saint Nicholas Cathedral", mix="Moldovans, Ukrainians and Russians (Russian widely spoken)"),
    "BD": dict(local="Municipiul Bender / Tighina (Бендеры)", dialect="Russian, the main language", river="Dniester", landmark="Bender Fortress (Tighina Fortress)",
               historic="Charles XII of Sweden's camp after Poltava (1709-1713); the 1992 war's fiercest fighting", known="Bender Fortress, and being governed by Transnistria though on the right bank",
               mix="Russians, Ukrainians and Moldovans"),
    "GA": dict(local="Gagauz Yeri (Găgăuzia)", demonym="Gagauz", dialect="Gagauz, a Turkic language (official here, with Romanian and Russian)",
               dish="Gagauz kaurma and şorpa", festival="Hederlez (Saint George's Day), a Gagauz spring festival", river="Ialpug",
               historic="The Gagauz, Orthodox Turkic people, settled here from the Balkans in the early 1800s", landmark="Comrat's Saint John the Baptist Cathedral",
               known="Moldova's Turkic autonomy since 1994, its wine and its Russian-speaking politics", wine="Comrat and Ceadîr-Lunga wineries (the south's Valul lui Traian)",
               mix="Gagauz (about 4 in 5), Bulgarians, Moldovans and Russians", person="Mihail Ceachir (priest who first wrote Gagauz)"),
    "AN": dict(local="Raionul Anenii Noi", river="Dniester", landmark="Castel Mimi, a winery château at Bulboaca", wine="Castel Mimi (Bulboaca)",
               known="Castel Mimi and the Dniester villages near the security zone", mix="Moldovans, with Russians and Ukrainians"),
    "BS": dict(local="Raionul Basarabeasca", known="A railway junction town, once German and Bulgarian colonists'", mix="Moldovans, Bulgarians, Gagauz and Russians"),
    "BR": dict(local="Raionul Briceni", river="Prut", known="The far north, Lipcani's Prut crossing", mix="Moldovans and Ukrainians (about a third)"),
    "CA": dict(local="Raionul Cahul", river="Prut", wonder="Lake Beleu in the Lower Prut reserve", landmark="Giurgiulești, Moldova's only port, on the Danube",
               known="The south's main town, the Lower Prut reserve and Giurgiulești's Danube port", company="Giurgiulești International Free Port",
               mix="Moldovans, with Bulgarians, Gagauz and Ukrainians"),
    "CT": dict(local="Raionul Cantemir", river="Prut", known="Named after Prince Dimitrie Cantemir", mix="Moldovans, with Bulgarians and Gagauz"),
    "CL": dict(local="Raionul Călărași", wonder="Codri forests", known="Călărași's Divin brandy and the monasteries of the Codri hills",
               drink="Călărași Divin (brandy)", monastery="Hârjauca, Răciula and Frumoasa monasteries", mix="Moldovans (most)"),
    "CS": dict(local="Raionul Căușeni", river="Dniester and Botna", landmark="The Church of the Assumption, half sunk in the ground (17th-century frescoes)",
               known="The sunken Church of the Assumption and its Dniester villages", monastery="Noul Neamț (Chițcani), in the Transnistrian-held part",
               mix="Moldovans, with Russians, Ukrainians and Bulgarians"),
    "CM": dict(local="Raionul Cimișlia", river="Cogîlnic", known="Farming country of the south", mix="Moldovans, with Bulgarians"),
    "CR": dict(local="Raionul Criuleni", river="Dniester", known="Dniester beaches and the wine cellars of Cricova's neighbours", mix="Moldovans (most)"),
    "DO": dict(local="Raionul Dondușeni", known="The northern plain's farms and sugar beet", mix="Moldovans, with Ukrainians"),
    "DR": dict(local="Raionul Drochia", river="Răut", known="Its sugar factory and the northern plain", mix="Moldovans, with Ukrainians"),
    "DU": dict(local="Raionul Dubăsari", river="Dniester (the Dubăsari reservoir)", wonder="Iagorlîc reserve, on the Dniester's bend",
               known="The right-bank villages of the old Dubăsari district (the town itself is in Transnistria), run from Cocieri", mix="Moldovans (most)"),
    "ED": dict(local="Raionul Edineț", river="Prut", known="Edineț town and the Prut valley's limestone reefs (toltry)", mix="Moldovans and Ukrainians"),
    "FA": dict(local="Raionul Fălești", river="Prut", known="Farming country of the north", mix="Moldovans, with Ukrainians"),
    "FL": dict(local="Raionul Florești", river="Răut and Dniester", known="Japca Monastery, never closed in Soviet times", monastery="Japca Monastery", mix="Moldovans, with Ukrainians"),
    "GL": dict(local="Raionul Glodeni", river="Prut", wonder="Pădurea Domnească ('the Lords' Forest') reserve, with its bison",
               known="Pădurea Domnească reserve on the Prut", mix="Moldovans, with Ukrainians and Russians"),
    "HI": dict(local="Raionul Hîncești", landmark="Manuc Bey's Palace", club="Petrocub Hîncești", person="Grigory Kotovsky (Soviet commander, born in Hîncești)",
               known="Manuc Bey's 19th-century palace and the Codri hills",
               mix="Moldovans (most)"),
    "IA": dict(local="Raionul Ialoveni", landmark="Mileștii Mici's cellars", wine="Mileștii Mici, the world's largest wine collection (Guinness record, 2005)",
               known="Mileștii Mici's 200 km of cellars and the Asconi winery", monastery="Suruceni Monastery", mix="Moldovans (most)"),
    "LE": dict(local="Raionul Leova", river="Prut", known="Its Prut wetlands and southern vineyards", mix="Moldovans, with Bulgarians and Gagauz"),
    "NI": dict(local="Raionul Nisporeni", high="Bălănești Hill (430 m), Moldova's highest point", wonder="The Codri hills",
               known="Bălănești Hill and the Codri forests", monastery="Hîncu Monastery", mix="Moldovans (most)"),
    "OC": dict(local="Raionul Ocnița", river="Dniester", known="The northernmost district, on the Ukrainian border", mix="Moldovans and Ukrainians (about a third)"),
    "OR": dict(local="Raionul Orhei", river="Răut", wonder="Orhei National Park", landmark="Orheiul Vechi, a cave monastery in a limestone gorge",
               historic="Old Orhei: Getic, Golden Horde and Moldavian towns in the Răut's loop", club="Milsami Orhei",
               known="Orheiul Vechi, the country's best-known sight", wine="Château Vartely", monastery="Orheiul Vechi's cave monastery and Curchi Monastery",
               mix="Moldovans (most)"),
    "RE": dict(local="Raionul Rezina", river="Dniester", wonder="Saharna's waterfalls", landmark="Saharna and Țipova monasteries on the Dniester cliffs",
               known="Saharna and Țipova, monasteries in the Dniester's limestone cliffs", monastery="Țipova, Moldova's largest cave monastery", mix="Moldovans, with Ukrainians"),
    "RI": dict(local="Raionul Rîșcani", river="Prut", known="The northern plain's farms", mix="Moldovans, with Ukrainians"),
    "SI": dict(local="Raionul Sîngerei", known="Farming country of the north", mix="Moldovans, with Ukrainians"),
    "SO": dict(local="Raionul Soroca", river="Dniester", landmark="Soroca Fortress (1499), Stephen the Great's round fort",
               known="Soroca Fortress and the 'Roma capital', Soroca's hill of Roma palaces", monastery="Cosăuți Monastery", mix="Moldovans, with Ukrainians, Russians and Roma"),
    "ST": dict(local="Raionul Strășeni", wonder="Codrii Reserve, Moldova's oldest nature reserve", landmark="Căpriana Monastery",
               known="Căpriana Monastery, the Codrii Reserve and the Romanești and Cojușna wineries", wine="Romanești winery (once the tsars' and the Soviet leaders' cellar)",
               monastery="Căpriana Monastery (1429)", mix="Moldovans (most)"),
    "SD": dict(local="Raionul Șoldănești", river="Dniester", known="The Dniester hills of the northeast", monastery="Dobrușa Monastery", mix="Moldovans, with Ukrainians"),
    "SV": dict(local="Raionul Ștefan Vodă", river="Dniester", wonder="Lower Dniester National Park", person="Maria Bieșu (opera singer, born in Volintiri)",
               known="Purcari's red wines and the Lower Dniester wetlands", wine="Purcari (its Negru de Purcari, once served at the British court)", mix="Moldovans, with Russians and Ukrainians"),
    "TA": dict(local="Raionul Taraclia", dialect="Bulgarian, spoken by most", known="The Bulgarian heart of Moldova, with Taraclia State University",
               wine="Vinăria Ciumai", mix="Bulgarians (about 2 in 3), Gagauz, Moldovans and Ukrainians"),
    "TE": dict(local="Raionul Telenești", river="Răut", known="The Codri hills' villages", mix="Moldovans (most)"),
    "UN": dict(local="Raionul Ungheni", river="Prut", landmark="The 'Eiffel bridge' over the Prut to Romania",
               known="The main rail crossing to Romania and its Eiffel bridge", mix="Moldovans, with Ukrainians and Russians"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
