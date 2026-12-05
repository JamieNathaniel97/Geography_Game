"""Albania's 12 counties (qarqe) (Albania_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Albania's own three: beach (beach or coast), heritage (Ottoman or ancient
heritage: Illyrian, Greek, Roman), castle. Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/al/wiki/); facts not found are left out.
Shapes: Natural Earth's 12 counties (current since 2000; Wikidata also lists the 36 old districts as current: ignored).
Names: English and Albanian, both forms (Shkodër / Shkodra, Vlorë / Vlora, Tiranë / Tirana: the indefinite and definite),
"Qarku i ..." and the old Italian names (Scutari, Valona, Durazzo).
Populations and areas: INSTAT, the 2023 census (the counties' table in "Counties of Albania"); they add up to the national
total, 2,402,113. Games 5 and 6 use the counties' coats of arms (all 12 on Commons and Wikidata: a judgement call, as the
plan expected some missing).
"""

A3, A2 = "ALB", "AL"
WINDOW = (16.0, 36.5, 24.0, 45.0)     # Albania and its neighbours, with room for a tall phone screen
DETAIL = (19.2, 39.6, 21.1, 42.7)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INSTAT, 2023 census", "2023", 2402113
FLAGS, EMBLEMS = "coats", True
CAP_LL = {"Peshkopi": [20.428, 41.685], "Berat": [19.952, 40.705], "Gjirokastër": [20.139, 40.076], "Kukës": [20.421, 42.077],
          "Lezhë": [19.643, 41.782], "Fier": [19.556, 40.724], "Vlorë": [19.489, 40.466], "Korçë": [20.781, 40.618],
          "Elbasan": [20.082, 41.113], "Durrës": [19.449, 41.323], "Shkodër": [19.512, 42.068], "Tirana": [19.819, 41.328]}

K = "County"


def P(name, indef, defi, qark, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[indef, defi, qark, f"{defi} County", f"Qarku i {qark}"] + list(names), capital=seat, capAlt=list(capAlt),
                pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "01": P("Berat County", "Berat", "Berati", "Beratit", "Berat", 140956, 1798, capAlt=["Berati"]),
    "09": P("Dibër County", "Dibër", "Dibra", "Dibrës", "Peshkopi", 107178, 2586, "Diber County", "Diber", "Dibrë", capAlt=["Peshkopia"]),
    "02": P("Durrës County", "Durrës", "Durrësi", "Durrësit", "Durrës", 226863, 766, "Durres County", "Durres", "Durazzo",
            capAlt=["Durresi", "Durres", "Durazzo"]),
    "03": P("Elbasan County", "Elbasan", "Elbasani", "Elbasanit", "Elbasan", 232580, 3199, capAlt=["Elbasani"]),
    "04": P("Fier County", "Fier", "Fieri", "Fierit", "Fier", 240377, 1890, capAlt=["Fieri"]),
    "05": P("Gjirokastër County", "Gjirokastër", "Gjirokastra", "Gjirokastrës", "Gjirokastër", 60013, 2884, "Gjirokaster County", "Gjirokaster",
            "Argyrokastro", capAlt=["Gjirokastra", "Gjirokaster", "Argyrokastro"]),
    "06": P("Korçë County", "Korçë", "Korça", "Korçës", "Korçë", 173091, 3711, "Korce County", "Korce", "Korca", "Koritsa",
            capAlt=["Korça", "Korce", "Korca", "Koritsa"]),
    "07": P("Kukës County", "Kukës", "Kukësi", "Kukësit", "Kukës", 61998, 2374, "Kukes County", "Kukes", capAlt=["Kukësi", "Kukes"]),
    "08": P("Lezhë County", "Lezhë", "Lezha", "Lezhës", "Lezhë", 99384, 1620, "Lezhe County", "Lezhe", "Alessio", capAlt=["Lezha", "Lezhe"]),
    "10": P("Shkodër County", "Shkodër", "Shkodra", "Shkodrës", "Shkodër", 154479, 3562, "Shkoder County", "Shkoder", "Scutari",
            capAlt=["Shkodra", "Shkoder", "Scutari"]),
    "11": P("Tirana County", "Tiranë", "Tirana", "Tiranës", "Tirana", 758513, 1652, "Tirane County", "Tirane", capAlt=["Tiranë", "Tirane"]),
    "12": P("Vlorë County", "Vlorë", "Vlora", "Vlorës", "Vlorë", 146681, 2706, "Vlore County", "Vlore", "Valona", "Vlona",
            capAlt=["Vlora", "Vlore", "Valona"]),
}

