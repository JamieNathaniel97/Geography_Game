"""Bulgaria's 28 provinces (oblasti), Sofia City included (Bulgaria_plan.md): the config for tools/build_country.py and the
Learning card facts. Card fact fields: see tools/at_facts.py; Bulgaria's own three: region (historic region: Thrace,
Moesia, Macedonia...), monastery (Orthodox monastery), rose (rose oil, yoghurt or wine). Written from general knowledge
and the downloaded Wikipedia articles (tools/downloads/bg/wiki/); facts not found are left out.
Names: Latin and Cyrillic (Благоевград), with and without 'Province' / 'oblast'.
Populations: National Statistical Institute, 31 December 2025 (via Wikidata); Burgas's 2025 figure isn't on Wikidata, so
it is the national total less the other 27 (391,500; its 2024 figure was 388,919). They add up to the national total,
6,423,207. Areas: the provinces' articles (NSI). No games 5 and 6: only 4 of the 28 coats of arms are on Commons.
Sofia Province is run from Sofia, outside it: its capital in the games is its largest town, Samokov (as Hungary's Pest
County and Érd).
"""

A3, A2 = "BGR", "BG"
WINDOW = (19.0, 36.5, 32.0, 48.5)     # Bulgaria, the Black Sea and the neighbours, with room for a tall phone screen
DETAIL = (22.3, 41.2, 28.7, 44.3)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "National Statistical Institute, 31 December 2025 (via Wikidata)", "2025", 6423207
CAP_LL = {"Samokov": [23.557, 42.337], "Blagoevgrad": [23.094, 42.021], "Veliko Tarnovo": [25.629, 43.081], "Vidin": [22.876, 43.990],
          "Gabrovo": [25.318, 42.874], "Kardzhali": [25.378, 41.650], "Lovech": [24.716, 43.137], "Pazardzhik": [24.333, 42.193],
          "Silistra": [27.260, 44.117], "Smolyan": [24.702, 41.575], "Targovishte": [26.572, 43.251], "Haskovo": [25.555, 41.934],
          "Yambol": [26.505, 42.484]}
FLAGS = "coats"                       # the 4 coats of arms on Commons show on their cards (games 5 and 6 are off)

K = "Province"


def P(short, cyr, pop, area, *names, cap=None, capAlt=(), **kw):
    return dict(name=f"{short} Province", names=[short, cyr, f"{short} oblast", f"област {cyr}", f"Oblast {short}"] + list(names),
                capital=cap or short, capAlt=list(capAlt) + ([cyr] if not cap else []), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "01": P("Blagoevgrad", "Благоевград", 285644, 6449),
    "02": P("Burgas", "Бургас", 391500, 7748, "Bourgas", capAlt=["Bourgas"]),
    "03": P("Varna", "Варна", 440532, 3820),
    "04": P("Veliko Tarnovo", "Велико Търново", 198803, 4662, "Veliko Turnovo", capAlt=["Veliko Turnovo", "Tarnovo"]),
    "05": P("Vidin", "Видин", 69465, 3033),
    "06": P("Vratsa", "Враца", 144502, 3620),
    "07": P("Gabrovo", "Габрово", 92722, 2023),
    "08": P("Dobrich", "Добрич", 143858, 4720),
    "09": P("Kardzhali", "Кърджали", 152028, 3209, "Kardjali", "Kurdzhali", capAlt=["Kardjali"]),
    "10": P("Kyustendil", "Кюстендил", 104740, 3084),
    "11": P("Lovech", "Ловеч", 109446, 4128),
    "12": P("Montana", "Монтана", 110970, 3636),
    "13": P("Pazardzhik", "Пазарджик", 221176, 4457, "Pazardjik", capAlt=["Pazardjik"]),
    "14": P("Pernik", "Перник", 108871, 2391),
    "15": P("Pleven", "Плевен", 212890, 4653),
    "16": P("Plovdiv", "Пловдив", 638290, 5973),
    "17": P("Razgrad", "Разград", 98083, 2640),
    "18": P("Ruse", "Русе", 184251, 2803, "Rousse", capAlt=["Rousse"]),
    "19": P("Silistra", "Силистра", 92365, 2846),
    "20": P("Sliven", "Сливен", 168267, 3544),
    "21": P("Smolyan", "Смолян", 88816, 3193),
    "22": dict(name="Sofia City", names=["Sofia City Province", "Sofia-City", "Sofia-grad", "Sofia Grad", "София-град", "Столична община", "Stolichna"],
               capital="Sofia", capAlt=["София"], pop=1303813, area=1344, kind="Capital city province", notTypo=["Sofia Province"]),
    "23": dict(name="Sofia Province", names=["Sofiyska", "Sofia Oblast", "Софийска област", "Sofiya Province", "Sofia region"],
               capital="Samokov", capAlt=["Самоков"], capNote="its largest town (the province is run from Sofia, outside it)",
               pop=222946, area=7059, kind=K, notTypo=["Sofia City"]),
    "24": P("Stara Zagora", "Стара Загора", 286722, 5152),
    "25": P("Targovishte", "Търговище", 93633, 2559, "Turgovishte", capAlt=["Turgovishte"]),
    "26": P("Haskovo", "Хасково", 205702, 5533, "Khaskovo", capAlt=["Khaskovo"]),
    "27": P("Shumen", "Шумен", 148601, 3390),
    "28": P("Yambol", "Ямбол", 104571, 3356),
}

