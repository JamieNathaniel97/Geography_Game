"""Ukraine's 24 oblasts, Kyiv, the Autonomous Republic of Crimea and Sevastopol (Ukraine_plan.md): the config for
tools/build_country.py and the Learning card facts. Card fact fields: see tools/at_facts.py; Ukraine's own three: hist
(historic region), occ (occupied or not), dish (a famous dish). Written from general knowledge and the downloaded
Wikipedia articles (tools/downloads/ua/wiki/); facts not found are left out. Names: the Ukrainian spellings shown (Kyiv,
Kharkiv, Odesa), the Russian-derived English forms accepted (Kiev, Kharkov, Odessa).
Shapes: the internationally recognised borders. Natural Earth's 24 oblasts and Kyiv, plus Crimea and Sevastopol, which
Natural Earth files under Russia (UA-43, UA-40): taken by their ISO codes (EXTRA_ISO), so no OpenStreetMap (ODbL) data is
needed. The occupied areas come from the world disputes layer (data/disputes.json): dotted, and added to the cards.
Populations: State Statistics Service of Ukraine, 1 January 2022 (its last estimate before the full-scale invasion; no
later official figures), for the 24 oblasts and Kyiv (41,167,335); Crimea and Sevastopol from the 2001 Ukrainian census
(the service has no figures for them since 2014). Areas: the articles. Games 5 and 6 use the official flags.
"""

A3, A2 = "UKR", "UA"
WINDOW = (19.0, 42.5, 43.5, 54.0)     # Ukraine and its neighbours, with room for a tall phone screen
DETAIL = (22.1, 44.3, 40.3, 52.4)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR = "State Statistics Service of Ukraine, 1 January 2022; Crimea and Sevastopol: 2001 census", "2022"
TOTAL = 41167335 + 2033700 + 379500
EXTRA_ISO = {"43": "UA-43", "40": "UA-40"}
CAP_LL = {"Bila Tserkva": [30.117, 49.796], "Kropyvnytskyi": [32.262, 48.508], "Simferopol": [34.100, 44.952], "Sevastopol": [33.522, 44.616],
          "Vinnytsia": [28.468, 49.233], "Zaporizhzhia": [35.139, 47.838], "Mykolaiv": [31.995, 46.975], "Khmelnytskyi": [26.987, 49.422]}

