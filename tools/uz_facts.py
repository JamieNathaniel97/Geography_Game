"""Uzbekistan's 12 regions (viloyatlar), the Republic of Karakalpakstan and Tashkent city (Uzbekistan_plan.md): the config
for tools/build_country.py and the Learning card facts. Card fact fields: see tools/at_facts.py; Uzbekistan's own three:
silk (Silk Road city), craft (silk, ceramics, suzani...), khanate (historic khanate or empire). The local name is the
Uzbek name in Latin (Wikidata); names typed in Latin or Cyrillic count. Written from general knowledge and the downloaded
Wikipedia articles (tools/downloads/uz/wiki/); facts not found are left out.
Populations: the Statistics Agency's estimates for 1 January 2025 (via City Population, tools/downloads/uz/stat/); they
add up to the national total, 37,543,167. Areas: the regions' articles. No games 5 and 6 (only Karakalpakstan and
Tashkent city have flags on Commons); those two show on their cards.
"""

A3, A2 = "UZB", "UZ"
CONT = "Asia"
WINDOW = (52.0, 33.0, 76.0, 48.5)     # Uzbekistan, the Aral Sea and its neighbours, with room for a tall phone screen
DETAIL = (55.9, 37.1, 73.2, 45.6)     # where the high-resolution shoreline (the Aral Sea, lakes) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Agency of Uzbekistan, 1 January 2025", "2025", 37543167
LANDLOCKED = True
CAP_LL = {"Nurafshon": [69.351, 41.042], "Guliston": [68.784, 40.490], "Navoiy": [65.379, 40.103], "Jizzakh": [67.842, 40.116],
          "Qarshi": [65.789, 38.860], "Termez": [67.278, 37.224], "Urgench": [60.633, 41.550], "Nukus": [59.603, 42.460],
          "Andijan": [72.344, 40.783], "Namangan": [71.673, 40.998], "Fergana": [71.784, 40.387], "Bukhara": [64.421, 39.775],
          "Samarkand": [66.959, 39.654], "Tashkent": [69.279, 41.311]}

K = "Region"


def P(short, uz, cyr, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=f"{short} Region", names=[short, uz, cyr, f"{uz} viloyati"] + list(names), capital=cap, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "AN": P("Andijan", "Andijon", "Андижон", "Andijan", 3461003, 4303, "Andizhan", capAlt=["Andijon"]),
    "BU": P("Bukhara", "Buxoro", "Бухоро", "Bukhara", 2077025, 40216, "Bukhoro", capAlt=["Buxoro"]),
    "FA": P("Fergana", "Fargʻona", "Фарғона", "Fergana", 4144653, 6760, "Ferghana", capAlt=["Fargʻona", "Ferghana"]),
    "JI": P("Jizzakh", "Jizzax", "Жиззах", "Jizzakh", 1537547, 21210, "Jizzax", capAlt=["Jizzax"]),
    "NG": P("Namangan", "Namangan", "Наманган", "Namangan", 3131706, 7440),
    "NW": P("Navoiy", "Navoiy", "Навоий", "Navoiy", 1094705, 111095, "Navoi", capAlt=["Navoi"]),
    "QA": P("Qashqadaryo", "Qashqadaryo", "Қашқадарё", "Qarshi", 3639318, 28568, "Kashkadarya"),
    "QR": dict(name="Karakalpakstan", names=["Republic of Karakalpakstan", "Qoraqalpogʻiston", "Qaraqalpaqstan", "Қорақалпоғистон"], capital="Nukus",
               pop=2029718, area=166590, kind="Autonomous republic"),
    "SA": P("Samarkand", "Samarqand", "Самарқанд", "Samarkand", 4297462, 16773, capAlt=["Samarqand"]),
    "SI": P("Sirdaryo", "Sirdaryo", "Сирдарё", "Guliston", 930843, 5276, "Syrdarya", "Syr Darya", capAlt=["Gulistan"]),
    "SU": P("Surxondaryo", "Surxondaryo", "Сурхондарё", "Termez", 2945512, 20099, "Surkhandarya", capAlt=["Termiz"]),
    "TK": dict(name="Tashkent", names=["Tashkent city", "Toshkent", "Toshkent shahri", "Тошкент", "Ташкент"], capital="Tashkent",
               capAlt=["Toshkent"], pop=3112748, area=631, kind="Capital city", notTypo=["Tashkent Region"]),
    "TO": P("Tashkent", "Toshkent", "Тошкент", "Nurafshon", 3108529, 15250, capAlt=["Nurafshan"], notTypo=["Tashkent"]),
    "XO": P("Xorazm", "Xorazm", "Хоразм", "Urgench", 2032398, 6050, "Khorezm", "Khorazm", capAlt=["Urganch"]),
}
PARTS["TO"]["names"] = ["Tashkent Region", "Toshkent viloyati", "Тошкент вилояти", "Tashkent Oblast"]  # (not plain "Tashkent": that's the city)

