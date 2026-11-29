"""Finland's 19 regions (maakunnat / landskap) (Finland_plan.md): the config for tools/build_country.py and the Learning
card facts. Card fact fields: see tools/at_facts.py; Finland's own three: lakes (lakes and forest), lang (Finnish/Swedish
bilingual or not), sauna (a sauna or sisu tradition). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/fi/wiki/); facts not found are left out.
Shapes: Natural Earth's 18 mainland regions, plus Åland, which Natural Earth keeps as its own "country" (ALD): its
municipalities are dissolved into FI-01 (so no OpenStreetMap/ODbL data is needed). Natural Earth's line between
Kymenlaakso and Päijät-Häme is from before 2021 (Iitti moved to Päijät-Häme then): the populations are current.
Populations: Statistics Finland, 31 December 2025 (table 11ra, its open API); the regions add up to the national total,
5,652,881. Areas: the region articles (Åland: its land area). Games 5 and 6 use the regions' coats of arms.
"""

A3, A2 = "FIN", "FI"
WINDOW = (15.0, 58.8, 35.5, 70.4)     # Finland and its neighbours, with room for a tall phone screen
DETAIL = (19.0, 59.6, 31.7, 70.2)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Finland, 31 December 2025 (11ra)", "2025", 5652881
FLAGS, EMBLEMS = "coats", True
EXTRA_A3 = {"01": "ALD"}              # Åland: its own adm0 in Natural Earth
DETAIL_TOL = 0.0035                   # the archipelagos and lakes, as for Sweden
CAP_LL = {"Mariehamn": [19.945, 60.097], "Lappeenranta": [28.188, 61.058], "Seinäjoki": [22.840, 62.790], "Mikkeli": [27.273, 61.689],
          "Kajaani": [27.728, 64.226], "Hämeenlinna": [24.464, 60.996], "Kokkola": [23.131, 63.838], "Jyväskylä": [25.747, 62.242],
          "Kotka": [26.946, 60.467], "Rovaniemi": [25.729, 66.503], "Tampere": [23.761, 61.498], "Vaasa": [21.616, 63.096],
          "Joensuu": [29.763, 62.601], "Oulu": [25.472, 65.012], "Kuopio": [27.678, 62.893], "Lahti": [25.661, 60.983],
          "Pori": [21.797, 61.485], "Helsinki": [24.941, 60.170], "Turku": [22.267, 60.452]}

K = "Region"


def P(name, fi, sv, seat, pop, area, *names, capAlt=(), **kw):
    n = [x for x in dict.fromkeys([fi, sv] + list(names)) if x != name]
    return dict(name=name, names=n, capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "01": P("Åland", "Ahvenanmaa", "Åland", "Mariehamn", 30836, 1580, "Aland", "Åland Islands", "Aland Islands", capAlt=["Maarianhamina"],
            kind="Autonomous region"),
    "02": P("South Karelia", "Etelä-Karjala", "Södra Karelen", "Lappeenranta", 124238, 6873, "Etela-Karjala", capAlt=["Villmanstrand"],
            notTypo=["North Karelia"]),
    "03": P("South Ostrobothnia", "Etelä-Pohjanmaa", "Södra Österbotten", "Seinäjoki", 189474, 14000, "Etela-Pohjanmaa", "Southern Ostrobothnia",
            capAlt=["Seinajoki"], notTypo=["North Ostrobothnia", "Ostrobothnia"]),
    "04": P("South Savo", "Etelä-Savo", "Södra Savolax", "Mikkeli", 128144, 18768, "Etela-Savo", "Southern Savonia", capAlt=["S:t Michel"],
            notTypo=["North Savo"]),
    "05": P("Kainuu", "Kainuu", "Kajanaland", "Kajaani", 69193, 22687, capAlt=["Kajana"]),
    "06": P("Kanta-Häme", "Kanta-Häme", "Egentliga Tavastland", "Hämeenlinna", 168957, 5706, "Kanta-Hame", "Tavastia Proper", capAlt=["Hameenlinna", "Tavastehus"]),
    "07": P("Central Ostrobothnia", "Keski-Pohjanmaa", "Mellersta Österbotten", "Kokkola", 67498, 6463, "Keski-Pohjanmaa", capAlt=["Karleby"],
            notTypo=["Ostrobothnia"]),
    "08": P("Central Finland", "Keski-Suomi", "Mellersta Finland", "Jyväskylä", 273731, 19950, "Keski-Suomi", capAlt=["Jyvaskyla"]),
    "09": P("Kymenlaakso", "Kymenlaakso", "Kymmenedalen", "Kotka", 156198, 4559, "Kymmene"),
    "10": P("Lapland", "Lappi", "Lappland", "Rovaniemi", 176215, 100366, "Finnish Lapland"),
    "11": P("Pirkanmaa", "Pirkanmaa", "Birkaland", "Tampere", 548910, 14469, capAlt=["Tammerfors"]),
    "12": P("Ostrobothnia", "Pohjanmaa", "Österbotten", "Vaasa", 179555, 7583, "Osterbotten", capAlt=["Vasa"],
            notTypo=["South Ostrobothnia", "Central Ostrobothnia", "North Ostrobothnia"]),
    "13": P("North Karelia", "Pohjois-Karjala", "Norra Karelen", "Joensuu", 161418, 21584, "Pohjois-Karjala", notTypo=["South Karelia"]),
    "14": P("North Ostrobothnia", "Pohjois-Pohjanmaa", "Norra Österbotten", "Oulu", 417939, 37149, "Pohjois-Pohjanmaa", "Northern Ostrobothnia",
            capAlt=["Uleåborg"], notTypo=["South Ostrobothnia", "Ostrobothnia"]),
    "15": P("North Savo", "Pohjois-Savo", "Norra Savolax", "Kuopio", 248512, 20367, "Pohjois-Savo", "Northern Savonia", notTypo=["South Savo"]),
    "16": P("Päijät-Häme", "Päijät-Häme", "Päijänne-Tavastland", "Lahti", 204522, 6257, "Paijat-Hame", "Päijänne Tavastia", capAlt=["Lahtis"]),
    "17": P("Satakunta", "Satakunta", "Satakunda", "Pori", 210112, 8412, capAlt=["Björneborg"]),
    "18": P("Uusimaa", "Uusimaa", "Nyland", "Helsinki", 1799629, 9568, capAlt=["Helsingfors"]),
    "19": P("Southwest Finland", "Varsinais-Suomi", "Egentliga Finland", "Turku", 497800, 10910, "Varsinais-Suomi", "Finland Proper", capAlt=["Åbo", "Abo"]),
}

