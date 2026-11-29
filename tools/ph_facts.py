"""The Philippines' 18 regions (Philippines_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; the Philippines' own three: group (island group: Luzon, Visayas, Mindanao), lang
(main language), volc (a volcano or beach). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ph/wiki/); facts not found are left out.
Shapes: Natural Earth has 118 provinces and cities and geoBoundaries' ADM1 has 17 regions (before the Negros Island Region
of 2024), so the 18 are dissolved from geoBoundaries' ADM2 provinces (87; NAMRIA, PSA and OCHA, CC BY 3.0 IGO, credited
on the map) with the current membership: the Negros Island Region (2024: Negros Occidental, Negros Oriental, Siquijor);
Sulu in the Zamboanga Peninsula since the Supreme Court took it out of Bangsamoro (2024); Cotabato City in Bangsamoro.
(The 63 barangays of Cotabato province in Bangsamoro's Special Geographic Area are drawn in Soccsksargen.) Sabah (claimed by
the Philippines) and Scarborough Shoal follow the disputes layer. The 82 provinces are downloaded for a possible second set.
Populations: the 2024 census (Philippine Statistics Authority, 1 July 2024; via Wikidata), regions as published;
Zamboanga Peninsula with Sulu added (1,146,097), and Bangsamoro as the national total less the other 17 (the census counted
Sulu in Bangsamoro). They add up to the national total, 112,729,484. Areas: from the shapes.
No games 5 and 6: the regions have no official flags.
"""

A3, A2 = "PHL", "PH"
CONT = "Asia"
WINDOW = (112.5, 3.5, 131.0, 22.0)    # the Philippines and its seas, with room for a tall phone screen
DETAIL = (116.9, 4.5, 126.7, 21.2)    # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Philippine Statistics Authority, 2024 census", "2024", 112729484
FLAGS = "no-flags"
SHAPES = dict(file="geoboundaries/PHL_ADM2.geojson", name="shapeName", groups={
    "00": ["NCR, City of Manila, First District", "NCR, Second District", "NCR, Third District", "NCR, Fourth District"],
    "15": ["Abra", "Apayao", "Benguet", "Ifugao", "Kalinga", "Mountain Province"],
    "01": ["Ilocos Norte", "Ilocos Sur", "La Union", "Pangasinan"],
    "02": ["Batanes", "Cagayan", "Isabela", "Nueva Vizcaya", "Quirino"],
    "03": ["Aurora", "Bataan", "Bulacan", "Nueva Ecija", "Pampanga", "Tarlac", "Zambales"],
    "40": ["Batangas", "Cavite", "Laguna", "Quezon", "Rizal"],
    "41": ["Marinduque", "Occidental Mindoro", "Oriental Mindoro", "Palawan", "Romblon"],
    "05": ["Albay", "Camarines Norte", "Camarines Sur", "Catanduanes", "Masbate", "Sorsogon"],
    "06": ["Aklan", "Antique", "Capiz", "Guimaras", "Iloilo"],
    "18": ["Negros Occidental", "Negros Oriental", "Siquijor"],
    "07": ["Bohol", "Cebu"],
    "08": ["Biliran", "Eastern Samar", "Leyte", "Northern Samar", "Samar", "Southern Leyte"],
    "09": ["Zamboanga del Norte", "Zamboanga del Sur", "Zamboanga Sibugay", "City of Isabela", "Sulu"],
    "10": ["Bukidnon", "Camiguin", "Lanao del Norte", "Misamis Occidental", "Misamis Oriental"],
    "11": ["Compostela Valley", "Davao del Norte", "Davao del Sur", "Davao Occidental", "Davao Oriental"],
    "12": ["Cotabato", "Sarangani", "South Cotabato", "Sultan Kudarat"],
    "13": ["Agusan del Norte", "Agusan del Sur", "Dinagat Islands", "Surigao del Norte", "Surigao del Sur"],
    "14": ["Basilan", "Lanao del Sur", "Maguindanao", "Tawi-Tawi", "Cotabato City"]})
CAP_LL = {"Calamba": [121.165, 14.212], "Calapan": [121.180, 13.411], "Koronadal": [124.848, 6.500], "Pagadian": [123.437, 7.826],
          "San Fernando, La Union": [120.317, 16.616], "San Fernando, Pampanga": [120.689, 15.035], "Cotabato City": [124.247, 7.223],
          "Iloilo City": [122.564, 10.720], "Cebu City": [123.891, 10.316], "Davao City": [125.613, 7.073]}