FACTS = {
    "01": dict(local="Област Благоевград", river="Struma and Mesta", high="Vihren (2,914 m), in the Pirin",
               wonder="Pirin National Park", unesco="Pirin National Park", landmark="Melnik, with its sand pyramids and wine cellars",
               known="Pirin, Bansko's ski slopes and Melnik's wine", region="Pirin Macedonia", monastery="Rozhen Monastery, near Melnik",
               rose="Melnik's Shiroka Melnishka wine", festival="Bansko Jazz Festival"),
    "02": dict(local="Област Бургас", river="Ropotamo", wonder="Strandzha Nature Park and the Burgas lakes",
               landmark="Nesebar's old town and Sozopol", unesco="The Ancient City of Nesebar", known="The southern Black Sea coast: Sunny Beach, Sozopol and Nesebar",
               festival="Spirit of Burgas music festival", region="Northern Thrace and Strandzha", monastery="Pomorie Monastery of St George"),
    "03": dict(local="Област Варна", club="Cherno More Varna", wonder="The Stone Forest (Pobiti Kamani) and Golden Sands",
               landmark="The Varna necropolis gold (the oldest worked gold in the world) and the Cathedral of the Assumption",
               historic="Odessos, a Greek colony", known="Varna, the 'sea capital', and the Golden Sands resort", region="Moesia and the Black Sea coast",
               monastery="Aladzha Monastery, carved into a cliff", rose="Black Sea wines of the Varna region", city="", company="Port of Varna"),
    "04": dict(local="Област Велико Търново", river="Yantra", landmark="Tsarevets fortress", historic="Tarnovo, capital of the Second Bulgarian Empire (1185–1393)",
               known="Tsarevets, Arbanasi and the old capital on the Yantra's bends", region="Moesia (north of the Balkan range)",
               monastery="Preobrazhenski and Kilifarevo monasteries", festival="The Tsarevets sound-and-light show"),
    "05": dict(local="Област Видин", river="Danube", landmark="Baba Vida fortress, Bulgaria's best-preserved medieval castle", known="Baba Vida and the Belogradchik rocks nearby",
               region="Moesia (the north-west)", monastery="Rakovitsa Monastery", rose="Novo Selo and the north-west's wines"),
    "06": dict(local="Област Враца", river="Danube and Iskar", wonder="Vrachanski Balkan Nature Park and the Ledenika cave",
               historic="The Rogozen treasure, a Thracian silver hoard", known="Ledenika cave, the Vratsa Balkan and Hristo Botev's landing at Kozloduy",
               company="Kozloduy Nuclear Power Plant", region="Moesia (the north-west)", monastery="Cherepish Monastery, in the Iskar gorge"),
    "07": dict(local="Област Габрово", landmark="Etar open-air ethnographic museum and the Shipka Memorial", historic="The Battle of Shipka Pass (1877)",
               known="Gabrovo's humour (the House of Humour and Satire) and the Shipka Pass", region="The Balkan range (Stara Planina)",
               monastery="Dryanovo and Sokolski monasteries", festival="Gabrovo's carnival of humour"),
    "08": dict(local="Област Добрич", landmark="Cape Kaliakra and Balchik Palace", known="Dobruja's wheat fields, Balchik and Kaliakra",
               region="Southern Dobruja (part of Romania until 1940)"),
    "09": dict(local="Област Кърджали", dialect="Turkish, spoken by most of the province", river="Arda", wonder="The Stone Mushrooms and Lake Kardzhali",
               landmark="Perperikon, a Thracian rock city", historic="Perperikon, a Thracian sanctuary of Dionysus", known="Perperikon, the Eastern Rhodopes and its Turkish community",
               region="Thrace (the Eastern Rhodopes)", monastery="St John the Forerunner Monastery, Kardzhali"),
    "10": dict(local="Област Кюстендил", river="Struma", wonder="Rila's Seven Lakes (part)", landmark="Kyustendil's Roman baths",
               known="Cherries, the Rila Monastery's valley and hot springs", region="Upper Struma (Western Bulgaria)",
               monastery="The Rila Monastery, Bulgaria's largest", unesco="The Rila Monastery"),
    "11": dict(local="Област Ловеч", river="Osam", landmark="Lovech's covered bridge and Troyan", known="Troyan's plum rakia and pottery, and the Central Balkan National Park",
               drink="Troyan plum rakia", region="Moesia and the Balkan range", monastery="Troyan Monastery, Bulgaria's third largest", wonder="Devetashka cave"),
    "12": dict(local="Област Монтана", river="Danube and Ogosta", landmark="The Belogradchik Rocks and fortress",
               wonder="The Belogradchik Rocks", known="The Belogradchik Rocks and the north-west", region="Moesia (the north-west)", monastery="Klisura Monastery"),
    "13": dict(local="Област Пазарджик", river="Maritsa", wonder="The Western Rhodopes and Velingrad's springs", landmark="Batak's church (the April Uprising, 1876)",
               known="Velingrad, 'the spa capital of the Balkans', and Bratsigovo", region="Upper Thrace"),
    "14": dict(local="Област Перник", river="Struma", festival="Surva, the International Festival of the Masquerade Games",
               known="Coal mining, steel and the Surva masked festival", region="Western Bulgaria (Shopluk)",
               unesco="Surva folk feast (intangible heritage, Pernik region)"),
    "15": dict(local="Област Плевен", river="Danube, Vit and Iskar", landmark="The Pleven Panorama (the siege of Pleven, 1877)",
               historic="The Siege of Plevna (1877), in the war that freed Bulgaria", known="The Plevna siege and Ulpia Oescus, a Roman town",
               region="Moesia (the Danubian Plain)", rose="Pleven's wine institute"),
    "16": dict(local="Област Пловдив", club="Botev Plovdiv and Lokomotiv Plovdiv", river="Maritsa", wonder="The Rhodopes' Red Wall reserve",
               landmark="Plovdiv's Roman theatre and Old Town", historic="Philippopolis, one of Europe's oldest continuously inhabited cities",
               known="Plovdiv, the European Capital of Culture 2019, and the Thracian Plain", company="Plovdiv's Trakia economic zone",
               region="Upper Thrace", monastery="Bachkovo Monastery, Bulgaria's second largest", rose="Karlovo and the Rose Valley (west end), Mavrud red wine"),
    "17": dict(local="Област Разград", dialect="Turkish, spoken by about half the province", landmark="Abritus, a Roman town",
               historic="The Battle of Abritus (251), where Emperor Decius died", known="Abritus and the Ludogorie plateau", club="Ludogorets Razgrad, Bulgaria's champions",
               region="Moesia (Ludogorie)", unesco="The Thracian Tomb of Sveshtari"),
    "18": dict(local="Област Русе", river="Danube", landmark="The Danube Bridge to Giurgiu and the Ivanovo rock-hewn churches",
               unesco="The Rock-Hewn Churches of Ivanovo", known="Ruse, 'Little Vienna' on the Danube", person="Elias Canetti (Nobel laureate in literature, born in Ruse)",
               region="Moesia (the Danube)", monastery="Basarbovo Monastery, carved into a cliff"),
    "19": dict(local="Област Силистра", river="Danube", wonder="Srebarna Lake, a pelican reserve", unesco="Srebarna Nature Reserve",
               landmark="Durostorum's Roman tomb", known="Srebarna's pelicans and apricots", region="Southern Dobruja"),
    "20": dict(local="Област Сливен", wonder="Sinite Kamani (the Blue Rocks) Nature Park", landmark="Kotel's old houses",
               historic="Sliven, 'the town of a hundred voivodes' (rebels against Ottoman rule)", known="The Blue Rocks, Kotel's carpets and Zheravna's houses",
               region="Northern Thrace and the Balkan range", rose="Sliven's wines"),
    "21": dict(local="Област Смолян", wonder="The Trigrad gorge and the Devil's Throat cave", landmark="Shiroka Laka's houses",
               known="Pamporovo ski resort, the Rhodope bagpipes (gaida) and caves", region="Thrace (the Central Rhodopes)",
               festival="Rozhen's folk gathering (Rozhen National Fair)"),
    "22": dict(local="Столична община (София-град)", club="CSKA Sofia and Levski Sofia", river="Iskar", high="Cherni Vrah (2,290 m), on Vitosha",
               wonder="Vitosha Nature Park, the mountain above the city", landmark="Alexander Nevsky Cathedral", unesco="Boyana Church",
               historic="Serdica, the Roman town where Constantine said 'Serdica is my Rome'", known="The capital, under Vitosha",
               company="Telelink and Sofia's tech companies", region="The Sofia valley (Shopluk)", monastery="Dragalevtsi and Boyana", city=""),
    "23": dict(local="Софийска област", river="Iskar", high="Musala (2,925 m), the highest peak in the Balkans", wonder="Rila National Park",
               landmark="Borovets ski resort and Koprivshtitsa's houses", historic="Koprivshtitsa, where the April Uprising began (1876)",
               known="Rila and Borovets, Koprivshtitsa and the Iskar gorge", region="Western Bulgaria and the Sredna Gora",
               monastery="Kremikovtsi Monastery", festival="Koprivshtitsa National Folklore Festival"),
    "24": dict(local="Област Стара Загора", landmark="The Kazanlak Thracian tomb", unesco="The Thracian Tomb of Kazanlak",
               historic="The Valley of the Thracian Kings, Kazanlak", known="The Rose Valley, Kazanlak's Thracian tombs and Maritsa Iztok power stations",
               festival="The Kazanlak Rose Festival", company="Maritsa Iztok power complex", region="Upper Thrace",
               monastery="Shipka Memorial Church", rose="The Rose Valley, which makes much of the world's rose oil"),
    "25": dict(local="Област Търговище", dialect="Turkish, spoken by many", known="The Preslav-region forests and wine", region="Moesia",
               monastery="Krasno Gradishte Monastery", rose="Targovishte's wines"),
    "26": dict(local="Област Хасково", river="Maritsa", landmark="Aleksandrovo Thracian tomb and the Virgin Mary statue",
               known="The Aleksandrovo tomb's frescoes and the Svilengrad crossing to Turkey and Greece", region="Thrace", rose="Haskovo's wines"),
    "27": dict(local="Област Шумен", landmark="The Madara Rider and the Founders of the Bulgarian State Monument", unesco="The Madara Rider",
               historic="Pliska and Preslav, capitals of the First Bulgarian Empire", known="Pliska, Preslav, the Madara Rider and Shumensko beer",
               drink="Shumensko beer", region="Moesia (north-east)", monastery="The rock monastery at Madara"),
    "28": dict(local="Област Ямбол", river="Tundzha", landmark="Kabile, a Thracian and Roman town", known="Kabile and the Tundzha plain",
               region="Northern Thrace", rose="Yambol's wines"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
