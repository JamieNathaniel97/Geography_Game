"""Croatia's 20 counties (županije) and the City of Zagreb (Croatia_plan.md): the config for tools/build_country.py and the
Learning card facts. Card fact fields: see tools/at_facts.py; Croatia's own three: region (historic region: Dalmatia,
Istria, Slavonia...), island (famous island or beach), heritage (Roman or Venetian heritage). Written from general
knowledge and the downloaded Wikipedia articles (tools/downloads/hr/wiki/); facts not found are left out.
Shapes: Natural Earth's 21 (current), but it files Požega-Slavonia as a second "Brodsko-Posavska" (HR-12): the northern of
the two rows is Požega-Slavonia (NE_FIX picks by the row's centre).
Populations: Croatian Bureau of Statistics, 1 January 2025, via Eurostat (demo_r_pjangrp3, NUTS 3 = the counties and the
City of Zagreb; tools/downloads/hr/eurostat/); they add up to the national total, 3,874,350. Areas: the counties'
articles. Games 5 and 6 use the county coats of arms (official; the City of Zagreb's too).
Zagreb County is run from the City of Zagreb, outside it: its capital in the games is its largest town, Velika Gorica
(as Hungary's Pest County and Érd).
"""

A3, A2 = "HRV", "HR"
WINDOW = (10.5, 39.0, 23.5, 49.5)     # Croatia, the Adriatic and the neighbours, with room for a tall phone screen
DETAIL = (13.4, 42.3, 19.5, 46.6)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Croatian Bureau of Statistics, 1 January 2025 (via Eurostat)", "2025", 3874350
FLAGS, EMBLEMS = "coats", True
NE_FIX = {("HR-12", "Brodsko-Posavska"): lambda r: "11" if r.geometry.centroid.y > 45.3 else "12"}
CAP_LL = {"Velika Gorica": [16.075, 45.713], "Pazin": [13.937, 45.240], "Gospić": [15.375, 44.546], "Krapina": [15.874, 46.161],
          "Čakovec": [16.434, 46.384], "Požega": [17.675, 45.340], "Virovitica": [17.384, 45.832], "Koprivnica": [16.834, 46.163],
          "Bjelovar": [16.842, 45.899], "Vukovar": [18.998, 45.351], "Šibenik": [15.894, 43.735], "Slavonski Brod": [18.016, 45.160],
          "Sisak": [16.372, 45.466], "Karlovac": [15.555, 45.487], "Varaždin": [16.336, 46.305]}

K = "County"


def P(short, hr, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=f"{short} County", names=[short, hr, hr.replace(" županija", "")] + list(names), capital=cap, capAlt=list(capAlt), pop=pop,
                area=area, **{"kind": K, **kw})


PARTS = {
    "01": P("Zagreb", "Zagrebačka županija", "Velika Gorica", 309964, 3060, "Zagreb county", capAlt=["Velika Gorica"],
            capNote="its largest town (the county is run from the City of Zagreb, outside it)", notTypo=["City of Zagreb"]),
    "02": P("Krapina-Zagorje", "Krapinsko-zagorska županija", "Krapina", 119320, 1229, "Zagorje", "Hrvatsko Zagorje"),
    "03": P("Sisak-Moslavina", "Sisačko-moslavačka županija", "Sisak", 134008, 4468),
    "04": P("Karlovac", "Karlovačka županija", "Karlovac", 109561, 3626),
    "05": P("Varaždin", "Varaždinska županija", "Varaždin", 158860, 1262),
    "06": P("Koprivnica-Križevci", "Koprivničko-križevačka županija", "Koprivnica", 99203, 1748),
    "07": P("Bjelovar-Bilogora", "Bjelovarsko-bilogorska županija", "Bjelovar", 98266, 2640),
    "08": P("Primorje-Gorski Kotar", "Primorsko-goranska županija", "Rijeka", 265990, 3588, "Primorje-Gorski kotar"),
    "09": P("Lika-Senj", "Ličko-senjska županija", "Gospić", 43200, 5353, "Lika"),
    "10": P("Virovitica-Podravina", "Virovitičko-podravska županija", "Virovitica", 67221, 2024),
    "11": P("Požega-Slavonia", "Požeško-slavonska županija", "Požega", 60594, 1823),
    "12": P("Brod-Posavina", "Brodsko-posavska županija", "Slavonski Brod", 125978, 2030),
    "13": P("Zadar", "Zadarska županija", "Zadar", 165766, 3646),
    "14": P("Osijek-Baranja", "Osječko-baranjska županija", "Osijek", 249734, 4155),
    "15": P("Šibenik-Knin", "Šibensko-kninska županija", "Šibenik", 95898, 2984),
    "16": P("Vukovar-Srijem", "Vukovarsko-srijemska županija", "Vukovar", 136797, 2454, "Vukovar-Syrmia", "Vukovar-Sirmium"),
    "17": P("Split-Dalmatia", "Splitsko-dalmatinska županija", "Split", 430526, 4540),
    "18": P("Istria", "Istarska županija", "Pazin", 204709, 2813, "Istra", "Istrian County"),
    "19": P("Dubrovnik-Neretva", "Dubrovačko-neretvanska županija", "Dubrovnik", 116393, 1781),
    "20": P("Međimurje", "Međimurska županija", "Čakovec", 105003, 729, "Medjimurje"),
    "21": dict(name="City of Zagreb", names=["Zagreb", "Grad Zagreb", "Zagreb City"], capital="Zagreb", pop=777359, area=641,
               kind="Capital city (a county in its own right)", notTypo=["Zagreb County"]),
}

