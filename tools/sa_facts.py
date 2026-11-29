"""Saudi Arabia's 13 regions (manatiq) (Saudi_Arabia_plan.md): the config for tools/build_country.py and the Learning card
facts. Card fact fields: see tools/at_facts.py; Saudi Arabia's own three: holy (a holy site or old town), terrain (desert
or mountains), dish (a famous dish). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/sa/wiki/); facts not found are left out. Local names in Arabic.
Shapes: Natural Earth's 13, current.
Populations: the 2022 census (General Authority for Statistics, GASTAT), as given in the region articles; they add up to
the national total, 32,175,224. Areas: the region articles. No games 5 and 6: no regional flags.
"""

A3, A2 = "SAU", "SA"
CONT = "Asia"
WINDOW = (30.0, 13.0, 60.0, 34.5)     # Arabia and its neighbours, with room for a tall phone screen
DETAIL = (34.4, 16.3, 55.7, 32.2)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "GASTAT, 2022 census", "2022", 32175224
FLAGS = "no-flags"
CAP_LL = {"Mecca": [39.826, 21.423], "Jazan": [42.551, 16.889], "Al-Baha": [41.467, 20.013], "Sakaka": [40.206, 29.970]}

K = "Region"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Region", f"{name} Province"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "01": P("Riyadh", "Riyadh", 8591748, 380000, "Ar Riyad", "Ar-Riyad", capAlt=["Ar Riyad"]),
    "02": P("Makkah", "Mecca", 7769994, 153148, "Mecca", "Makkah al-Mukarramah", capAlt=["Makkah"]),
    "03": P("Madinah", "Medina", 2389452, 151990, "Medina", "Al Madinah", "Al-Madinah", capAlt=["Madinah", "Al Madinah"]),
    "04": P("Eastern", "Dammam", 5125254, 672522, "Eastern Province", "Ash Sharqiyah", "Ash-Sharqiyah", "Sharqiyah"),
    "05": P("Qassim", "Buraydah", 1336179, 58046, "Al-Qassim", "Al Qassim", capAlt=["Buraidah", "Burayda"]),
    "06": P("Ha'il", "Ha'il", 746406, 103887, "Hail", capAlt=["Hail"]),
    "07": P("Tabuk", "Tabuk", 886036, 146072, "Tabouk"),
    "08": P("Northern Borders", "Arar", 373577, 111797, "Al Hudud ash Shamaliyah", "Northern Frontier"),
    "09": P("Jazan", "Jazan", 1404997, 11671, "Jizan", "Gizan", capAlt=["Jizan"], notTypo=["Najran"]),
    "10": P("Najran", "Najran", 592300, 149511, notTypo=["Jazan"]),
    "11": P("Al-Baha", "Al-Baha", 339174, 9921, "Al Bahah", "Baha", capAlt=["Al Bahah", "Baha"]),
    "12": P("Al-Jawf", "Sakaka", 595822, 85212, "Al Jawf", "Al-Jouf", "Jouf", capAlt=["Sakakah"]),
    "14": P("Asir", "Abha", 2024285, 76693, "'Asir", "Aseer"),
}

FACTS = {
    "01": dict(local="منطقة الرياض", dish="Kabsa (spiced rice with meat)", drink="Arabic coffee (qahwa) with dates", club="Al-Hilal and Al-Nassr",
               landmark="The Kingdom Centre and Masmak Fort", unesco="At-Turaif in Diriyah, the first Saudi state's capital",
               known="The capital: government, Diriyah and the Riyadh Season festival", company="Saudi Aramco's offices, SABIC and Al Rajhi Bank",
               holy="Diriyah's mud-brick At-Turaif", terrain="The Najd plateau and the Edge of the World cliffs (Tuwaiq escarpment)"),
    "02": dict(local="منطقة مكة المكرمة", dish="Mutabbaq and Hijazi saleeg", club="Al-Ittihad and Al-Ahli (Jeddah)", festival="The Hajj, the pilgrimage to Mecca",
               landmark="The Kaaba in the Great Mosque, and the Abraj Al-Bait clock tower", unesco="Historic Jeddah, the Gate to Makkah",
               known="Mecca, Islam's holiest city, and Jeddah on the Red Sea", city="Jeddah (the capital is Mecca)",
               holy="The Masjid al-Haram and the Kaaba", terrain="The Hejaz mountains and Taif's rose gardens"),
    "03": dict(local="منطقة المدينة المنورة", dish="Medina dates (ajwa)", landmark="Al-Masjid an-Nabawi, the Prophet's Mosque", unesco="Hegra (Al-Hijr), Nabataean tombs at AlUla",
               known="Medina, Islam's second holy city, and AlUla's rock tombs", holy="The Prophet's Mosque in Medina", terrain="AlUla's sandstone canyons and Elephant Rock"),
    "04": dict(local="المنطقة الشرقية", dish="Fish machboos", club="Al-Ettifaq and Al-Qadsiah", wonder="Al-Ahsa Oasis, one of the world's largest", unesco="Al-Ahsa Oasis",
               known="Oil: Ghawar, the world's largest oilfield, and Saudi Aramco in Dhahran", company="Saudi Aramco (Dhahran)", holy="Al-Ahsa's old Hofuf",
               terrain="The Rub' al Khali (Empty Quarter), the largest sand desert", city="Dammam (with Khobar and Dhahran)"),
    "05": dict(local="منطقة القصيم", dish="Dates (the Buraydah date festival) and kleija biscuits", known="Dates and farming in central Najd", holy="Unaizah's old town",
               terrain="Sand dunes and farms in the Najd"),
    "06": dict(local="منطقة حائل", unesco="The rock art of Ha'il (Jubbah and Shuwaymis)", known="Rock art, the Ha'il Rally and the poet Hatim al-Ta'i's generosity",
               holy="A'arif Fort", terrain="The Aja and Salma mountains and the Nafud desert"),
    "07": dict(local="منطقة تبوك", wonder="The Red Sea coast and NEOM's planned city", known="NEOM, the Red Sea coast and snow on Jabal al-Lawz", holy="Tabuk castle",
               terrain="The Hisma desert and the Midian mountains"),
    "08": dict(local="منطقة الحدود الشمالية", known="The Iraqi border and phosphate mining", holy="Lineh's old well station", terrain="Desert steppe (the Hamad)"),
    "09": dict(local="منطقة جازان", dish="Mangoes and Jazan coffee", wonder="The Farasan Islands", known="Mangoes, coffee and the Farasan Islands on the Red Sea", holy="Jazan's Ottoman fort",
               terrain="The Tihamah coastal plain and the Fifa mountains"),
    "10": dict(local="منطقة نجران", unesco="Hima Cultural Area (rock art)", known="Mud-brick houses, Al-Ukhdood ruins and the Yemeni border", holy="The Al-Ukhdood archaeological site",
               terrain="The Empty Quarter's edge"),
    "11": dict(local="منطقة الباحة", known="Green mountains, juniper forests and stone villages like Dhee Ain", holy="Dhee Ain's marble village", terrain="The Sarawat mountains"),
    "12": dict(local="منطقة الجوف", known="Olives, Dumat al-Jandal and the Marid castle", holy="Dumat al-Jandal's Umar ibn al-Khattab Mosque", terrain="The Nafud desert"),
    "14": dict(local="منطقة عسير", high="Jabal Sawda (about 3,000 m), the country's highest peak", unesco="Al-Qatt Al-Asiri, women's wall painting (intangible)",
               known="Cool mountains, Abha and Rijal Almaa's painted stone village", holy="Rijal Almaa's stone village", terrain="The Asir mountains"),
}
