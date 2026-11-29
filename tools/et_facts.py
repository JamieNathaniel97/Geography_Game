"""Ethiopia's 12 regions and 2 chartered cities (Ethiopia_plan.md): the config for tools/build_country.py and the Learning
card facts. Card fact fields: see tools/at_facts.py; Ethiopia's own three: ethnic (main ethnic group and language),
kingdom (an ancient kingdom or church), coffee (coffee). Written from general knowledge and the downloaded Wikipedia
articles (tools/downloads/et/wiki/); facts not found are left out. Local names in Amharic (Ge'ez script).
Shapes: tools/downloads/et/regions_2023.geojson, made by tools/make_et_regions.py: Natural Earth's 9 old regions and 2
cities, with the old Southern Nations region split into Sidama, South West Ethiopia Peoples', Central Ethiopia and South
Ethiopia by geoBoundaries' woredas (OpenStreetMap-derived, ODbL: "© OpenStreetMap contributors" on the map).
Populations: the Ethiopian Statistics Service's projections for 2025 (there has been no census since 2007), as listed in
"Regions of Ethiopia"; they add up to 133,635,000. Areas: the same list (Sidama: its article).
Games 5 and 6 use the regional flags (all official; Central and South Ethiopia's from Commons).
"""

A3, A2 = "ETH", "ET"
CONT = "Africa"
WINDOW = (30.0, 1.5, 50.0, 16.5)      # Ethiopia and the Horn of Africa, with room for a tall phone screen
DETAIL = (33.0, 3.3, 48.0, 14.9)      # (landlocked: lakes only)
POP_SOURCE, POP_YEAR, TOTAL = "Ethiopian Statistics Service, 2025 projection (no census since 2007)", "2025", 133635000
LANDLOCKED = True
SHAPES = dict(file="regions_2023.geojson", name="name", groups={k: [k] for k in
              ["AA", "AF", "AM", "BE", "CE", "DD", "GA", "HA", "OR", "SE", "SI", "SO", "SW", "TI"]})
CAP_LL = {"Semera": [41.009, 11.792], "Hosaena": [37.854, 7.550], "Wolaita Sodo": [37.756, 6.856], "Bonga": [36.233, 7.267],
          "Hawassa": [38.476, 7.062], "Jijiga": [42.800, 9.350], "Asosa": [34.533, 10.067], "Gambela": [34.583, 8.250],
          "Mekelle": [39.475, 13.497], "Adama": [39.270, 8.540]}

K = "Region"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "AA": P("Addis Ababa", "Addis Ababa", 6287000, 527, "Addis Abeba", "Finfinne", capAlt=["Addis Abeba", "Finfinne"], kind="Chartered city"),
    "DD": P("Dire Dawa", "Dire Dawa", 600000, 1559, kind="Chartered city"),
    "TI": P("Tigray", "Mekelle", 7467000, 50079, "Tigray Region", capAlt=["Mek'ele", "Mekele"]),
    "AF": P("Afar", "Semera", 2525000, 72051, "Afar Region"),
    "AM": P("Amhara", "Bahir Dar", 32936000, 154709, "Amhara Region", capAlt=["Bahirdar"]),
    "BE": P("Benishangul-Gumuz", "Asosa", 1096000, 50699, "Benishangul Gumuz", "Benshangul-Gumuz", capAlt=["Assosa"]),
    "GA": P("Gambela", "Gambela", 496000, 29783, "Gambella", "Gambela Peoples' Region", capAlt=["Gambella"]),
    "HA": P("Harari", "Harar", 312000, 334, "Harari Region", "Harar"),
    "OR": P("Oromia", "Adama", 44597000, 284538, "Oromiya", "Oromia Region", capAlt=["Nazret"],
            capNote="the seat in practice (in law it's Addis Ababa, outside the region)"),
    "SO": P("Somali", "Jijiga", 12615000, 279525, "Somali Region", "Ogaden"),
    "SI": P("Sidama", "Hawassa", 4868000, 6538, "Sidama Region", capAlt=["Awasa", "Hawaasa"]),
    "SW": P("South West Ethiopia Peoples'", "Bonga", 2473000, 39400, "South West Ethiopia", "South West Ethiopia Peoples' Region", "South West Region",
            notTypo=["South Ethiopia"]),
    "CE": P("Central Ethiopia", "Hosaena", 9521000, 15099, "Central Ethiopia Region", "Central Ethiopia Regional State", capAlt=["Hosaina", "Hossana"]),
    "SE": P("South Ethiopia", "Wolaita Sodo", 7842000, 45209, "South Ethiopia Region", "South Ethiopia Regional State", "Southern Ethiopia",
            capAlt=["Sodo", "Soddo"], notTypo=["South West Ethiopia Peoples'"]),
}

