"""Turkey's 81 provinces (iller) (Turkey_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Turkey's own three: region (geographic region, also the map's region filter),
civ (an ancient civilisation or empire there), food (a famous kebab, dish or sweet). Written from general knowledge and
the downloaded Wikipedia articles (tools/downloads/tr/wiki/); facts not found are left out.
Shapes: Natural Earth's 81 provinces, current. Turkey spans Europe and Asia: listed under both.
Populations: Turkish Statistical Institute (TurkStat), the address-based register on 31 December 2024, via Eurostat (NUTS
3 = the provinces, dated 1 January 2025); they add up to the national total, 85,664,944. Areas: the province articles.
No games 5 and 6: the provinces have logos, not flags or arms. The 12 statistical regions (NUTS 1) are downloaded
(tools/downloads/tr/regions/) for a possible second set later.
"""

A3, A2 = "TUR", "TR"
CONT = "Asia"                         # (listed under Europe too: js/app.js)
WINDOW = (24.0, 34.0, 46.5, 43.6)     # Turkey and its neighbours, with room for a tall phone screen
DETAIL = (25.6, 35.8, 44.9, 42.2)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "TurkStat, 31 December 2024 (address-based register, via Eurostat)", "2024", 85664944
FLAGS = "no-flags"
CAP_LL = {"Afyonkarahisar": [30.543, 38.757], "Aksaray": [34.029, 38.369], "Bayburt": [40.225, 40.255], "Şırnak": [42.459, 37.518],
          "Bartın": [32.338, 41.636], "Ardahan": [42.702, 41.110], "Iğdır": [44.045, 39.920], "Yalova": [29.277, 40.655],
          "Osmaniye": [36.247, 37.074], "Düzce": [31.163, 40.843]}

K = "Province"
MAR, AEG, MED, CEN, BLK, EAS, SEA = ("Marmara", "Aegean", "Mediterranean", "Central Anatolia", "Black Sea", "Eastern Anatolia",
                                     "Southeastern Anatolia")
TR_ASCII = str.maketrans("çğıİöşüÇĞÖŞÜâ", "cgiIosuCGOSUa")


