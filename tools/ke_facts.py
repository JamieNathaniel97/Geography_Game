"""Kenya's 47 counties (since 2013) (Kenya_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Kenya's own three: ethnic (main ethnic group), park (a wildlife park), prov (the
former province). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/ke/wiki/); facts
not found are left out.
Shapes: Natural Earth has the 8 old provinces, so the counties are geoBoundaries' ADM1 (47; RCMRD, public domain).
The Ilemi Triangle follows the disputes layer.
Populations: the 2019 census (Kenya National Bureau of Statistics), the latest; they add up to the national total,
47,564,296. Areas: "Counties of Kenya". No games 5 and 6: the county flags and seals' licences weren't checked.
"""

A3, A2 = "KEN", "KE"
CONT = "Africa"
WINDOW = (30.5, -6.5, 45.5, 6.5)      # Kenya and its neighbours, with room for a tall phone screen
DETAIL = (33.8, -4.8, 42.0, 5.2)      # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Kenya National Bureau of Statistics, 2019 census", "2019", 47564296
FLAGS = "no-flags"
SHAPES = dict(file="geoboundaries/KEN_ADM1.geojson", name="shapeName", groups=None)  # (filled in below: one county each)
CAP_LL = {"Kathwana": [37.845, -0.293], "Wote": [37.629, -1.782], "Rumuruti": [36.537, 0.273], "Mwatate": [38.380, -3.505],
          "Iten": [35.508, 0.670], "Kapenguria": [35.112, 1.239], "Ol Kalou": [36.380, -0.270], "Mbale": [34.719, 0.077], "Hola": [40.030, -1.500],
          "Maralal": [36.698, 1.097], "Kerugoya": [37.280, -0.499], "Kabarnet": [35.743, 0.492], "Kapsabet": [35.105, 0.204],
          "Kwale": [39.452, -4.174], "Isiolo": [37.582, 0.354], "Kitui": [38.011, -1.367], "Murang'a": [37.152, -0.721], "Kiambu": [36.835, -1.171],
          "Narok": [35.860, -1.078], "Kajiado": [36.776, -1.852], "Bomet": [35.342, -0.782], "Siaya": [34.288, 0.061], "Homa Bay": [34.457, -0.527],
          "Migori": [34.473, -1.063], "Nyamira": [34.935, -0.567]}

C, CO, E, NE, NY, RV, W, NB = "Central", "Coast", "Eastern", "North Eastern", "Nyanza", "Rift Valley", "Western", "Nairobi"
K = "County"