K = "Region"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "00": P("Metro Manila", "Manila", 14001751, 599, "National Capital Region", "NCR", "Manila", "Kalakhang Maynila", capAlt=["Maynila"], kind="National Capital Region"),
    "15": P("Cordillera", "Baguio", 1808985, 18193, "Cordillera Administrative Region", "CAR", "Cordillera Region"),
    "01": P("Ilocos Region", "San Fernando, La Union", 5342453, 12310, "Ilocos", "Region I", "Region 1", capAlt=["San Fernando"]),
    "02": P("Cagayan Valley", "Tuguegarao", 3777608, 26390, "Region II", "Region 2"),
    "03": P("Central Luzon", "San Fernando, Pampanga", 12989074, 21309, "Region III", "Region 3", capAlt=["San Fernando"]),
    "40": P("Calabarzon", "Calamba", 16933234, 15849, "CALABARZON", "Region IV-A", "Southern Tagalog Mainland"),
    "41": P("Mimaropa", "Calapan", 3245446, 26792, "MIMAROPA", "Region IV-B", "Southwestern Tagalog Region"),
    "05": P("Bicol Region", "Legazpi", 6064426, 17318, "Bicol", "Bikol", "Region V", "Region 5"),
    "06": P("Western Visayas", "Iloilo City", 4861911, 12383, "Region VI", "Region 6", capAlt=["Iloilo"], notTypo=["Eastern Visayas"]),
    "18": P("Negros Island Region", "Bacolod", 4904944, 13114, "Negros", "NIR", "Region XVIII", capAlt=["Dumaguete"]),
    "07": P("Central Visayas", "Cebu City", 6640875, 8837, "Region VII", "Region 7", capAlt=["Cebu"]),
    "08": P("Eastern Visayas", "Tacloban", 4625929, 20833, "Region VIII", "Region 8", notTypo=["Western Visayas"]),
    "09": P("Zamboanga Peninsula", "Pagadian", 5089934, 16103, "Zamboanga", "Region IX", "Region 9"),
    "10": P("Northern Mindanao", "Cagayan de Oro", 5178326, 17488, "Region X", "Region 10"),
    "11": P("Davao Region", "Davao City", 5389422, 18813, "Davao", "Region XI", "Region 11", capAlt=["Davao"]),
    "12": P("Soccsksargen", "Koronadal", 4462776, 17907, "SOCCSKSARGEN", "Region XII", "Region 12"),
    "13": P("Caraga", "Butuan", 2865196, 18604, "Region XIII", "Region 13"),
    "14": P("Bangsamoro", "Cotabato City", 4547194, 11391, "BARMM", "Bangsamoro Autonomous Region in Muslim Mindanao", "Bangsamoro Autonomous Region",
            capAlt=["Cotabato"], kind="Autonomous region"),
}
PARTS["01"]["notTypo"] = ["Central Luzon"]
for _p in PARTS.values():  # (the numbered names, "Region V", "Region 7", are a letter or digit apart: not accepted)
    _p["names"] = [n for n in _p["names"] if not n.startswith("Region ")]

