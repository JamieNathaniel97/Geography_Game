"""The Democratic Republic of the Congo's 26 provinces (since the 2015 split of the old 11), Kinshasa included
(DR_Congo_plan.md): the config for tools/build_country.py and the Learning card facts. Card fact fields: see
tools/at_facts.py; DR Congo's own three: lang (main language: Lingala, Swahili, Kikongo, Tshiluba), mineral (cobalt,
copper, diamonds...), river (river or rainforest). French names; the main national language on the card. Written from
general knowledge and the downloaded Wikipedia articles (tools/downloads/cd/wiki/); facts not found are left out.
Shapes: geoBoundaries COD ADM1 (OpenStreetMap-derived, ODbL: "© OpenStreetMap contributors" on the map), the only
up-to-date source (Natural Earth has the 11 provinces before 2015); cut to Natural Earth's outline (CLIP_A3).
Populations: the National Institute of Statistics' estimates for mid-2020 (via Wikidata), the only complete set by
province: there has been no census since 1984. They add up to 105,586,600. Areas: the provinces' articles. No games 5
and 6 (only 1 provincial flag on Commons).
"""

A3, A2 = "COD", "CD"
CONT = "Africa"
WINDOW = (8.0, -18.0, 36.0, 9.5)      # DR Congo and its neighbours, with room for a tall phone screen
DETAIL = (12.2, -13.5, 31.4, 5.4)     # where the high-resolution shoreline (the short coast and the great lakes) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "National Institute of Statistics, estimates for mid-2020 (no census since 1984)", "2020", 105586600
FLAGS = "no-flags"
CLIP_A3 = True
_G = {"BC": "Kongo-Central", "BU": "Lower Uele", "EQ": "Équateur", "HK": "Haut-Katanga", "HL": "Haut-Lomami", "HU": "Upper Uele", "IT": "Ituri",
      "KC": "Central Kasai", "KE": "Kasai-Oriental", "KG": "Kwango", "KL": "Kwilu", "KN": "Kinshasa", "KS": "Kasai", "LO": "Lomami", "LU": "Lualaba",
      "MA": "Maniema", "MN": "Mai-Ndombe", "MO": "Mongala", "NK": "North Kivu", "NU": "Nord-Ubangi", "SA": "Sankuru", "SK": "South Kivu", "SU": "Sud-Ubangi",
      "TA": "Tanganyika", "TO": "Tshopo", "TU": "Tshuapa"}
SHAPES = dict(file="geoboundaries/COD_ADM1.geojson", name="shapeName", groups={c: [n] for c, n in _G.items()})
CAP_LL = {"Matadi": [13.450, -5.817], "Buta": [24.733, 2.800], "Mbandaka": [18.267, 0.050], "Lubumbashi": [27.479, -11.664], "Kamina": [25.000, -8.733],
          "Isiro": [27.617, 2.767], "Bunia": [30.250, 1.567], "Kananga": [22.417, -5.896], "Mbuji-Mayi": [23.600, -6.133], "Kenge": [16.817, -4.800],
          "Bandundu": [17.367, -3.317], "Kinshasa": [15.307, -4.322], "Tshikapa": [20.800, -6.417], "Kabinda": [24.483, -6.133], "Kolwezi": [25.467, -10.717],
          "Kindu": [25.917, -2.950], "Inongo": [18.267, -1.950], "Lisala": [21.517, 2.150], "Goma": [29.229, -1.679], "Gbadolite": [21.000, 4.283],
          "Lusambo": [23.450, -4.967], "Bukavu": [28.857, -2.508], "Gemena": [19.767, 3.250], "Kalemie": [29.183, -5.933], "Kisangani": [25.200, 0.517],
          "Boende": [20.867, -0.283]}

K = "Province"


def P(name, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Province", f"Province du {name}", f"Province de {name}"] + list(names), capital=cap, capAlt=list(capAlt), pop=pop,
                area=area, **{"kind": K, **kw})


