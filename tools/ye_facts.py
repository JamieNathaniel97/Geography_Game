"""Yemen's 22 governorates (Yemen_plan.md): the config for tools/build_country.py and the Learning card facts.
Sanaa city (Amanat al-Asimah) and Socotra (its own governorate since 2013, 350 km out: an inset) among them. The civil war
since 2014 (the Houthis hold the north-west and Sanaa): a plain line on Sanaa city's card, no areas of control drawn.
Card fact fields: see tools/at_facts.py; Yemen's own three: oldcity (old city or architecture), wild (island, mountain or
wadi), coffee (coffee, honey or qat). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ye/wiki/); facts not found are left out.
Shapes: geoBoundaries YEM ADM1 (from OpenStreetMap: ODbL, credited), the 22; fitted to Natural Earth's outline (FILL_A3).
Names: English, with the other spellings; Arabic on the cards.
Populations: the Central Statistical Organisation's projections for 2025, by district (the Population Taskforce: CSO,
UNFPA, IOM and OCHA, on HDX, CC BY: tools/downloads/ye/pop/), summed by governorate; they add up to 34,052,616. No census
since 2004; the projections assume even growth and leave out the war's displacement. Areas: measured from the shapes.
No games 5 and 6 (no flags).
"""

A3, A2 = "YEM", "YE"
WINDOW = (41.4, 11.7, 53.6, 19.3)     # Yemen and its neighbours (Socotra moved in), with room for a tall phone screen
DETAIL = (41.8, 12.0, 54.6, 19.0)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Central Statistical Organisation, projections for 2025", "2025", 34052616
FLAGS = "no-flags"
CONT = "Asia"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/YEM_ADM1.geojson", name="shapeName", groups={
    "SA": ["Sanʿaʾ"], "SN": ["Sanʿaʾ Governorate"], "LA": ["Lahij Governorate"], "AD": ["‘Adan Governorate"], "HU": ["Al Hudaydah Governorate"],
    "TA": ["Ta'izz Governorate"], "SH": ["Shabwah Governorate"], "HD": ["Hadhramaut"], "AB": ["Abyan Governorate"], "JA": ["Al Jawf Governorate"],
    "IB": ["Ibb Governorate"], "BA": ["Al Bayda' Governorate"], "DA": ["Ad Dali' Governorate"], "MW": ["Al Mahwit Governorate"], "SD": ["Sa'dah Governorate"],
    "HJ": ["Hajjah Governorate"], "DH": ["Dhamar Governorate"], "AM": ["'Amran Governorate"], "MR": ["Al Mahrah Governorate"], "MA": ["Ma'rib Governorate"],
    "RA": ["Raymah Governorate"], "SU": ["Socotra"]})
INSETS = [dict(codes=["SU"], box=(52.0, 11.9, 54.6, 12.8), to=(51.4, 13.55), pad=0.2)]
ISLES = [("SA", (44.21, 15.36), 0.14)]   # a circle for Sanaa city
CAP_LL = {"Sanaa": [44.207, 15.352], "Aden": [45.033, 12.800], "Al Hudaydah": [42.954, 14.798], "Taiz": [44.021, 13.579], "Ataq": [46.833, 14.550],
          "Al Mukalla": [49.124, 14.542], "Zinjibar": [45.383, 13.133], "Al Hazm": [44.700, 16.167], "Ibb": [44.183, 13.967], "Al Bayda": [45.573, 13.985],
          "Ad Dali'": [44.733, 13.700], "Al Mahwit": [43.545, 15.470], "Saada": [43.760, 16.940], "Hajjah": [43.605, 15.694], "Dhamar": [44.405, 14.543],
          "Amran": [43.940, 15.659], "Al Ghaydah": [52.176, 16.208], "Marib": [45.325, 15.463], "Al Jabin": [43.600, 14.704], "Hadibu": [54.020, 12.650],
          "Al Hawtah": [44.883, 13.050]}

K = "Governorate"


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Governorate"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), local


