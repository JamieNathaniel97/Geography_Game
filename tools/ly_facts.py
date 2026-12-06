"""Libya's 22 districts (Libya_plan.md): the config for tools/build_country.py and the Learning card facts. The districts
(shabiyat) of 2007, the top level in use; the 3 historical regions (Tripolitania, Cyrenaica, Fezzan) as a region filter
(each card's "Historic region", as the districts table groups them). Two rival governments since 2014: the country card's
government line ("Provisional government (country divided)"), nothing drawn.
Card fact fields: see tools/at_facts.py; Libya's own three: site (ancient site), oasis (desert or oasis), oil (oil field or
port). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/ly/wiki/); facts not found
are left out.
Shapes: Natural Earth's 22 (public domain; geoBoundaries' file is the same), five under their 2001 codes and names
(Ghadamis, Ajdabiya, Tajura', Al Qubbah, Mizdah) renamed to the 2007 districts (NE_FIX). The 2007 boundaries are poorly
documented: Natural Earth's and OpenStreetMap's disagree with each other and with the official areas (OpenStreetMap's set
is a muddle of 23: not used). Areas: the official table's.
Names: English transliterations with the other spellings; Arabic on the cards, and Tamazight (Tifinagh) for the Amazigh
districts of the west.
Populations: the Bureau of Statistics and Census's 2020 figures (the table in "Districts of Libya"; the last census is
2006); they add up to 6,931,061. No games 5 and 6 (the districts have no flags).
"""

A3, A2 = "LBY", "LY"
WINDOW = (7.5, 17.5, 27.5, 35.5)      # Libya and its neighbours, with room for a tall phone screen
DETAIL = (9.2, 19.4, 25.3, 33.3)      # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Bureau of Statistics and Census, 2020 figures by district (the last census is 2006)", "2020", 6931061
FLAGS = "no-flags"
NE_FIX = {("LY-GD", "Ghadamis"): "NL", ("LY-AJ", "Ajdabiya"): "WA", ("LY-TN", "Tajura' wa an Nawahi al Arba"): "TB", ("LY-QB", "Al Qubbah"): "DR",
          ("LY-MZ", "Mizdah"): "JG"}
CAP_LL = {"Tobruk": [23.961, 32.083], "Derna": [22.637, 32.767], "Bayda": [21.755, 32.762], "Marj": [20.833, 32.492], "Benghazi": [20.067, 32.117],
          "Ajdabiya": [20.225, 30.755], "Al Jawf": [23.290, 24.200], "Sirte": [16.589, 31.205], "Misrata": [15.092, 32.375], "Khoms": [14.262, 32.649],
          "Tripoli": [13.191, 32.888], "Aziziya": [13.018, 32.531], "Zawiya": [12.728, 32.757], "Zuwara": [12.082, 32.931], "Gharyan": [13.020, 32.172],
          "Nalut": [10.982, 31.868], "Hun": [15.947, 29.127], "Brak": [14.273, 27.550], "Sabha": [14.429, 27.038], "Ubari": [12.780, 26.590],
          "Ghat": [10.173, 24.964], "Murzuq": [13.917, 25.917]}

