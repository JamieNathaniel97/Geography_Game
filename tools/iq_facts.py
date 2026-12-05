"""Iraq's 19 governorates (muhafazat) (Iraq_plan.md): the config for tools/build_country.py and the Learning card facts.
Halabja became the 19th governorate when Iraq's parliament approved it on 14 April 2025 (cut from Sulaymaniyah): built
as in force. The Kurdistan Region (Erbil, Duhok, Sulaymaniyah, Halabja) and the rest ("Federal Iraq") are a region filter
(`groups` on the card fact `krd`). The territories disputed between Baghdad and the Kurdistan Region (Kirkuk and others)
are a line on the cards, not drawn.
Card fact fields: see tools/at_facts.py; Iraq's own three: site (ancient site: Babylon, Ur, Nineveh...), river (the Tigris
or Euphrates, or the marshes), krd (Kurdistan Region or not). Written from general knowledge and the downloaded Wikipedia
articles (tools/downloads/iq/wiki/); facts not found are left out.
Shapes: geoBoundaries IRQ ADM1 (CC0): the 18; Halabja from OpenStreetMap's Halabja District (osm/admin6.geojson, ODbL,
credited), cut out of Sulaymaniyah (ADD, new).
Names: English with the other transliterations (Ninawa, Salah al-Din, Dohuk...); Arabic and, for the Kurdistan Region,
Sorani Kurdish (Arabic script) on the cards.
Populations: the 2024 census (Central Statistical Organization), from the governorates' articles; they add up to the
national total, 46,118,793. Areas: the governorates' articles (Sulaymaniyah's less Halabja's).
No games 5 and 6 (the governorates have no flags).
"""

A3, A2 = "IRQ", "IQ"
WINDOW = (36.5, 26.5, 51.0, 39.5)     # Iraq and its neighbours, with room for a tall phone screen
DETAIL = (38.7, 29.0, 48.7, 37.4)     # where the high-resolution shoreline (the Gulf at Basra, the rivers and lakes) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Central Statistical Organization, 2024 census", "2024", 46118793
FLAGS = "no-flags"
CAP_LL = {"Ramadi": [43.301, 33.419], "Al Diwaniyah": [44.925, 31.990], "Hillah": [44.420, 32.479], "Baghdad": [44.366, 33.315],
          "Basra": [47.783, 30.508], "Nasiriyah": [46.257, 31.044], "Baqubah": [44.655, 33.746], "Duhok": [42.999, 36.867],
          "Erbil": [44.009, 36.191], "Halabja": [45.986, 35.178], "Karbala": [44.024, 32.616], "Kirkuk": [44.392, 35.468],
          "Amarah": [47.164, 31.836], "Samawah": [45.294, 31.332], "Najaf": [44.336, 32.000], "Mosul": [43.130, 36.340],
          "Tikrit": [43.678, 34.607], "Sulaymaniyah": [45.435, 35.557], "Kut": [45.819, 32.512]}

SHAPES = dict(file="geoboundaries/IRQ_ADM1.geojson", name="shapeName", groups={
    "AN": ["Al-Anbar"], "KA": ["Karbala"], "NA": ["An-Najaf"], "BB": ["Babil"], "BG": ["Baghdad"], "QA": ["Al-Qadisiyah"], "MU": ["Al-Muthanna"],
    "DQ": ["Dhi Qar"], "BA": ["Al-Basrah"], "MA": ["Maysan"], "WA": ["Wasit"], "NI": ["Ninawa"], "DA": ["Dohuk"], "SD": ["Salah al-Din"],
    "DI": ["Diyala"], "KI": ["Kirkuk"], "AR": ["Erbil"], "SU": ["Al-Sulaimaniyah"]})
FILL_A3 = True
ADD = {"HA": dict(file="osm/admin6.geojson", field="name:en", value="Halabja District", within="SU")}

K = "Governorate"
KRD, FED = "Kurdistan Region", "Federal Iraq"