def P(name, pop, area, seat=None, *names, capAlt=(), **kw):
    plain = name.translate(TR_ASCII)
    nm = [x for x in dict.fromkeys([plain, f"{name} Province", f"{name} ili"] + list(names)) if x != name]
    seat = seat or name
    alt = [x for x in dict.fromkeys([seat.translate(TR_ASCII)] + list(capAlt)) if x != seat]
    return dict(name=name, names=nm, capital=seat, capAlt=alt, pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "01": P("Adana", 2280484, 13844), "02": P("Adıyaman", 611037, 7337), "03": P("Afyonkarahisar", 750193, 14016, None, "Afyon", capAlt=["Afyon"]),
    "04": P("Ağrı", 499801, 11099), "05": P("Amasya", 342378, 5628), "06": P("Ankara", 5864049, 25632), "07": P("Antalya", 2722103, 20177),
    "08": P("Artvin", 169280, 7393), "09": P("Aydın", 1165943, 8116), "10": P("Balıkesir", 1276096, 14583), "11": P("Bilecik", 228495, 4179),
    "12": P("Bingöl", 283276, 8003), "13": P("Bitlis", 359808, 8294), "14": P("Bolu", 326409, 8313), "15": P("Burdur", 275826, 7175),
    "16": P("Bursa", 3238618, 10813), "17": P("Çanakkale", 568966, 9817), "18": P("Çankırı", 199981, 7542), "19": P("Çorum", 521335, 12428),
    "20": P("Denizli", 1061371, 12134), "21": P("Diyarbakır", 1833684, 15101), "22": P("Edirne", 421247, 6145), "23": P("Elazığ", 603941, 9383),
    "24": P("Erzincan", 241239, 11815), "25": P("Erzurum", 745005, 25006), "26": P("Eskişehir", 921630, 13960), "27": P("Gaziantep", 2193363, 6803, None, "Antep", capAlt=["Antep"]),
    "28": P("Giresun", 455922, 6972), "29": P("Gümüşhane", 142617, 6668), "30": P("Hakkâri", 282191, 7095, None, "Hakkari"),
    "31": P("Hatay", 1562185, 5524, "Antakya", capAlt=["Antioch"]), "32": P("Isparta", 446409, 8946), "33": P("Mersin", 1954279, 16010, None, "İçel", "Icel"),
    "34": P("İstanbul", 15701602, 5461, None, "Istanbul", "Constantinople", capAlt=["Constantinople"]), "35": P("İzmir", 4493242, 11891, None, "Izmir", "Smyrna", capAlt=["Smyrna"]),
    "36": P("Kars", 272300, 10193), "37": P("Kastamonu", 381991, 13064), "38": P("Kayseri", 1452458, 16970), "39": P("Kırklareli", 379031, 6459),
    "40": P("Kırşehir", 244546, 6584), "41": P("Kocaeli", 2130006, 3397, "İzmit", capAlt=["Izmit"]), "42": P("Konya", 2330024, 40838),
    "43": P("Kütahya", 571078, 11634), "44": P("Malatya", 750491, 12259), "45": P("Manisa", 1475353, 13339),
    "46": P("Kahramanmaraş", 1134105, 14520, None, "Maraş", "Maras", "K. Maraş", capAlt=["Maraş", "Maras"]), "47": P("Mardin", 895911, 8780),
    "48": P("Muğla", 1081867, 12654), "49": P("Muş", 392301, 8718), "50": P("Nevşehir", 317952, 5485), "51": P("Niğde", 372708, 7234),
    "52": P("Ordu", 770711, 5914), "53": P("Rize", 346977, 3835), "54": P("Sakarya", 1110735, 4824, "Adapazarı", capAlt=["Adapazari"]),
    "55": P("Samsun", 1382376, 9725), "56": P("Siirt", 336453, 5717), "57": P("Sinop", 226957, 5717), "58": P("Sivas", 637007, 28164),
    "59": P("Tekirdağ", 1187162, 6190), "60": P("Tokat", 612674, 10042), "61": P("Trabzon", 822270, 4628, None, "Trebizond", capAlt=["Trebizond"]),
    "62": P("Tunceli", 86612, 7582, None, "Dersim"), "63": P("Şanlıurfa", 2237745, 19242, None, "Urfa", capAlt=["Urfa"]), "64": P("Uşak", 375310, 5555),
    "65": P("Van", 1118087, 20921), "66": P("Yozgat", 413161, 13690), "67": P("Zonguldak", 586802, 3342), "68": P("Aksaray", 439474, 7659),
    "69": P("Bayburt", 83676, 3746), "70": P("Karaman", 262791, 8678), "71": P("Kırıkkale", 283053, 4791), "72": P("Batman", 654528, 4477),
    "73": P("Şırnak", 570826, 7078), "74": P("Bartın", 206715, 2330), "75": P("Ardahan", 91354, 4934), "76": P("Iğdır", 206857, 3664),
    "77": P("Yalova", 307882, 798), "78": P("Karabük", 250478, 4142), "79": P("Kilis", 156739, 1412), "80": P("Osmaniye", 561061, 3320),
    "81": P("Düzce", 412344, 2492),
}
PARTS["39"]["notTypo"] = ["Kırşehir"]; PARTS["40"]["notTypo"] = ["Kırklareli"]
PARTS["68"]["notTypo"] = ["Ankara"]; PARTS["06"]["notTypo"] = ["Aksaray"]


def F(region, **kw):
    return dict(region=region, **kw)


