"""Slovenia's 12 statistical regions (NUTS 3) (Slovenia_plan.md): the config for tools/build_country.py and the Learning
card facts. Slovenia has no official top-level units, so the map has the 12 statistical regions, the usual subdivision
on maps (decided 2026-11-28; the 212 municipalities are downloaded for a possible second set later).
Card fact fields: see tools/at_facts.py; Slovenia's own three: region (historic region: Carniola, Styria, the
Littoral...), caves (caves or the Alps), wine (wine region). Written from general knowledge and the downloaded Wikipedia
articles (tools/downloads/si/wiki/); facts not found are left out.
Shapes: Natural Earth's 193 municipalities (before the 19 newer ones were split off, each inside one region), dissolved
into the 12 regions (SHAPES) with the membership in the regions' Wikipedia articles (tools/downloads/si/wiki/regions/),
as since 2015 (Litija in Central Sava; Bistrica ob Sotli and Radeče in Lower Sava). The municipalities are written from
Natural Earth to tools/downloads/si/ne_municipalities.geojson on first use.
Populations and areas: Statistical Office of the Republic of Slovenia, 1 January 2025 (the regions' table in
"Statistical regions of Slovenia"); they add up to the national total, 2,130,850. The regions have no capitals: the
capitals games use each region's main town (as Latvia's). No flag games (the regions have no symbols).
"""
import pathlib as _pl

A3, A2 = "SVN", "SI"
WINDOW = (8.5, 41.5, 21.0, 50.5)      # Slovenia and its neighbours, with room for a tall phone screen
DETAIL = (13.3, 45.4, 16.7, 46.9)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistical Office of the Republic of Slovenia, 1 January 2025", "2025", 2130850
CAP_LL = {"Murska Sobota": [16.166, 46.662], "Slovenj Gradec": [15.080, 46.510], "Celje": [15.267, 46.231], "Trbovlje": [15.054, 46.155],
          "Krško": [15.492, 45.959], "Novo Mesto": [15.169, 45.804], "Postojna": [14.215, 45.776], "Kranj": [14.355, 46.239],
          "Nova Gorica": [13.648, 45.956], "Koper": [13.729, 45.548]}

_f = _pl.Path(__file__).resolve().parent / "downloads" / "si" / "ne_municipalities.geojson"
if not _f.exists():
    import geopandas as _gpd
    _a1 = _gpd.read_file(_f.parent.parent / "ne10" / "ne_10m_admin_1_states_provinces.geojson")
    _a1[_a1["adm0_a3"] == "SVN"][["name", "iso_3166_2", "geometry"]].to_file(_f, driver="GeoJSON")