PARTS = {
    "BC": P("Kongo Central", "Matadi", 6838500, 53920, "Kongo-Central", "Bas-Congo"),
    "BU": P("Bas-Uélé", "Buta", 1369600, 148331, "Bas-Uele", "Lower Uele", notTypo=["Haut-Uélé"]),
    "EQ": P("Équateur", "Mbandaka", 1856000, 103902, "Equateur", "Equator"),
    "HK": P("Haut-Katanga", "Lubumbashi", 5718800, 132425, "Upper Katanga", notTypo=["Haut-Lomami"]),
    "HL": P("Haut-Lomami", "Kamina", 3662800, 108204, "Upper Lomami", notTypo=["Haut-Katanga", "Lomami"]),
    "HU": P("Haut-Uélé", "Isiro", 2242500, 89683, "Haut-Uele", "Upper Uele", notTypo=["Bas-Uélé"]),
    "IT": P("Ituri", "Bunia", 4392200, 65658),
    "KC": P("Kasaï-Central", "Kananga", 4045300, 59111, "Kasai-Central", "Central Kasai", notTypo=["Kasaï", "Kasaï-Oriental"]),
    "KE": P("Kasaï-Oriental", "Mbuji-Mayi", 3864300, 9545, "Kasai-Oriental", "East Kasai", "Eastern Kasai", notTypo=["Kasaï", "Kasaï-Central"]),
    "KG": P("Kwango", "Kenge", 2618700, 89974, notTypo=["Kwilu"]),
    "KL": P("Kwilu", "Bandundu", 6682300, 78219, capAlt=["Kikwit"], notTypo=["Kwango"]),
    "KN": dict(name="Kinshasa", names=["Kinshasa city-province", "Ville de Kinshasa", "Kin"], capital="Kinshasa", pop=14565700, area=9965,
               kind="Capital city-province"),
    "KS": P("Kasaï", "Tshikapa", 3417000, 95631, "Kasai", notTypo=["Kasaï-Central", "Kasaï-Oriental"]),
    "LO": P("Lomami", "Kabinda", 3001900, 56426, notTypo=["Haut-Lomami"]),
    "LU": P("Lualaba", "Kolwezi", 3183300, 121308),
    "MA": P("Maniema", "Kindu", 2856300, 132520),
    "MN": P("Mai-Ndombe", "Inongo", 2254100, 127465, "Mai Ndombe", "Maï-Ndombe"),
    "MO": P("Mongala", "Lisala", 2114100, 58141),
    "NK": P("North Kivu", "Goma", 8147400, 59483, "Nord-Kivu", notTypo=["South Kivu"]),
    "NU": P("Nord-Ubangi", "Gbadolite", 1542500, 56644, "North Ubangi", notTypo=["Sud-Ubangi"]),
    "SA": P("Sankuru", "Lusambo", 2593400, 105000),
    "SK": P("South Kivu", "Bukavu", 7066400, 64791, "Sud-Kivu", notTypo=["North Kivu"]),
    "SU": P("Sud-Ubangi", "Gemena", 2987100, 51648, "South Ubangi", notTypo=["Nord-Ubangi"]),
    "TA": P("Tanganyika", "Kalemie", 3792200, 134940),
    "TO": P("Tshopo", "Kisangani", 2829700, 199567, notTypo=["Tshuapa"]),
    "TU": P("Tshuapa", "Boende", 1944500, 132940, notTypo=["Tshopo"]),
}

