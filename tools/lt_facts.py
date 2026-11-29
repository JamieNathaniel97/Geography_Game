"""Lithuania's 10 counties (apskritys) (Lithuania_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Lithuania's own three: eth (ethnographic region), basket (basketball club),
fort (hill fort or castle). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/lt/wiki/); facts not found are left out.
Populations: Statistics Lithuania, resident population at the beginning of 2026 (dataflow S3R167_M3010203, its open
SDMX API); the counties add up to the national total, 2,887,592. Areas: the counties' Wikipedia infoboxes. Games 5 and 6
use the county flags (official).
"""

A3, A2 = "LTU", "LT"
WINDOW = (19.0, 52.8, 28.8, 57.6)     # Lithuania and its neighbours, with room for a tall phone screen
DETAIL = (20.9, 53.8, 26.9, 56.5)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Lithuania, 1 January 2026 (S3R167)", "2026", 2887592
CAP_LL = {"Tauragė": [22.290, 55.252], "Telšiai": [22.248, 55.982], "Utena": [25.600, 55.498], "Marijampolė": [23.351, 54.559],
          "Alytus": [24.050, 54.396]}

C = "County"


def P(short, local, seat, pop, area, *names, **kw):
    return dict(name=f"{short} County", names=[short, f"{local} apskritis", local] + list(names), capital=seat, pop=pop, area=area, kind=C, **kw)


PARTS = {
    "AL": P("Alytus", "Alytaus", "Alytus", 130630, 5418),
    "KU": P("Kaunas", "Kauno", "Kaunas", 587094, 8086),
    "KL": P("Klaipėda", "Klaipėdos", "Klaipėda", 345218, 5222),
    "MR": P("Marijampolė", "Marijampolės", "Marijampolė", 131348, 4466),
    "PN": P("Panevėžys", "Panevėžio", "Panevėžys", 203565, 7878),
    "SA": P("Šiauliai", "Šiaulių", "Šiauliai", 263692, 8537),
    "TA": P("Tauragė", "Tauragės", "Tauragė", 88803, 4409),
    "TE": P("Telšiai", "Telšių", "Telšiai", 128136, 4349),
    "UT": P("Utena", "Utenos", "Utena", 120394, 7191),
    "VL": P("Vilnius", "Vilniaus", "Vilnius", 888712, 9730),
}

FACTS = {
    "AL": dict(local="Alytaus apskritis", wonder="Dzūkija National Park: pine forests full of mushrooms and berries", historic="Dzūkija",
               person="M. K. Čiurlionis (painter and composer, grew up in Druskininkai)", known="Dzūkija's forests and mushrooms, and the spa town of Druskininkai",
               eth="Dzūkija"),
    "KU": dict(local="Kauno apskritis", club="FK Kauno Žalgiris", river="The Nemunas and the Neris, which meet in Kaunas", festival="Kaunas Jazz",
               wonder="The Nemunas Loops Regional Park", historic="Kaunas was Lithuania's capital between the wars (1920–1939)",
               landmark="Kaunas Castle and the city's interwar modernist buildings", unesco="Modernist Kaunas: Architecture of Optimism, 1919–1939",
               person="Czesław Miłosz (Nobel Prize-winning poet, born near Kėdainiai)", known="Lithuania's second city and its interwar capital",
               eth="Aukštaitija and Suvalkija", basket="Žalgiris Kaunas", fort="Kaunas Castle and the forts of the Kaunas Fortress"),
    "KL": dict(local="Klaipėdos apskritis", festival="The Klaipėda Sea Festival", club="FK Atlantas", river="Danė",
               wonder="The Curonian Spit's great dunes", historic="Lithuania Minor (the Klaipėda Region, once Memelland)",
               landmark="Klaipėda's Old Town and the Ännchen von Tharau statue", unesco="The Curonian Spit (shared with Russia)",
               known="Lithuania's only seaport, and the seaside resort of Palanga", eth="Lithuania Minor and Samogitia", basket="BC Neptūnas"),
    "MR": dict(local="Marijampolės apskritis", club="FK Sūduva", historic="Sūduva (Suvalkija)",
               person="Vincas Kudirka (author of Lithuania's national anthem)", known="Suvalkija's farmland, and the main road and railway to Poland",
               eth="Suvalkija (Sūduva)"),
    "PN": dict(local="Panevėžio apskritis", drink="Biržai beer: Biržai is Lithuania's beer capital", landmark="Biržai Castle",
               known="Aukštaitija's farm country, and the Panevėžys Drama Theatre", eth="Aukštaitija", basket="BC Lietkabelis", fort="Biržai Castle"),
    "SA": dict(local="Šiaulių apskritis", landmark="The Hill of Crosses", historic="The Battle of Saule (1236) was fought near Šiauliai",
               known="The Hill of Crosses, and Šiauliai, 'the city of the sun'", eth="Samogitia and Aukštaitija", basket="BC Šiauliai"),
    "TA": dict(local="Tauragės apskritis", river="Jūra", known="Small towns and farmland along the Jūra valley", eth="Samogitia (Žemaitija)"),
    "TE": dict(local="Telšių apskritis", dialect="Samogitian", wonder="Žemaitija National Park and Lake Plateliai", historic="Samogitia (Žemaitija)",
               landmark="The Plokštinė Cold War missile base (now a museum)", known="The heart of Samogitia", city="Mažeikiai (the county seat is Telšiai)",
               company="ORLEN Lietuva's oil refinery in Mažeikiai", eth="Samogitia (Žemaitija)"),
    "UT": dict(local="Utenos apskritis", drink="Utenos beer", wonder="Aukštaitija National Park's lakes and forests", known="Lake country: hundreds of lakes",
               company="The Ignalina nuclear power plant (closed in 2009, being taken apart)", eth="Aukštaitija"),
    "VL": dict(local="Vilniaus apskritis", dish="Cepelinai (potato dumplings)", festival="Kaziukas Fair (St Casimir's Fair) in Vilnius", club="FK Žalgiris",
               river="Neris", high="Aukštojas Hill (294 m), Lithuania's highest point", wonder="Trakai Historical National Park",
               historic="The heart of the Grand Duchy of Lithuania", landmark="Trakai Island Castle and Gediminas' Tower",
               unesco="Vilnius Old Town, and the Kernavė archaeological site", person="Romain Gary (writer, born in Vilnius)",
               known="The capital: a baroque Old Town and the self-declared Republic of Užupis", company="Vinted (founded in Vilnius)",
               eth="Dzūkija and Aukštaitija", basket="BC Rytas Vilnius", fort="Kernavė's hill forts and Trakai Island Castle"),
}