FACTS = {
    "11": dict(local="Qarku i Tiranës", dialect="Gheg and Tosk meet here (the Shkumbin divides them)",
               dish="Tavë kosi (baked lamb with yoghurt)", drink="Raki and Tirana's own beer, Birra Tirana", club="KF Tirana and Partizani",
               river="Lanë, Tiranë and Erzen", high="Mount Dajti (1,613 m) above the city", wonder="Dajti Mountain National Park, with its cable car",
               landmark="Skanderbeg Square, the Et'hem Bey Mosque and the Pyramid of Tirana", historic="Tirana, the capital since 1920",
               known="The capital, its painted blocks and the communist-era bunkers of Bunk'Art", company="Air Albania and Albtelecom",
               beach="Golem and Mali i Robit beaches, Kavajë", heritage="The Et'hem Bey Mosque (Ottoman, 1823) and Petrelë Castle",
               castle="Petrelë Castle and Tirana Castle", city="Tirana"),
    "10": dict(local="Qarku i Shkodrës", dialect="Gheg Albanian", river="Buna and Drin", high="Maja Jezercë (2,694 m), the Accursed Mountains",
               wonder="Lake Shkodër and the Theth valley in the Accursed Mountains (Albanian Alps)", landmark="Rozafa Castle and the Lead Mosque",
               historic="Scodra, capital of the Illyrian king Gentius", person="Gjergj Fishta (poet and priest)",
               known="Rozafa Castle, Lake Shkodër, Theth's mountain villages and photography (the Marubi archive)", club="KF Vllaznia",
               beach="Velipojë beach, at the Buna's mouth", heritage="Rozafa Castle (Illyrian, Venetian and Ottoman) and the Lead Mosque (Ottoman)",
               castle="Rozafa Castle"),
    "07": dict(local="Qarku i Kukësit", dialect="Gheg Albanian", river="White and Black Drin, meeting in Lake Fierza", high="Mount Korab (2,764 m), Albania's highest",
               wonder="Valbona Valley National Park", known="Valbona, the Korab-Koritnik mountains and the 1999 refugee camps for Kosovars",
               landmark="Lake Fierza and the Komani-Fierza ferry", heritage="Tropojë's kullas (stone tower-houses)",),
    "09": dict(local="Qarku i Dibrës", dialect="Gheg Albanian", river="Black Drin and Mat", high="Mount Korab (2,764 m), on the border",
               wonder="Lura National Park and its glacial lakes", landmark="Peshkopi's hot springs", known="Lura's lakes, Peshkopi's spa and chromium mines (Bulqizë)",
               company="Bulqizë chromium mine", heritage="Skanderbeg's Mat valley"),
    "08": dict(local="Qarku i Lezhës", dialect="Gheg Albanian", river="Drin and Mat", wonder="Kune-Vain lagoon", landmark="Skanderbeg's memorial and Lezhë Castle",
               historic="The League of Lezhë (1444), where Skanderbeg united the Albanian princes", person="Skanderbeg (buried in Lezhë)",
               known="Skanderbeg's grave, Shëngjin's beach and Mirditë's Catholic highlands", beach="Shëngjin beach",
               heritage="Lissus, the Illyrian and Roman town, and Skanderbeg's memorial", castle="Lezhë Castle"),
    "02": dict(local="Qarku i Durrësit", dialect="Gheg Albanian", wonder="Durrës's long sandy coast", landmark="Durrës Amphitheatre and Krujë Castle",
               historic="Epidamnos (Dyrrachium), founded by Greek colonists in 627 BC; the Via Egnatia began here",
               known="Albania's main port, its Roman amphitheatre and Krujë, Skanderbeg's stronghold", club="KF Teuta",
               beach="Durrës beach, the busiest in Albania", heritage="Durrës Amphitheatre (Roman, 2nd century) and Krujë's Ottoman bazaar",
               castle="Krujë Castle, Skanderbeg's stronghold against the Ottomans", company="Port of Durrës"),
    "03": dict(local="Qarku i Elbasanit", dialect="Tosk and Gheg (the Shkumbin river divides them)", river="Shkumbin",
               landmark="Elbasan Castle", historic="Scampa, a Roman station on the Via Egnatia", festival="Dita e Verës (Summer Day), 14 March",
               known="Summer Day's festival and its ballakume cookies, and the old steelworks", dish="Ballakume (cornmeal cookies for Summer Day)",
               company="Kombinati Metalurgjik (the steelworks)", heritage="Elbasan Castle (Roman and Ottoman) and its King Mosque", castle="Elbasan Castle"),
    "04": dict(local="Qarku i Fierit", dialect="Tosk Albanian", river="Seman and Vjosë", wonder="Divjakë-Karavasta National Park, with its Dalmatian pelicans",
               landmark="Apollonia's ruins and Ardenica Monastery", historic="Apollonia, the Greek city where the young Augustus studied",
               known="Apollonia, the Karavasta lagoon's pelicans and the oil fields of Patos-Marinza", company="Bankers Petroleum (Patos-Marinza oil field)",
               beach="Divjakë beach and the Karavasta lagoon", heritage="Apollonia (Greek and Roman) and Byllis"),
    "01": dict(local="Qarku i Beratit", dialect="Tosk Albanian", river="Osum", high="Mount Tomorr (2,416 m)", wonder="The Osum Canyon and Mount Tomorr",
               landmark="Berat Castle and the Mangalem quarter", unesco="Historic Centres of Berat and Gjirokastra", known="'The town of a thousand windows'",
               drink="Berat wine (Shesh i zi)", festival="The Bektashi pilgrimage to Mount Tomorr (August)",
               heritage="Berat's Ottoman quarters and the Byzantine churches of its castle (Onufri's icons)", castle="Berat Castle, still lived in"),
    "12": dict(local="Qarku i Vlorës", dialect="Tosk Albanian (and Greek in Himarë)", river="Vjosë", high="Maja e Çikës (2,044 m), Ceraunian Mountains",
               wonder="The Llogara Pass and Karaburun-Sazan Marine Park", landmark="The Independence Monument and Zvërnec Monastery",
               historic="Albania's independence was declared here (28 November 1912)", person="Ismail Qemali (declared independence in Vlorë)",
               known="Independence, the Albanian Riviera and Sazan Island", beach="The Albanian Riviera: Dhërmi, Himarë and Jalë",
               heritage="Amantia (Illyrian) and the Muradie Mosque (Ottoman)", castle="Porto Palermo Castle (Ali Pasha's)"),
    "05": dict(local="Qarku i Gjirokastrës", dialect="Tosk Albanian; Greek, spoken by the Greek minority (Dropull)", river="Drino and Vjosë",
               wonder="The Blue Eye spring (Syri i Kaltër)", landmark="Gjirokastër Castle and the stone-roofed old town", unesco="Historic Centres of Berat and Gjirokastra",
               person="Ismail Kadare (novelist, born in Gjirokastër)", known="'The city of stone', Kadare's birthplace and the National Folklore Festival",
               festival="National Folklore Festival, Gjirokastër Castle", dish="Qifqi (rice balls)",
               heritage="Gjirokastër's Ottoman tower-houses and Antigonea (ancient Greek)", castle="Gjirokastër Castle"),
    "06": dict(local="Qarku i Korçës", dialect="Tosk Albanian; Macedonian (Pustec) and Aromanian", river="Devoll", wonder="Lake Prespa and Lake Ohrid (Pogradec)",
               landmark="Korçë's Resurrection Cathedral and the Old Bazaar", historic="The first Albanian-language school (1887)",
               known="Korçë's serenades, its beer and the Voskopojë churches", drink="Birra Korça, Albania's oldest beer (1928)",
               festival="Korçë Beer Festival", dish="Lakror (a layered pie)", beach="Lake Ohrid's shore at Pogradec",
               heritage="Voskopojë's 18th-century churches and Maliq's prehistoric lake dwellings"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