def P(name, gb, seat, pop, area, prov, *names, capAlt=(), **kw):
    return dict(name=name, gb=gb, names=[f"{name} County"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, prov=prov, **{"kind": K, **kw})


_ROWS = [
    ("01", P("Mombasa", "Mombasa", "Mombasa", 1208333, 213, CO)),
    ("02", P("Kwale", "Kwale", "Kwale", 866820, 8270, CO)),
    ("03", P("Kilifi", "Kilifi", "Kilifi", 1453787, 12246, CO)),
    ("04", P("Tana River", "Tana River", "Hola", 315943, 35376, CO)),
    ("05", P("Lamu", "Lamu", "Lamu", 143920, 6498, CO)),
    ("06", P("Taita–Taveta", "Taita Taveta", "Mwatate", 340671, 17084, CO, "Taita Taveta", "Taita-Taveta")),
    ("07", P("Garissa", "Garissa", "Garissa", 841353, 45720, NE)),
    ("08", P("Wajir", "Wajir", "Wajir", 781263, 55841, NE)),
    ("09", P("Mandera", "Mandera", "Mandera", 867457, 25798, NE)),
    ("10", P("Marsabit", "Marsabit", "Marsabit", 459785, 66923, E)),
    ("11", P("Isiolo", "Isiolo", "Isiolo", 268002, 25336, E)),
    ("12", P("Meru", "Meru", "Meru", 1545714, 7003, E)),
    ("13", P("Tharaka-Nithi", "Tharaka", "Kathwana", 393177, 2610, E, "Tharaka Nithi", "Tharaka")),
    ("14", P("Embu", "Embu", "Embu", 608599, 2556, E)),
    ("15", P("Kitui", "Kitui", "Kitui", 1136187, 24385, E)),
    ("16", P("Machakos", "Machakos", "Machakos", 1421932, 5953, E)),
    ("17", P("Makueni", "Makueni", "Wote", 987653, 8009, E)),
    ("18", P("Nyandarua", "Nyandarua", "Ol Kalou", 638289, 3108, C)),
    ("19", P("Nyeri", "Nyeri", "Nyeri", 759164, 2361, C)),
    ("20", P("Kirinyaga", "Kirinyaga", "Kerugoya", 610411, 1205, C)),
    ("21", P("Murang'a", "Murang'a", "Murang'a", 1056640, 2326, C, "Muranga", capAlt=["Muranga"])),
    ("22", P("Kiambu", "Kiambu", "Kiambu", 2417735, 2543, C)),
    ("23", P("Turkana", "Turkana", "Lodwar", 926976, 98598, RV)),
    ("24", P("West Pokot", "West Pokot", "Kapenguria", 621241, 8418, RV)),
    ("25", P("Samburu", "Samburu", "Maralal", 310327, 20183, RV)),
    ("26", P("Trans-Nzoia", "Trans Nzoia", "Kitale", 990341, 2470, RV, "Trans Nzoia")),
    ("27", P("Uasin Gishu", "Uasin Gishu", "Eldoret", 1163186, 2955, RV)),
    ("28", P("Elgeyo-Marakwet", "Elgeyo-Marakwet", "Iten", 454480, 3050, RV, "Elgeyo Marakwet")),
    ("29", P("Nandi", "Nandi", "Kapsabet", 885711, 2885, RV)),
    ("30", P("Baringo", "Baringo", "Kabarnet", 666763, 11075, RV)),
    ("31", P("Laikipia", "Laikipia", "Rumuruti", 518560, 8696, RV)),
    ("32", P("Nakuru", "Nakuru", "Nakuru", 2162202, 7496, RV)),
    ("33", P("Narok", "Narok", "Narok", 1157873, 17921, RV)),
    ("34", P("Kajiado", "Kajiado", "Kajiado", 1117840, 21293, RV)),
    ("35", P("Kericho", "Kericho", "Kericho", 901777, 2455, RV)),
    ("36", P("Bomet", "Bomet", "Bomet", 875689, 1998, RV)),
    ("37", P("Kakamega", "Kakamega", "Kakamega", 1867579, 3034, W)),
    ("38", P("Vihiga", "Vihiga", "Mbale", 590013, 531, W, capAlt=["Vihiga"])),
    ("39", P("Bungoma", "Bungoma", "Bungoma", 1670570, 2207, W)),
    ("40", P("Busia", "Busia", "Busia", 893681, 1628, W)),
    ("41", P("Siaya", "Siaya", "Siaya", 993183, 2496, NY)),
    ("42", P("Kisumu", "Kisumu", "Kisumu", 1155574, 2010, NY)),
    ("43", P("Homa Bay", "Homa Bay", "Homa Bay", 1131950, 3155, NY, "Homabay")),
    ("44", P("Migori", "Migori", "Migori", 1116436, 2586, NY)),
    ("45", P("Kisii", "Kisii", "Kisii", 1266860, 1318, NY, notTypo=["Kilifi"])),
    ("46", P("Nyamira", "Nyamira", "Nyamira", 605576, 913, NY)),
    ("47", P("Nairobi", "Nairobi", "Nairobi", 4397073, 695, NB, "Nairobi City", kind="Capital city county")),
]
_GB = {code: p.pop("gb") for code, p in _ROWS}  # (geoBoundaries' name for each county)
PARTS = {}
for code, p in _ROWS:
    p.pop("prov")
    PARTS[code] = p
SHAPES["groups"] = {c: [g] for c, g in _GB.items()}
PROV = {"01": CO, "02": CO, "03": CO, "04": CO, "05": CO, "06": CO, "07": NE, "08": NE, "09": NE, "10": E, "11": E, "12": E, "13": E, "14": E, "15": E, "16": E,
        "17": E, "18": C, "19": C, "20": C, "21": C, "22": C, "47": NB, "37": W, "38": W, "39": W, "40": W, "41": NY, "42": NY, "43": NY, "44": NY, "45": NY, "46": NY}

_F = {
    "01": dict(ethnic="Mijikenda and Swahili", dish="Biryani and pilau", landmark="Fort Jesus (Portuguese, 1593)", unesco="Fort Jesus", known="Kenya's port city and beaches", park="Haller Park"),
    "02": dict(ethnic="Digo and Duruma (Mijikenda)", park="Shimba Hills National Reserve", known="Diani Beach"),
    "03": dict(ethnic="Giriama (Mijikenda)", park="Arabuko Sokoke Forest and Watamu Marine Park", known="Malindi, Watamu and the Gede ruins", unesco="The Mijikenda Kaya forests"),
    "04": dict(ethnic="Pokomo and Orma", river="Tana, Kenya's longest", park="Tana River Primate Reserve", known="The Tana River delta"),
    "05": dict(ethnic="Bajuni and Swahili", unesco="Lamu Old Town", known="Lamu's Swahili stone town and dhows", park="Kiunga Marine Reserve"),
    "06": dict(ethnic="Taita", park="Tsavo East and Tsavo West National Parks", known="Tsavo's red elephants and the Taita Hills"),
    "07": dict(ethnic="Somali", known="Dadaab refugee camps and camel herding", park="Arawale National Reserve"),
    "08": dict(ethnic="Somali", known="Camel herding on the Somali border"),
    "09": dict(ethnic="Somali", known="Kenya's north-east corner, where Kenya, Ethiopia and Somalia meet"),
    "10": dict(ethnic="Borana, Gabra and Rendille", wonder="Lake Turkana's east shore and Koobi Fora's fossils", unesco="Lake Turkana National Parks (Sibiloi)", park="Marsabit National Park"),
    "11": dict(ethnic="Borana and Samburu", park="Buffalo Springs and Shaba reserves", known="The gateway to the north"),
    "12": dict(ethnic="Meru (Ameru)", park="Meru National Park, of Elsa the lioness", known="Miraa (khat), tea and Mount Kenya's slopes"),
    "13": dict(ethnic="Tharaka and Chuka", known="Mount Kenya's eastern slopes and the Tharaka lowlands"),
    "14": dict(ethnic="Embu", known="Mount Kenya's south-east slopes and the Seven Forks dams"),
    "15": dict(ethnic="Kamba", park="Tsavo East (part)", known="Kamba woodcarving and dry savanna"),
    "16": dict(ethnic="Kamba", known="Machakos, Kenya's first colonial capital, and Konza Technopolis"),
    "17": dict(ethnic="Kamba", park="Chyulu Hills National Park", known="Fruit farming and the Chyulu Hills"),
    "18": dict(ethnic="Kikuyu", known="Potatoes and the Aberdares' moorland", park="Aberdare National Park (part)"),
    "19": dict(ethnic="Kikuyu", high="Mount Kenya (5,199 m), Kenya's highest point", unesco="Mount Kenya National Park", park="Aberdare National Park", known="Coffee, tea, and Treetops, where Elizabeth became queen (1952)"),
    "20": dict(ethnic="Kikuyu", known="Mwea's rice fields and Mount Kenya's south side"),
    "21": dict(ethnic="Kikuyu", known="Tea, coffee and Ndakaini dam (Nairobi's water)"),
    "22": dict(ethnic="Kikuyu", known="Coffee and tea farms and Nairobi's suburbs (Thika, Ruiru)", company="Del Monte's pineapple farms at Thika"),
    "23": dict(ethnic="Turkana", wonder="Lake Turkana, the jade sea, the world's largest desert lake", unesco="Lake Turkana National Parks", known="Lake Turkana, oil and nomadic herders", park="Central Island National Park"),
    "24": dict(ethnic="Pokot", known="The Cherangani Hills and the Pokot herders"),
    "25": dict(ethnic="Samburu", park="Samburu National Reserve", known="Samburu warriors and the 'Samburu Special Five' animals"),
    "26": dict(ethnic="Luhya and Kalenjin", park="Saiwa Swamp National Park", known="Maize and Kitale's farms"),
    "27": dict(ethnic="Kalenjin (Nandi and Keiyo)", known="Eldoret, the 'City of Champions' runners", person="Many Olympic runners train here"),
    "28": dict(ethnic="Kalenjin (Keiyo and Marakwet)", wonder="The Kerio Valley escarpment", known="Iten, the 'Home of Champions' for distance runners"),
    "29": dict(ethnic="Kalenjin (Nandi)", known="Tea and the Nandi Hills; Kipchoge Keino's home"),
    "30": dict(ethnic="Kalenjin (Tugen) and Pokot", wonder="Lakes Baringo and Bogoria, with flamingos and geysers", unesco="Kenya Lake System (Bogoria)", known="Lake Bogoria's flamingos"),
    "31": dict(ethnic="Kikuyu and Maasai", park="Ol Pejeta Conservancy, home of the last northern white rhinos", known="Ranches and conservancies"),
    "32": dict(ethnic="Kikuyu and Kalenjin", park="Lake Nakuru National Park, with flamingos and rhinos", unesco="Kenya Lake System (Nakuru and Elmenteita)", known="Lake Naivasha's flower farms and Hell's Gate",
               company="Flower farms round Lake Naivasha"),
    "33": dict(ethnic="Maasai", park="Maasai Mara National Reserve and the Great Migration", known="The Maasai Mara's wildebeest migration"),
    "34": dict(ethnic="Maasai", park="Amboseli National Park, with Kilimanjaro as a backdrop", known="Amboseli's elephants and Lake Magadi"),
    "35": dict(ethnic="Kalenjin (Kipsigis)", known="Tea estates", company="Unilever and Finlay's tea estates"),
    "36": dict(ethnic="Kalenjin (Kipsigis)", known="Tea and the Mau Forest's edge"),
    "37": dict(ethnic="Luhya", park="Kakamega Forest, Kenya's last tropical rainforest", known="Kakamega Forest and bullfighting"),
    "38": dict(ethnic="Luhya", known="Kenya's most densely farmed rural county"),
    "39": dict(ethnic="Luhya (Bukusu)", wonder="Mount Elgon", park="Mount Elgon National Park", known="Maize, sugarcane and Mount Elgon's caves"),
    "40": dict(ethnic="Luhya and Teso", known="The Busia border crossing to Uganda"),
    "41": dict(ethnic="Luo", known="Lake Victoria and Barack Obama Sr.'s home village, Kogelo"),
    "42": dict(ethnic="Luo", known="Kisumu, Kenya's lake port on Lake Victoria", park="Kisumu Impala Sanctuary"),
    "43": dict(ethnic="Luo", park="Ruma National Park", known="Lake Victoria islands (Rusinga, Mfangano)"),
    "44": dict(ethnic="Luo and Kuria", known="Gold mines and the Tanzanian border"),
    "45": dict(ethnic="Kisii (Abagusii)", known="Kisii soapstone carvings and bananas"),
    "46": dict(ethnic="Kisii (Abagusii)", known="Tea and the Kisii highlands"),
    "47": dict(ethnic="Mixed (Kikuyu, Luo, Luhya, Kamba)", dish="Nyama choma and ugali", club="Gor Mahia and AFC Leopards", park="Nairobi National Park, inside the city",
               landmark="The Kenyatta International Convention Centre", known="The capital, East Africa's business hub, with a national park on its edge",
               company="Safaricom (M-Pesa) and Kenya Airways"),
}
FACTS = {c: dict(prov=PROV.get(c, RV), **f) for c, f in _F.items()}