FACTS = {
    "BC": dict(river="Congo (its mouth and the Inga falls)", wonder="The Inga Falls and the Mangroves National Park", known="Matadi's port, the Inga dams and the only coast",
               company="The Inga hydroelectric dams", lang="Kikongo", historic="The Kingdom of Kongo (from the 14th century)", mineral="Cement and the Inga dams' power",
               rforest="The Congo's mouth and Mayombe forest"),
    "BU": dict(river="Uele", known="Buta, forests and okapi country", lang="Lingala and Zande", rforest="The northern rainforest and savanna"),
    "EQ": dict(river="Congo (on the Equator)", known="Mbandaka, on the Equator, and the Congo river", lang="Lingala", rforest="The central rainforest, on the Equator",
               wonder="Lake Tumba"),
    "HK": dict(club="TP Mazembe (Lubumbashi)", known="Lubumbashi, the copper capital", company="Gécamines and the copper mines", lang="Swahili",
               mineral="Copper and cobalt: the Copperbelt", historic="The Katanga secession (1960–63)"),
    "HL": dict(wonder="Upemba National Park", known="Kamina, lakes and Upemba National Park", lang="Swahili and Kiluba", historic="The Luba Kingdom's heartland",
               mineral="Copper and cobalt (west)"),
    "HU": dict(wonder="Garamba National Park", unesco="Garamba National Park", known="Gold mines (Kibali) and Garamba's last northern white rhinos (gone since 2008)",
               company="Kibali gold mine", lang="Lingala and Zande", mineral="Gold (Kibali, one of Africa's largest)"),
    "IT": dict(wonder="The Okapi Wildlife Reserve", unesco="Okapi Wildlife Reserve", known="Bunia, gold and the okapi reserve; long troubled by conflict",
               lang="Swahili and Lendu", mineral="Gold", rforest="The Ituri rainforest, home of the Mbuti"),
    "KC": dict(known="Kananga and the Kasai river", lang="Tshiluba", mineral="Diamonds", river="Kasai and Lulua"),
    "KE": dict(known="Mbuji-Mayi, the diamond capital", company="MIBA (diamonds)", lang="Tshiluba", mineral="Diamonds: Mbuji-Mayi's mines", river="Sankuru"),
    "KG": dict(known="Kenge and the Kwango river's savanna", lang="Kikongo", river="Kwango", historic="The Yaka kingdom"),
    "KL": dict(known="Kikwit and Bandundu, palm oil and the Kwilu river", lang="Kikongo", river="Kwilu and Kasai", mineral="Palm oil"),
    "KN": dict(dish="Moambe chicken and fufu", drink="Primus beer", club="AS Vita Club and DC Motema Pembe", river="Congo (the Pool Malebo)",
               landmark="The Boulevard du 30 Juin and the Palais du Peuple", known="Kinshasa, Africa's biggest French-speaking city, across the river from Brazzaville",
               festival="", person="Papa Wemba and Koffi Olomide (rumba singers)", lang="Lingala", unesco="Congolese rumba (intangible heritage)",
               rforest="The Pool Malebo, where the river widens between the two capitals"),
    "KS": dict(known="Tshikapa and diamond digging", lang="Tshiluba and Tshokwe", mineral="Diamonds (artisanal)", historic="The Kuba Kingdom's lands"),
    "LO": dict(known="Kabinda and the Lomami river", lang="Tshiluba and Songye", river="Lomami"),
    "LU": dict(known="Kolwezi, the world's largest cobalt mines", company="Tenke Fungurume and Kamoto mines", lang="Swahili", mineral="Cobalt: most of the world's supply"),
    "MA": dict(river="Congo (the Lualaba)", known="Kindu, tin and the upper Congo river", lang="Swahili", mineral="Tin and coltan"),
    "MN": dict(wonder="Lake Mai-Ndombe", known="Lake Mai-Ndombe, forests and bonobos", lang="Lingala", rforest="The Mai-Ndombe forest, with bonobos"),
    "MO": dict(river="Congo", known="Lisala, on the Congo river; Mobutu's homeland", person="Mobutu Sese Seko (born in Lisala)", lang="Lingala"),
    "NK": dict(wonder="Virunga National Park: mountain gorillas and the Nyiragongo volcano", unesco="Virunga National Park", known="Goma, Lake Kivu and the Virunga volcanoes",
               lang="Swahili", mineral="Coltan and tin", rforest="Virunga's mountain gorillas"),
    "NU": dict(known="Gbadolite, Mobutu's 'Versailles of the jungle'", landmark="Mobutu's palace ruins at Gbadolite", lang="Lingala and Ngbandi", river="Ubangi"),
    "SA": dict(river="Sankuru and Lomami", known="Lusambo and the Sankuru river", person="Patrice Lumumba (first prime minister, born in Onalua)", lang="Tetela and Tshiluba"),
    "SK": dict(wonder="Kahuzi-Biega National Park (eastern lowland gorillas) and Lake Kivu", unesco="Kahuzi-Biega National Park", known="Bukavu, Lake Kivu and gorillas",
               lang="Swahili", mineral="Gold and coltan", rforest="Kahuzi-Biega's gorillas"),
    "SU": dict(known="Gemena, farming and the Ubangi river", lang="Lingala and Ngbaka", river="Ubangi"),
    "TA": dict(wonder="Lake Tanganyika, the world's second-deepest lake", known="Kalemie on Lake Tanganyika", lang="Swahili", mineral="Tin and coltan", river="Lake Tanganyika and the Lukuga"),
    "TO": dict(river="Congo (Boyoma Falls)", wonder="Boyoma Falls (Stanley Falls)", known="Kisangani, the river port where the Congo becomes navigable", lang="Lingala and Swahili",
               rforest="The Boyoma Falls and the central rainforest"),
    "TU": dict(known="Boende, remote rainforest and bonobos (Salonga)", wonder="Salonga National Park, Africa's largest tropical rainforest reserve", unesco="Salonga National Park",
               lang="Lingala and Mongo", rforest="Salonga National Park"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