def P(name, seat, pop, area, *names, capAlt=(), krd=FED, **kw):
    short = name.replace(" Governorate", "")
    return dict(name=name, names=[short] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "BG": P("Baghdad Governorate", "Baghdad", 9780429, 5200),
    "AN": P("Al Anbar Governorate", "Ramadi", 2004418, 138501, "Anbar", "Al-Anbar", "Anbar Governorate", capAlt=["Ar-Ramadi"]),
    "BA": P("Basra Governorate", "Basra", 3664168, 19070, "Basrah", "Al-Basrah", capAlt=["Basrah"]),
    "BB": P("Babylon Governorate", "Hillah", 2482324, 5119, "Babil", "Babil Governorate", capAlt=["Al-Hillah", "Hilla"]),
    "DQ": P("Dhi Qar Governorate", "Nasiriyah", 2499468, 12900, "Thi Qar", "Dhi Qar", capAlt=["An-Nasiriyah", "Nasiriya"]),
    "QA": P("Al-Qādisiyyah Governorate", "Al Diwaniyah", 1477310, 8153, "Qadisiyah", "Al-Qadisiyah", "Al-Qadisiyyah", "Diwaniyah",
            capAlt=["Diwaniyah", "Ad-Diwaniyah"]),
    "DI": P("Diyala Governorate", "Baqubah", 1934504, 14700, "Diyala", capAlt=["Baquba", "Baqouba"]),
    "DA": P("Duhok Governorate", "Duhok", 1599871, 10956, "Dohuk", "Dahuk", capAlt=["Dohuk", "Dahuk"], krd=KRD),
    "AR": P("Erbil Governorate", "Erbil", 2517534, 14872, "Arbil", "Hewlêr", "Hawler", capAlt=["Arbil", "Hewlêr", "Hawler"], krd=KRD),
    "SU": P("Sulaymaniyah Governorate", "Sulaymaniyah", 2287798, 19255, "Sulaimaniyah", "Al-Sulaimaniyah", "Slemani", "Silêmanî",
            capAlt=["Sulaimaniyah", "Slemani", "Sulaymaniya"], krd=KRD),
    "HA": P("Halabja Governorate", "Halabja", 113926, 889, "Helebce", "Halabjah", capAlt=["Helebce", "Halabjah"], krd=KRD),
    "KA": P("Karbala Governorate", "Karbala", 1754065, 5034, "Kerbala", capAlt=["Kerbala"]),
    "KI": P("Kirkuk Governorate", "Kirkuk", 2034627, 9679, "Kerkuk", "Ta'mim", "At-Ta'mim", capAlt=["Kerkuk"]),
    "MA": P("Maysan Governorate", "Amarah", 1293636, 16072, "Misan", capAlt=["Al-Amarah", "Amara"]),
    "MU": P("Muthanna Governorate", "Samawah", 1043087, 51740, "Al-Muthanna", "Muthanna", capAlt=["As-Samawah", "Samawa"]),
    "NA": P("Najaf Governorate", "Najaf", 1950833, 28824, "An-Najaf", capAlt=["An-Najaf"]),
    "NI": P("Nineveh Governorate", "Mosul", 4261980, 37323, "Ninawa", "Ninewa", "Nineveh", capAlt=["Al-Mawsil"]),
    "SD": P("Saladin Governorate", "Tikrit", 1774542, 24751, "Salah al-Din", "Salahuddin", "Salah ad-Din", capAlt=["Tikrit"]),
    "WA": P("Wasit Governorate", "Kut", 1644273, 17153, "Wasit", capAlt=["Al-Kut"]),
}
_KRD = {"DA", "AR", "SU", "HA"}

