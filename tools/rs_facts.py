"""Serbia's 24 districts (okruzi) outside Kosovo and the City of Belgrade (Serbia_plan.md): the config for
tools/build_country.py and the Learning card facts. Card fact fields: see tools/at_facts.py; Serbia's own three: region
(historic region: Vojvodina, Šumadija...), monastery, rsite (a Danube or other river site). Written from general
knowledge and the downloaded Wikipedia articles (tools/downloads/rs/wiki/); facts not found are left out.
Kosovo (decided 2026-11-28) is disputed grey, not a Serbian part: Natural Earth keeps it as its own country, so it is grey
context on this map; the NEW_MAPS row lists its whole-country dispute (data/disputes.json, "XKX") so a tap on it opens its
dispute card in Learning mode, and its edges are dotted. Serbia's 5 districts in Kosovo are left out.
Names: Latin and Cyrillic (Нишавски округ), with and without 'District' / 'okrug'.
Populations: Statistical Office of the Republic of Serbia, 1 January 2025, via Eurostat (demo_r_pjangrp3, NUTS 3 = the
districts and Belgrade; tools/downloads/hr/eurostat/); they add up to Serbia's total without Kosovo, 6,567,783.
Areas: the districts' articles. No games 5 and 6 (the districts have no official flags or arms: 2 of 25 on Wikidata).
"""

A3, A2 = "SRB", "RS"
WINDOW = (14.5, 38.5, 27.5, 50.0)     # Serbia, Kosovo and the neighbours, with room for a tall phone screen
DETAIL = (18.8, 41.8, 23.1, 46.2)     # where the high-resolution shoreline (rivers and lakes) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistical Office of the Republic of Serbia, 1 January 2025 (via Eurostat; without Kosovo)", "2025", 6567783
LANDLOCKED = True
FLAGS = "no-flags"
CAP_LL = {"Sremska Mitrovica": [19.613, 44.976], "Jagodina": [21.261, 43.977], "Prokuplje": [21.588, 43.234], "Užice": [19.848, 43.856],
          "Požarevac": [21.188, 44.620], "Zaječar": [22.274, 43.904], "Šabac": [19.690, 44.756], "Kikinda": [20.466, 45.830],
          "Vranje": [21.900, 42.551], "Leskovac": [21.946, 42.998], "Pirot": [22.586, 43.153], "Bor": [22.096, 44.075],
          "Valjevo": [19.890, 44.275], "Smederevo": [20.930, 44.665], "Kraljevo": [20.687, 43.725], "Kruševac": [21.334, 43.580],
          "Čačak": [20.349, 43.891], "Zrenjanin": [20.389, 45.381], "Pančevo": [20.640, 44.871], "Sombor": [19.112, 45.774]}

K = "District"