K = "District"
TRI, CYR, FEZ = "Tripolitania", "Cyrenaica", "Fezzan"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} District"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "BU": P("Butnan", "Tobruk", 195088, 84996, "Al Butnan", "Al Boutnan", capAlt=["Tubruq"]),
    "DR": P("Derna", "Derna", 201639, 31511, "Darnah", capAlt=["Darnah"]),
    "JA": P("Jabal al Akhdar", "Bayda", 250020, 11429, "Al Jabal al Akhdar", "Jebel Akhdar", "Green Mountain", capAlt=["Al Bayda", "Beida"], notTypo=["Jabal al Gharbi"]),
    "MJ": P("Marj", "Marj", 286045, 13515, "Al Marj", capAlt=["Al Marj"]),
    "BA": P("Benghazi", "Benghazi", 807255, 11372, capAlt=["Banghazi"]),
    "WA": P("Al Wahat", "Ajdabiya", 213728, 103143, "Wahat", "Al Wahat District"),
    "KF": P("Kufra", "Al Jawf", 55495, 453161, "Al Kufrah", "Koufra"),
    "SR": P("Sirte", "Sirte", 170869, 77660, "Surt", "Syrte", capAlt=["Surt"]),
    "MI": P("Misrata", "Misrata", 663853, 29172, "Misratah", "Misurata", capAlt=["Misratah", "Misurata"]),
    "MB": P("Murqub", "Khoms", 532227, 6796, "Al Marqab", "Al Murqub", capAlt=["Al Khums", "Homs"]),
    "TB": P("Tripoli", "Tripoli", 1293016, 2666, "Tarabulus", capAlt=["Tarabulus"]),
    "JI": P("Jafara", "Aziziya", 548855, 835, "Al Jifarah", "Jafarah", capAlt=["Al Aziziya", "'Aziziya"]),
    "ZA": P("Zawiya", "Zawiya", 351306, 2753, "Az Zawiyah", "Zawiyah", capAlt=["Az Zawiyah"]),
    "NQ": P("Nuqat al Khams", "Zuwara", 349755, 6089, "An Nuqat al Khams", "Nuqat al-Khams", capAlt=["Zuwarah"]),
    "JG": P("Jabal al Gharbi", "Gharyan", 374911, 76717, "Al Jabal al Gharbi", "Nafusa Mountains", "Jebel Nafusa", capAlt=["Gharian"], notTypo=["Jabal al Akhdar"]),
    "NL": P("Nalut", "Nalut", 113886, 67191, "Nalout"),
    "JU": P("Jufra", "Hun", 60853, 117410, "Al Jufrah", "Al Jufra", capAlt=["Houn"]),
    "WS": P("Wadi al Shatii", "Brak", 95294, 97160, "Wadi ash Shati'", "Wadi al Shati", "Ash Shati'", capAlt=["Brach"], notTypo=["Wadi al Hayaa"]),
    "SB": P("Sabha", "Sabha", 153454, 15330, "Sebha", capAlt=["Sebha"]),
    "WD": P("Wadi al Hayaa", "Ubari", 91749, 31485, "Wadi al Hayat", "Wadi al Hayat District", capAlt=["Awbari", "Obari"], notTypo=["Wadi al Shatii"]),
    "GT": P("Ghat", "Ghat", 27675, 68482),
    "MQ": P("Murzuq", "Murzuq", 94088, 356308, "Murzuk", "Mourzouq", capAlt=["Murzuk"]),
}

