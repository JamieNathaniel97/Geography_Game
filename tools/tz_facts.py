"""Tanzania's 31 regions (26 on the mainland, 5 on Zanzibar) (Tanzania_plan.md): the config for tools/build_country.py
and the Learning card facts. Card fact fields: see tools/at_facts.py; Tanzania's own three: park (safari park or
mountain), ethnic (main ethnic group), coast (Swahili coast or spice island). The local name is the Swahili name
(Wikidata), on the card. Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/tz/wiki/);
facts not found are left out.
Shapes: geoBoundaries TZA ADM1 (the 31 regions, National Bureau of Statistics 2019; CC BY 4.0: credited on the map), cut
to Natural Earth's outline (CLIP_A3). Natural Earth has 30 (no Songwe). Zanzibar's 5 regions get island ovals. Lake
Malawi's border (Tanzania claims to the middle of the lake, Malawi all of it) is the disputes layer's (added for this map:
tools/disputes_facts.py EXTRA) and opens its dispute card.
Populations: the 2022 census (NBS; via Wikidata, with Pemba's two regions from the census, 272,091 and 271,350, as
Wikidata's are projections); they add up to the national total, 61,741,120. Areas: the regions' articles. No games 5
and 6 (no regional flags).
"""

A3, A2 = "TZA", "TZ"
CONT = "Africa"
WINDOW = (25.0, -15.5, 44.5, 3.0)     # Tanzania, the Indian Ocean, the great lakes and the neighbours, for a tall phone screen
DETAIL = (29.3, -11.8, 40.5, -0.9)    # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "National Bureau of Statistics, 2022 census", "2022", 61741120
FLAGS = "no-flags"
CLIP_A3 = True
_G = {"01": "Arusha", "02": "Dar-es-salaam", "03": "Dodoma", "04": "Iringa", "05": "Kagera", "06": "Kaskazini Pemba", "07": "Kaskazini Unguja", "08": "Kigoma",
      "09": "Kilimanjaro", "10": "Kusini Pemba", "11": "Kusini Unguja", "12": "Lindi", "13": "Mara", "14": "Mbeya", "15": "Mjini Magharibi", "16": "Morogoro",
      "17": "Mtwara", "18": "Mwanza", "19": "Pwani", "20": "Rukwa", "21": "Ruvuma", "22": "Shinyanga", "23": "Singida", "24": "Tabora", "25": "Tanga",
      "26": "Manyara", "27": "Geita", "28": "Katavi", "29": "Njombe", "30": "Simiyu", "31": "Songwe"}
SHAPES = dict(file="geoboundaries/TZA_ADM1.geojson", name="shapeName", groups={c: [n] for c, n in _G.items()})
ISLES = [("06", (39.76, -5.00), 0.17, 0.13), ("10", (39.72, -5.32), 0.17, 0.13), ("07", (39.33, -5.85), 0.15, 0.13),
         ("15", (39.15, -6.16), 0.12, 0.10), ("11", (39.48, -6.20), 0.15, 0.15)]
CAP_LL = {"Arusha": [36.683, -3.367], "Dar es Salaam": [39.283, -6.817], "Dodoma": [35.742, -6.173], "Iringa": [35.693, -7.770], "Bukoba": [31.812, -1.332],
          "Wete": [39.722, -5.063], "Mkokotoni": [39.252, -5.874], "Kigoma": [29.627, -4.877], "Moshi": [37.340, -3.335], "Mkoani": [39.650, -5.367],
          "Koani": [39.316, -6.133], "Lindi": [39.714, -9.997], "Musoma": [33.800, -1.500], "Mbeya": [33.460, -8.900], "Zanzibar City": [39.199, -6.165],
          "Morogoro": [37.661, -6.821], "Mtwara": [40.183, -10.267], "Mwanza": [32.900, -2.517], "Kibaha": [38.917, -6.767], "Sumbawanga": [31.617, -7.967],
          "Songea": [35.650, -10.683], "Shinyanga": [33.421, -3.662], "Singida": [34.743, -4.816], "Tabora": [32.800, -5.017], "Tanga": [39.100, -5.069],
          "Babati": [35.747, -4.212], "Geita": [32.231, -2.872], "Mpanda": [31.067, -6.343], "Njombe": [34.767, -9.333], "Bariadi": [33.989, -2.800],
          "Vwawa": [32.932, -9.111]}