def P(name, lat, cyr, cap, pop, area, *names, capAlt=(), **kw):
    short = name.replace(" District", "")
    return dict(name=name, names=[short, lat, cyr, cyr.replace(" управни", ""), lat.replace(" okrug", "")] + list(names), capital=cap,
                capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "00": dict(name="City of Belgrade", names=["Belgrade", "Beograd", "Grad Beograd", "Београд", "Град Београд"], capital="Belgrade",
               capAlt=["Beograd", "Београд"], pop=1682015, area=3235, kind="Capital city"),
    "01": P("North Bačka District", "Severnobački okrug", "Севернобачки управни округ", "Subotica", 157170, 1784, "North Backa District", "North Backa"),
    "02": P("Central Banat District", "Srednjobanatski okrug", "Средњобанатски управни округ", "Zrenjanin", 154418, 3256),
    "03": P("North Banat District", "Severnobanatski okrug", "Севернобанатски управни округ", "Kikinda", 114991, 2329),
    "04": P("South Banat District", "Južnobanatski okrug", "Јужнобанатски управни округ", "Pančevo", 256492, 4245, capAlt=["Pancevo"]),
    "05": P("West Bačka District", "Zapadnobački okrug", "Западнобачки управни округ", "Sombor", 150317, 2420, "West Backa District", "West Backa"),
    "06": P("South Bačka District", "Južnobački okrug", "Јужнобачки управни округ", "Novi Sad", 607370, 4016, "South Backa District", "South Backa"),
    "07": P("Srem District", "Sremski okrug", "Сремски управни округ", "Sremska Mitrovica", 279669, 3486, "Syrmia District", "Syrmia"),
    "08": P("Mačva District", "Mačvanski okrug", "Мачвански управни округ", "Šabac", 260256, 3268, "Macva District", "Macva", capAlt=["Sabac"]),
    "09": P("Kolubara District", "Kolubarski okrug", "Колубарски управни округ", "Valjevo", 151616, 2474),
    "10": P("Podunavlje District", "Podunavski okrug", "Подунавски управни округ", "Smederevo", 172263, 1248),
    "11": P("Braničevo District", "Braničevski okrug", "Браничевски управни округ", "Požarevac", 152211, 3865, "Branicevo District", "Branicevo",
            capAlt=["Pozarevac"]),
    "12": P("Šumadija District", "Šumadijski okrug", "Шумадијски управни округ", "Kragujevac", 266573, 2387, "Sumadija District", "Sumadija"),
    "13": P("Pomoravlje District", "Pomoravski okrug", "Поморавски управни округ", "Jagodina", 177228, 2614),
    "14": P("Bor District", "Borski okrug", "Борски управни округ", "Bor", 97353, 3507),
    "15": P("Zaječar District", "Zaječarski okrug", "Зајечарски управни округ", "Zaječar", 93310, 3623, "Zajecar District", "Zajecar",
            capAlt=["Zajecar"]),
    "16": P("Zlatibor District", "Zlatiborski okrug", "Златиборски управни округ", "Užice", 249487, 6140, capAlt=["Uzice"]),
    "17": P("Moravica District", "Moravički okrug", "Моравички управни округ", "Čačak", 185913, 3016, capAlt=["Cacak"]),
    "18": P("Raška District", "Raški okrug", "Рашки управни округ", "Kraljevo", 296153, 3918, "Raska District", "Raska"),
    "19": P("Rasina District", "Rasinski okrug", "Расински управни округ", "Kruševac", 202252, 2667, capAlt=["Krusevac"]),
    "20": P("Nišava District", "Nišavski okrug", "Нишавски управни округ", "Niš", 340169, 2729, "Nisava District", "Nisava", capAlt=["Nis"]),
    "21": P("Toplica District", "Toplički okrug", "Топлички управни округ", "Prokuplje", 75591, 2231),
    "22": P("Pirot District", "Pirotski okrug", "Пиротски управни округ", "Pirot", 74424, 2761),
    "23": P("Jablanica District", "Jablanički okrug", "Јабланички управни округ", "Leskovac", 180035, 2769),
    "24": P("Pčinja District", "Pčinjski okrug", "Пчињски управни округ", "Vranje", 190507, 3520, "Pcinja District", "Pcinja"),
}