L, V, M = "Luzon", "Visayas", "Mindanao"
FACTS = {
    "00": dict(local="Kalakhang Maynila", group=L, lang="Tagalog (Filipino) and English", dish="Sisig and halo-halo", festival="The Feast of the Black Nazarene in Quiapo",
               landmark="Intramuros, Rizal Park and Makati's skyline", unesco="The San Agustin Church in Intramuros (Baroque Churches of the Philippines)",
               known="The capital region: 16 cities, jeepneys, malls and Manila Bay sunsets", company="SM, Ayala, Jollibee and San Miguel", river="Pasig River",
               volc="Manila Bay's sunsets (Taal volcano is to the south, in Calabarzon)", city="Quezon City (the capital is Manila)"),
    "15": dict(local="Rehiyong Administratibo ng Cordillera", group=L, lang="Ilocano and the Cordillera languages (Kankanaey, Ibaloi)", festival="Baguio's Panagbenga flower festival",
               unesco="The Rice Terraces of the Philippine Cordilleras (Banaue, Batad)", high="Mount Pulag (2,928 m), Luzon's highest peak", landmark="The Banaue rice terraces",
               known="Rice terraces, Baguio, the 'summer capital', and Sagada's hanging coffins", volc="Mount Pulag's sea of clouds"),
    "01": dict(local="Rehiyon ng Ilocos", group=L, lang="Ilocano and Pangasinan", dish="Vigan longganisa and empanada", unesco="Vigan's Spanish colonial town, and Paoay Church",
               known="Vigan, the Hundred Islands and garlic", person="Ferdinand Marcos (president, born in Sarrat)", volc="Pagudpud's beaches and the Hundred Islands"),
    "02": dict(local="Lambak ng Cagayan", group=L, lang="Ilocano, Ibanag and Ivatan", wonder="Batanes's stone houses and green hills", river="Cagayan River, the country's longest",
               known="Batanes, the Callao caves and the Cagayan river", dish="Pancit batil patong (Tuguegarao noodles)", volc="Batanes's coast and Palaui island"),
    "03": dict(local="Gitnang Luzon", group=L, lang="Tagalog and Kapampangan", dish="Pampanga's sisig and tocino ('the culinary capital')", festival="The Giant Lantern Festival (San Fernando)",
               known="Rice fields, Clark and Subic former US bases, and Kapampangan cooking", historic="Malolos, seat of the first Philippine Republic (1899)",
               volc="Mount Pinatubo, whose 1991 eruption was the century's second-largest"),
    "40": dict(local="Calabarzon", group=L, lang="Tagalog", dish="Batangas lomi and kapeng barako coffee", person="José Rizal (national hero, born in Calamba)",
               landmark="Aguinaldo Shrine in Kawit, where independence was declared (1898)", known="Factories, Tagaytay's views and the Pahiyas festival (Lucban)",
               festival="The Pahiyas harvest festival", volc="Taal Volcano, a volcano in a lake on an island in a lake", city="Antipolo (the regional centre is Calamba)"),
    "41": dict(local="Mimaropa", group=L, lang="Tagalog and Cuyonon", unesco="The Puerto Princesa Underground River and Tubbataha Reefs", wonder="El Nido and Coron's lagoons",
               known="Palawan, often voted the world's best island, and Mindoro", festival="The Moriones festival (Marinduque)", volc="El Nido's limestone cliffs and beaches"),
    "05": dict(local="Rehiyon ng Bicol", group=L, lang="Bikol", dish="Bicol express (pork in coconut milk and chillies) and laing", wonder="Mayon Volcano's perfect cone",
               known="Mayon, chilli dishes, whale sharks at Donsol and CamSur's surfing", festival="The Peñafrancia festival (Naga)", volc="Mayon Volcano"),
    "06": dict(local="Kanlurang Bisayas", group=V, lang="Hiligaynon and Kinaray-a", dish="La Paz batchoy (Iloilo noodle soup)", festival="The Ati-Atihan (Kalibo) and Dinagyang (Iloilo)",
               unesco="Miagao Church (Baroque Churches of the Philippines)", known="Boracay, Iloilo's churches and the Ati-Atihan", volc="Boracay's White Beach"),
    "18": dict(local="Rehiyon ng Pulo ng Negros", group=V, lang="Hiligaynon and Cebuano", festival="Bacolod's MassKara Festival", known="Sugar plantations and Bacolod's chicken inasal, and Dumaguete",
               dish="Chicken inasal", landmark="The Ruins in Talisay", volc="Mount Kanlaon, an active volcano, and Apo Island's reefs"),
    "07": dict(local="Gitnang Bisayas", group=V, lang="Cebuano", dish="Cebu lechon (roast pig)", festival="The Sinulog festival (Cebu)", landmark="Magellan's Cross and the Chocolate Hills",
               historic="The Battle of Mactan (1521), where Lapulapu defeated Magellan", known="Cebu, the oldest Spanish city, and Bohol's Chocolate Hills and tarsiers",
               wonder="The Chocolate Hills", volc="Panglao's beaches and the Chocolate Hills"),
    "08": dict(local="Silangang Bisayas", group=V, lang="Waray and Cebuano", landmark="The San Juanico Bridge", historic="The Leyte landing (1944), where MacArthur returned",
               known="Typhoon Haiyan (2013), the San Juanico Bridge and Samar's caves", volc="Kalanggaman island's sandbar"),
    "09": dict(local="Tangway ng Zamboanga", group=M, lang="Chavacano, Cebuano and Tausug", known="Zamboanga City, 'Asia's Latin city', and Sulu", dish="Satti and curacha crabs",
               landmark="Fort Pilar in Zamboanga City", historic="The Sultanate of Sulu (1405)", city="Zamboanga City (the regional centre is Pagadian)", volc="Zamboanga's pink sand beach (Great Santa Cruz Island)"),
    "10": dict(local="Hilagang Mindanao", group=M, lang="Cebuano and Maranao", known="Cagayan de Oro's white-water rafting and Bukidnon's pineapples", wonder="Camiguin's volcanoes and springs",
               volc="Camiguin, the island born of fire, and White Island"),
    "11": dict(local="Rehiyon ng Davao", group=M, lang="Cebuano", dish="Durian", festival="The Kadayawan harvest festival", high="Mount Apo (2,954 m), the country's highest point",
               unesco="Mount Hamiguitan Wildlife Sanctuary", known="Davao City, durian, the Philippine eagle and Mount Apo", volc="Mount Apo"),
    "12": dict(local="Soccsksargen", group=M, lang="Hiligaynon, Cebuano and Maguindanao", known="General Santos, 'the tuna capital', and Lake Sebu's T'boli", festival="The T'nalak festival",
               volc="Lake Sebu's waterfalls and Mount Matutum"),
    "13": dict(local="Caraga", group=M, lang="Cebuano and Surigaonon", wonder="Siargao's Cloud 9 surf break and Enchanted River", known="Siargao, surfing and nickel mines",
               volc="Siargao's beaches and lagoons"),
    "14": dict(local="Bangsamoro", group=M, lang="Maguindanao, Maranao and Tausug", dish="Pastil (rice with shredded meat)", landmark="The Grand Mosque of Cotabato",
               historic="The Sultanate of Maguindanao, and autonomy since 2019", known="The Muslim autonomous region: Lake Lanao, Marawi and Tawi-Tawi", wonder="Lake Lanao",
               volc="Tawi-Tawi's beaches and Bud Bongao"),
}
