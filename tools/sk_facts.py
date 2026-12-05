"""Slovakia's 8 self-governing regions (kraje) (Slovakia_plan.md): the config for tools/build_country.py and the Learning
card facts. Card fact fields: see tools/at_facts.py; Slovakia's own three: region (historic region), castle, tatras (the
Tatras, mountains or caves). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/sk/wiki/); facts not found are left out.
Populations: Statistical Office of the Slovak Republic, 31 December 2025 (via Wikidata); the regions add up to the
national total, 5,409,407. Areas: the Statistical Office (the regions' articles). Games 5 and 6 use the regions' coats of
arms (official).
"""

A3, A2 = "SVK", "SK"
WINDOW = (13.0, 45.0, 26.5, 52.5)     # Slovakia and its neighbours, with room for a tall phone screen
DETAIL = (16.8, 47.7, 22.6, 49.7)     # where the high-resolution shoreline (lakes and rivers) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistical Office of the Slovak Republic, 31 December 2025 (via Wikidata)", "2025", 5409407
FLAGS, EMBLEMS = "coats", True
LANDLOCKED = True
CAP_LL = {"Trenčín": [18.044, 48.894], "Nitra": [18.087, 48.307]}

K = "Region"


def P(name, sk, seat, pop, area, *names, capAlt=(), **kw):
    short = name.replace(" Region", "")
    return dict(name=name, names=[short, sk, f"{short} kraj"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "BL": P("Bratislava Region", "Bratislavský kraj", "Bratislava", 739635, 2053, "Bratislavsky kraj", "Pozsonyi kerület"),
    "TA": P("Trnava Region", "Trnavský kraj", "Trnava", 565462, 4147, "Trnavsky kraj", "Nagyszombati kerület"),
    "TC": P("Trenčín Region", "Trenčiansky kraj", "Trenčín", 562536, 4502, "Trencin Region", "Trencin", "Trenciansky kraj",
            capAlt=["Trencin"]),
    "NI": P("Nitra Region", "Nitriansky kraj", "Nitra", 661995, 6344, "Nyitrai kerület"),
    "ZI": P("Žilina Region", "Žilinský kraj", "Žilina", 684190, 6809, "Zilina Region", "Zilina", "Zilinsky kraj", capAlt=["Zilina"]),
    "BC": P("Banská Bystrica Region", "Banskobystrický kraj", "Banská Bystrica", 607581, 9454, "Banska Bystrica Region",
            "Banska Bystrica", "Banskobystricky kraj", "Besztercebányai kerület", capAlt=["Banska Bystrica"]),
    "PV": P("Prešov Region", "Prešovský kraj", "Prešov", 810075, 8973, "Presov Region", "Presov", "Presovsky kraj", capAlt=["Presov"]),
    "KI": P("Košice Region", "Košický kraj", "Košice", 777933, 6754, "Kosice Region", "Kosice", "Kosicky kraj", "Kassai kerület",
            capAlt=["Kosice"]),
}

FACTS = {
    "BL": dict(local="Bratislavský kraj", demonym="Bratislavan", dish="Bratislava rolls (bratislavské rožky), with poppy seed or walnut",
               drink="Little Carpathian wine", festival="Bratislava Music Festival and the Christmas market",
               club="ŠK Slovan Bratislava", river="Danube and Morava", high="Vysoká (754 m), in the Little Carpathians",
               wonder="The Little Carpathians and the Danube floodplain forests", historic="Pressburg (Pozsony), the Kingdom of Hungary's capital and coronation town (1536–1783)",
               landmark="Bratislava Castle and Devín Castle", person="Johann Nepomuk Hummel (composer, born in Bratislava)",
               known="The capital, on the Danube where Slovakia meets Austria and Hungary", company="Volkswagen Slovakia and Slovnaft",
               region="Záhorie and the Little Carpathians", castle="Devín Castle, on a rock where the Morava meets the Danube",
               tatras="The Little Carpathians, where the Carpathians begin"),
    "TA": dict(local="Trnavský kraj", dialect="Hungarian, spoken by many on Žitný ostrov (Rye Island)",
               river="Danube, Váh and Morava", wonder="Žitný ostrov (Rye Island), the largest river island in Europe",
               historic="Trnava, 'the Slovak Rome', with its many churches", landmark="Smolenice Castle and Piešťany spa",
               known="Trnava's churches, Piešťany's spa and car factories", company="Stellantis (Peugeot and Citroën), Trnava",
               region="Záhorie and Žitný ostrov", castle="Smolenice Castle, a fairytale castle in the Little Carpathians",
               tatras="Driny Cave, in the Little Carpathians"),
    "TC": dict(local="Trenčiansky kraj", river="Váh and Nitra",
               wonder="Strážov Mountains", historic="Laugaricio, the Roman inscription on Trenčín's castle rock (179 AD), the furthest north the Romans reached here",
               landmark="Trenčín Castle and Bojnice Castle", festival="Pohoda festival, Trenčín",
               known="Trenčín Castle, Bojnice Castle and the Pohoda festival", company="Trenčín's textiles (Merina) and Prievidza's coal",
               region="Považie and Horná Nitra", castle="Bojnice Castle, Slovakia's most visited, rebuilt like a French château"),
    "NI": dict(local="Nitriansky kraj", dialect="Hungarian, widely spoken in the south (Komárno, Nové Zámky)", river="Danube, Váh, Nitra and Hron",
               historic="The Principality of Nitra, the first Slavic state here (9th century)",
               landmark="Nitra Castle and Komárno's fortress", known="Nitra, Slovakia's oldest town, and the warm farming south",
               drink="Wine from the Nitra and South Slovak regions", company="Jaguar Land Rover (Nitra)",
               region="The Danubian Lowland and Ponitrie", castle="Nitra Castle, with St Emmeram's Cathedral",
               tatras="Zobor, the hill above Nitra"),
    "ZI": dict(local="Žilinský kraj", river="Váh, Orava and Turiec", high="Bystrá (2,248 m), in the Western Tatras",
               wonder="Malá Fatra National Park (Jánošíkove diery gorges)", historic="Orava, Liptov, Turiec and Kysuce, old counties of Hungary",
               landmark="Orava Castle and the Vlkolínec wooden village", unesco="Vlkolínec, a village of log houses",
               person="Juraj Jánošík (outlaw folk hero, born in Terchová)", known="Mountains, ski resorts, Orava Castle and folk villages",
               company="Kia Slovakia (Žilina)", region="Orava, Liptov, Turiec and Kysuce", castle="Orava Castle, high on a rock above the Orava river",
               tatras="The Western Tatras, Jasná ski resort and Demänovská Ice Cave"),
    "BC": dict(local="Banskobystrický kraj", dialect="Hungarian, in the south (Lučenec, Rimavská Sobota)", dish="Bryndzové halušky (potato dumplings with sheep's cheese)",
               river="Hron, Ipeľ and Rimava", high="Ďumbier (2,043 m), in the Low Tatras", wonder="Low Tatras National Park and Muránska planina",
               historic="Banská Štiavnica and Kremnica, medieval mining towns of silver and gold", landmark="Banská Štiavnica and Zvolen Castle",
               unesco="Banská Štiavnica and the caves of the Slovak Karst (shared)", known="The mining towns, Kremnica's mint and the Slovak National Uprising (1944)",
               company="Kremnica Mint", region="Gemer, Novohrad, Hont and Pohronie", castle="Zvolen Castle and Banská Štiavnica's Old and New Castles",
               tatras="The Low Tatras and Ochtinská Aragonite Cave"),
    "PV": dict(local="Prešovský kraj", dialect="Rusyn, spoken in the north-east (a recognised minority language)", river="Poprad, Hornád and Torysa",
               high="Gerlachovský štít (2,655 m), Slovakia's highest point", wonder="Tatra National Park and Pieniny (rafting on the Dunajec)",
               historic="Spiš and Šariš, old counties; the Rusyn and Greek Catholic north-east", landmark="Spiš Castle and Levoča",
               unesco="Levoča, Spiš Castle, Bardejov and the wooden churches", person="Andy Warhol's parents came from Miková",
               known="The High Tatras, Spiš Castle and wooden churches", festival="Východná folk festival",
               region="Spiš, Šariš and Zemplín (north)", castle="Spiš Castle, one of the largest castle ruins in Central Europe",
               tatras="The High Tatras: Štrbské Pleso and Lomnický štít"),
    "KI": dict(local="Košický kraj", dialect="Hungarian, in the south", river="Hornád, Bodrog and Laborec",
               wonder="Slovak Paradise National Park and the Slovak Karst", historic="Košice, a free royal town of medieval Hungary",
               landmark="St Elisabeth Cathedral, Košice, the easternmost Gothic cathedral in Europe", unesco="The Caves of Aggtelek and Slovak Karst (Domica, Dobšinská Ice Cave)",
               known="Košice, Slovakia's second city, and the Tokaj vineyards", drink="Tokaj wine (the Slovak part of the region)",
               festival="The Košice Peace Marathon, Europe's oldest marathon (1924)", company="U.S. Steel Košice", city="",
               region="Abov, Gemer and Zemplín", castle="Krásna Hôrka Castle", tatras="Dobšinská Ice Cave and the Slovak Paradise gorges"),
}
for f in FACTS.values():
    for k in [k for k, v in f.items() if not v]:
        del f[k]