FACTS = {
    "BG": dict(local="محافظة بغداد (Muhafazat Baghdad)", demonym="Baghdadi", dish="Masgouf (grilled carp) and kebab", drink="Strong sweet tea (chai)",
               club="Al-Zawraa, Al-Quwa Al-Jawiya and Al-Shorta", landmark="Al-Mustansiriya Madrasa, the Kadhimiya Shrine and the Monument of Liberty",
               historic="Baghdad, the Abbasid capital founded in 762, centre of the Islamic Golden Age (the House of Wisdom)",
               known="The capital on the Tigris, the 'Round City' of The Thousand and One Nights", company="Iraqi Airways and Asiacell",
               site="Ctesiphon's arch (Taq Kasra), the Persian capital just to the south", river="Tigris"),
    "AN": dict(local="محافظة الأنبار (Muhafazat al-Anbar)", wonder="The western desert and Lake Habbaniyah", landmark="Haditha's dam and the water wheels (norias) of Hit and Haditha",
               known="Iraq's largest governorate, the desert road to Jordan and Syria, Ramadi and Fallujah", site="Hit's bitumen springs and the ruins of Anah",
               river="Euphrates"),
    "BA": dict(local="محافظة البصرة (Muhafazat al-Basra)", dialect="Southern Mesopotamian Arabic", dish="Masgouf and Basra dates", club="Al-Minaa",
               landmark="The Shatt al-Arab corniche and the old Basra canals", historic="Basra, founded in 636, the port of Sinbad the Sailor's tales",
               known="Iraq's oil capital and only port, Umm Qasr, on the Shatt al-Arab", company="Basra Oil Company and Rumaila oil field",
               unesco="The Ahwar of Southern Iraq (the Hammar marshes, shared)", river="Shatt al-Arab, where the Tigris and Euphrates meet", site="Old Basra (Zubayr)"),
    "BB": dict(local="محافظة بابل (Muhafazat Babil)", landmark="The ruins of Babylon and the reconstructed Ishtar Gate's foundations",
               unesco="Babylon (2019)", historic="Babylon, Hammurabi's and Nebuchadnezzar's capital, with the legendary Hanging Gardens",
               known="Babylon, and Hillah on the Euphrates", site="Babylon and Kish", river="Euphrates (the Shatt al-Hillah)"),
    "DQ": dict(local="محافظة ذي قار (Muhafazat Dhi Qar)", landmark="The Great Ziggurat of Ur", unesco="The Ahwar of Southern Iraq: the marshes and the cities of Ur, Uruk and Eridu",
               historic="Ur, Uruk and Eridu, the first cities of Sumer; Ur, Abraham's birthplace in tradition", known="The Ziggurat of Ur and the central marshes",
               site="Ur and Uruk, where writing began", river="Euphrates and the Central Marshes"),
    "QA": dict(local="محافظة القادسية (Muhafazat al-Qadisiyyah)", historic="Nippur, the holy city of Sumer; the Battle of al-Qadisiyyah (636)",
               known="Diwaniyah's rice and wheat farms", site="Nippur", river="Euphrates"),
    "DI": dict(local="محافظة ديالى (Muhafazat Diyala)", dish="Diyala's oranges and pomegranates", known="Its orchards along the Diyala and the road to Iran",
               site="Eshnunna (Tell Asmar)", river="Diyala"),
    "DA": dict(local="پارێزگای دھۆک (Duhok)", dialect="Kurmanji Kurdish (Badini); Assyrian Neo-Aramaic in its villages", landmark="Amadiya, a town on a mountain top",
               historic="Assyrian and Yazidi homeland: Lalish, the Yazidis' holiest shrine", known="Amadiya, Lalish and the mountain resorts near Turkey",
               site="Lalish temple and the Khinis reliefs of Sennacherib", river="Khabur and Great Zab", krd=KRD),
    "AR": dict(local="پارێزگای ھەولێر (Hewlêr)", dialect="Sorani Kurdish", high="Cheekha Dar (3,611 m), Iraq's highest", landmark="Erbil Citadel",
               unesco="Erbil Citadel", historic="Arbela, lived in continuously for about 6,000 years", known="The Kurdistan Region's capital and its citadel",
               company="Korek Telecom", club="Erbil SC", site="Erbil Citadel", river="Great Zab and Little Zab", krd=KRD),
    "SU": dict(local="پارێزگای سلێمانی (Silêmanî)", dialect="Sorani Kurdish", landmark="The Amna Suraka museum and the Grand Bazaar",
               historic="Founded in 1784 by the Baban princes", known="The Kurdistan Region's cultural capital, Dukan Lake and the mountains",
               festival="Newroz (Kurdish new year, 21 March)", site="Jarmo, one of the first farming villages", river="Little Zab (Lake Dukan) and Diyala (Sirwan)",
               krd=KRD),
    "HA": dict(local="پارێزگای ھەڵەبجە (Helebce)", dialect="Sorani Kurdish (Hawrami in the mountains)", landmark="The Halabja Monument and memorial",
               historic="The chemical attack of 16 March 1988 killed about 5,000 people", known="'The city of peace', its pomegranates and the Hawraman mountains",
               dish="Halabja pomegranates", river="Sirwan", krd=KRD),
    "KA": dict(local="محافظة كربلاء (Muhafazat Karbala)", landmark="The Imam Husayn and Al-Abbas shrines", historic="The Battle of Karbala (680), where Husayn was killed",
               known="One of Shia Islam's holiest cities; the Arbaeen pilgrimage brings millions", festival="Arbaeen, one of the largest gatherings in the world",
               site="Al-Ukhaidir Fortress (8th century)", river="Euphrates and Lake Razzaza"),
    "KI": dict(local="محافظة كركوك (Muhafazat Kirkuk)", dialect="Arabic, Kurdish and Turkmen", landmark="Kirkuk Citadel and Baba Gurgur's eternal flame",
               historic="Arrapha; disputed between Baghdad and the Kurdistan Region (Article 140 of the constitution)", known="Its oil fields and its mix of Kurds, Arabs and Turkmen",
               company="North Oil Company (Baba Gurgur field, struck in 1927)", site="Kirkuk Citadel", river="Little Zab"),
    "MA": dict(local="محافظة ميسان (Muhafazat Maysan)", wonder="The Central and Hawizeh marshes", known="The Marsh Arabs' reed houses (mudhif) and water buffalo",
               unesco="The Ahwar of Southern Iraq (Hawizeh marshes, shared)", site="The mudhif reed guesthouses", river="Tigris and the Hawizeh Marshes"),
    "MU": dict(local="محافظة المثنى (Muhafazat al-Muthanna)", wonder="The southern desert (Badiyat al-Sham)", known="Iraq's emptiest desert, to Saudi Arabia",
               unesco="The Ahwar of Southern Iraq: Uruk's ruins (Warka)", site="Uruk (Warka), Gilgamesh's city", river="Euphrates"),
    "NA": dict(local="محافظة النجف (Muhafazat an-Najaf)", landmark="The Imam Ali Shrine and Wadi al-Salam, the world's largest cemetery",
               historic="Najaf, centre of Shia learning (its hawza) for a thousand years", known="The Imam Ali Shrine and its seminaries", site="Al-Hirah, the Lakhmid capital",
               river="Euphrates (the Kufa branch)"),
    "NI": dict(local="محافظة نينوى (Muhafazat Ninawa)", dialect="Arabic, Kurdish, Syriac, Turkmen and the Yazidis' Kurmanji", landmark="The Great Mosque of al-Nuri's leaning minaret (rebuilt)",
               unesco="Hatra", historic="Nineveh, the Assyrian capital, and Nimrud", known="Mosul, Iraq's second city, retaken from ISIS in 2017, and the Nineveh Plains",
               city="Mosul", site="Nineveh, Nimrud and Hatra", river="Tigris", dish="Mosul's kubba"),
    "SD": dict(local="محافظة صلاح الدين (Muhafazat Salah ad-Din)", landmark="The Great Mosque of Samarra's spiral minaret (Malwiya)",
               unesco="Samarra Archaeological City and Ashur", historic="Samarra, the Abbasid capital (836-892); Ashur, the first Assyrian capital",
               known="Samarra's spiral minaret, Tikrit (Saladin's birthplace) and the Baiji refinery", person="Saladin (born in Tikrit, 1137)",
               site="Samarra and Ashur", river="Tigris"),
    "WA": dict(local="محافظة واسط (Muhafazat Wasit)", historic="The Siege of Kut (1915-1916)", known="Kut on the Tigris and its barrage", site="Wasit, the Umayyad city",
               river="Tigris (the Kut Barrage)"),
}
for _c, _f in FACTS.items():
    _f["krd"] = _f.get("krd", KRD if _c in _KRD else FED)
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