FACTS = {
    "00": dict(local="Град Београд (Grad Beograd)", dish="Ćevapi and pljeskavica", drink="Šljivovica (plum rakija)", festival="Belgrade Beer Fest and BITEF theatre festival",
               club="Red Star Belgrade and Partizan", river="The Sava meeting the Danube", wonder="Ada Ciganlija and Avala hill", historic="Singidunum, Roman Belgrade",
               landmark="Belgrade Fortress (Kalemegdan) and the Church of Saint Sava", person="Novak Đoković (tennis player, born in Belgrade)",
               known="The capital at the meeting of the Sava and the Danube, and its nightlife", company="NIS (oil), Telekom Srbija and Delta Holding",
               region="Belgrade, between Šumadija and Syrmia", monastery="Rakovica Monastery", rsite="Great War Island, where the Sava meets the Danube"),
    "01": dict(local="Севернобачки округ (Severnobački okrug)", dialect="Hungarian, spoken by many (Subotica and the north); Bunjevac",
               river="Tisa (border)", wonder="Lake Palić", landmark="Subotica's Art Nouveau town hall and synagogue", known="Subotica's Art Nouveau buildings and Lake Palić",
               festival="Palić European Film Festival", region="Bačka (Vojvodina)"),
    "02": dict(local="Средњобанатски округ (Srednjobanatski okrug)", dialect="Hungarian and Romanian minorities", river="Tisa and Begej",
               wonder="Carska Bara, a marsh reserve", landmark="Zrenjanin's old town", known="Zrenjanin and the flat Banat plain", region="Banat (Vojvodina)",
               festival="Days of Beer, Zrenjanin"),
    "03": dict(local="Севернобанатски округ (Severnobanatski okrug)", dialect="Hungarian, spoken by many", river="Tisa", known="Kikinda's mammoth 'Kika' and long-eared owls",
               landmark="Kikinda's National Museum (the Kikinda mammoth)", region="Banat (Vojvodina)"),
    "04": dict(local="Јужнобанатски округ (Južnobanatski okrug)", dialect="Romanian, Hungarian and Slovak minorities", river="Danube and Tamiš",
               wonder="Deliblato Sands, a sandy steppe", landmark="Vršac's hill fortress", known="Vršac's vineyards, Pančevo and the Deliblato Sands",
               drink="Vršac wine", region="Banat (Vojvodina)", monastery="Mesić Monastery"),
    "05": dict(local="Западнобачки округ (Zapadnobački okrug)", river="Danube", wonder="Gornje Podunavlje reserve", known="Sombor, 'the green town', and the Danube's marshes",
               region="Bačka (Vojvodina)"),
    "06": dict(local="Јужнобачки округ (Južnobački okrug)", dialect="Hungarian, Slovak and Rusyn minorities (Rusyn is official in some villages)", festival="EXIT, at Petrovaradin Fortress",
               river="Danube", wonder="Fruška Gora National Park (part)", landmark="Petrovaradin Fortress", historic="Novi Sad, 'the Serbian Athens'",
               known="Novi Sad, the EXIT festival and Fruška Gora's monasteries", city="Novi Sad", region="Bačka (Vojvodina)", monastery="Kovilj Monastery",
               rsite="Petrovaradin, on the Danube"),
    "07": dict(local="Сремски округ (Sremski okrug)", river="Sava and Danube", wonder="Fruška Gora National Park", historic="Sirmium, one of the four capitals of the Roman Empire",
               landmark="Sremski Karlovci's Patriarchate and Sirmium's imperial palace", known="Fruška Gora's 16 monasteries, Sremski Karlovci and its bermet wine",
               drink="Bermet, a fortified wine of Sremski Karlovci", region="Syrmia (Vojvodina)", monastery="Krušedol Monastery, on Fruška Gora"),
    "08": dict(local="Мачвански округ (Mačvanski okrug)", river="Drina and Sava", landmark="Tronoša Monastery and Tršić, Vuk Karadžić's birthplace",
               person="Vuk Karadžić (reformer of the Serbian language, born in Tršić)", historic="The Battle of Cer (1914), the Allies' first victory of WWI",
               known="Šabac, the Drina and Vuk's Tršić", region="Mačva and Podrinje", monastery="Tronoša Monastery"),
    "09": dict(local="Колубарски округ (Kolubarski okrug)", river="Kolubara", landmark="Valjevo's old Tešnjar quarter", historic="The Battle of Kolubara (1914)",
               known="Valjevo, the Kolubara coal mines and the Battle of Kolubara", region="Western Serbia", monastery="Ćelije and Lelić monasteries"),
    "10": dict(local="Подунавски округ (Podunavski okrug)", river="Danube", landmark="Smederevo Fortress, one of Europe's largest lowland fortresses",
               historic="Smederevo, the last capital of medieval Serbia (fell 1459)", known="Smederevo Fortress and its steelworks", region="Šumadija and Podunavlje",
               rsite="Smederevo Fortress, on the Danube"),
    "11": dict(local="Браничевски округ (Braničevski okrug)", river="Danube and Velika Morava", wonder="Silver Lake (Srebrno jezero)", historic="Viminacium, a Roman legionary town",
               landmark="Viminacium's ruins and Golubac Fortress", festival="Ljubičevo equestrian games, Požarevac",
               known="Viminacium, Golubac Fortress at the Iron Gates' entrance and Silver Lake", region="Eastern Serbia (Stig and Braničevo)", monastery="Tumane Monastery",
               rsite="Golubac Fortress, where the Danube enters the Iron Gates"),
    "12": dict(local="Шумадијски округ (Šumadijski okrug)", club="FK Radnički Kragujevac", wonder="Oplenac hill", historic="The First Serbian Uprising began at Orašac (1804)",
               landmark="Oplenac (the Karađorđević mausoleum) and Kragujevac's Šumarice memorial park", known="Kragujevac, the Zastava car works (Fiat) and Topola",
               company="Stellantis Kragujevac (formerly Zastava)", region="Šumadija", monastery="Drača Monastery"),
    "13": dict(local="Поморавски округ (Pomoravski okrug)", river="Velika Morava", landmark="Manasija Monastery's fortress walls", known="Jagodina and the Resava valley",
               wonder="Resava Cave", region="Central Serbia (Pomoravlje)", monastery="Manasija (Resava) Monastery, a fortified 15th-century monastery"),
    "14": dict(local="Борски округ (Borski okrug)", dialect="Vlach, spoken in many villages", river="Danube (the Iron Gates) and Timok", wonder="Đerdap National Park and the Iron Gates gorge",
               landmark="Lepenski Vir, a Mesolithic settlement", known="Bor's copper mine, the Iron Gates and Lepenski Vir", company="Zijin Bor Copper",
               region="Eastern Serbia (Timok)", rsite="The Iron Gates, Europe's deepest river gorge"),
    "15": dict(local="Зајечарски округ (Zaječarski okrug)", river="Timok", landmark="Felix Romuliana, Emperor Galerius's palace", unesco="Gamzigrad-Romuliana, Palace of Galerius",
               known="Felix Romuliana, Zaječar's Gitarijada rock festival and Negotin's wine cellars", festival="Gitarijada, Zaječar", region="Eastern Serbia (Timok)",
               drink="Negotin wine (the Rajac cellars)"),
    "16": dict(local="Златиборски округ (Zlatiborski okrug)", river="Drina and Uvac", high="Zlatibor's Tornik (1,496 m); Tara's peaks", wonder="Tara National Park and the Uvac meanders",
               landmark="Mokra Gora's Šargan Eight railway and Drvengrad", unesco="Stećci (medieval tombstones, shared) in Bajina Bašta and Prijepolje",
               known="Zlatibor's mountain resort, Tara and Mokra Gora", dish="Zlatibor's pršuta (smoked ham) and kajmak", region="Western Serbia (Zlatibor and Stari Vlah)",
               monastery="Mileševa Monastery (the White Angel fresco)", rsite="The Uvac canyon's meanders, with griffon vultures"),
    "17": dict(local="Моравички округ (Moravički okrug)", river="West Morava", festival="The Guča Trumpet Festival (Dragačevo)", wonder="The Ovčar-Kablar gorge",
               known="Guča's brass bands, Čačak and the Ovčar-Kablar monasteries", region="Western Serbia (Dragačevo)", monastery="The Ovčar-Kablar gorge's monasteries"),
    "18": dict(local="Рашки округ (Raški okrug)", dialect="Bosnian, spoken in the Novi Pazar area (Sandžak)", river="Ibar", high="Pančić's Peak (2,017 m), Kopaonik",
               wonder="Kopaonik National Park", landmark="Studenica and Žiča monasteries", unesco="Studenica Monastery and Stari Ras with Sopoćani",
               historic="Raška, the core of the medieval Serbian state", known="Kopaonik ski resort, Studenica and Novi Pazar", region="Raška (Sandžak)",
               monastery="Studenica Monastery (1190), the mother church of Serbian monasteries"),
    "19": dict(local="Расински округ (Rasinski okrug)", river="West and South Morava", historic="Kruševac, Prince Lazar's capital before the Battle of Kosovo (1389)",
               landmark="Lazarica Church, Kruševac", known="Kruševac, Prince Lazar's town, and Župa's wine", drink="Župa wine (Aleksandrovac)",
               festival="Župa Wine Harvest Festival", region="Central Serbia (Rasina and Župa)", monastery="Ljubostinja Monastery"),
    "20": dict(local="Нишавски округ (Nišavski okrug)", river="Nišava", landmark="Niš Fortress and the Skull Tower (Ćele Kula)",
               historic="Naissus, birthplace of Constantine the Great", person="Constantine the Great (Roman emperor, born in Naissus)",
               known="Niš, Serbia's third city, and Constantine's birthplace", festival="Nišville jazz festival", city="Niš", region="Southern Serbia (the Nišava valley)",
               company="Niš's Philip Morris and electronics plants"),
    "21": dict(local="Топлички округ (Toplički okrug)", wonder="Đavolja Varoš (Devil's Town), rock pillars", known="Devil's Town and the Toplica uprising (1917)",
               region="Southern Serbia (Toplica)"),
    "22": dict(local="Пиротски округ (Pirotski okrug)", wonder="Stara Planina Nature Park", landmark="Pirot fortress (Momčilov grad)", known="Pirot carpets (ćilim) and its cheese",
               dish="Pirot kačkavalj (sheep's cheese)", region="Eastern Serbia (the Nišava)", monastery="Poganovo Monastery"),
    "23": dict(local="Јабланички округ (Jablanički okrug)", river="South Morava", dish="Leskovac's grilled meat (roštilj)", festival="Leskovac's Roštiljijada grill festival",
               landmark="Caričin Grad (Justiniana Prima)", historic="Justiniana Prima, Emperor Justinian's 6th-century city", known="Leskovac's grill festival and Caričin Grad",
               region="Southern Serbia"),
    "24": dict(local="Пчињски округ (Pčinjski okrug)", dialect="Albanian, spoken in Preševo and Bujanovac", river="South Morava and Pčinja",
               known="Vranje's old houses and Bora Stanković's stories", person="Borisav Stanković (writer)", region="Southern Serbia (the Pčinja)",
               monastery="Prohor Pčinjski Monastery"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
