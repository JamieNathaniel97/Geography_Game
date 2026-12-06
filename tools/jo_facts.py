"""Jordan's 12 governorates (muhafazat) (Jordan_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Jordan's own three: site (ancient site: Petra, Jerash...), desert (desert or the
Dead Sea), bedouin (Bedouin heritage). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/jo/wiki/); facts not found are left out. The West Bank isn't part of this map (it's on the disputes
layer).
Names: English, with the other transliterations (Ajlun, Jarash, Kerak, Tafila...); Arabic on the cards.
Populations and areas: Department of Statistics, end-2022 estimates (the governorates' table in "Governorates of
Jordan"); they add up to the national total, 11,057,000. No games 5 and 6 (the governorates have no flags).
"""

A3, A2 = "JOR", "JO"
WINDOW = (32.5, 26.5, 41.5, 35.0)     # Jordan and its neighbours, with room for a tall phone screen
DETAIL = (34.8, 29.1, 39.4, 33.4)     # where the high-resolution shoreline (the Gulf of Aqaba, the Dead Sea) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Department of Statistics, end-2022 estimates", "2022", 11057000
FLAGS = "no-flags"
CAP_LL = {"Irbid": [35.850, 32.556], "Ajloun": [35.752, 32.333], "Jerash": [35.899, 32.281], "Mafraq": [36.208, 32.343],
          "Salt": [35.727, 32.039], "Amman": [35.930, 31.951], "Zarqa": [36.088, 32.072], "Madaba": [35.794, 31.716],
          "Al-Karak": [35.704, 31.185], "Tafilah": [35.605, 30.837], "Ma'an": [35.734, 30.196], "Aqaba": [35.007, 29.532]}

K = "Governorate"


def P(name, ar, seat, pop, area, *names, capAlt=(), **kw):
    short = name.replace(" Governorate", "")
    return dict(name=name, names=[short] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, "ar": ar, **kw})


PARTS = {
    "IR": P("Irbid Governorate", "إربد", "Irbid", 2050300, 1572, "Irbed"),
    "AJ": P("Ajloun Governorate", "عجلون", "Ajloun", 204000, 420, "Ajlun", "Ajloun", capAlt=["Ajlun", "Ajloun"]),
    "JA": P("Jerash Governorate", "جرش", "Jerash", 274500, 410, "Jarash", capAlt=["Jarash"]),
    "MA": P("Mafraq Governorate", "المفرق", "Mafraq", 637000, 26551, "Al Mafraq", capAlt=["Al Mafraq"]),
    "BA": P("Balqa Governorate", "البلقاء", "Salt", 569500, 1120, "Al Balqa", "Balka", capAlt=["As-Salt", "Al-Salt"]),
    "AM": P("Amman Governorate", "العاصمة", "Amman", 4642000, 7579, "Capital Governorate", "Al Asimah"),
    "AZ": P("Zarqa Governorate", "الزرقاء", "Zarqa", 1581000, 4761, "Az Zarqa", "Zarka", capAlt=["Az-Zarqa", "Zarka"]),
    "MD": P("Madaba Governorate", "مادبا", "Madaba", 219100, 940, "Madaba"),
    "KA": P("Karak Governorate", "الكرك", "Al-Karak", 366700, 3495, "Al Karak", "Kerak", capAlt=["Karak", "Kerak", "Al Karak"]),
    "AT": P("Tafilah Governorate", "الطفيلة", "Tafilah", 111500, 2209, "Tafila", "At Tafilah", "Tafileh", capAlt=["Tafila", "Tafileh"]),
    "MN": P("Ma'an Governorate", "معان", "Ma'an", 183500, 32832, "Maan", "Ma`an", capAlt=["Maan"]),
    "AQ": P("Aqaba Governorate", "العقبة", "Aqaba", 217900, 6905, "Al Aqabah", "Akaba", capAlt=["Akaba"]),
}
for _p in PARTS.values():
    _p.pop("ar")