FACTS = {
    "01": F(MED, food="Adana kebab, spicy minced lamb on a skewer", river="Seyhan", landmark="The Stone Bridge (Taşköprü), Roman, still in use",
            known="Turkey's cotton plain, Çukurova", civ="The Hittites, then the Romans (Roman Adana)"),
    "02": F(SEA, unesco="Mount Nemrut, the great stone heads of King Antiochus", civ="The Kingdom of Commagene", food="Çiğ köfte"),
    "03": F(AEG, food="Kaymak (clotted cream) and sucuk sausage", known="Thermal springs, marble and opium poppies", civ="The Phrygians"),
    "04": F(EAS, high="Mount Ararat (Ağrı Dağı, 5,137 m), Turkey's highest point", landmark="İshak Pasha Palace", known="Mount Ararat, where tradition puts Noah's Ark",
            civ="The Urartians"),
    "05": F(BLK, landmark="The rock-cut tombs of the Pontic kings above the Yeşilırmak", known="Apples and the Pontic kings' tombs", civ="The Kingdom of Pontus (Amaseia was its capital)",
            person="Strabo (geographer, born in Amaseia)"),
    "06": F(CEN, food="Ankara tava (lamb and rice)", landmark="Anıtkabir, Atatürk's mausoleum", known="The capital since 1923, Atatürk's choice",
            civ="The Phrygians, then the Galatians (Ancyra)", club="Ankaragücü and Gençlerbirliği", company="Turkish Aerospace and Roketsan"),
    "07": F(MED, food="Piyaz (white bean salad) and Antalya's citrus", landmark="Kaleiçi old town and Aspendos's Roman theatre",
            unesco="Xanthos–Letoon (shared with Muğla)", known="The Turkish Riviera: beaches, resorts and Turkey's busiest tourist airport",
            civ="Lycians, Pamphylians and Romans (Perge, Aspendos, Side)"),
    "08": F(BLK, wonder="The Kaçkar Mountains and the Çoruh river", known="Mountains, honey and Georgian-era churches", civ="Georgian kingdoms (Tao-Klarjeti)"),
    "09": F(AEG, unesco="Aphrodisias, the city of sculptors", known="Figs, olives and the resort of Kuşadası",
            food="Aydın figs", civ="The Ionian Greeks and Romans (Priene, Miletus, Didyma)"),
    "10": F(MAR, food="Höşmerim (a cheese dessert)", known="Olive oil, the Ayvalık coast and the Kazdağları (Mount Ida)", civ="The Mysians and Aeolian Greeks"),
    "11": F(MAR, historic="Söğüt, where the Ottoman state was born (c. 1299)", known="The birthplace of the Ottoman Empire", civ="The Ottomans' first home"),
    "12": F(EAS, known="Mountain springs and Lake Yüzen Ada's floating islands", food="Bingöl honey"),
    "13": F(EAS, wonder="Nemrut crater lake and Lake Van's western shore", landmark="Ahlat's Seljuk tombstones", known="Ahlat's Seljuk cemetery and Nemrut crater",
            civ="The Seljuks (the Battle of Manzikert, 1071, nearby in Muş)"),
    "14": F(BLK, wonder="Abant and Yedigöller (Seven Lakes)", known="Lakes, forests and Turkey's famous chefs from Mengen", food="Mengen's cooks"),
    "15": F(MED, wonder="Salda Lake, 'Turkey's Maldives'", known="Lakes and the ancient city of Sagalassos", civ="The Pisidians"),
    "16": F(MAR, food="İskender kebab and candied chestnuts", landmark="The Green Mosque and Ulu Cami", unesco="Bursa and Cumalıkızık: the birth of the Ottoman Empire",
            high="Uludağ (2,543 m), a ski mountain", known="The first Ottoman capital, silk, and car factories", club="Bursaspor", civ="The early Ottomans"),
    "17": F(MAR, unesco="Troy", landmark="The Wooden Horse and the Gallipoli memorials", historic="The Gallipoli campaign (1915)",
            known="Troy, Gallipoli and the Dardanelles", civ="Troy (Trojans), and Greeks at Assos"),
    "18": F(CEN, known="Salt caves and the Ilgaz mountains", food="Çankırı rock salt"),
    "19": F(BLK, unesco="Hattusa, the Hittite capital", known="Hattusa and roasted chickpeas (leblebi)", food="Leblebi (roasted chickpeas)", civ="The Hittites"),
    "20": F(AEG, unesco="Hierapolis-Pamukkale, white travertine terraces", known="Pamukkale and textiles", civ="The Romans (Hierapolis, Laodicea)"),
    "21": F(SEA, unesco="Diyarbakır Fortress and the Hevsel Gardens", food="Diyarbakır watermelons and kaburga dolması", river="Tigris",
            known="Its black basalt walls, the second-longest after China's", civ="Assyrians, Romans and Artuqids (Amida)"),
    "22": F(MAR, unesco="The Selimiye Mosque, by Mimar Sinan", festival="Kırkpınar, the oil-wrestling festival (since 1346)",
            known="Selimiye Mosque, oil wrestling, and the gateway to Greece and Bulgaria", food="Fried liver (tava ciğer)", civ="The Ottomans (Edirne was their capital before Istanbul)"),
    "23": F(EAS, river="Euphrates", landmark="Harput castle", known="Lake Hazar and Keban dam", civ="The Urartians and Artuqids (Harput)"),
    "24": F(EAS, river="Euphrates", known="Mountains, the Kemaliye gorge and tulum cheese", food="Tulum cheese"),
    "25": F(EAS, food="Cağ kebab (lamb on a horizontal spit)", landmark="The Çifte Minareli Medrese", known="Palandöken ski resort and the 2011 Winter Universiade",
            civ="The Seljuks and Saltukids"),
    "26": F(CEN, landmark="Odunpazarı's Ottoman houses", known="Meerschaum pipes, the university city and the 'Turkish Venice' on the Porsuk", food="Çibörek", civ="The Phrygians (Midas City)"),
    "27": F(SEA, food="Baklava and pistachios (Antep fıstığı)", landmark="The Zeugma Mosaic Museum", known="Baklava, a UNESCO city of gastronomy",
            club="Gaziantep FK", civ="The Romans (Zeugma)"),
    "28": F(BLK, known="Hazelnuts: the world's biggest growing area", food="Giresun hazelnuts"),
    "29": F(BLK, landmark="Santa Harabeleri, a Pontic Greek village", known="Pestil (dried fruit leather) and mountain valleys", food="Pestil and köme"),
    "30": F(EAS, high="Cilo-Sat mountains", known="High mountains on the Iraqi and Iranian borders", civ="The Urartians"),
    "31": F(MED, food="Künefe and oruk", landmark="St Peter's Cave Church, one of the first churches", historic="Antioch, where Christ's followers were first called Christians",
            known="Antakya, ancient Antioch, rebuilding after the 2023 earthquakes", civ="The Seleucids and Romans (Antioch)"),
    "32": F(MED, known="Roses and rose oil, and Lake Eğirdir", food="Rose jam and rose oil", civ="The Pisidians"),
    "33": F(MED, food="Tantuni and cezerye", landmark="The Maiden's Castle (Kızkalesi) offshore", known="Turkey's biggest port, citrus and Tarsus, birthplace of St Paul",
            civ="Cilicia: Tarsus and the Romans"),
    "34": F(MAR, food="Balık ekmek (fish sandwich), simit and Turkish delight", landmark="Hagia Sophia, the Blue Mosque and Topkapı Palace",
            unesco="The Historic Areas of Istanbul", club="Galatasaray, Fenerbahçe and Beşiktaş", river="The Bosphorus",
            known="Europe's largest city, across two continents", civ="The Byzantine and Ottoman Empires (Byzantium, Constantinople)",
            company="Turkish Airlines and Koç Holding"),
    "35": F(AEG, food="Boyoz pastry and kumru sandwich", landmark="The Clock Tower in Konak", unesco="Ephesus", club="Göztepe and Karşıyaka",
            known="Turkey's third city, 'the pearl of the Aegean'", civ="The Ionian Greeks and Romans (Smyrna, Ephesus)"),
    "36": F(EAS, unesco="Ani, the medieval Armenian capital", known="Ani's ruins, kaşar cheese and goose", food="Kars kaşarı and Kars goose", civ="Armenian kingdoms (Ani)"),
    "37": F(BLK, wonder="Küre Mountains and Ilgaz", known="Forests, wooden mosques and Mahmut Bey Mosque", food="Kastamonu garlic and etli ekmek"),
    "38": F(CEN, food="Mantı (tiny dumplings) and pastırma", high="Mount Erciyes (3,917 m), an extinct volcano and ski resort",
            known="Pastırma, mantı and Erciyes", civ="Assyrian traders at Kültepe (Kanesh), and the Seljuks"),
    "39": F(MAR, known="Sunflowers, wine and the Strandja forests", food="Kırklareli hardaliye (grape drink)", civ="The Thracians"),
    "40": F(CEN, known="Thermal springs and the Cacabey madrasa", civ="The Seljuks (Cacabey Madrasa)"),
    "41": F(MAR, known="Turkey's industrial heartland on the Gulf of İzmit", food="Pişmaniye (cotton-candy sweet)", civ="The Romans (Nicomedia, Diocletian's capital)",
            company="Ford Otosan and Hyundai factories, and Tüpraş refinery"),
    "42": F(CEN, food="Etli ekmek and fırın kebab", landmark="The Mevlana Museum, Rumi's tomb", unesco="Çatalhöyük, a 9,000-year-old town",
            known="Rumi and the whirling dervishes, Turkey's breadbasket", civ="Çatalhöyük, and the Seljuk Sultanate of Rum (Konya was its capital)"),
    "43": F(AEG, known="Tiles and pottery, and the Temple of Zeus at Aizanoi", civ="The Phrygians and Romans (Aizanoi)"),
    "44": F(EAS, known="Apricots: the world's biggest growers", food="Malatya apricots", unesco="Arslantepe mound", civ="The Hittites (Arslantepe)"),
    "45": F(AEG, food="Mesir macunu, a spiced paste", known="Grapes and sultanas", civ="The Lydians: Sardis, where coins were first struck"),
    "46": F(MED, food="Maraş ice cream (dondurma), stretchy and chewy", known="Dondurma, and rebuilding after the 2023 earthquakes", civ="The Hittites (Gurgum)"),
    "47": F(SEA, landmark="Mardin's stone old town above the Mesopotamian plain", known="Honey-coloured stone houses and Syriac monasteries (Deyrulzafaran)",
            civ="The Syriac Christians and Artuqids"),
    "48": F(AEG, landmark="Bodrum Castle", known="Bodrum, Marmaris, Fethiye and Ölüdeniz",
            civ="The Carians: the Mausoleum at Halicarnassus (Bodrum), one of the Seven Wonders"),
    "49": F(EAS, historic="The Battle of Manzikert (1071), which opened Anatolia to the Turks", known="Malazgirt and the Muş plain's tulips", civ="The Seljuks"),
    "50": F(CEN, unesco="Göreme National Park and the Rock Sites of Cappadocia", known="Cappadocia: fairy chimneys, cave churches and balloon flights",
            food="Testi kebab, cooked in a sealed clay pot", civ="Byzantine Christians (the underground cities of Derinkuyu and Kaymaklı)"),
    "51": F(CEN, known="Apples and the Aladağlar mountains", civ="The Hittites (Tyana)"),
    "52": F(BLK, known="Hazelnuts and Boztepe's view over the Black Sea", food="Ordu hazelnuts"),
    "53": F(BLK, known="Tea: almost all of Turkey's grows on Rize's hillsides", wonder="The Ayder plateau and the Kaçkar Mountains", food="Rize tea"),
    "54": F(MAR, known="Lake Sapanca and the Adapazarı factories", food="Islama köfte"),
    "55": F(BLK, historic="Atatürk landed here on 19 May 1919 to start the War of Independence", known="Samsun port and the Bafra and Çarşamba plains",
            club="Samsunspor", civ="The Amazons of legend, on the Thermodon"),
    "56": F(SEA, known="Pistachios and the Botan valley", food="Büryan kebab, roasted in a pit"),
    "57": F(BLK, known="Turkey's northernmost point (İnceburun) and Sinop's prison", person="Diogenes the Cynic (philosopher, born in Sinope)", civ="Greek Sinope, and the Kingdom of Pontus"),
    "58": F(CEN, unesco="The Great Mosque and Hospital of Divriği", historic="The Sivas Congress (1919)", known="Divriği, kangal shepherd dogs and Seljuk madrasas",
            civ="The Seljuks and Danishmendids"),
    "59": F(MAR, known="Wine, sunflowers and the Marmara coast", food="Tekirdağ köfte and rakı", civ="The Thracians"),
    "60": F(BLK, known="Tokat kebab and the Ballıca Cave", food="Tokat kebab", civ="The Kingdom of Pontus (Comana)"),
    "61": F(BLK, food="Hamsi (Black Sea anchovies) and Akçaabat köfte", landmark="Sümela Monastery, built into a cliff", club="Trabzonspor",
            known="Sümela, hamsi and the Uzungöl lake", civ="The Empire of Trebizond (1204–1461), the last Byzantine state"),
    "62": F(EAS, wonder="Munzur Valley National Park", known="The Munzur mountains and the Alevi Kurds", civ="The Urartians"),
    "63": F(SEA, unesco="Göbekli Tepe, the world's oldest known temple (c. 9500 BC)", landmark="Balıklıgöl, the pool of sacred fish",
            known="Göbekli Tepe, Abraham's birthplace by tradition, and Harran's beehive houses", food="Urfa kebab and isot pepper", civ="Göbekli Tepe and Harran"),
    "64": F(AEG, known="Carpets, leather and the Lydian Hoard", civ="The Lydians (the Karun Treasure)"),
    "65": F(EAS, food="The Van breakfast and otlu peynir (herb cheese)", wonder="Lake Van, Turkey's largest lake", landmark="Akdamar Island's Armenian church",
            known="Lake Van, the Van cat with odd-coloured eyes, and its breakfast", civ="The Urartian Kingdom (Tushpa, its capital, is Van Fortress)"),
    "66": F(CEN, known="Bozok plateau and folk music", food="Testi kebab and arabaşı soup"),
    "67": F(BLK, known="Coal mining since 1848", civ="Greek Heraclea Pontica nearby"),
    "68": F(CEN, wonder="The Ihlara Valley and Mount Hasan", known="The Ihlara Valley and Lake Tuz (Salt Lake)", civ="Byzantine cave churches in the Ihlara Valley"),
    "69": F(BLK, known="Turkey's least populous province, and Bayburt castle", food="Bayburt lor dolması"),
    "70": F(CEN, known="The home of written Turkish: Karamanoğlu Mehmet Bey made it the official language (1277)", civ="The Karamanids"),
    "71": F(CEN, known="Arms factories (MKE) and the Kızılırmak", company="MKE (Machinery and Chemical Industry)"),
    "72": F(SEA, known="Turkey's oil fields and the Hasankeyf town, flooded by the Ilısu dam", company="TPAO's Batman oil fields", civ="Hasankeyf: Artuqids and Ayyubids"),
    "73": F(SEA, known="The Cudi mountain, where tradition puts Noah's Ark, and the Tigris valley", river="Tigris"),
    "74": F(BLK, landmark="Amasra's harbour and castle", known="Amasra, a fishing town of Genoese walls", civ="The Genoese (Amasra) and Greek Sesamos"),
    "75": F(EAS, wonder="Lake Çıldır, frozen in winter", known="Lake Çıldır's horse sleighs and cattle", food="Ardahan honey and gravyer cheese"),
    "76": F(EAS, known="Ararat's eastern foot and the borders with Armenia, Iran and Azerbaijan (Nakhchivan)", food="Iğdır apricots"),
    "77": F(MAR, known="Thermal spas at Termal and Atatürk's house; Turkey's smallest province", civ="The Romans (Helenopolis)"),
    "78": F(BLK, unesco="Safranbolu's Ottoman houses", known="Safranbolu and the Karabük steelworks", food="Safranbolu lokum and saffron", company="Kardemir steelworks"),
    "79": F(SEA, known="Turkey's second-smallest province, on the Syrian border", food="Kilis tava and olive oil"),
    "80": F(MED, known="Peanuts and Karatepe-Aslantaş", food="Osmaniye peanuts", civ="The Neo-Hittites (Karatepe)"),
    "81": F(BLK, known="Düzce's waterfalls and hazelnuts, on the old Istanbul–Ankara road", food="Düzce hazelnuts"),
}