K = "Oblast"
OCC22 = "Partly occupied by Russia since 2022; Russia claims to have annexed it (2022), which almost all countries reject"
NORTH = "Not occupied now: Russian forces held part of it from February to April 2022"
FREE = "Not occupied"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    short = name.replace(" Oblast", "")
    return dict(name=name, names=[short, f"{short} Region", f"{short} oblast"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "30": dict(name="Kyiv", names=["Kiev", "Kyiv City", "Kiev City", "Kyiv city"], capital="Kyiv", capAlt=["Kiev"], pop=2952301, area=839,
               kind="City with special status", notTypo=["Kyiv Oblast"]),
    "32": dict(name="Kyiv Oblast", names=["Kyiv Region", "Kyiv oblast", "Kiev Oblast", "Kiev Region", "Kyivska oblast"], capital="Bila Tserkva",
               capAlt=["Belaya Tserkov"], capNote="the oblast's largest town (it is run from Kyiv, outside the oblast)", pop=1795079, area=28131, kind=K,
               notTypo=["Kyiv"]),
    "43": dict(name="Crimea", names=["Autonomous Republic of Crimea", "Krym", "Crimean Peninsula"], capital="Simferopol", capAlt=["Simferopil"],
               pop=2033700, popYear="2001", area=26081, kind="Autonomous republic"),
    "40": dict(name="Sevastopol", names=["Sebastopol", "Sevastopil"], capital="Sevastopol", capAlt=["Sebastopol", "Sevastopil"], pop=379500, popYear="2001",
               area=864, kind="City with special status"),
    "05": P("Vinnytsia Oblast", "Vinnytsia", 1509515, 26513, "Vinnytsya", "Vinnitsa"),
    "07": P("Volyn Oblast", "Lutsk", 1021356, 20144, "Volhynia"),
    "09": P("Luhansk Oblast", "Luhansk", 2102921, 26684, "Lugansk", capAlt=["Lugansk"]),
    "12": P("Dnipropetrovsk Oblast", "Dnipro", 3096485, 31974, "Dnipro Oblast", "Dnipropetrovs'k", "Dnepropetrovsk", capAlt=["Dnipropetrovsk", "Dnepropetrovsk"]),
    "14": P("Donetsk Oblast", "Kramatorsk", 4059372, 26517, "Donets'k", capAlt=["Donetsk"],
            capNote="the oblast's administration has been in Kramatorsk since 2014 (Donetsk city is occupied)"),
    "18": P("Zhytomyr Oblast", "Zhytomyr", 1179032, 29832, "Zhitomir", capAlt=["Zhitomir"]),
    "21": P("Zakarpattia Oblast", "Uzhhorod", 1244476, 12777, "Transcarpathia", "Zakarpattia", "Zakarpattya", capAlt=["Uzhgorod"]),
    "23": P("Zaporizhzhia Oblast", "Zaporizhzhia", 1638462, 27183, "Zaporizhia", "Zaporizhzhya", "Zaporozhye", capAlt=["Zaporizhia", "Zaporozhye"]),
    "26": P("Ivano-Frankivsk Oblast", "Ivano-Frankivsk", 1351822, 13900, "Ivano-Frankivs'k"),
    "35": P("Kirovohrad Oblast", "Kropyvnytskyi", 903712, 24588, "Kirovograd", capAlt=["Kirovohrad", "Kropyvnytskyy"]),
    "46": P("Lviv Oblast", "Lviv", 2478133, 21833, "L'viv", "Lvov", capAlt=["Lvov", "Lwów", "Lemberg"]),
    "48": P("Mykolaiv Oblast", "Mykolaiv", 1091821, 24598, "Mykolayiv", "Nikolaev", capAlt=["Nikolaev", "Mykolayiv"]),
    "51": P("Odesa Oblast", "Odesa", 2351392, 33314, "Odessa", capAlt=["Odessa"]),
    "53": P("Poltava Oblast", "Poltava", 1352283, 28847),
    "56": P("Rivne Oblast", "Rivne", 1141784, 20047, "Rovno", capAlt=["Rovno"]),
    "59": P("Sumy Oblast", "Sumy", 1035772, 23834),
    "61": P("Ternopil Oblast", "Ternopil", 1021713, 13823, "Ternopol", capAlt=["Ternopol"]),
    "63": P("Kharkiv Oblast", "Kharkiv", 2598961, 31415, "Kharkov", capAlt=["Kharkov"]),
    "65": P("Kherson Oblast", "Kherson", 1001598, 28461),
    "68": P("Khmelnytskyi Oblast", "Khmelnytskyi", 1228829, 20645, "Khmel'nyts'kyy", "Khmelnitsky", capAlt=["Khmelnytskyy", "Khmelnitsky"]),
    "71": P("Cherkasy Oblast", "Cherkasy", 1160744, 20903, "Cherkassy", capAlt=["Cherkassy"]),
    "74": P("Chernihiv Oblast", "Chernihiv", 959315, 31865, "Chernigov", capAlt=["Chernigov"]),
    "77": P("Chernivtsi Oblast", "Chernivtsi", 890457, 8097, "Chernovtsy", "Bukovina", capAlt=["Czernowitz", "Chernovtsy"]),
}

FACTS = {
    "30": dict(local="Kyiv (Київ)", dish="Chicken Kyiv and Kyiv cake", club="Dynamo Kyiv", river="Dnipro", landmark="Saint Sophia Cathedral and the Golden Gate",
               unesco="Saint Sophia Cathedral and the Kyiv Pechersk Lavra", person="Mikhail Bulgakov (writer, born in Kyiv)",
               known="The capital, founded over 1,400 years ago: the heart of Kyivan Rus'", hist="Kyivan Rus', the medieval state centred here",
               occ="Not occupied: Russia's attack on the city was beaten back in 2022", company="Naftogaz, Ukrainian Railways and Kyivstar"),
    "32": dict(local="Kyivska oblast", river="Dnipro", landmark="The Chernobyl exclusion zone (shared with Zhytomyr)",
               historic="Bucha and Irpin, occupied in 2022", known="Kyiv's suburbs, Bila Tserkva and Pereiaslav", hist="Kyivan Rus'", occ=NORTH,
               dish="Borscht"),
    "43": dict(local="Avtonomna Respublika Krym", dialect="Crimean Tatar, the language of its native people", dish="Chebureki (Crimean Tatar fried pies)",
               wonder="The Crimean Mountains and Ai-Petri", landmark="The Swallow's Nest castle and Livadia Palace (the 1945 Yalta Conference)",
               known="The Black Sea resorts of Yalta and the south coast, and the Crimean Tatars", hist="The Crimean Khanate and ancient Greek Tauris",
               occ="Occupied and annexed by Russia in 2014; internationally recognised as part of Ukraine", city="Simferopol"),
    "40": dict(local="Sevastopol (Севастополь)", landmark="The Monument to the Scuttled Ships", unesco="The Ancient City of Tauric Chersonese",
               historic="The sieges of the Crimean War (1854–55) and World War II", known="The Black Sea Fleet's home port",
               hist="Chersonesus, the ancient Greek city", occ="Occupied and annexed by Russia in 2014; internationally recognised as part of Ukraine"),
    "05": dict(local="Vinnytska oblast", river="Southern Bug", landmark="The Roshen fountain in Vinnytsia, a floating light show", hist="Podolia", occ=FREE,
               dish="Varenyky (dumplings)"),
    "07": dict(local="Volynska oblast", landmark="Lubart's Castle in Lutsk", known="Lakes such as Svitiaz, and old Volhynian towns", hist="Volhynia", occ=FREE),
    "09": dict(local="Luhanska oblast", river="Siverskyi Donets", known="The Donbas coalfield", hist="Sloboda Ukraine and the Donbas",
               occ="Almost all occupied by Russia: part since 2014, the rest since 2022; Russia claims to have annexed it (2022)", company="Coal mines and steelworks of the Donbas"),
    "12": dict(local="Dnipropetrovska oblast", river="Dnipro", landmark="The Menorah Centre in Dnipro", known="Dnipro and Kryvyi Rih's iron ore and steel",
               company="Pivdenmash (rockets, Dnipro) and ArcelorMittal Kryvyi Rih", hist="Zaporozhian Sich lands and Sloboda Ukraine", occ=FREE),
    "14": dict(local="Donetska oblast", club="Shakhtar Donetsk", landmark="The Sviatohirsk Lavra on the Siverskyi Donets", historic="Mariupol, besieged and destroyed in 2022",
               known="The Donbas coal and steel region and the Sea of Azov coast", hist="The Donbas", company="Azovstal (Mariupol), destroyed in 2022",
               occ="Largely occupied by Russia: part since 2014, more since 2022; Russia claims to have annexed it (2022)"),
    "18": dict(local="Zhytomyrska oblast", person="Sergei Korolev (rocket designer, born in Zhytomyr)", known="Forests of Polesia and amber", hist="Volhynia and Polesia",
               occ=NORTH),
    "21": dict(local="Zakarpatska oblast", dialect="Rusyn, Hungarian and Romanian", unesco="The wooden tserkvas and the primeval beech forests of the Carpathians",
               landmark="Mukachevo's Palanok Castle", known="The Carpathians, wine and Hungarian-speaking villages beyond the mountains",
               hist="Transcarpathia (once Hungarian, then Czechoslovak)", occ=FREE, dish="Bograch (Transcarpathian goulash)"),
    "23": dict(local="Zaporizka oblast", river="Dnipro", landmark="Khortytsia island, home of the Zaporozhian Cossacks",
               known="The Cossacks of the Sich, the DniproHES dam and Europe's largest nuclear power plant (Enerhodar, occupied)", hist="The Zaporozhian Sich",
               occ=OCC22),
    "26": dict(local="Ivano-Frankivska oblast", high="Hoverla (2,061 m), Ukraine's highest point (on the Zakarpattia border)", wonder="The Carpathians and Bukovel ski resort",
               known="The Hutsul highlanders and the Carpathians", hist="Galicia", occ=FREE, dish="Banosh (Hutsul cornmeal with brynza cheese)"),
    "35": dict(local="Kirovohradska oblast", known="The steppe heartland and Ukrainian theatre in Kropyvnytskyi", hist="New Serbia and Zaporozhian lands", occ=FREE),
    "46": dict(local="Lvivska oblast", dish="Lviv's coffee, chocolate and syrnyk (cheesecake)", club="Karpaty Lviv", landmark="Lviv's Market Square and Opera House",
               unesco="The Historic Centre of Lviv", known="Lviv, Ukraine's cultural capital in the west", hist="Galicia", occ=FREE),
    "48": dict(local="Mykolaivska oblast", river="Southern Bug", known="Mykolaiv's shipyards, which built the Soviet aircraft carriers", hist="Yedisan and New Russia",
               occ="Not occupied now: Russian forces held its southern edge in 2022"),
    "51": dict(local="Odeska oblast", dish="Odesa's fish dishes and forshmak", landmark="The Potemkin Stairs and the Opera House in Odesa", unesco="The Historic Centre of Odesa",
               known="Odesa, the Black Sea port city of humour and jazz, and the Danube Delta", hist="Bessarabia (Budjak) and Yedisan", occ=FREE),
    "53": dict(local="Poltavska oblast", dish="Poltava halushky (dumplings)", historic="The Battle of Poltava (1709), when Peter the Great beat Charles XII of Sweden",
               person="Nikolai Gogol (writer, born in Sorochyntsi)", known="Gogol's homeland, and Sorochyntsi's fair", hist="Left-bank Ukraine (the Hetmanate)", occ=FREE),
    "56": dict(local="Rivnenska oblast", wonder="The Tunnel of Love near Klevan", known="Forests and lakes of Polesia, and a nuclear power plant", hist="Volhynia", occ=FREE),
    "59": dict(local="Sumska oblast", known="Old Cossack towns and the Russian border", hist="Sloboda Ukraine", occ=NORTH),
    "61": dict(local="Ternopilska oblast", wonder="The Optymistychna cave, one of the world's longest", landmark="The castles of Zbarazh and Terebovlia", known="Castles and caves of Podolia",
               hist="Galicia and Podolia", occ=FREE),
    "63": dict(local="Kharkivska oblast", club="Metalist Kharkiv", landmark="Freedom Square and the Derzhprom building in Kharkiv",
               known="Kharkiv, Ukraine's second city: universities, tanks and tractors", hist="Sloboda Ukraine",
               occ="Partly occupied in 2022; most of it retaken that September", company="Turboatom and the Malyshev tank factory"),
    "65": dict(local="Khersonska oblast", wonder="The Oleshky Sands, a desert, and Askania-Nova steppe reserve", known="Watermelons, and the Dnipro's mouth",
               historic="Kherson city, retaken from Russian occupation in November 2022", hist="Tavria", occ=OCC22 + " (the land south of the Dnipro)",
               dish="Kherson watermelons"),
    "68": dict(local="Khmelnytska oblast", landmark="Kamianets-Podilskyi's castle on its river loop", known="Kamianets-Podilskyi and Podolia's fortresses", hist="Podolia", occ=FREE),
    "71": dict(local="Cherkaska oblast", river="Dnipro", person="Taras Shevchenko (national poet, born in Moryntsi; buried at Kaniv)", landmark="Sofiyivka Park in Uman",
               known="Shevchenko's grave at Kaniv, and Uman's Hasidic pilgrimage", hist="Right-bank Ukraine (the Cossack Hetmanate's heart)", occ=FREE),
    "74": dict(local="Chernihivska oblast", landmark="Chernihiv's churches, among the oldest in Ukraine", known="Medieval Chernihiv and the Desna river", hist="Siveria (Chernihiv principality)",
               occ=NORTH),
    "77": dict(local="Chernivetska oblast", unesco="The Residence of Bukovinian and Dalmatian Metropolitans (Chernivtsi University)", landmark="Khotyn Fortress",
               known="Chernivtsi's Habsburg architecture and Bukovina's Romanian minority", hist="Bukovina", occ=FREE),
}