PARTS["01"]["names"] = [n for n in PARTS["01"]["names"] if n != "Zagreb"]  # (bare "Zagreb" is the city)

FACTS = {
    "01": dict(local="Zagrebačka županija", river="Sava and Kupa", wonder="Žumberak – Samoborsko gorje Nature Park",
               landmark="Samobor's old town", known="Samobor's kremšnita cream cake and the ring of towns round Zagreb", dish="Samoborska kremšnita",
               city="Velika Gorica", region="Central Croatia (Prigorje, Turopolje)", heritage="Andautonia, a Roman town at Ščitarjevo"),
    "02": dict(local="Krapinsko-zagorska županija", landmark="Trakošćan Castle and Veliki Tabor", historic="The Croatian Peasant Revolt of 1573 (Matija Gubec)",
               wonder="Hušnjakovo, where the Krapina Neanderthals were found", person="Josip Broz Tito (born in Kumrovec)",
               known="Hills, castles, spas and the Krapina Neanderthal Museum", region="Hrvatsko Zagorje"),
    "03": dict(local="Sisačko-moslavačka županija", river="Sava, Kupa and Una", wonder="Lonjsko Polje Nature Park, with storks and wooden villages",
               historic="The Battle of Sisak (1593), a turning point against the Ottomans", landmark="Sisak's old fortress",
               known="Lonjsko Polje, oil and the 2020 Petrinja earthquake", region="Banovina and Moslavina", heritage="Siscia, a Roman city and mint"),
    "04": dict(local="Karlovačka županija", river="Kupa, Korana, Mrežnica and Dobra (four rivers)", wonder="Plitvice Lakes National Park (part)",
               landmark="Karlovac's six-pointed star fortress", known="Karlovac's four rivers and Karlovačko beer", drink="Karlovačko beer",
               unesco="Plitvice Lakes National Park (shared with Lika-Senj)", region="Central Croatia (the Military Frontier)"),
    "05": dict(local="Varaždinska županija", river="Drava", landmark="Varaždin's old town and castle", historic="Varaždin, Croatia's capital in 1767–1776",
               festival="Špancirfest, Varaždin's street festival", known="Baroque Varaždin, its cemetery and Špancirfest", region="Northern Croatia",
               heritage="Aquae Iasae, the Roman spa at Varaždinske Toplice"),
    "06": dict(local="Koprivničko-križevačka županija", river="Drava", known="Podravka food company (Vegeta) and naïve art at Hlebine",
               company="Podravka (food, Vegeta seasoning)", landmark="Hlebine's naïve art gallery", region="Podravina and Prigorje"),
    "07": dict(local="Bjelovarsko-bilogorska županija", known="Farmland, the Bilogora hills and Daruvar's spa", landmark="Daruvar's thermal spa",
               region="Central Croatia (Moslavina and Bilogora)", heritage="Aquae Balissae, the Roman spa at Daruvar"),
    "08": dict(local="Primorsko-goranska županija", dialect="Chakavian Croatian", festival="The Rijeka Carnival", club="HNK Rijeka",
               river="Rječina and Kupa", high="Bjelolasica (1,534 m), in Gorski Kotar", wonder="Risnjak National Park and the Učka mountain",
               landmark="Opatija's villas and Trsat Castle", known="Rijeka, Croatia's biggest port, and Opatija's old resorts",
               region="The Kvarner and Gorski Kotar", island="Krk, Cres, Lošinj and Rab", heritage="Tarsatica, Roman Rijeka; Venetian Cres and Rab"),
    "09": dict(local="Ličko-senjska županija", wonder="Plitvice Lakes National Park and Northern Velebit", unesco="Plitvice Lakes National Park",
               person="Nikola Tesla (born in Smiljan)", landmark="Nehaj Fortress, Senj", historic="The Uskoks of Senj, pirates of the 16th century",
               known="Plitvice's lakes, Tesla's birthplace and Pag's cheese", dish="Paški sir (Pag cheese, from the Lika-Senj half of Pag)",
               region="Lika and the Velebit coast", island="Pag (northern half: Novalja and Zrće beach)"),
    "10": dict(local="Virovitičko-podravska županija", river="Drava", landmark="Pejačević Castle, Virovitica", known="Farmland and the Papuk hills",
               region="Slavonia and Podravina"),
    "11": dict(local="Požeško-slavonska županija", wonder="Papuk Nature Park, a UNESCO Global Geopark", known="The 'Golden Valley' (Vallis Aurea) and Kutjevo's wine",
               drink="Kutjevo graševina wine", region="Slavonia", heritage="Incerum, Roman Požega"),
    "12": dict(local="Brodsko-posavska županija", river="Sava", landmark="Brod Fortress, Slavonski Brod", historic="The Military Frontier against the Ottomans",
               known="Brod Fortress and Ivana Brlić-Mažuranić, Croatia's 'Andersen'", person="Ivana Brlić-Mažuranić (writer)",
               region="Slavonia (Posavina)", heritage="Marsonia, Roman Slavonski Brod"),
    "13": dict(local="Zadarska županija", wonder="Paklenica National Park and Kornati (part)", landmark="Zadar's Sea Organ and Greeting to the Sun",
               unesco="Zadar's Venetian walls (Venetian Works of Defence)", known="Zadar's Sea Organ, Nin's salt and maraschino liqueur", drink="Maraschino (Zadar)",
               region="Northern Dalmatia", island="Pag (southern half), Ugljan and Dugi Otok", heritage="Zadar's Roman forum and the Venetian walls"),
    "14": dict(local="Osječko-baranjska županija", club="NK Osijek", river="Drava and Danube", wonder="Kopački Rit Nature Park, a huge wetland",
               landmark="Tvrđa, Osijek's Baroque fortress town", known="Osijek, Kopački Rit, kulen sausage and Baranja's wine", dish="Kulen (spicy paprika sausage)",
               region="Slavonia and Baranja", heritage="Mursa, Roman Osijek"),
    "15": dict(local="Šibensko-kninska županija", river="Krka", wonder="Krka National Park's waterfalls and the Kornati islands",
               unesco="St James's Cathedral, Šibenik, and St Nicholas Fortress", landmark="St James's Cathedral and Knin Fortress",
               known="Krka's waterfalls, the Kornati and Šibenik's cathedral", region="Northern Dalmatia", island="The Kornati, Murter and Zlarin",
               heritage="Venetian Šibenik (St Nicholas Fortress)"),
    "16": dict(local="Vukovarsko-srijemska županija", river="Danube and Sava", landmark="The Vukovar Water Tower", historic="The Battle of Vukovar (1991)",
               known="Vukovar, Vučedol culture and Ilok's wine", drink="Ilok traminac wine", region="Syrmia (Srijem) and Slavonia",
               heritage="Cibalae, Roman Vinkovci, one of Europe's oldest towns"),
    "17": dict(local="Splitsko-dalmatinska županija", dialect="Chakavian and Dalmatian speech", dish="Pašticada (beef stewed in wine)", club="HNK Hajduk Split",
               river="Cetina", high="Sveti Jure (1,762 m), in the Biokovo", wonder="Biokovo Nature Park and Zlatni Rat beach",
               landmark="Diocletian's Palace, Split", unesco="Diocletian's Palace, Trogir and the Stari Grad Plain on Hvar", festival="Sinjska alka, a knights' tournament",
               person="Ivan Meštrović (sculptor)", known="Split, Diocletian's Palace and the islands", region="Central Dalmatia",
               island="Hvar, Brač (Zlatni Rat) and Vis", heritage="Diocletian's Palace (Roman) and Venetian Trogir"),
    "18": dict(local="Istarska županija", dialect="Italian is co-official in much of Istria", dish="Truffles and Istrian prosciutto", drink="Malvazija wine",
               landmark="The Pula Arena", unesco="The Euphrasian Basilica, Poreč", wonder="Brijuni National Park",
               known="Pula's Roman arena, Rovinj, Motovun and truffles", city="Pula", region="Istria", island="Brijuni",
               heritage="Pula Arena (Roman) and Venetian Rovinj and Poreč"),
    "19": dict(local="Dubrovačko-neretvanska županija", river="Neretva", wonder="Mljet National Park and the Neretva delta",
               landmark="Dubrovnik's city walls", unesco="The Old City of Dubrovnik", historic="The Republic of Ragusa (1358–1808)",
               known="Dubrovnik, Pelješac's oysters and wine, and Korčula", drink="Dingač and Plavac Mali wines (Pelješac)",
               region="Southern Dalmatia", island="Korčula, Mljet, Lastovo and the Elaphites", heritage="Ston's walls and the Republic of Ragusa (rival to Venice)"),
    "20": dict(local="Međimurska županija", dialect="Kajkavian Croatian", river="Mura and Drava", landmark="Zrinski Castle, Čakovec",
               historic="The Zrinski family's lands; part of Hungary until 1920", known="Croatia's smallest and most densely settled county",
               region="Međimurje", heritage="Zrinski Castle"),
    "21": dict(local="Grad Zagreb", dish="Štrukli (cheese pastry)", festival="Advent in Zagreb", club="GNK Dinamo Zagreb", river="Sava",
               high="Sljeme (1,035 m), on Medvednica", wonder="Medvednica Nature Park, on the city's edge", landmark="Zagreb Cathedral and St Mark's Church",
               known="The capital: the Upper Town, the Museum of Broken Relationships and the Dolac market",
               company="Ericsson Nikola Tesla, INA and Rimac Automobili (near Zagreb)", person="Janica Kostelić (skier, four Olympic golds, born in Zagreb)",
               region="Central Croatia"),
}
