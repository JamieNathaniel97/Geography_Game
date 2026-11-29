"""Norway's 15 counties (fylker, from the 2024 reform) (Norway_plan.md): the config for tools/build_country.py and the
Learning card facts. Card fact fields: see tools/at_facts.py; Norway's own three: fjord (a fjord or glacier), sami (the
Sámi area), resource (oil and gas, fishing or hydropower). Written from general knowledge and the downloaded Wikipedia
articles (tools/downloads/no/wiki/); facts not found are left out.
Shapes: Natural Earth has the 19 counties from before 2020: they're dissolved into the 2024 15 with MERGE (Innlandet =
Hedmark + Oppland, Agder = Aust- + Vest-Agder, Vestland = Hordaland + Sogn og Fjordane, Trøndelag = Sør- + Nord-Trøndelag,
the rest renumbered). A few municipalities that changed county since (Asker's Røyken and Hurum, Jevnaker and Lunner to
Akershus; Svelvik to Buskerud; Halsa and Rindal to Trøndelag; Skånland's Tjeldsund to Troms) are drawn in their old county.
Svalbard, Jan Mayen and Bouvet Island are left off (not counties).
Populations: Statistics Norway, 1 January 2026 (table 07459, its open API); the counties add up to the national total,
5,627,400. Areas: the county articles. Games 5 and 6 use the county coats of arms (Oslo's is the city's: it is both).
"""

A3, A2 = "NOR", "NO"
WINDOW = (1.5, 57.2, 33.0, 71.6)      # mainland Norway and its neighbours, with room for a tall phone screen
DETAIL = (4.4, 57.8, 31.3, 71.3)      # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Norway, 1 January 2026 (07459)", "2026", 5627400
FLAGS, EMBLEMS = "coats", True
DROP = ("21", "X01~")                 # Svalbard, Bouvet Island
MERGE = {"31": ["01"], "32": ["02"], "33": ["06"], "34": ["04", "05"], "39": ["07"], "40": ["08"], "42": ["09", "10"],
         "46": ["12", "14"], "50": ["16", "17"], "55": ["19"], "56": ["20"]}
DETAIL_TOL = 0.0035                   # the fjords and skerries
CAP_LL = {"Oslo": [10.752, 59.913], "Stavanger": [5.733, 58.970], "Molde": [7.160, 62.737], "Bodø": [14.405, 67.280],
          "Sarpsborg": [11.110, 59.284], "Lillestrøm": [11.049, 59.956], "Drammen": [10.205, 59.744], "Hamar": [11.068, 60.795],
          "Tønsberg": [10.408, 59.267], "Skien": [9.610, 59.209], "Kristiansand": [7.996, 58.146], "Bergen": [5.324, 60.393],
          "Steinkjer": [11.495, 64.015], "Tromsø": [18.955, 69.649], "Vadsø": [29.749, 70.074]}

K = "County"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "03": P("Oslo", "Oslo", 728714, 454, "Oslove", kind="County and city"),
    "11": P("Rogaland", "Stavanger", 508922, 9377),
    "15": P("Møre og Romsdal", "Molde", 273169, 14356, "More og Romsdal", "More and Romsdal"),
    "18": P("Nordland", "Bodø", 243272, 38155, "Nordlánnda", capAlt=["Bodo"]),
    "31": P("Østfold", "Sarpsborg", 316448, 4181, "Ostfold"),
    "32": P("Akershus", "Lillestrøm", 749207, 4918, capAlt=["Lillestrom"],
            capNote="the county's largest town (its offices are in Oslo, outside the county)"),
    "33": P("Buskerud", "Drammen", 272981, 14694),
    "34": P("Innlandet", "Hamar", 379488, 52072),
    "39": P("Vestfold", "Tønsberg", 259332, 2168, capAlt=["Tonsberg"], notTypo=["Vestland"]),
    "40": P("Telemark", "Skien", 177923, 15298),
    "42": P("Agder", "Kristiansand", 323930, 16434, capAlt=["Arendal"]),
    "46": P("Vestland", "Bergen", 658342, 33871, notTypo=["Vestfold"]),
    "50": P("Trøndelag", "Steinkjer", 489166, 42202, "Trondelag", "Trööndelage", capAlt=["Trondheim"]),
    "55": P("Troms", "Tromsø", 171218, 25877, "Romsa", "Tromssa", capAlt=["Tromso", "Romsa"]),
    "56": P("Finnmark", "Vadsø", 75288, 48618, "Finnmárku", "Finmarkku", "Finnmarku", capAlt=["Vadso", "Čáhcesuolu"]),
}