FACTS = {
    "TB": dict(historic=TRI, local="طرابلس", demonym="Libyan", dialect="Libyan Arabic; Tamazight in the western mountains and Zuwara", dish="Bazeen (barley dough with a spicy stew) and couscous",
               drink="Strong green tea, often with peanuts or almonds", club="Al-Ittihad and Al-Ahly Tripoli", landmark="The Red Castle (Assaraya al-Hamra) and the Arch of Marcus Aurelius",
               known="The capital, its old medina and Martyrs' Square", company="The National Oil Corporation and Libyan Airlines",
               site="Oea, the Roman city under Tripoli (the Arch of Marcus Aurelius)", oil="The National Oil Corporation's head office"),
    "BA": dict(historic=CYR, local="بنغازي", club="Al-Ahly Benghazi and Al-Nasr", known="Libya's second city, where the 2011 revolution began",
               site="Euesperides and Berenice, the Greek cities under Benghazi", company="The Arabian Gulf Oil Company (AGOCO)", oil="AGOCO's head office"),
    "MB": dict(historic=TRI, local="المرقب", unesco="Archaeological Site of Leptis Magna", site="Leptis Magna, one of the grandest Roman cities", known="Al Khums and Leptis Magna",
               person="Septimius Severus, the Roman emperor born at Leptis Magna"),
    "ZA": dict(historic=TRI, local="الزاوية", unesco="Archaeological Site of Sabratha", site="Sabratha, a Roman city with a theatre by the sea",
               known="Zawiya, its oil refinery, and Sabratha", oil="The Zawiya oil refinery and terminal"),
    "NQ": dict(historic=TRI, local="النقاط الخمس / ⵍⵏⵇⴰⵟ ⵍⵅⵎⵙ", known="Zuwara, an Amazigh port town, and the coast to Tunisia", dialect="Tamazight (Zuwara) and Arabic",
               oil="The Mellitah gas and oil complex"),
    "JG": dict(historic=TRI, local="الجبل الغربي / ⴰⴷⵔⴰⵔ ⵏ ⵉⵏⴼⵓⵙⵏ", known="The Nafusa Mountains, Gharyan and the Amazigh towns (Yefren, Jadu)", dialect="Tamazight (Nafusi) and Arabic",
               landmark="Gharyan's underground troglodyte houses", high="The Nafusa Mountains (about 980 m)"),
    "NL": dict(historic=TRI, local="نالوت / ⵏⴰⵍⵓⵜ", unesco="Old Town of Ghadamès", oasis="Ghadames, the 'pearl of the desert', with its covered streets",
               landmark="Nalut's ksar, a fortified granary", known="Nalut's granary and the oasis town of Ghadames", dialect="Tamazight and Arabic"),
    "JI": dict(historic=TRI, local="الجفارة", known="Al Aziziya, once credited with the world's hottest temperature (58 °C, 1922), a record struck out in 2012"),
    "MI": dict(historic=TRI, local="مصراتة", known="Misrata, the port and steel city, besieged in 2011", company="The Libyan Iron and Steel Company", oil="Misrata's free-trade port"),
    "SR": dict(historic=TRI, local="سرت", known="Sirte, Gaddafi's hometown, on the Gulf of Sidra", oil="The Sirte Basin, Libya's richest oil region"),
    "BU": dict(historic=CYR, local="البطنان", known="Tobruk, besieged in the Second World War (1941), and the seat of the eastern parliament", oil="Tobruk's Marsa al-Hariga oil terminal"),
    "DR": dict(historic=CYR, local="درنة", known="Derna, devastated when two dams burst in the 2023 flood"),
    "JA": dict(historic=CYR, local="الجبل الأخضر", unesco="Archaeological Site of Cyrene", site="Cyrene, a Greek city founded about 630 BC, and its port Apollonia",
               wonder="The Green Mountain, the wettest and greenest part of Libya", known="Bayda, the Green Mountain and Cyrene"),
    "MJ": dict(historic=CYR, local="المرج", site="Ptolemais (Tolmeita), a Greek and Roman port city", known="Al Marj, rebuilt after the 1963 earthquake"),
    "WA": dict(historic=CYR, local="الواحات", oasis="The Jalu and Awjila oases", oil="Brega's oil port and the Sirte Basin's fields", known="Ajdabiya, the Brega oil port and the Jalu and Awjila oases"),
    "KF": dict(historic=CYR, local="الكفرة", high="Bikku Bitti (2,267 m), Libya's highest, in the Tibesti", oasis="The Kufra oasis and its desert farms of round fields",
               known="Kufra, the oasis of the far south-east, and its circular irrigated fields"),
    "JU": dict(historic=FEZ, local="الجفرة", oasis="Hun, Waddan and Sokna, the oases of the Jufra", known="The Jufra oases and their date palms"),
    "SB": dict(historic=FEZ, local="سبها", known="Sabha, the Fezzan's main city", landmark="Sabha's Italian-era fort"),
    "WS": dict(historic=FEZ, local="وادي الشاطئ", oasis="The oases along the Wadi al Shatii", known="Brak and the oases of the Wadi al Shatii"),
    "WD": dict(historic=FEZ, local="وادي الحياة", oasis="The Ubari lakes, salt lakes among the dunes of the Ubari Sand Sea", site="Germa (Garama), capital of the Garamantes",
               known="Ubari, Germa and the lakes of the Ubari Sand Sea"),
    "GT": dict(historic=FEZ, local="غات", unesco="Rock-Art Sites of Tadrart Acacus", wonder="The Acacus Mountains' rock art and sandstone arches", oasis="Ghat, a Tuareg oasis town",
               known="Ghat and the Acacus Mountains", dialect="Tuareg (Tamasheq) and Arabic"),
    "MQ": dict(historic=FEZ, local="مرزق", oasis="The Murzuq Sand Sea", oil="The Murzuq Basin's oil fields (El Sharara, El Feel)", known="Murzuq, an old Fezzan capital, and its sand sea"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