_P = {
    "SA": P("Sanaa City", "Sanaa", 4058132, 534, "أمانة العاصمة", "Amanat al-Asimah", "Amanat Al Asimah", "Sana'a City", "Sanaa city", capAlt=["Sana'a"],
            notTypo=["Sanaa"], kind="Capital city"),
    "TA": P("Taiz", "Taiz", 3665999, 10001, "محافظة تعز", "Ta'izz", "Taizz", capAlt=["Ta'izz"]),
    "HU": P("Al Hudaydah", "Al Hudaydah", 3929000, 13203, "محافظة الحديدة", "Hodeidah", "Hudaydah", "Al Hodeidah", capAlt=["Hodeidah", "Hudaydah"]),
    "IB": P("Ibb", "Ibb", 3268999, 5347, "محافظة إب"),
    "HJ": P("Hajjah", "Hajjah", 2581999, 8304, "محافظة حجة", "Hajja"),
    "DH": P("Dhamar", "Dhamar", 2320001, 7588, "محافظة ذمار"),
    "HD": P("Hadhramaut", "Al Mukalla", 1731380, 162555, "محافظة حضرموت", "Hadramawt", "Hadramaut", "Hadhramawt", capAlt=["Mukalla"]),
    "SN": P("Sanaa", "Sanaa", 1663868, 11770, "محافظة صنعاء", "Sana'a", "Sanaa Governorate", capAlt=["Sana'a"], notTypo=["Sanaa City"]),
    "SD": P("Saada", "Saada", 1366001, 12394, "محافظة صعدة", "Sa'dah", "Saadah", capAlt=["Sa'dah"]),
    "AD": P("Aden", "Aden", 1178999, 734, "محافظة عدن", "Adan", capAlt=["Adan"]),
    "LA": P("Lahij", "Al Hawtah", 1151000, 12639, "محافظة لحج", "Lahj", "Lahej", capAlt=["Lahij", "Hawtah"]),
    "AM": P("Amran", "Amran", 1118998, 7903, "محافظة عمران", "'Amran"),
    "DA": P("Ad Dali'", "Ad Dali'", 904998, 4000, "محافظة الضالع", "Dhale", "Al Dhale", "Ad Dali", capAlt=["Dhale", "Al Dhale"]),
    "BA": P("Al Bayda", "Al Bayda", 867998, 9279, "محافظة البيضاء", "Al Bayda'", "Bayda", capAlt=["Al Bayda'"]),
    "MW": P("Al Mahwit", "Al Mahwit", 830001, 2327, "محافظة المحويت", "Mahwit", "Al Mahweet"),
    "SH": P("Shabwah", "Ataq", 734001, 38837, "محافظة شبوة", "Shabwa", capAlt=["Ateq"]),
    "RA": P("Raymah", "Al Jabin", 685999, 1893, "محافظة ريمة", "Rayma", capAlt=["Al-Jabin"]),
    "JA": P("Al Jawf", "Al Hazm", 674999, 39532, "محافظة الجوف", "Jawf", capAlt=["Al-Hazm"]),
    "AB": P("Abyan", "Zinjibar", 645999, 16317, "محافظة أبين"),
    "MA": P("Marib", "Marib", 397626, 17490, "محافظة مأرب", "Ma'rib", capAlt=["Ma'rib"]),
    "MR": P("Al Mahrah", "Al Ghaydah", 198000, 66449, "محافظة المهرة", "Mahrah", "Al Maharah", capAlt=["Al-Ghaydah", "Ghaydah"]),
    "SU": P("Socotra", "Hadibu", 78619, 3771, "محافظة أرخبيل سقطرى", "Socotra Archipelago", "Soqotra", "Suqutra", capAlt=["Hadiboh"]),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "SA": dict(demonym="Yemeni; Sanaani", dialect="Sanaani Arabic", dish="Saltah (meat stew with fenugreek froth), Yemen's national dish", drink="Qishr (spiced coffee-husk drink)",
               club="Al-Ahli Sanaa and Al-Wahda", landmark="Bab al-Yemen, the old city's gate", oldcity="The Old City of Sanaa's tower houses of mud brick, a UNESCO site",
               unesco="The Old City of Sanaa", historic="Held by the Houthis since 2014; the civil war that followed", known="Sanaa, the capital, one of the highest capitals at about 2,300 m"),
    "HD": dict(known="Al Mukalla and the Wadi Hadhramaut", oldcity="Shibam, 'the Manhattan of the desert', with mud-brick towers of the 16th century (UNESCO)",
               unesco="The Old Walled City of Shibam", wild="The Wadi Hadhramaut", coffee="Hadhrami sidr honey", historic="Tarim and Seiyun, old towns of the wadi"),
    "SU": dict(wild="Dragon's blood trees and other plants found nowhere else", unesco="The Socotra Archipelago (natural site)", known="Hadibu and the island's isolation, 350 km out to sea",
               wonder="A third of its plants are found nowhere else"),
    "AD": dict(known="Aden, the port and former capital of South Yemen", historic="A British colony (1839–1967), then capital of South Yemen until unification in 1990",
               landmark="The Cisterns of Tawila", club="Al-Tilal"),
    "TA": dict(known="Taiz, the third city, under siege since 2015", oldcity="The Al-Qahera castle and the Al-Ashrafiya mosque", wild="Jabal Sabir above the city"),
    "HU": dict(known="Al Hudaydah, the Red Sea port", oldcity="Zabid, the old university town (UNESCO, in danger)", unesco="The Historic Town of Zabid",
               coffee="Mocha (Al Makha), the port that gave its name to the coffee", historic="Mocha's coffee trade of the 17th century"),
    "IB": dict(known="Ibb, the green province", oldcity="Jibla, seat of Queen Arwa (11th–12th century)"),
    "SN": dict(known="The mountains around Sanaa and the Wadi Dhahr's Rock Palace", wild="Jabal An-Nabi Shu'ayb (3,666 m), the highest point in Arabia",
               high="Jabal An-Nabi Shu'ayb, 3,666 m", landmark="Dar al-Hajar, the Rock Palace in Wadi Dhahr"),
    "MA": dict(known="Marib, the ancient capital of Saba (Sheba)", oldcity="The Great Dam of Marib and the temples of Saba (UNESCO)",
               unesco="The Landmarks of the Ancient Kingdom of Saba, Marib", company="Safer oil fields"),
    "MW": dict(known="Kawkaban and the terraced mountains west of Sanaa", coffee="Coffee terraces of the western highlands"),
    "HJ": dict(known="Hajjah and its mountain fortresses", coffee="Coffee and qat terraces"),
    "SD": dict(known="Saada, the Houthi movement's home", oldcity="Saada's mud-brick city walls"),
    "MR": dict(known="Al Ghaydah and the far east, bordering Oman", dialect="Mehri, a Modern South Arabian language, alongside Arabic"),
    "DH": dict(known="Dhamar and the high plains", historic="Dhamar's old university town"),
    "AM": dict(known="Amran and Thula's old stone town", oldcity="Thula's stone houses and fortress"),
    "RA": dict(known="The steep terraced mountains of Raymah", coffee="Coffee from the Raymah highlands"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