FACTS = {
    "03": dict(local="Oslo", dish="Brunost (brown cheese) on waffles", festival="Holmenkollen Ski Festival and the Nobel Peace Prize ceremony",
               club="Vålerenga and Lyn", landmark="The Opera House, the Royal Palace and the Holmenkollen ski jump",
               person="Edvard Munch (painter, grew up in Oslo)", known="The capital: the Munch Museum, the Viking Ship Museum and the Oslofjord",
               company="Equinor (state oil company, offices in Oslo) and Telenor", fjord="The Oslofjord",
               resource="The Government Pension Fund, the world's largest sovereign wealth fund, run from Oslo on oil money"),
    "11": dict(local="Rogaland", club="Viking FK (Stavanger)", wonder="Preikestolen (Pulpit Rock) and Kjeragbolten", landmark="Stavanger's old wooden town",
               historic="The Battle of Hafrsfjord (c. 872), where Harald Fairhair united Norway", known="Stavanger, Norway's oil capital, and Lysefjord",
               company="Equinor (headquarters in Stavanger)", fjord="Lysefjord, under Preikestolen",
               resource="Oil and gas: the Norwegian Petroleum Museum and the North Sea fields run from Stavanger"),
    "15": dict(local="Møre og Romsdal", dish="Bacalao (salt cod stew), from Kristiansund's klippfisk", club="Molde FK and Aalesunds FK",
               wonder="The Trollstigen road and the Atlantic Road", landmark="Ålesund's Art Nouveau town", unesco="Geirangerfjord (with Nærøyfjord)",
               known="Ålesund, Molde's jazz festival and roads over the sea", fjord="Geirangerfjord and the Seven Sisters waterfall",
               resource="Fishing and klippfisk (dried salt cod) from Ålesund and Kristiansund"),
    "18": dict(local="Nordland / Nordlánnda", club="FK Bodø/Glimt", wonder="Saltstraumen, the world's strongest tidal current, and the Lofoten Islands",
               landmark="Reine in Lofoten", unesco="The Vega Archipelago", known="Lofoten, the Arctic Circle, and the midnight sun",
               fjord="Svartisen glacier and the Lofoten fjords", sami="Lule and Southern Sámi areas",
               resource="Lofoten cod fishing (stockfish, dried on racks every winter)"),
    "31": dict(local="Østfold", river="Glomma, Norway's longest river, reaches the sea at Fredrikstad", landmark="Fredrikstad's fortified old town",
               known="Fredrikstad, Halden's Fredriksten fortress and the Swedish border", company="Borregaard (Sarpsborg)"),
    "32": dict(local="Akershus", landmark="Oslo Airport, Gardermoen", historic="Eidsvoll, where Norway's constitution was signed on 17 May 1814",
               known="Oslo's suburbs, Eidsvoll and Norway's main airport", city="Lillestrøm"),
    "33": dict(local="Buskerud", wonder="Hardangervidda's eastern edge", unesco="The Rjukan–Notodden industrial site (shared with Telemark)",
               landmark="The Kongsberg Silver Mines", known="Kongsberg's silver mines, Hallingdal and Geilo's ski slopes",
               company="Kongsberg Gruppen (defence and maritime technology)", resource="Hydropower in Hallingdal and Numedal"),
    "34": dict(local="Innlandet", festival="The Birkebeiner ski race (Rena to Lillehammer)", river="Glomma and Gudbrandsdalslågen",
               high="Galdhøpiggen (2,469 m), Norway's highest point", wonder="Jotunheimen and Rondane National Parks",
               landmark="Lillehammer's 1994 Olympic ski jumps", known="Mountains, Lake Mjøsa and Lillehammer", fjord="Lake Mjøsa, Norway's largest lake", sami="Southern Sámi reindeer herding in the north-east"),
    "39": dict(local="Vestfold", historic="The Oseberg and Gokstad Viking ship burials", landmark="Tønsberg, Norway's oldest town",
               known="Viking ship graves, beaches and summer towns like Sandefjord", resource="Whaling, once based in Sandefjord"),
    "40": dict(local="Telemark", unesco="The Rjukan–Notodden industrial heritage site", landmark="Heddal Stave Church, Norway's largest",
               person="Henrik Ibsen (playwright, born in Skien)", known="The Telemark Canal, telemark skiing and the heavy-water sabotage at Vemork",
               resource="Hydropower: Vemork's power station made Norsk Hydro"),
    "42": dict(local="Agder", club="IK Start (Kristiansand)", landmark="Kristiansand Zoo and Amusement Park, and Lindesnes Lighthouse",
               known="Sørlandet, Norway's southern coast of white wooden towns and summer holidays", resource="Hydropower and smelting"),
    "46": dict(local="Vestland", dish="Raspeballer and fish soup in Bergen's fish market", club="SK Brann (Bergen)", festival="The Bergen International Festival",
               wonder="Hardangerfjord, Sognefjord and the Jostedal glacier", landmark="Bryggen's wooden wharf in Bergen", unesco="Bryggen, Urnes Stave Church and Nærøyfjord",
               person="Edvard Grieg (composer, born in Bergen)", known="Bergen, fjords, the Flåm Railway and Hardanger's fruit orchards",
               fjord="Sognefjord, Norway's longest and deepest fjord", resource="Oil and gas (Troll field, Mongstad and Kollsnes), salmon farming and hydropower"),
    "50": dict(local="Trøndelag / Trööndelage", club="Rosenborg BK (Trondheim)", festival="St Olav's Festival in Trondheim",
               landmark="Nidaros Cathedral in Trondheim", unesco="Røros Mining Town and the Circumference", historic="The Battle of Stiklestad (1030), where St Olav fell",
               known="Trondheim, Norway's first capital, and its university NTNU", city="Trondheim (the county seat is Steinkjer)",
               sami="Southern Sámi areas round Snåsa and Røros", resource="Salmon farming on Frøya and Hitra"),
    "55": dict(local="Troms / Romsa / Tromssa", club="Tromsø IL", landmark="Tromsø's Arctic Cathedral", wonder="The northern lights over Tromsø and Senja's peaks",
               known="Tromsø, 'the gateway to the Arctic', and the island of Senja", fjord="Lyngen Alps and their glaciers", sami="Northern Sámi areas and Kven villages",
               resource="Fishing and fish farming"),
    "56": dict(local="Finnmark / Finnmárku / Finmarkku", dialect="Northern Sámi (official in Kautokeino and Karasjok) and Kven", wonder="North Cape (Nordkapp)",
               unesco="The Rock Art of Alta", landmark="The Sámi Parliament in Karasjok", known="North Cape, the Sámi, reindeer and the Russian border",
               city="Alta (the county seat is Vadsø)", sami="The heart of Sápmi: Kautokeino and Karasjok", resource="Snøhvit gas field and Hammerfest LNG, and king crab"),
}