K = "Region"


def P(short, sw, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=f"{short} Region", names=[short, f"Mkoa wa {sw}", sw] + list(names), capital=cap, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "01": P("Arusha", "Arusha", "Arusha", 2356255, 37576),
    "02": P("Dar es Salaam", "Dar es Salaam", "Dar es Salaam", 5383728, 1599, "Dar"),
    "03": P("Dodoma", "Dodoma", "Dodoma", 3085625, 41311),
    "04": P("Iringa", "Iringa", "Iringa", 1192728, 35503),
    "05": P("Kagera", "Kagera", "Bukoba", 2989299, 35686),
    "06": P("North Pemba", "Pemba Kaskazini", "Wete", 272091, 574, "Pemba North", "Kaskazini Pemba", notTypo=["South Pemba Region"]),
    "07": P("North Unguja", "Unguja Kaskazini", "Mkokotoni", 257290, 470, "Unguja North", "Zanzibar North", "Kaskazini Unguja", notTypo=["South Unguja Region"]),
    "08": P("Kigoma", "Kigoma", "Kigoma", 2470967, 37040),
    "09": P("Kilimanjaro", "Kilimanjaro", "Moshi", 1861934, 13250),
    "10": P("South Pemba", "Pemba Kusini", "Mkoani", 271350, 332, "Pemba South", "Kusini Pemba", notTypo=["North Pemba Region"]),
    "11": P("South Unguja", "Unguja Kusini", "Koani", 195873, 854, "Unguja South", "Zanzibar South", "Kusini Unguja", notTypo=["North Unguja Region"]),
    "12": P("Lindi", "Lindi", "Lindi", 1194028, 66040),
    "13": P("Mara", "Mara", "Musoma", 2372015, 21760),
    "14": P("Mbeya", "Mbeya", "Mbeya", 2343754, 35954),
    "15": P("Mjini Magharibi", "Unguja Mjini Magharibi", "Zanzibar City", 893169, 230, "Zanzibar Urban/West", "Zanzibar West", "Urban West",
            capAlt=["Zanzibar", "Stone Town"]),
    "16": P("Morogoro", "Morogoro", "Morogoro", 3197104, 70624),
    "17": P("Mtwara", "Mtwara", "Mtwara", 1634947, 16710),
    "18": P("Mwanza", "Mwanza", "Mwanza", 3699872, 25233),
    "19": P("Pwani", "Pwani", "Kibaha", 2024947, 32547, "Coast Region", "Coast"),
    "20": P("Rukwa", "Rukwa", "Sumbawanga", 1540519, 27765),
    "21": P("Ruvuma", "Ruvuma", "Songea", 1848794, 63669),
    "22": P("Shinyanga", "Shinyanga", "Shinyanga", 2241299, 18901),
    "23": P("Singida", "Singida", "Singida", 2008058, 49340),
    "24": P("Tabora", "Tabora", "Tabora", 3391679, 72150),
    "25": P("Tanga", "Tanga", "Tanga", 2615597, 26677),
    "26": P("Manyara", "Manyara", "Babati", 1892502, 44522),
    "27": P("Geita", "Geita", "Geita", 2977608, 20054),
    "28": P("Katavi", "Katavi", "Mpanda", 1152958, 45843),
    "29": P("Njombe", "Njombe", "Njombe", 889946, 21347),
    "30": P("Simiyu", "Simiyu", "Bariadi", 2140497, 25212),
    "31": P("Songwe", "Songwe", "Vwawa", 1344687, 27656),
}

