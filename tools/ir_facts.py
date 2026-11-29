"""Iran's 31 provinces (ostanha) (Iran_plan.md): the config for tools/build_country.py and the Learning card facts. Card
fact fields: see tools/at_facts.py; Iran's own three: ethnic (main ethnic group), site (an ancient site), craft (a famous
carpet or craft). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/ir/wiki/); facts
not found are left out. Local names in Persian.
Shapes: Natural Earth's 31, current (Natural Earth gives Alborz Tehran's old code: re-keyed with NE_FIX). Abu Musa and the
Tunbs follow the disputes layer.
Populations: the 2016 census (Statistical Centre of Iran), the latest census with provincial figures; they add up to the
national total, 79,926,270. Areas: the province articles. No games 5 and 6: no provincial flags.
"""

A3, A2 = "IRN", "IR"
CONT = "Asia"
WINDOW = (40.0, 22.0, 66.0, 41.5)     # Iran and its neighbours, with room for a tall phone screen
DETAIL = (44.0, 25.0, 63.4, 39.8)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistical Centre of Iran, 2016 census", "2016", 79926270
FLAGS = "no-flags"
NE_FIX = {("IR-07", "Alborz"): "32"}
CAP_LL = {"Bandar Abbas": [56.274, 27.183], "Bojnord": [57.329, 37.475]}

K = "Province"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Province"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "07": P("Tehran", "Tehran", 13267637, 18814, "Teheran", capAlt=["Teheran"]),
    "32": P("Alborz", "Karaj", 2712400, 5833),
    "01": P("East Azerbaijan", "Tabriz", 3909652, 45650, "East Azarbaijan", "Azarbayjan-e Sharqi", notTypo=["West Azerbaijan", "West Azarbaijan"]),
    "02": P("West Azerbaijan", "Urmia", 3265219, 37437, "West Azarbaijan", "Azarbayjan-e Gharbi", capAlt=["Orumiyeh", "Urmiyeh"],
            notTypo=["East Azerbaijan", "East Azarbaijan"]),
    "03": P("Ardabil", "Ardabil", 1270420, 17800, "Ardebil", capAlt=["Ardebil"]),
    "04": P("Isfahan", "Isfahan", 5120850, 107018, "Esfahan", capAlt=["Esfahan"]),
    "05": P("Ilam", "Ilam", 580158, 20164),
    "06": P("Bushehr", "Bushehr", 1163400, 22743),
    "08": P("Chaharmahal and Bakhtiari", "Shahrekord", 947763, 16332, "Chahar Mahall and Bakhtiari", "Chaharmahal", capAlt=["Shahr-e Kord"]),
    "10": P("Khuzestan", "Ahvaz", 4710509, 64055, capAlt=["Ahwaz"]),
    "11": P("Zanjan", "Zanjan", 1057461, 21773),
    "12": P("Semnan", "Semnan", 702360, 97491),
    "13": P("Sistan and Baluchestan", "Zahedan", 2775014, 180726, "Sistan and Baluchistan", "Sistan-Baluchestan"),
    "14": P("Fars", "Shiraz", 4851274, 122608, "Pars"),
    "15": P("Kerman", "Kerman", 3164718, 183285, notTypo=["Kermanshah"]),
    "16": P("Kurdistan", "Sanandaj", 1603011, 29137, "Kordestan"),
    "17": P("Kermanshah", "Kermanshah", 1952434, 24998, notTypo=["Kerman"]),
    "18": P("Kohgiluyeh and Boyer-Ahmad", "Yasuj", 713052, 15504, "Kohgiluyeh and Buyer Ahmad", "Kohgiluyeh", capAlt=["Yasouj"]),
    "19": P("Gilan", "Rasht", 2530696, 14042, "Guilan", notTypo=["Ilam"]),
    "20": P("Lorestan", "Khorramabad", 1760649, 28294, "Luristan", notTypo=["Golestan"]),
    "21": P("Mazandaran", "Sari", 3283582, 23833),
    "22": P("Markazi", "Arak", 1429475, 29127, "Central Province"),
    "23": P("Hormozgan", "Bandar Abbas", 1776415, 70697),
    "24": P("Hamadan", "Hamadan", 1738234, 19493, "Hamedan", capAlt=["Hamedan"]),
    "25": P("Yazd", "Yazd", 1138533, 76469),
    "26": P("Qom", "Qom", 1292283, 11526, "Ghom", capAlt=["Ghom"]),
    "27": P("Golestan", "Gorgan", 1868819, 20367, notTypo=["Lorestan"]),
    "28": P("Qazvin", "Qazvin", 1273761, 15567, "Ghazvin", capAlt=["Ghazvin"]),
    "29": P("South Khorasan", "Birjand", 768898, 151913, "Khorasan-e Jonubi", notTypo=["North Khorasan"]),
    "30": P("Razavi Khorasan", "Mashhad", 6434501, 118884, "Khorasan Razavi", "Khorasan", capAlt=["Meshed"]),
    "31": P("North Khorasan", "Bojnord", 863092, 28434, "Khorasan-e Shomali", capAlt=["Bojnurd"], notTypo=["South Khorasan"]),
}