FACTS = {
    "AA": dict(local="አዲስ አበባ", ethnic="Mixed: Amhara and Oromo, Amharic", dish="Injera with doro wat", drink="Coffee, and tej (honey wine)", club="Saint George SC",
               landmark="Holy Trinity Cathedral, the African Union headquarters and Meskel Square", festival="Meskel and Timket (Epiphany)",
               known="The capital, seat of the African Union: 'the political capital of Africa'", company="Ethiopian Airlines and Ethio Telecom",
               kingdom="The Ethiopian Empire's capital since 1886 (Menelik II)", coffee="The coffee ceremony, roasted and brewed in a jebena"),
    "DD": dict(local="ድሬዳዋ", ethnic="Mixed: Oromo, Somali and Amhara", known="The railway town on the Addis Ababa–Djibouti line", kingdom="Founded with the railway (1902)",
               coffee="Harar coffee's trading town"),
    "TI": dict(local="ትግራይ", ethnic="Tigrayans, Tigrinya", unesco="Aksum's obelisks", landmark="The rock-hewn churches of Gheralta", kingdom="The Kingdom of Aksum (1st–10th centuries)",
               known="Aksum, the Ark of the Covenant's church, and the 2020–22 war", coffee="Highland coffee ceremonies"),
    "AF": dict(local="አፋር", ethnic="Afar", wonder="The Danakil Depression and Dallol, the hottest inhabited place, and the Erta Ale lava lake",
               unesco="The Lower Valley of the Awash, where 'Lucy' was found", known="Lucy, salt caravans and the Danakil", kingdom="The Sultanate of Aussa"),
    "AM": dict(local="አማራ", ethnic="Amhara, Amharic", unesco="Lalibela's rock-hewn churches, Gondar's Fasil Ghebbi and the Simien Mountains", high="Ras Dashen (4,550 m), Ethiopia's highest point",
               river="The Blue Nile, from Lake Tana", wonder="The Blue Nile Falls and the Simien Mountains' geladas", known="Lalibela, Gondar's castles and Lake Tana's monasteries",
               kingdom="Gondar, the imperial capital (17th–19th centuries), and the Zagwe kings of Lalibela", coffee="Lake Tana's island monasteries' coffee"),
    "BE": dict(local="ቤንሻንጉል ጉሙዝ", ethnic="Berta and Gumuz", landmark="The Grand Ethiopian Renaissance Dam on the Blue Nile", known="The GERD, Africa's largest hydro dam, and gold",
               kingdom="Bela Shangul's sheikdoms"),
    "GA": dict(local="ጋምቤላ", ethnic="Nuer and Anuak", wonder="Gambela National Park and the white-eared kob migration", known="Lowland wetlands and refugee camps near South Sudan",
               river="Baro"),
    "HA": dict(local="ሐረሪ", ethnic="Oromo and Harari (Harari language)", unesco="Harar Jugol, the walled city", landmark="Harar's hyena men", known="Harar, Islam's fourth holy city, and its feeding of hyenas",
               kingdom="The Sultanate of Harar", coffee="Harar coffee, fruity and sun-dried"),
    "OR": dict(local="ኦሮሚያ", ethnic="Oromo, Afaan Oromo", festival="Irreecha, the Oromo thanksgiving", wonder="The Bale Mountains and the Ethiopian wolf",
               known="Ethiopia's largest region: coffee, Adama and the Rift Valley lakes", kingdom="The Gadaa system of Oromo self-government (UNESCO)",
               coffee="Jimma, Limu and Harar coffees", city="Adama"),
    "SO": dict(local="ሶማሌ", ethnic="Somali", known="Pastoral herders, the Ogaden and the Shebelle river", river="Shebelle", kingdom="The Ajuran and Adal sultanates' lands"),
    "SI": dict(local="ሲዳማ", ethnic="Sidama, Sidaamu Afoo", festival="Fichee Chambalaalla, the Sidama new year (UNESCO)", wonder="Lake Hawassa", known="Hawassa, a lakeside city, and coffee",
               coffee="Sidamo coffee, one of the world's famous origins"),
    "SW": dict(local="ደቡብ ምዕራብ ኢትዮጵያ", ethnic="Kafficho, Bench and Sheko", known="Rainforests and the birthplace of coffee", kingdom="The Kingdom of Kaffa (until 1897)",
               coffee="Kaffa, where coffee grows wild: the word 'coffee' may come from it"),
    "CE": dict(local="ማዕከላዊ ኢትዮጵያ", ethnic="Gurage, Hadiya, Silte and Kembata", unesco="Tiya's carved stelae", known="Gurage traders, enset (false banana) and Tiya",
               dish="Kitfo, a Gurage dish of minced raw beef", coffee="Enset fields and coffee gardens"),
    "SE": dict(local="ደቡብ ኢትዮጵያ", ethnic="Wolaita, Gamo, Gedeo and the peoples of the Omo", unesco="The Lower Valley of the Omo, and the Konso cultural landscape",
               wonder="The Omo Valley and Lakes Abaya and Chamo", known="The Omo Valley's peoples, Arba Minch and Konso's terraces", kingdom="The Kingdom of Wolaita",
               coffee="Yirgacheffe coffee (Gedeo zone)"),
}