FACTS = {
    "AM": dict(local="محافظة العاصمة (Muhafazat al-Asimah)", demonym="Ammani", dish="Mansaf (lamb in jameed yoghurt, the national dish) and falafel",
               drink="Arabic coffee with cardamom", club="Al-Faisaly and Al-Wehdat",
               landmark="The Amman Citadel, the Roman Theatre and the King Abdullah I Mosque", historic="Rabbath Ammon, then Roman Philadelphia",
               known="The capital, on its seven hills, and home of many Palestinian, Iraqi and Syrian refugees",
               company="Arab Bank, Royal Jordanian and Hikma Pharmaceuticals", site="The Amman Citadel's Temple of Hercules and the Umayyad Palace",
               desert="Qasr Amra and the desert castles to the east", bedouin="The Bedouin tribes of the Balqa and the desert east"),
    "IR": dict(local="محافظة إربد (Muhafazat Irbid)", river="Yarmouk and the Jordan", landmark="Umm Qais (Gadara), above the Sea of Galilee",
               historic="Gadara, Pella and Abila, cities of the Roman Decapolis", known="Irbid, Jordan's second city, and its universities", city="Irbid",
               site="Umm Qais (Gadara) and Pella", desert="The Jordan Valley's farms below sea level", club="Al-Hussein Irbid"),
    "AJ": dict(local="محافظة عجلون (Muhafazat Ajloun)", wonder="Ajloun Forest Reserve's oak and pine woods", landmark="Ajloun Castle (Qal'at ar-Rabad)",
               historic="Ajloun Castle, built by Saladin's general in 1184 against the Crusaders", known="Ajloun Castle, its forests and olive groves",
               site="Ajloun Castle"),
    "JA": dict(local="محافظة جرش (Muhafazat Jerash)", landmark="The Roman city of Gerasa: its Oval Plaza, colonnaded street and Hadrian's Arch",
               festival="The Jerash Festival of Culture and Arts", historic="Gerasa, a city of the Decapolis", known="One of the best-preserved Roman cities outside Italy",
               site="Jerash (Gerasa)", dish="Jerash's olive oil"),
    "MA": dict(local="محافظة المفرق (Muhafazat al-Mafraq)", wonder="The black basalt desert (Harrat al-Sham)", landmark="Umm al-Jimal's basalt town",
               historic="Umm al-Jimal, a Nabataean, Roman and Byzantine town", known="The Zaatari refugee camp, one of the world's largest, and the eastern desert to Iraq",
               unesco="Umm al-Jimal (2024)", site="Umm al-Jimal", desert="The Badia, Jordan's eastern desert", bedouin="The Badia's Bedouin tribes"),
    "BA": dict(local="محافظة البلقاء (Muhafazat al-Balqa)", river="Jordan", landmark="As-Salt's yellow-stone Ottoman houses", unesco="As-Salt, the Place of Tolerance and Urban Hospitality",
               historic="Bethany beyond the Jordan, where Jesus was baptised (Al-Maghtas)", known="As-Salt, the Baptism Site and the Dead Sea's north shore",
               site="The Baptism Site (Al-Maghtas)", desert="The Dead Sea's north shore, its resorts at the lowest place on land"),
    "AZ": dict(local="محافظة الزرقاء (Muhafazat az-Zarqa)", river="Zarqa (the biblical Jabbok)", landmark="Qasr al-Hallabat, an Umayyad desert palace",
               known="Zarqa's industry and its old army base, and the desert castles", company="Jordan Petroleum Refinery (Zarqa)", site="Qasr al-Hallabat",
               desert="Azraq Wetland Reserve, an oasis in the desert"),
    "MD": dict(local="محافظة مادبا (Muhafazat Madaba)", landmark="The Madaba mosaic map and Mount Nebo", historic="Mount Nebo, where Moses saw the Promised Land",
               known="'The City of Mosaics' and Mount Nebo", site="The Madaba Map, the oldest surviving map of the Holy Land (6th century)",
               desert="Ma'in's hot springs and Mukawir (Machaerus)"),
    "KA": dict(local="محافظة الكرك (Muhafazat al-Karak)", landmark="Kerak Castle", historic="Moab; Kerak, a Crusader castle taken by Saladin (1188)",
               known="Kerak Castle and the Dead Sea's south shore", site="Kerak Castle", desert="The Dead Sea's south shore and its potash works",
               company="Arab Potash Company (Ghor al-Safi)", dish="Karaki mansaf"),
    "AT": dict(local="محافظة الطفيلة (Muhafazat at-Tafilah)", wonder="Dana Biosphere Reserve", landmark="Dana village, above the Wadi Dana",
               historic="Edom", known="Dana Biosphere Reserve, Jordan's largest nature reserve", desert="Wadi Dana's descent to the Wadi Araba desert",
               company="Jordan Phosphate Mines (Al-Hasa)"),
    "MN": dict(local="محافظة معان (Muhafazat Ma'an)", landmark="Petra's Treasury (Al-Khazneh) and Monastery (Ad-Deir)",
               unesco="Petra", historic="Petra, the Nabataean capital carved into rose-red rock", known="Petra, one of the New Seven Wonders of the World",
               site="Petra", desert="The desert plateau to Saudi Arabia", bedouin="The Bdul Bedouin, who lived in Petra's caves"),
    "AQ": dict(local="محافظة العقبة (Muhafazat al-Aqaba)", high="Jabal Umm al-Dami (1,854 m), Jordan's highest", wonder="Wadi Rum's red desert and the Red Sea's coral reefs",
               landmark="Aqaba Fort and the Wadi Rum desert", unesco="Wadi Rum Protected Area", historic="The Arab Revolt's capture of Aqaba (1917), with T. E. Lawrence",
               known="Jordan's only port and beach, Red Sea diving and Wadi Rum", company="Aqaba Container Terminal", site="Aqaba Fort and the Ayla ruins",
               desert="Wadi Rum, 'the Valley of the Moon'", bedouin="Wadi Rum's Zalabia Bedouin and their desert camps"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