PER, AZ, KU, LU, AR, BA, GI, MA, TU, BK = ("Persian", "Azerbaijani", "Kurdish", "Lur", "Arab", "Baloch", "Gilak", "Mazandarani", "Turkmen", "Bakhtiari (Lur)")
FACTS = {
    "07": dict(local="استان تهران", ethnic=PER, dish="Chelow kabab", club="Persepolis and Esteghlal", landmark="The Azadi Tower and Milad Tower", unesco="Golestan Palace",
               high="Mount Damavand (5,610 m), Iran's highest point (on the Mazandaran border)", known="The capital, below the Alborz mountains", site="Rey, an ancient city older than Tehran",
               craft="The Tehran bazaar's carpets and the National Jewels Museum", company="Iran Khodro (cars) and the National Iranian Oil Company"),
    "32": dict(local="استان البرز", ethnic=PER, known="Karaj, Tehran's neighbour, and the Chalus road through the Alborz", site="Takht-e Rostam", craft="Karaj's carpet workshops"),
    "01": dict(local="استان آذربایجان شرقی", ethnic=AZ, dialect="Azerbaijani Turkish", club="Tractor (Tabriz)", unesco="The Tabriz Historic Bazaar and the Armenian monasteries",
               known="Tabriz, its bazaar and carpets", site="Kandovan's cave village", craft="Tabriz carpets"),
    "02": dict(local="استان آذربایجان غربی", ethnic=f"{AZ} and {KU}", wonder="Lake Urmia", unesco="Takht-e Soleyman and the Armenian monastic ensembles (St Thaddeus)",
               known="Lake Urmia, Christians and Kurds", site="Takht-e Soleyman, the Sasanian fire temple", craft="Kurdish and Azerbaijani kilims"),
    "03": dict(local="استان اردبیل", ethnic=AZ, unesco="Sheikh Safi al-din Khanegah, the Safavids' shrine", known="Sabalan mountain, hot springs and honey", site="The Safavid shrine",
               craft="The Ardabil Carpet (now in London's V&A)"),
    "04": dict(local="استان اصفهان", ethnic=PER, dish="Beryani (Isfahan's lamb sandwich) and gaz nougat", club="Sepahan", landmark="Naqsh-e Jahan Square and Si-o-se-pol bridge",
               unesco="Naqsh-e Jahan Square and the Jameh Mosque of Isfahan", river="Zayanderud", known="'Isfahan is half the world': Safavid mosques and bridges",
               site="Naqsh-e Jahan Square, the Safavid capital", craft="Isfahan carpets and miniature painting"),
    "05": dict(local="استان ایلام", ethnic=f"{KU} and {LU}", known="The Zagros oak forests and the Iraqi border", site="The Sasanian Palace of Shirvan", craft="Kurdish kilims"),
    "06": dict(local="استان بوشهر", ethnic=PER, known="The Persian Gulf, the Bushehr nuclear plant and South Pars gas", company="South Pars gas field (Asaluyeh)", site="Siraf, an old port",
               craft="Bushehr's music (neyanban bagpipes)"),
    "08": dict(local="استان چهارمحال و بختیاری", ethnic=BK, river="Karun (its source) and Zayanderud", known="The Zagros mountains and Bakhtiari nomads", site="Bakhtiari migration routes",
               craft="Bakhtiari carpets with garden patterns"),
    "10": dict(local="استان خوزستان", ethnic=f"{AR} and {LU}", dish="Ghalieh mahi (fish stew)", river="Karun, Iran's largest river", unesco="Susa, Chogha Zanbil and the Shushtar water system",
               known="Oil, Ahvaz and the ancient Elamite cities", site="Chogha Zanbil ziggurat and Susa", craft="Basketry and Arab-style weaving", company="National Iranian Oil Company's fields"),
    "11": dict(local="استان زنجان", ethnic=AZ, unesco="Soltaniyeh's dome", known="Knives, the Soltaniyeh dome and the Saltmen mummies", site="The Dome of Soltaniyeh", craft="Zanjan knives and malileh filigree"),
    "12": dict(local="استان سمنان", ethnic=PER, wonder="The Dasht-e Kavir salt desert", known="The salt desert and the Shahrud caravan routes", site="Tepe Hissar", craft="Felt"),
    "13": dict(local="استان سیستان و بلوچستان", ethnic=BA, unesco="Shahr-i Sokhta, the Burnt City", known="Iran's largest, poorest province, Chabahar port and the Baloch", site="Shahr-i Sokhta (3200 BC)",
               craft="Baloch needlework (suzandozi)"),
    "14": dict(local="استان فارس", ethnic=f"{PER} and Qashqai", dish="Faloodeh Shirazi", landmark="Hafez's and Saadi's tombs, and the Pink Mosque in Shiraz",
               unesco="Persepolis, Pasargadae and the Persian Garden (Eram)", known="Shiraz, poets, gardens and Persepolis", person="Hafez and Saadi (poets, from Shiraz)",
               site="Persepolis, the Achaemenid capital", craft="Qashqai gabbeh rugs"),
    "15": dict(local="استان کرمان", ethnic=PER, unesco="Bam and its Cultural Landscape, and the Lut Desert", wonder="The Lut Desert, the hottest place on Earth",
               known="Pistachios, the Bam citadel and the Lut Desert", site="Arg-e Bam, a mud-brick citadel", craft="Kerman carpets and pateh embroidery"),
    "16": dict(local="استان کردستان", ethnic=KU, unesco="The Uramanat cultural landscape (Hawraman)", known="Kurdish villages of Hawraman and Sanandaj's music", site="Hawraman's stepped villages",
               craft="Senneh (Sanandaj) kilims"),
    "17": dict(local="استان کرمانشاه", ethnic=KU, unesco="Bisotun inscription", known="Bisotun and Taq-e Bostan's Sasanian carvings", site="The Behistun Inscription of Darius the Great",
               craft="Giveh shoes"),
    "18": dict(local="استان کهگیلویه و بویراحمد", ethnic=LU, known="Zagros waterfalls and nomads", site="Sasanian bridges", craft="Nomad kilims"),
    "19": dict(local="استان گیلان", ethnic=GI, dish="Mirza ghasemi and fesenjan", unesco="The Hyrcanian forests (shared)", known="Rice, tea, the Caspian Sea and Masuleh's stepped village",
               site="Masuleh", craft="Rasht's rashti-duzi embroidery", city="Rasht"),
    "20": dict(local="استان لرستان", ethnic=LU, known="The Zagros, waterfalls and the Luristan bronzes", site="Falak-ol-Aflak castle in Khorramabad", craft="The Luristan bronzes"),
    "21": dict(local="استان مازندران", ethnic=MA, wonder="Mount Damavand and the Caspian coast", unesco="The Hyrcanian forests", known="The Caspian coast, rice and Tehran's holiday villas",
               site="Abbasabad garden", craft="Mazandaran woodwork"),
    "22": dict(local="استان مرکزی", ethnic=PER, known="Arak's factories and Sarouk carpets", site="Khomein", craft="Sarouk carpets"),
    "23": dict(local="استان هرمزگان", ethnic=f"{PER} and {BA}", wonder="Hormuz Island's coloured soils, Qeshm's geopark", unesco="The Persian Qanat and Qeshm Geopark",
               known="The Strait of Hormuz, Bandar Abbas and Kish Island", site="Hormuz's Portuguese castle", craft="Golabatoon embroidery"),
    "24": dict(local="استان همدان", ethnic=f"{PER} and {AZ}", known="Avicenna's tomb and Ali-Sadr's water cave", person="Avicenna (Ibn Sina), buried in Hamadan",
               site="Ecbatana, the Median capital, and Ganjnameh's inscriptions", craft="Lalejin pottery"),
    "25": dict(local="استان یزد", ethnic=PER, unesco="The Historic City of Yazd", known="Windcatchers, Zoroastrian fire temples and the desert", site="The Zoroastrian Towers of Silence",
               craft="Termeh silk brocade"),
    "26": dict(local="استان قم", ethnic=PER, landmark="The Fatima Masumeh Shrine", known="Shia seminaries and the Fatima Masumeh Shrine", site="The Fatima Masumeh Shrine", craft="Qom silk carpets",
               dish="Sohan (saffron brittle)"),
    "27": dict(local="استان گلستان", ethnic=f"{TU} and {PER}", unesco="Gonbad-e Qabus tower", known="Turkmen horses, forests and the Gonbad-e Qabus tower", site="Gonbad-e Qabus (1006)", craft="Turkmen carpets"),
    "28": dict(local="استان قزوین", ethnic=f"{AZ} and {PER}", known="Alamut, the Assassins' castle, and the old Safavid capital", site="Alamut Castle", craft="Qazvin calligraphy"),
    "29": dict(local="استان خراسان جنوبی", ethnic=PER, known="Saffron, barberries and Birjand", site="The Birjand citadel", craft="Birjand carpets"),
    "30": dict(local="استان خراسان رضوی", ethnic=PER, landmark="The Imam Reza Shrine in Mashhad, the world's largest mosque by area", known="Mashhad's shrine, saffron and Ferdowsi's tomb",
               person="Ferdowsi (author of the Shahnameh, from Tus)", site="Tus and Ferdowsi's tomb", craft="Mashhad carpets and saffron"),
    "31": dict(local="استان خراسان شمالی", ethnic=f"Kurmanji {KU} and {TU}", known="Bojnord and Kurmanji music", site="Mofakham mirror house", craft="Kurmanji kilims"),
}