GROUPS = {
    "011": [  # Mura
        "Apace", "Beltinci", "Cankova", "Dobrovnik", "Gornja Radgona", "Gornji Petrovci", "Grad", "Hodoš", "Kobilje",
        "Križevci", "Kuzma", "Lendava", "Ljutomer", "Moravske Toplice", "Murska Sobota", "Odranci", "Puconci",
        "Radenci", "Razkrižje", "Rogašovci", "Sveti Jurij", "Turnišče", "Velika Polana", "Veržej", "Črenšovci",
        "Šalovci",],
    "012": [  # Drava
        "Benedikt", "Cerkvenjak", "Destrnik", "Dornava", "Duplek", "Gorišnica", "Hajdina", "Hoce-Slivnica", "Juršinci",
        "Kidricevo", "Kungota", "Lenart", "Lovrenc na Pohorju", "Majšperk", "Maribor", "Markovci",
        "Miklavž na Dravskem polju", "Oplotnica", "Ormož", "Pesnica", "Podlehnik", "Ptuj", "Race-Fram", "Ruše",
        "Selnica ob Dravi", "Slovenska Bistrica", "Starše", "Sveta Ana", "Sveti Andraž v Slovenskih Goricah",
        "Trnovska vas", "Videm", "Zavrc", "Šentilj", "Žetale",],
    "013": [  # Carinthia
        "Dravograd", "Mežica", "Mislinja", "Muta", "Podvelka", "Prevalje", "Radlje ob Dravi", "Ravne na Koroškem",
        "Ribnica na Pohorju", "Slovenj Gradec", "Vuzenica", "Črna na Koroškem",],
    "014": [  # Savinja
        "Braslovce", "Celje", "Dobje", "Dobrna", "Gornji Grad", "Kozje", "Laško", "Ljubno", "Luce", "Mozirje",
        "Nazarje", "Podcetrtek", "Polzela", "Prebold", "Rogatec", "Rogaška Slatina", "Slovenske Konjice", "Solcava",
        "Tabor", "Velenje", "Vitanje", "Vojnik", "Vransko", "Zrece", "Šentjur pri Celju", "Šmarje pri Jelšah",
        "Šmartno ob Paki", "Šoštanj", "Štore", "Žalec",],
    "015": [  # Central Sava
        "Hrastnik", "Litija", "Trbovlje", "Zasavska",],
    "016": [  # Lower Sava
        "Bistrica ob Sotli", "Brežice", "Krsko", "Krško", "Radece", "Sevnica",],
    "017": [  # Southeast Slovenia
        "Crnomelj", "Dolenjske Toplice", "Kocevje", "Kostel", "Loški Potok", "Metlika", "Mirna Pec", "Novo Mesto",
        "Ribnica", "Semic", "Sodražica", "Trebnje", "Šentjernej", "Škocjan", "Žužemberk",],
    "018": [  # Littoral–Inner Carniola
        "Bloke", "Cerknica", "Ilirska Bistrica", "Loška dolina", "Pivka", "Postojna",],
    "021": [  # Central Slovenia
        "Borovnica", "Brezovica", "Dobrepolje", "Dobrova-Polhov Gradec", "Dol pri Ljubljani", "Domžale", "Grosuplje",
        "Horjul", "Ig", "Ivancna Gorica", "Kamnik", "Komenda", "Ljubljana", "Logatec", "Lukovica", "Medvode", "Mengeš",
        "Moravce", "Trzin", "Velike Lašče", "Vodice", "Vrhnika", "Škofljica", "Šmartno in Litiji",],
    "022": [  # Upper Carniola
        "Bled", "Bohinj", "Cerklje na Gorenjskem", "Gorenja vas-Poljane", "Jesenice", "Jezersko", "Kranj",
        "Kranjska Gora", "Naklo", "Preddvor", "Radovljica", "Tržič", "Šenčur", "Škofja Loka", "Železniki", "Žiri",
        "Žirovnica",],
    "023": [  # Gorizia
        "Ajdovščina", "Bovec", "Brda", "Cerkno", "Idrija", "Kanal", "Kobarid", "Miren-Kostanjevica", "Nova Goriška",
        "Tolmin", "Vipava", "Šempeter-Vrtojba",],
    "024": [  # Coastal–Karst
        "Divaca", "Hrpelje-Kozina", "Izola", "Komen", "Koper", "Piran", "Sežana",],
}
SHAPES = dict(file="ne_municipalities.geojson", name="name", groups=GROUPS)

K = "Statistical region"
NOTE = "the main town: statistical regions have no capital"


def P(name, sl, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Statistical Region", sl, f"{sl} regija", f"{sl} statistična regija"] + list(names), capital=seat,
                capAlt=list(capAlt), capNote=f"{seat} ({NOTE})", pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "011": P("Mura", "Pomurska", "Murska Sobota", 113172, 1337, "Pomurje", "Prekmurje"),
    "012": P("Drava", "Podravska", "Maribor", 331815, 2170, "Podravje"),
    "013": P("Carinthia", "Koroška", "Slovenj Gradec", 70358, 1041, "Koroska", "Slovenian Carinthia", "Koroška regija"),
    "014": P("Savinja", "Savinjska", "Celje", 262814, 2301),
    "015": P("Central Sava", "Zasavska", "Trbovlje", 57083, 485, "Zasavje"),
    "016": P("Lower Sava", "Posavska", "Krško", 75993, 968, "Spodnjeposavska", "Posavje", capAlt=["Krsko"]),
    "017": P("Southeast Slovenia", "Jugovzhodna Slovenija", "Novo Mesto", 148670, 2675, "South-East Slovenia", "Southeastern Slovenia",
             capAlt=["Novo mesto"]),
    "018": P("Littoral–Inner Carniola", "Primorsko-notranjska", "Postojna", 53826, 1456, "Littoral-Inner Carniola", "Inner Carniola",
             "Notranjsko-kraška"),
    "021": P("Central Slovenia", "Osrednjeslovenska", "Ljubljana", 569475, 2334),
    "022": P("Upper Carniola", "Gorenjska", "Kranj", 209921, 2137, "Gorenjsko"),
    "023": P("Gorizia", "Goriška", "Nova Gorica", 118096, 2325, "Goriska"),
    "024": P("Coastal–Karst", "Obalno-kraška", "Koper", 119627, 1044, "Coastal-Karst", "Obalno-kraska", capAlt=["Capodistria"]),
}

