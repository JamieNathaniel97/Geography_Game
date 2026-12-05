"""The United Arab Emirates' 7 emirates (United_Arab_Emirates_plan.md): the config for tools/build_country.py and the Learning
card facts. A spare of jobs/overnight_v14.md (decided 2026-12-02). Games 5 and 6 use the emirates' flags (all 7).
Card fact fields: see tools/at_facts.py; the UAE's own three: tower (landmark tower or island), pearl (pearling or oil
history), joined (date of joining the federation). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ae/wiki/); facts not found are left out.
Shapes: Natural Earth's 7 emirates, with their exclaves, and its two "Neutral Zone" pieces folded in (MERGE): the larger
is Ajman's exclave of Masfout (OpenStreetMap's outline, geoBoundaries ARE ADM1, has it there), the smaller, near Fujairah's
own small piece, goes to Fujairah (a judgement call: it was a Sharjah-Fujairah shared area). Abu Musa and the Tunbs
(held by Iran, claimed by the UAE) are on the disputes layer, dotted.
Names: English with the other transliterations (Dubay, Ras al-Khaimah, Umm al-Qaiwain...); Arabic on the cards.
Populations: the UAE has no recent national census by emirate: each emirate's latest official figure, in different years
(Abu Dhabi 2024, Statistics Centre; Dubai 2025, Dubai Statistics Center; Sharjah 2022 census; Ajman 2017; Fujairah 2019;
Ras Al Khaimah and Umm Al Quwain 2015), so the total here is their sum, 10,948,087. Areas: the emirates' table.
"""

A3, A2 = "ARE", "AE"
WINDOW = (50.0, 20.0, 60.0, 28.5)     # the UAE and its neighbours, with room for a tall phone screen
DETAIL = (51.5, 22.6, 56.4, 26.1)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR = "Each emirate's latest official figure (Abu Dhabi 2024, Dubai 2025, Sharjah 2022, others older)", "2024"
TOTAL = 4135985 + 3825000 + 1808000 + 504846 + 256256 + 345000 + 73000
MERGE = {"AJ": ["AJ", "X02~"], "FU": ["FU", "X01~"]}
CAP_LL = {"Abu Dhabi": [54.367, 24.467], "Dubai": [55.296, 25.276], "Sharjah": [55.412, 25.357], "Ajman": [55.445, 25.405],
          "Umm Al Quwain": [55.555, 25.565], "Ras Al Khaimah": [55.943, 25.789], "Fujairah": [56.326, 25.128]}

K = "Emirate"


def P(name, seat, pop, year, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"Emirate of {name}"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, popYear=year, area=area,
                **{"kind": K, **kw})


PARTS = {
    "AZ": P("Abu Dhabi", "Abu Dhabi", 4135985, "2024", 67340, "Abu Zabi", "Abu Dabi", capAlt=["Abu Zabi"]),
    "DU": P("Dubai", "Dubai", 3825000, "2025", 4114, "Dubay"),
    "SH": P("Sharjah", "Sharjah", 1808000, "2022", 2590, "Ash Shariqah", "Shariqah"),
    "AJ": P("Ajman", "Ajman", 504846, "2017", 259, "Ujman"),
    "UQ": P("Umm Al Quwain", "Umm Al Quwain", 73000, "2015", 720, "Umm al-Qaiwain", "Umm al Qaywayn", "Umm al-Quwain", "UAQ",
            capAlt=["Umm al-Qaiwain", "Umm al-Quwain"]),
    "RK": P("Ras Al Khaimah", "Ras Al Khaimah", 345000, "2015", 1684, "Ras al-Khaimah", "Ras al Khaymah", "RAK", capAlt=["Ras al-Khaimah"]),
    "FU": P("Fujairah", "Fujairah", 256256, "2019", 1450, "Al Fujayrah", "Fujeirah", capAlt=["Al Fujayrah"]),
}

J71, J72 = "2 December 1971, a founding member", "10 February 1972, the last to join"

