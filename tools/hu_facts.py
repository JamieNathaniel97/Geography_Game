"""Hungary's 19 counties (megyék) and Budapest (Hungary_plan.md): the config for tools/build_country.py and the Learning
card facts. Card fact fields: see tools/at_facts.py; Hungary's own three: region (historic region), wine (wine region),
bath (a thermal bath or spa). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/hu/wiki/); facts not found are left out.
Shapes: Natural Earth has the 19 counties, Budapest and the 23 cities with county rights as their own rows: each city is
merged back into its county (MERGE), as the county's population includes it.
Populations: Hungarian Central Statistical Office, 1 January 2025, via Eurostat (demo_r_pjangrp3, NUTS 3 = the counties
and Budapest; the office's own site refused automated requests); they add up to the national total, 9,539,502.
Areas: the county articles. Games 5 and 6 use the county coats of arms (and Budapest's).
"""

A3, A2 = "HUN", "HU"
WINDOW = (13.0, 44.2, 25.5, 49.8)     # Hungary and its neighbours, with room for a tall phone screen
DETAIL = (16.1, 45.7, 22.9, 48.6)     # where the high-resolution shoreline (Lake Balaton) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Hungarian Central Statistical Office, 1 January 2025 (via Eurostat)", "2025", 9539502
FLAGS, EMBLEMS = "coats", True
LANDLOCKED = True
NE_FIX = {("HU-ED", "Érd"): "ER"}     # Natural Earth's code for Érd
MERGE = {"BA": ["BA", "PS"], "BZ": ["BZ", "MI"], "BK": ["BK", "KM"], "BE": ["BE", "BC"], "CS": ["CS", "SD", "HV"], "FE": ["FE", "SF", "DU"],
         "GS": ["GS", "GY", "SN"], "HB": ["HB", "DE"], "HE": ["HE", "EG"], "JN": ["JN", "SK"], "KE": ["KE", "TB"], "NO": ["NO", "ST"],
         "PE": ["PE", "ER"], "SO": ["SO", "KV"], "SZ": ["SZ", "NY"], "TO": ["TO", "SS"], "VA": ["VA", "SH"], "VE": ["VE", "VM"],
         "ZA": ["ZA", "ZE", "NK"]}
CAP_LL = {"Érd": [18.913, 47.394]}