FACTS = {
    "011": dict(local="Pomurska regija", dialect="Prekmurje Slovene; Hungarian is official round Lendava", dish="Prekmurska gibanica, a layered cake",
                river="Mura", wonder="The Mura floodplains and the Goričko nature park", historic="Prekmurje, part of Hungary until 1919",
                landmark="Bogojina church (Plečnik) and Grad Castle", known="Flat farmland, pumpkin-seed oil, thermal spas and storks",
                drink="Pumpkin-seed oil is its emblem; Radenska mineral water", company="Radenska (mineral water)",
                region="Prekmurje and Prlekija", wine="Prekmurje and Ljutomer-Ormož hills"),
    "012": dict(local="Podravska regija", dish="Ptuj's sausages and Štajerska cuisine", drink="Wine from the world's oldest vine, Maribor",
                festival="Kurentovanje, Ptuj's carnival with the shaggy kurent masks", club="NK Maribor", river="Drava",
                high="Črni vrh (1,543 m), on the Pohorje", wonder="Pohorje", historic="Lower Styria; Ptuj, Slovenia's oldest town (Roman Poetovio)",
                landmark="Ptuj Castle and Maribor's Old Vine House", person="Rudolf Maister (general who secured Maribor for Slovenia, 1918)",
                known="Maribor, Slovenia's second city, Ptuj and the Pohorje ski slopes", company="Talum (aluminium, Kidričevo)",
                region="Styria (Štajerska)", caves="The Pohorje: Maribor's ski slopes host the Golden Fox World Cup race", wine="Štajerska (Podravje)"),
    "013": dict(local="Koroška regija", river="Drava and Meža", high="Peca (2,125 m), on the Austrian border", wonder="Mount Peca and the Mežica lead mine you can kayak through",
                historic="Slovenian Carinthia, the part of the Duchy of Carinthia that joined Yugoslavia in 1920", landmark="Slovenj Gradec's old town",
                known="Forests, the Mežica mine and King Matjaž, who sleeps under Peca", company="TAB (batteries, Mežica)",
                region="Carinthia (Koroška)", caves="Underground Mežica: the old lead and zinc mine under Mount Peca"),
    "014": dict(local="Savinjska regija", drink="Laško beer", festival="Pivo in cvetje (beer and flowers), Laško", club="NK Celje",
                river="Savinja", high="Ojstrica (2,350 m), above Logar Valley", wonder="Logar Valley (Logarska dolina)",
                historic="The Counts of Celje, who rivalled the Habsburgs in the 15th century", landmark="Celje Old Castle and Velenje Castle",
                known="Celje, hops, Laško beer and Logar Valley", company="Gorenje (household appliances, Velenje) and Pivovarna Laško",
                region="Styria (Štajerska)", caves="The Kamnik–Savinja Alps and Snežna jama", wine="Šmarje-Virštanj hills"),
    "015": dict(local="Zasavska regija", river="Sava", wonder="Kum hill, 'the Slovenian Triglav of Zasavje'",
                historic="A coal-mining valley since the 18th century (Trbovlje, Hrastnik, Zagorje)", landmark="Trbovlje power station's chimney (360 m), the tallest in Europe",
                known="Coal mining, glassworks and workers' history", company="Steklarna Hrastnik (glass)", region="Zasavje, between Carniola and Styria",
                caves="Kum and the Sava gorge"),
    "016": dict(local="Posavska regija", river="Sava, Krka and Sotla", landmark="Brežice Castle and the Krško nuclear power plant",
                historic="Lower Styria and Lower Carniola's border along the Sava", known="Slovenia's only nuclear power plant, Krško, and cviček wine",
                company="Krško Nuclear Power Plant (shared with Croatia)", region="Lower Carniola and Styria", wine="Bizeljsko-Sremič and cviček",
                caves="Kostanjevica Cave"),
    "017": dict(local="Jugovzhodna Slovenija", dialect="Kočevje's old German speakers (Gottscheers) once lived here", drink="Cviček, a light red blend",
                river="Krka and Kolpa", wonder="Kočevje forests, with brown bears", historic="Lower Carniola and White Carniola (Bela krajina)",
                landmark="Otočec Castle, on an island in the Krka", unesco="Krokar virgin forest (the Ancient Beech Forests of Europe)", known="Novo Mesto, Krka pharmaceuticals, forests and bears",
                company="Krka (pharmaceuticals) and Revoz (Renault, Novo Mesto)", region="Lower Carniola and White Carniola",
                caves="Karst caves and the Kolpa valley", wine="Dolenjska (cviček) and Bela krajina"),
    "018": dict(local="Primorsko-notranjska regija", wonder="Lake Cerknica, which fills and drains every year", historic="Inner Carniola",
                landmark="Predjama Castle, built into a cliff", unesco="Snežnik-Ždrocle forest (the Ancient Beech Forests of Europe)",
                known="Postojna Cave, Predjama Castle and Lake Cerknica", region="Inner Carniola (Notranjska)",
                caves="Postojna Cave, with its cave train and the olm (the 'baby dragon')"),
    "021": dict(local="Osrednjeslovenska regija", dish="Kranjska klobasa (Carniolan sausage) and štruklji", drink="Union beer",
                festival="Ljubljana Festival", club="NK Olimpija Ljubljana", river="Ljubljanica and Sava",
                wonder="Ljubljana Marshes and Mount Krim", historic="Carniola's capital, Ljubljana; Roman Emona",
                landmark="Ljubljana Castle, the Triple Bridge and Prešeren Square", unesco="Plečnik's works in Ljubljana and the Ljubljana Marshes' pile dwellings",
                person="Jože Plečnik (architect)", known="Ljubljana, the capital, the dragon on its bridges and Plečnik's buildings",
                company="Petrol, Krka and Mercator", region="Upper and Lower Carniola", caves="Mount Krim and the Iška gorge"),
    "022": dict(local="Gorenjska regija", dish="Kranjska klobasa and Bled cream cake (kremšnita)", river="Sava Dolinka and Sava Bohinjka",
                high="Triglav (2,864 m), Slovenia's highest point", wonder="Triglav National Park, Lake Bled and Lake Bohinj",
                historic="Upper Carniola", landmark="Bled Castle and the church on Bled Island",
                person="France Prešeren (poet, born in Vrba)", known="Lake Bled, Triglav, Planica's ski jumps and Kranjska Gora",
                company="Sava (Kranj) and Elan (skis, Begunje)", region="Upper Carniola (Gorenjska)", caves="The Julian Alps: Triglav and Planica"),
    "023": dict(local="Goriška regija", river="Soča", high="Kanin and Krn above the Soča valley", wonder="The Soča valley, emerald-green",
                historic="The Battles of the Isonzo, World War I's front on the Soča (1915–1917)", landmark="Kobarid's World War I museum and Solkan Bridge",
                unesco="The Idrija mercury mine (with Almadén)", known="The Soča, Idrija lace, the Vipava and Brda wine hills",
                city="Nova Gorica, beside Gorizia in Italy", company="Hit (casinos, Nova Gorica)", region="The Slovene Littoral (Goriška)",
                caves="The Julian Alps and the Soča gorges", wine="Goriška Brda and the Vipava valley"),
    "024": dict(local="Obalno-kraška regija", dialect="Italian is official in Koper, Izola and Piran", dish="Karst prosciutto (kraški pršut)", drink="Teran, a Karst red wine",
                wonder="The Škocjan Caves", historic="Venetian Istria: Koper, Izola and Piran were Venice's for 500 years",
                landmark="Piran's Tartini Square and Lipica stud farm", unesco="The Škocjan Caves", person="Giuseppe Tartini (violinist and composer, born in Piran)",
                known="Slovenia's 47 km of coast, Piran, the Lipizzaner horses and the Karst", company="Port of Koper (Luka Koper)",
                region="Slovene Istria and the Karst", caves="The Škocjan Caves, with one of the largest underground canyons in the world", wine="Karst teran and Slovene Istria's refošk"),
}