FACTS = {
    "AN": dict(local="Andijon viloyati", known="Uzbekistan's most crowded region, cotton and its car factory (Asaka)", company="UzAuto Motors (Asaka)",
               person="Babur (founder of the Mughal Empire, born in Andijan)", silk="Andijan, in the Fergana Valley", craft="Atlas silk weaving", khanate="The Kokand Khanate"),
    "BU": dict(local="Buxoro viloyati", landmark="The Kalyan Minaret and the Ark fortress", unesco="The Historic Centre of Bukhara",
               known="Bukhara, a holy city of Islam with 140 monuments, and the Kyzylkum desert", silk="Bukhara", craft="Gold embroidery and carpets ('Bukhara' rugs)",
               khanate="The Emirate of Bukhara (to 1920)"),
    "FA": dict(local="Fargʻona viloyati", known="The Fergana Valley's silk, cotton and Rishton's blue pottery", landmark="Kokand's Khudayar Khan Palace",
               silk="Kokand and Margilan", craft="Rishton ceramics and Margilan's ikat silk", khanate="The Kokand Khanate (1709–1876)"),
    "JI": dict(local="Jizzax viloyati", wonder="Lake Aydar and the Nuratau mountains", known="The 'Hungry Steppe' farmland and Lake Aydar", khanate="Part of the Emirate of Bukhara"),
    "NG": dict(local="Namangan viloyati", known="Namangan, Uzbekistan's third city, and its flower festival", festival="The Namangan Flower Festival", craft="Chust knives and skullcaps",
               khanate="The Kokand Khanate"),
    "NW": dict(local="Navoiy viloyati", wonder="The Kyzylkum desert and Lake Aydar (part)", known="The Kyzylkum desert, gold (Muruntau) and uranium mines",
               company="Navoi Mining and Metallurgical Company (Muruntau, one of the world's largest gold mines)", silk="Nurata and the caravan route to Bukhara",
               khanate="Part of the Emirate of Bukhara"),
    "QA": dict(local="Qashqadaryo viloyati", landmark="Shahrisabz's Ak-Saray Palace", unesco="The Historic Centre of Shahrisabz", person="Timur (Tamerlane, born near Shahrisabz)",
               known="Timur's birthplace, Shahrisabz, and gas fields", silk="Shahrisabz", khanate="The Timurid Empire began here"),
    "QR": dict(local="Qoraqalpogʻiston Respublikasi", dialect="Karakalpak, a Kazakh-like language, co-official", wonder="The Aral Sea's dried bed, now the Aralkum desert",
               landmark="The Savitsky Museum of Russian avant-garde art in Nukus", known="The shrinking Aral Sea, the Ustyurt plateau and Moynaq's ship graveyard",
               craft="Karakalpak felt and embroidery", khanate="Part of the Khanate of Khiva"),
    "SA": dict(local="Samarqand viloyati", dish="Samarkand plov and bread (non)", landmark="The Registan and the Gur-e-Amir, Timur's tomb",
               unesco="Samarkand – Crossroad of Cultures", known="Samarkand, Timur's capital and the jewel of the Silk Road", silk="Samarkand",
               craft="Silk paper (Konigil) and suzani embroidery", khanate="The Timurid Empire (capital Samarkand)"),
    "SI": dict(local="Sirdaryo viloyati", river="Syr Darya", known="Cotton farms on the Syr Darya", khanate="The Kokand Khanate's western edge"),
    "SU": dict(local="Surxondaryo viloyati", river="Amu Darya (the Afghan border)", high="Khazret Sultan (4,643 m), Uzbekistan's highest point",
               landmark="Termez's Buddhist sites (Fayaz Tepe)", known="The warmest region, Termez on the Afghan border and old Buddhist ruins", silk="Termez",
               khanate="Ancient Bactria and the Kushan Empire"),
    "TK": dict(local="Toshkent shahri", dish="Plov, at the Central Asian Plov Centre", club="Pakhtakor Tashkent", landmark="The Tashkent Metro's ornate stations and the Hazrati Imam complex",
               known="The capital, Central Asia's largest city, rebuilt after the 1966 earthquake", company="Uzbekistan Airways and the national companies",
               silk="Tashkent (ancient Chach)", khanate="The Kokand Khanate, then Russian Turkestan's capital"),
    "TO": dict(local="Toshkent viloyati", wonder="Chimgan mountains and the Charvak reservoir", known="Chimgan's mountains, Almalyk's copper and Chirchiq's industry",
               company="Almalyk Mining and Metallurgical Complex", khanate="The Kokand Khanate"),
    "XO": dict(local="Xorazm viloyati", landmark="Itchan Kala, Khiva's walled inner town", unesco="Itchan Kala (Khiva)", known="Khiva, a museum city in the desert, and the Amu Darya delta",
               silk="Khiva", craft="Wood carving (Khiva's carved columns)", khanate="The Khanate of Khiva (to 1920)"),
}