FACTS = {
    "AZ": dict(local="إمارة أبو ظبي (Imarat Abu Zabi)", demonym="Abu Dhabian", dish="Machboos (spiced rice with meat) and luqaimat", drink="Gahwa (cardamom coffee) and dates",
               festival="The Abu Dhabi Grand Prix (Yas Marina) and the Al Dhafra camel festival", club="Al Ain FC and Al Jazira",
               wonder="The Empty Quarter's dunes at Liwa and the Al Ain oasis", landmark="The Sheikh Zayed Grand Mosque and the Louvre Abu Dhabi",
               unesco="The Cultural Sites of Al Ain (Hafit, Hili, Bidaa Bint Saud and the oases)", historic="The Bani Yas tribe and the Al Nahyan family, from Liwa",
               known="The federal capital, about 9 in 10 of the UAE's oil, and Al Ain's oases", company="ADNOC (the national oil company), Etihad Airways and Mubadala",
               person="Sheikh Zayed bin Sultan Al Nahyan (the UAE's founding president, born in Al Ain)", tower="Yas Island and Saadiyat Island's museums",
               pearl="Pearling at Dalma and the islands until oil was struck at Umm Shaif (1958) and Murban (1960)", joined=J71),
    "DU": dict(local="إمارة دبي (Imarat Dubai)", festival="The Dubai Shopping Festival and the Dubai World Cup (horse racing)", club="Al Ahli Shabab and Al Wasl",
               wonder="The Hatta mountains (an exclave) and the Ras Al Khor flamingos", landmark="The Burj Khalifa, the world's tallest building (828 m), and the Dubai Creek",
               historic="Founded by the Al Maktoum family in 1833; a free port from 1902", known="The Burj Khalifa, the Palm Jumeirah, Emirates airline and the world's busiest international airport",
               company="Emirates, DP World and Emaar", city="Dubai", tower="The Burj Khalifa and the Palm Jumeirah",
               pearl="Pearling and the Creek's trade, then oil from 1966 (now under a tenth of its economy)", joined=J71),
    "SH": dict(local="إمارة الشارقة (Imarat ash-Shariqah)", wonder="The Kalba mangroves on the east coast (an exclave) and Mleiha's desert", landmark="The Sharjah Museum of Islamic Civilization and Al Noor Mosque",
               historic="The Al Qasimi family's seaport; Mleiha's Stone Age sites", known="The UAE's 'cultural capital' (UNESCO's Arab Capital of Culture, 1998), and its alcohol ban",
               company="Air Arabia", club="Sharjah FC", tower="Al Noor Island and Sir Abu Nu'ayr island", pearl="Pearling, and the Mubarak oil field off Abu Musa", joined=J71),
    "AJ": dict(local="إمارة عجمان (Imarat Ajman)", landmark="Ajman Museum, in an 18th-century fort", known="The smallest emirate, a dhow-building town, with exclaves at Masfout and Manama",
               pearl="Dhow-building and pearling", joined=J71),
    "UQ": dict(local="إمارة أم القيوين (Imarat Umm al-Qaywayn)", wonder="The Khor Al Beida mangroves and Sinniyah Island's cormorants",
               historic="Ed-Dur, a 1st-century trading town", known="The least populated emirate, its lagoon, Dreamland water park and the old fort",
               tower="Sinniyah Island", pearl="Pearling and fishing", joined=J71),
    "RK": dict(local="إمارة رأس الخيمة (Imarat Ras al-Khaymah)", high="Jebel Jais (1,934 m), the UAE's highest peak", wonder="The Hajar Mountains and Jebel Jais",
               landmark="Jebel Jais's zipline, the world's longest, and Dhayah Fort", historic="Julfar, a medieval port; the Al Qasimi naval power of the Gulf",
               known="Jebel Jais, its ceramics and cement, and its date palms", company="RAK Ceramics and Julphar (pharmaceuticals)",
               tower="Marjan Island", pearl="Julfar's pearl trade, recorded since the Middle Ages", joined=J72),
    "FU": dict(local="إمارة الفجيرة (Imarat al-Fujayrah)", wonder="The Hajar Mountains and the Gulf of Oman's reefs at Dibba", landmark="Al Bidya Mosque, the UAE's oldest (15th century), and Fujairah Fort",
               known="The only emirate wholly on the Gulf of Oman, and a giant oil-bunkering port", company="Port of Fujairah, a world hub for ship fuel",
               festival="Bull-butting on Fridays", tower="Snoopy Island, Dibba", pearl="Fishing and dates; oil storage since the 1980s",
               joined=J71),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