FACTS = {
    "01": dict(local="Mkoa wa Arusha", wonder="Ngorongoro Crater and Arusha National Park (Mount Meru)", unesco="Ngorongoro Conservation Area",
               known="The safari capital: Ngorongoro, Serengeti's edge and Tanzanite", high="Mount Meru (4,562 m)", park="Ngorongoro Crater", ethnic="Maasai and Arusha (Waarusha)",
               coast=""),
    "02": dict(local="Mkoa wa Dar es Salaam", dish="Nyama choma and chipsi mayai", club="Simba SC and Young Africans (Yanga)", landmark="Kariakoo market and the Askari Monument",
               known="Tanzania's biggest city and port, and its former capital", company="Port of Dar es Salaam", ethnic="Zaramo (and people from everywhere)",
               coast="The Swahili coast: Dar es Salaam, 'haven of peace'"),
    "03": dict(local="Mkoa wa Dodoma", known="Dodoma, the official capital since 1996, and its vineyards", drink="Dodoma wine", ethnic="Gogo", park="", coast=""),
    "04": dict(local="Mkoa wa Iringa", wonder="Ruaha National Park, one of Africa's largest", known="Ruaha's elephants and Iringa's hills", park="Ruaha National Park", ethnic="Hehe",
               historic="Chief Mkwawa's Hehe resistance to the Germans (1891–98)"),
    "05": dict(local="Mkoa wa Kagera", wonder="Lake Victoria's western shore", known="Bukoba, bananas, coffee and Lake Victoria", ethnic="Haya", park="Rubondo Island (part)"),
    "06": dict(local="Mkoa wa Pemba Kaskazini", known="Pemba's cloves and diving", ethnic="Pemba Swahili", coast="Pemba, 'the green island', most of the world's cloves once came from here"),
    "07": dict(local="Mkoa wa Unguja Kaskazini", wonder="Nungwi and Kendwa beaches", known="Zanzibar's northern beaches and dhow builders", ethnic="Zanzibari Swahili",
               coast="Nungwi's beaches and dhow yards"),
    "08": dict(local="Mkoa wa Kigoma", wonder="Gombe Stream and Mahale Mountains, with chimpanzees", known="Lake Tanganyika, Gombe's chimpanzees (Jane Goodall) and Ujiji",
               historic="Ujiji, where Stanley met Livingstone (1871)", park="Gombe Stream National Park", ethnic="Ha"),
    "09": dict(local="Mkoa wa Kilimanjaro", high="Kilimanjaro (5,895 m), Africa's highest mountain", unesco="Kilimanjaro National Park", known="Kilimanjaro and its coffee",
               drink="Kilimanjaro coffee", park="Mount Kilimanjaro", ethnic="Chaga"),
    "10": dict(local="Mkoa wa Pemba Kusini", known="Cloves and the Misali Island reef", ethnic="Pemba Swahili", coast="Pemba's cloves and Misali Island"),
    "11": dict(local="Mkoa wa Unguja Kusini", wonder="Jozani Forest, home of the red colobus", known="Jozani Forest, Paje's beaches and seaweed farming", ethnic="Zanzibari Swahili",
               coast="Spice farms and Jozani Forest"),
    "12": dict(local="Mkoa wa Lindi", landmark="Kilwa Kisiwani's ruins", unesco="The Ruins of Kilwa Kisiwani and Songo Mnara", known="Kilwa, a medieval Swahili trading city, and Selous (part)",
               historic="Kilwa, once the richest town on the Swahili coast", park="Nyerere (Selous) National Park (part)", ethnic="Mwera", coast="Kilwa's Swahili ruins"),
    "13": dict(local="Mkoa wa Mara", wonder="The Serengeti (part) and Lake Victoria", unesco="Serengeti National Park", person="Julius Nyerere (first president, born in Butiama)",
               known="The Serengeti's migration, Lake Victoria and Nyerere's birthplace", park="The Serengeti's northern migration crossing", ethnic="Kurya and Luo"),
    "14": dict(local="Mkoa wa Mbeya", wonder="Kitulo Plateau, 'the Serengeti of flowers', and Lake Nyasa's north shore", known="Tea, coffee and the southern highlands",
               park="Kitulo National Park", ethnic="Nyakyusa and Safwa"),
    "15": dict(local="Mkoa wa Unguja Mjini Magharibi", landmark="Stone Town's House of Wonders and the Old Fort", unesco="Stone Town of Zanzibar",
               person="Freddie Mercury (born in Stone Town)", historic="The Sultanate of Zanzibar, and the 1896 war, the shortest ever (38 minutes)",
               known="Stone Town, spices and Zanzibar's history", ethnic="Zanzibari Swahili", coast="Stone Town, the Spice Island's old capital"),
    "16": dict(local="Mkoa wa Morogoro", wonder="Mikumi and Udzungwa national parks and Nyerere National Park (part)", known="The Uluguru mountains, sugar and Mikumi",
               park="Mikumi National Park", ethnic="Luguru"),
    "17": dict(local="Mkoa wa Mtwara", known="Cashews and the Mnazi Bay marine park, on the Mozambique border", ethnic="Makonde", coast="Mikindani, an old Swahili town"),
    "18": dict(local="Mkoa wa Mwanza", wonder="Lake Victoria, Africa's largest lake", landmark="Bismarck Rock, Mwanza", known="Mwanza, 'the rock city', fishing and gold",
               ethnic="Sukuma", park="Saanane Island National Park"),
    "19": dict(local="Mkoa wa Pwani", wonder="Mafia Island's whale sharks", known="Bagamoyo, the old caravan port, and Mafia Island", historic="Bagamoyo, end of the slave and ivory caravans",
               park="Saadani National Park, where the bush meets the beach", ethnic="Zaramo and Kwere", coast="Bagamoyo and Mafia Island"),
    "20": dict(local="Mkoa wa Rukwa", wonder="Lake Rukwa and Kalambo Falls (on the Zambian border)", known="Lake Rukwa and the Kalambo Falls", ethnic="Fipa"),
    "21": dict(local="Mkoa wa Ruvuma", known="Songea, tobacco and the Maji Maji rebellion museum", historic="The Maji Maji rebellion against German rule (1905–07)", ethnic="Ngoni"),
    "22": dict(local="Mkoa wa Shinyanga", known="Diamonds (the Williamson mine) and cotton", company="Williamson Diamond Mine (Mwadui)", ethnic="Sukuma"),
    "23": dict(local="Mkoa wa Singida", known="Lakes Singida and Kindai, sunflowers and onions", ethnic="Nyaturu (Rimi) and Nyiramba"),
    "24": dict(local="Mkoa wa Tabora", known="Tabora, an old caravan crossroads, and honey and tobacco", historic="Kazeh (Tabora), a hub of the 19th-century caravan trade", ethnic="Nyamwezi"),
    "25": dict(local="Mkoa wa Tanga", wonder="The Usambara mountains and Amboni caves", known="Sisal, the Usambara mountains and Pangani's beaches", ethnic="Sambaa and Digo",
               coast="Pangani and Tanga, old Swahili ports"),
    "26": dict(local="Mkoa wa Manyara", wonder="Lake Manyara and Tarangire National Park", known="Tarangire's elephants, Lake Manyara and tanzanite at Mererani",
               park="Tarangire National Park", ethnic="Iraqw and Maasai", company="Tanzanite mines (Mererani)"),
    "27": dict(local="Mkoa wa Geita", known="Gold: the Geita gold mine", company="Geita Gold Mine", ethnic="Sukuma", park="Rubondo Island National Park"),
    "28": dict(local="Mkoa wa Katavi", wonder="Katavi National Park, remote and full of hippos", known="Katavi National Park", park="Katavi National Park", ethnic="Fipa and Konongo"),
    "29": dict(local="Mkoa wa Njombe", known="Tea, potatoes and the Kipengere range; the coldest region", ethnic="Bena", wonder="Lake Nyasa's eastern shore (part)"),
    "30": dict(local="Mkoa wa Simiyu", wonder="The Serengeti (part) and Lake Victoria's shore", known="Cotton and the Serengeti's western corridor", park="The Serengeti's western corridor", ethnic="Sukuma"),
    "31": dict(local="Mkoa wa Songwe", known="Coffee and the Mbozi meteorite, one of the world's largest", wonder="The Mbozi meteorite (16 tonnes)", ethnic="Nyiha and Nyamwanga"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