K = "County"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    short = name.replace(" County", "")
    return dict(name=name, names=[short, f"{short} megye"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "BU": dict(name="Budapest", names=["Budapest Főváros"], capital="Budapest", pop=1685209, area=525, kind="Capital city"),
    "PE": P("Pest County", "Érd", 1336134, 6393, capAlt=["Erd"], capNote="the county's largest town (its offices are in Budapest, outside the county)"),
    "FE": P("Fejér County", "Székesfehérvár", 418562, 4358, "Fejer", capAlt=["Szekesfehervar"]),
    "KE": P("Komárom-Esztergom County", "Tatabánya", 299262, 2265, "Komarom-Esztergom", capAlt=["Tatabanya"]),
    "VE": P("Veszprém County", "Veszprém", 333345, 4464, "Veszprem", capAlt=["Veszprem"]),
    "GS": P("Győr-Moson-Sopron County", "Győr", 471648, 4208, "Gyor-Moson-Sopron", "Győr–Moson–Sopron", capAlt=["Gyor"]),
    "VA": P("Vas County", "Szombathely", 245598, 3336),
    "ZA": P("Zala County", "Zalaegerszeg", 257371, 3784),
    "BA": P("Baranya County", "Pécs", 351158, 4430, capAlt=["Pecs"]),
    "SO": P("Somogy County", "Kaposvár", 290245, 6065, capAlt=["Kaposvar"]),
    "TO": P("Tolna County", "Szekszárd", 204567, 3703, capAlt=["Szekszard"]),
    "BZ": P("Borsod-Abaúj-Zemplén County", "Miskolc", 610927, 7250, "Borsod-Abauj-Zemplen", "Borsod–Abaúj–Zemplén", "Borsod"),
    "HE": P("Heves County", "Eger", 282490, 3637),
    "NO": P("Nógrád County", "Salgótarján", 178815, 2545, "Nograd", capAlt=["Salgotarjan"]),
    "HB": P("Hajdú-Bihar County", "Debrecen", 520129, 6211, "Hajdu-Bihar", "Hajdú–Bihar"),
    "JN": P("Jász-Nagykun-Szolnok County", "Szolnok", 349726, 5582, "Jasz-Nagykun-Szolnok", "Jász–Nagykun–Szolnok"),
    "SZ": P("Szabolcs-Szatmár-Bereg County", "Nyíregyháza", 520551, 5936, "Szabolcs-Szatmar-Bereg", "Szabolcs–Szatmár–Bereg", "Szabolcs",
            capAlt=["Nyiregyhaza"]),
    "BK": P("Bács-Kiskun County", "Kecskemét", 488547, 8445, "Bacs-Kiskun", capAlt=["Kecskemet"]),
    "BE": P("Békés County", "Békéscsaba", 307112, 5630, "Bekes", capAlt=["Bekescsaba"]),
    "CS": P("Csongrád-Csanád County", "Szeged", 388106, 4263, "Csongrad-Csanad", "Csongrád", "Csongrad"),
}

FACTS = {
    "BU": dict(local="Budapest", dish="Goulash (gulyás) and chimney cake (kürtőskalács)", drink="Unicum herbal liqueur", festival="Sziget Festival, on an island in the Danube",
               club="Ferencváros and MTK Budapest", river="Danube", landmark="The Parliament, the Chain Bridge and Buda Castle",
               unesco="The Banks of the Danube, the Buda Castle Quarter and Andrássy Avenue", person="Ernő Rubik (inventor of the Rubik's Cube, born in Budapest)",
               known="The capital: Buda and Pest across the Danube, thermal baths and ruin bars", company="MOL (oil and gas), OTP Bank and Richter Gedeon",
               region="Buda and Pest, joined in 1873 (with Óbuda)", bath="The Széchenyi and Gellért baths: Budapest has over a hundred thermal springs"),
    "PE": dict(local="Pest vármegye", river="Danube", wonder="The Danube Bend at Visegrád", landmark="Gödöllő Palace (Empress Sisi's) and Visegrád Castle",
               known="Szentendre's artists' town, the Danube Bend and Budapest's suburbs",
               city="Érd (the county is run from Budapest)", wine="Etyek-Buda (part) and the Danube vineyards", region="The Danube Bend and the Gödöllő Hills"),
    "FE": dict(local="Fejér vármegye", historic="Székesfehérvár, where Hungary's kings were crowned for 500 years", landmark="Lake Velence",
               known="Székesfehérvár, the old royal seat, and Lake Velence", region="Mezőföld", wine="Mór"),
    "KE": dict(local="Komárom-Esztergom vármegye", river="Danube", landmark="Esztergom Basilica, Hungary's largest church",
               historic="Esztergom, Hungary's first capital, where St Stephen was crowned (1000)", known="Esztergom Basilica and Tata's lakes", wine="Neszmély"),
    "VE": dict(local="Veszprém vármegye", wonder="Lake Balaton's north shore and the Tihany Peninsula", landmark="Tihany Abbey and Herend porcelain",
               known="Balaton's north shore, Herend porcelain and the Bakony hills", company="Herend Porcelain Manufactory",
               wine="Badacsony and Balatonfüred-Csopak", bath="Balatonfüred, a heart spa since the 18th century", region="The Bakony"),
    "GS": dict(local="Győr-Moson-Sopron vármegye", river="Danube (the Moson arm) and Rába", landmark="Esterházy Palace at Fertőd, 'the Hungarian Versailles'",
               unesco="Fertő / Neusiedlersee (shared with Austria) and Pannonhalma Archabbey", known="Győr's Audi plant, Sopron's old town and Pannonhalma",
               company="Audi Hungaria (Győr)", wine="Sopron", region="The Kisalföld (Little Hungarian Plain)"),
    "VA": dict(local="Vas vármegye", high="Írott-kő (882 m), on the Austrian border", landmark="Kőszeg's old town and Ják Abbey",
               historic="Savaria (Szombathely), Hungary's oldest town, founded by the Romans", known="Kőszeg, Ják's Romanesque abbey and the Őrség",
               bath="Bük and Sárvár spas", region="The Őrség"),
    "ZA": dict(local="Zala vármegye", wonder="Lake Hévíz, the largest swimmable thermal lake in the world", landmark="Keszthely's Festetics Palace",
               known="Keszthely, Hévíz and the west end of Lake Balaton", company="MOL's Zala oil fields", wine="Zala",
               bath="Hévíz thermal lake and Zalakaros", region="Göcsej"),
    "BA": dict(local="Baranya vármegye", landmark="The Zsolnay Cultural Quarter and the mosque of Pasha Qasim in Pécs",
               unesco="The Early Christian Necropolis of Pécs", known="Pécs, its Ottoman mosques and Zsolnay ceramics", company="Zsolnay porcelain",
               wine="Villány, for red wine", bath="Harkány spa", region="Southern Transdanubia, round the Mecsek hills"),
    "SO": dict(local="Somogy vármegye", wonder="Lake Balaton's south shore", known="Siófok, the 'capital of Balaton', and its sandy beaches",
               wine="Balatonboglár", bath="Igal and Csokonyavisonta spas", region="Somogy, the hills south of Balaton"),
    "TO": dict(local="Tolna vármegye", river="Danube", landmark="Szekszárd's vineyards and the Gemenc Forest", known="Szekszárd's red wine and the Gemenc floodplain",
               wine="Szekszárd (Bikavér, 'bull's blood')", bath="Dombóvár-Gunaras spa", region="Southern Transdanubia"),
    "BZ": dict(local="Borsod-Abaúj-Zemplén vármegye", river="Tisza, Sajó and Hernád", wonder="The Aggtelek caves (Baradla)",
               landmark="Diósgyőr Castle and Tokaj's wine cellars", unesco="Tokaj Wine Region and the Caves of Aggtelek Karst",
               known="Tokaj wine, Miskolc's industry and the Bükk hills", wine="Tokaj, for Tokaji Aszú, 'the wine of kings, the king of wines'",
               bath="Miskolctapolca's cave bath", region="Borsod, Abaúj and Zemplén, three old counties"),
    "HE": dict(local="Heves vármegye", high="Kékes (1,014 m), Hungary's highest point", landmark="Eger Castle and its minaret",
               historic="The Siege of Eger (1552), when the castle held off the Ottoman army", known="Eger's castle, its minaret and the Mátra hills",
               wine="Eger (Egri Bikavér, 'bull's blood')", bath="Eger's Turkish bath", region="The Mátra and Bükk hills"),
    "NO": dict(local="Nógrád vármegye", unesco="Hollókő, a preserved Palóc village", known="Hollókő, castles and the Palóc folk traditions",
               region="The Palóc country"),
    "HB": dict(local="Hajdú-Bihar vármegye", festival="The Debrecen Flower Carnival", wonder="Hortobágy, the 'puszta' grassland",
               landmark="The Great Reformed Church of Debrecen", unesco="Hortobágy National Park – the Puszta", known="Debrecen, the puszta's horsemen and grey cattle",
               bath="Hajdúszoboszló, one of Europe's biggest spa complexes", region="Hajdúság and Bihar"),
    "JN": dict(local="Jász-Nagykun-Szolnok vármegye", river="Tisza and Zagyva", wonder="Lake Tisza", known="Lake Tisza, the Jász and Cumanian lands",
               bath="Berekfürdő and Cserkeszőlő spas", region="Jászság and Nagykunság"),
    "SZ": dict(local="Szabolcs-Szatmár-Bereg vármegye", river="Tisza", known="Apples, plum brandy (pálinka) and old wooden churches",
               drink="Szatmár plum pálinka", bath="Nyíregyháza-Sóstó spa", region="Szabolcs, Szatmár and Bereg, three old counties"),
    "BK": dict(local="Bács-Kiskun vármegye", wonder="Kiskunság National Park", landmark="Kecskemét's Art Nouveau town hall",
               known="Apricot pálinka, the Kiskunság puszta and Kalocsa's paprika", drink="Kecskemét apricot pálinka", wine="Kunság, Hungary's largest wine region",
               bath="Kiskunmajsa spa", region="Kiskunság and Bácska"),
    "BE": dict(local="Békés vármegye", dish="Csabai sausage", festival="The Csaba Sausage Festival", known="Csabai kolbász, Gyula Castle and flat farmland",
               landmark="Gyula Castle, a brick castle", bath="Gyula Castle Bath", region="The Great Plain's south-east"),
    "CS": dict(local="Csongrád-Csanád vármegye", dish="Fisherman's soup (halászlé) and Pick salami", festival="Szeged Open-Air Festival", river="Tisza and Maros",
               landmark="Szeged's Votive Church and Ópusztaszer's Feszty Panorama", known="Szeged's paprika, salami and the sunniest city in Hungary",
               company="Pick (salami, Szeged)", bath="Hódmezővásárhely and Szeged's Anna Bath", region="Csongrád and Csanád"),
}