FACTS = {
    "01": dict(local="Ahvenanmaa / Åland", dish="Åland pancake (Ålandspannkaka) with prune jam", festival="Åland's Midsummer poles",
               historic="Demilitarised and autonomous since 1921, by a League of Nations ruling", landmark="Kastelholm Castle and the Bomarsund fortress ruins",
               known="Some 6,700 islands, its own flag and stamps, and sailing ships (the Pommern in Mariehamn)",
               lakes="Few lakes: a granite archipelago of rocks and pines", lang="Swedish only: Finland's only monolingual Swedish region"),
    "02": dict(local="Etelä-Karjala", dish="Vety, Lappeenranta's meat pie", wonder="Lake Saimaa's southern shore", landmark="Lappeenranta fortress",
               known="Lake Saimaa, the Saimaa Canal and the border with Russia", company="UPM and Stora Enso paper mills", lakes="Saimaa, Finland's largest lake",
               lang="Finnish"),
    "03": dict(local="Etelä-Pohjanmaa", festival="Provinssi rock festival and the Seinäjoki tango festival (Tangomarkkinat)",
               landmark="Alvar Aalto's town centre in Seinäjoki", known="Flat fields, big barns, tango and independent-minded 'häjyt'",
               lakes="Few lakes: Finland's broad plain of farmland", lang="Finnish", sauna="Smoke saunas on the old farmsteads"),
    "04": dict(local="Etelä-Savo", festival="The Savonlinna Opera Festival", wonder="Linnansaari National Park, home of the Saimaa ringed seal",
               landmark="Olavinlinna, a medieval castle on an island in Savonlinna", known="Lakes and summer cottages: the heart of Lake Saimaa",
               lakes="The region is about a quarter water: Saimaa's maze of islands", lang="Finnish",
               sauna="Lakeside cottage saunas, with a jump into the lake"),
    "05": dict(local="Kainuu", wonder="Hossa National Park", historic="Elias Lönnrot collected songs for the Kalevala in the east", landmark="Kajaani Castle ruins",
               known="Forests, the Winter War battle of Suomussalmi, and Vuokatti's ski slopes", lakes="Oulujärvi, a great lake; over 80% forest",
               lang="Finnish", sauna="Sisu: the Winter War battles of Suomussalmi and the Raate road (1939–40)"),
    "06": dict(local="Kanta-Häme", landmark="Häme Castle in Hämeenlinna", person="Jean Sibelius (composer, born in Hämeenlinna)",
               known="Häme Castle, the Iittala glassworks and Sibelius's birthplace", company="Iittala (glass, Hämeenlinna)",
               lakes="Lake Vanajavesi", lang="Finnish"),
    "07": dict(local="Keski-Pohjanmaa", landmark="Kokkola's old wooden town, Neristan", known="Ostrobothnian farms and Kokkola's port",
               lang="Finnish, with a Swedish-speaking minority"),
    "08": dict(local="Keski-Suomi", festival="Rally Finland (the 'Thousand Lakes Rally') round Jyväskylä", landmark="Alvar Aalto's buildings in Jyväskylä",
               person="Alvar Aalto (architect, grew up in Jyväskylä)", unesco="Petäjävesi Old Church", known="Lakes, rallying and Alvar Aalto",
               lakes="Päijänne, Finland's deepest and second-largest lake, in the south", lang="Finnish"),
    "09": dict(local="Kymenlaakso", club="KTP (Kotka)", river="Kymijoki", landmark="The Maritime Centre Vellamo in Kotka", unesco="Verla groundwood and board mill",
               known="Paper mills on the Kymi river and Kotka's port", company="UPM and Stora Enso paper mills", lang="Finnish"),
    "10": dict(local="Lappi", dialect="Sámi languages (Northern, Inari and Skolt Sámi)", dish="Sautéed reindeer (poronkäristys) with lingonberries",
               high="Halti (1,324 m), Finland's highest point", wonder="The northern lights, and the midnight sun", landmark="Santa Claus Village on the Arctic Circle",
               unesco="The Struve Geodetic Arc (shared)", known="Santa Claus, reindeer, the Sámi, and ski resorts like Levi and Ylläs",
               lakes="Inarijärvi; fells and endless forests", lang="Finnish, with Sámi in the north",
               sauna="Ice-hole swimming after the sauna"),
    "11": dict(local="Pirkanmaa", dish="Mustamakkara (black sausage)", festival="Tampere Film Festival", club="Ilves and Tappara (ice hockey)",
               landmark="Tampere's red-brick mills by the Tammerkoski rapids", known="Tampere, 'the Manchester of Finland', between two lakes", company="Nokia began in the town of Nokia", lakes="Näsijärvi and Pyhäjärvi",
               lang="Finnish", sauna="Tampere, 'the sauna capital of the world', with its public saunas such as Rajaportti"),
    "12": dict(local="Pohjanmaa / Österbotten", unesco="The Kvarken Archipelago (with Sweden's High Coast)", landmark="The Replot Bridge, Finland's longest",
               known="The Kvarken's rising land, and Vaasa, Finland's sunniest city", company="Wärtsilä engines (Vaasa)", lakes="Few lakes: a flat coast that rises from the sea",
               lang="Bilingual: about half Swedish-speaking, the most of any mainland region"),
    "13": dict(local="Pohjois-Karjala", dish="Karelian pasties (karjalanpiirakka)", wonder="Koli National Park, the 'national landscape'",
               known="Karelian culture, Koli's hills and the Orthodox church", lakes="Pielinen, and Koli's view over it", lang="Finnish"),
    "14": dict(local="Pohjois-Pohjanmaa", club="Kärpät (ice hockey, Oulu)", festival="The Air Guitar World Championships in Oulu",
               wonder="Oulanka National Park and the Karhunkierros trail", known="Oulu, a technology city on the Gulf of Bothnia, and Hailuoto island",
               company="Nokia's mobile networks (Oulu)", lakes="Oulujoki river; lakes and bogs inland", lang="Finnish"),
    "15": dict(local="Pohjois-Savo", dish="Kalakukko, fish baked inside a rye loaf", club="KalPa (ice hockey, Kuopio)", landmark="Puijo Tower above Kuopio",
               known="Kuopio's lakes, kalakukko and the Savo dialect's humour", lakes="Kallavesi, round Kuopio", lang="Finnish",
               sauna="Jätkänkämppä in Kuopio, one of the world's largest smoke saunas"),
    "16": dict(local="Päijät-Häme", club="Pelicans (ice hockey, Lahti)", landmark="The Lahti ski jumps", known="Lahti's Salpausselkä ski games and its symphony orchestra",
               lakes="Päijänne, Finland's deepest lake", lang="Finnish"),
    "17": dict(local="Satakunta", festival="Pori Jazz", river="Kokemäenjoki", unesco="Old Rauma's wooden town and the Sammallahdenmäki Bronze Age cairns",
               known="Pori Jazz, Old Rauma and the Yyteri beach", company="Olkiluoto nuclear power plant (Eurajoki)", lang="Finnish"),
    "18": dict(local="Uusimaa / Nyland", dish="Karelian pasties and salmon soup (lohikeitto)", festival="Helsinki Festival and Flow Festival",
               club="HJK Helsinki and Jokerit", landmark="Helsinki Cathedral and Senate Square, and the Oodi library", unesco="The Suomenlinna sea fortress",
               person="Linus Torvalds (creator of Linux, born in Helsinki)", known="Helsinki, the capital, and a third of Finland's people",
               company="Kone, Supercell and Marimekko", lakes="Nuuksio National Park's forests and lakes", lang="Bilingual: Finnish and Swedish",
               sauna="Löyly and Allas Sea Pool, public saunas by the sea in Helsinki"),
    "19": dict(local="Varsinais-Suomi / Egentliga Finland", club="TPS (Turku)", landmark="Turku Castle and Turku Cathedral", festival="Ruisrock, Finland's oldest rock festival",
               person="Paavo Nurmi (runner, born in Turku)", known="Turku, Finland's oldest city and first capital, and the Archipelago Sea",
               company="Meyer Turku (cruise ships)", lakes="The Archipelago Sea, with some 20,000 islands", lang="Finnish, with bilingual towns in the archipelago"),
}
