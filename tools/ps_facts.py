"""Palestine's 16 governorates (Palestine_plan.md): the config for tools/build_country.py and the Learning card facts.
The West Bank's 11 (Jerusalem governorate among them, East Jerusalem included, as Palestine defines it) and the Gaza Strip's
5; the region filter (card fact `region`) is the West Bank or the Gaza Strip. The West Bank's cards carry a line on Areas
A, B and C and the Israeli settlements, Gaza's on the war since October 2023: facts only.
Card fact fields: see tools/at_facts.py; Palestine's own three: holy (holy or historic site), craft (olive, craft or food),
camp (refugee camp or modern history). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ps/wiki/); facts not found are left out.
Shapes: geoBoundaries PSE ADM2 (Open Data Watch, CC BY 4.0: credited), the 16; fitted to Natural Earth's outline (FILL_A3).
Names: English, with the other spellings; Arabic and Hebrew on the cards.
Populations: the Palestinian Central Bureau of Statistics' projections for mid-2023, from the 2017 census (via
citypopulation.de; the latest by governorate). They count the Arabs of East Jerusalem, not the Israeli settlers, and were
made before the war: Gaza's figures since October 2023 are uncertain. They add up to 5,483,450. Areas: measured from the
shapes. No games 5 and 6 (no flags).
"""

A3, A2 = "PSX", "PS"   # (Natural Earth's code; the app's row is PSE)
WINDOW = (33.9, 31.0, 36.0, 32.75)    # the West Bank and Gaza and their neighbours, with room for a tall phone screen
DETAIL = (34.15, 31.2, 35.65, 32.6)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Palestinian Central Bureau of Statistics, projections for mid-2023", "2023", 5483450
FLAGS = "no-flags"
CONT = "Asia"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/PSE_ADM2.geojson", name="shapeName", groups={
    "JEN": ["Jenin"], "TBS": ["Tubas"], "TKM": ["Tulkarm"], "NBS": ["Nablus"], "QQA": ["Qalqiliya"], "SLT": ["Salfit"], "RBH": ["Ramallah & Al Bireh"],
    "JRH": ["Jericho & Al Aghwar"], "JEM": ["Jerusalem"], "BTH": ["Bethlehem"], "HBN": ["Hebron"],
    "NGZ": ["North Gaza"], "GZA": ["Gaza"], "DEB": ["Deir Al Balah"], "KYS": ["Khan Yunis"], "RFH": ["Rafah"]})
CAP_LL = {"Jenin": [35.300, 32.461], "Tubas": [35.369, 32.321], "Tulkarm": [35.029, 32.311], "Nablus": [35.262, 32.222], "Qalqilya": [34.971, 32.190],
          "Salfit": [35.181, 32.085], "Ramallah": [35.204, 31.902], "Jericho": [35.444, 31.857], "Jerusalem": [35.235, 31.778], "Bethlehem": [35.202, 31.705],
          "Hebron": [35.095, 31.532], "Jabalia": [34.483, 31.531], "Gaza City": [34.467, 31.517], "Deir al-Balah": [34.350, 31.417], "Khan Yunis": [34.303, 31.346],
          "Rafah": [34.250, 31.287]}

K = "Governorate"
WB, GZ = "West Bank", "Gaza Strip"


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Governorate"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), local


_P = {
    "HBN": P("Hebron", "Hebron", 822435, 1000, "محافظة الخليل · חברון", "Al-Khalil", capAlt=["Al-Khalil"]),
    "GZA": P("Gaza", "Gaza City", 749100, 75, "محافظة غزة · עזה", "Gaza City Governorate", "Ghazzah", capAlt=["Gaza"], notTypo=["North Gaza"]),
    "JEM": P("Jerusalem", "Jerusalem", 492340, 349, "محافظة القدس · ירושלים", "Al-Quds", "Quds", capAlt=["Al-Quds"],
             capNote="Jerusalem (the governorate's offices are at al-Ram)"),
    "NGZ": P("North Gaza", "Jabalia", 444412, 61, "محافظة شمال غزة · צפון רצועת עזה", "Gaza North", "Northern Gaza", capAlt=["Jabalia"], notTypo=["Gaza"]),
    "KYS": P("Khan Yunis", "Khan Yunis", 438557, 110, "محافظة خان يونس · ח'אן יונס", "Khan Younis", "Khan Younes", capAlt=["Khan Younis"]),
    "NBS": P("Nablus", "Nablus", 431584, 598, "محافظة نابلس · שכם", "Nabulus", capAlt=["Nabulus"]),
    "RBH": P("Ramallah and al-Bireh", "Ramallah", 370030, 838, "محافظة رام الله والبيرة · רמאללה ואל-בירה", "Ramallah & Al Bireh", "Ramallah", "Ramallah and Al-Bireh",
             capAlt=["Ram Allah", "Al-Bireh"]),
    "JEN": P("Jenin", "Jenin", 352875, 583, "محافظة جنين · ג'נין", "Janin", capAlt=["Janin"]),
    "DEB": P("Deir al-Balah", "Deir al-Balah", 319208, 57, "محافظة دير البلح · דיר אל-בלח", "Deir Al Balah", "Dayr al-Balah", capAlt=["Deir Al Balah"]),
    "RFH": P("Rafah", "Rafah", 275267, 63, "محافظة رفح · רפיח"),
    "BTH": P("Bethlehem", "Bethlehem", 244704, 655, "محافظة بيت لحم · בית לחם", "Bayt Lahm", "Beit Lahm", capAlt=["Bayt Lahm", "Beit Lahm"]),
    "TKM": P("Tulkarm", "Tulkarm", 205946, 246, "محافظة طولكرم · טול כרם", "Tulkarem", "Tulkarim", capAlt=["Tulkarem"]),
    "QQA": P("Qalqilya", "Qalqilya", 127025, 165, "محافظة قلقيلية · קלקיליה", "Qalqiliya", "Qalqilyah", capAlt=["Qalqiliya", "Qalqilyah"]),
    "SLT": P("Salfit", "Salfit", 85920, 204, "محافظة سلفيت · סלפית"),
    "TBS": P("Tubas", "Tubas", 68779, 409, "محافظة طوباس والأغوار الشمالية · טובאס", "Tubas and Northern Valleys", "Tubas & Northern Jordan Valley"),
    "JRH": P("Jericho", "Jericho", 55268, 593, "محافظة أريحا والأغوار · יריחו", "Jericho and al-Aghwar", "Jericho & Al Aghwar", "Ariha", capAlt=["Ariha"]),
}
PARTS = {c: v[0] for c, v in _P.items()}

ABC = "Under the Oslo Accords (1995), divided into Areas A, B and C; Area C, about 60% of the West Bank, is under full Israeli control, with Israeli settlements"
WAR = "Under Israeli bombardment and ground operations in the war since October 2023; most of the population has been displaced"
FACTS = {
    "JEM": dict(demonym="Palestinian; Jerusalemite", dialect="Palestinian Arabic", dish="Maqluba and musakhan", drink="Arabic coffee with cardamom and mint tea",
                club="Hilal Al-Quds", holy="The Al-Aqsa Mosque and the Dome of the Rock, and the Church of the Holy Sepulchre", unesco="The Old City of Jerusalem and its walls",
                historic="East Jerusalem, held by Israel since 1967 and annexed in 1980; Palestine calls it its capital", known="East Jerusalem's Old City",
                craft="Jerusalem's ka'ak bread with sesame", camp="Shu'fat refugee camp"),
    "RBH": dict(known="Ramallah, the seat of the Palestinian Authority", landmark="The Mausoleum of Yasser Arafat at the Muqata'a", historic=ABC,
                company="Paltel (Palestine Telecommunications)", craft="Taybeh, the Palestinian brewery", camp="Al-Am'ari and Jalazone refugee camps"),
    "BTH": dict(known="Bethlehem, where Jesus was born", holy="The Church of the Nativity (UNESCO)", unesco="The Church of the Nativity and the Pilgrimage Route",
                craft="Olive-wood carving and mother-of-pearl", camp="Dheisheh and Aida refugee camps", historic=ABC),
    "HBN": dict(known="Hebron, the largest city in the West Bank, and its industries", holy="The Cave of the Patriarchs (Ibrahimi Mosque), holy to Jews and Muslims",
                unesco="Hebron/Al-Khalil Old Town", craft="Hebron glass and ceramics, and grapes", historic=ABC),
    "NBS": dict(known="Nablus, the commercial centre of the north", craft="Knafeh (cheese pastry) and Nabulsi olive-oil soap", holy="Jacob's Well and Mount Gerizim of the Samaritans",
                camp="Balata, the largest refugee camp in the West Bank", historic=ABC),
    "JEN": dict(known="Jenin and the farms of the Marj Ibn Amer plain", camp="Jenin refugee camp, the scene of the 2002 battle and raids since", historic=ABC),
    "TKM": dict(known="Tulkarm and its farmland", camp="Tulkarm and Nur Shams refugee camps", historic=ABC),
    "QQA": dict(known="Qalqilya, almost surrounded by the Israeli barrier", historic=ABC),
    "SLT": dict(known="Salfit and its olive groves", craft="Olive oil from Salfit's hills", historic=ABC),
    "TBS": dict(known="Tubas and the northern Jordan Valley", historic=ABC),
    "JRH": dict(known="Jericho, one of the oldest cities, about 250 m below sea level", holy="Hisham's Palace and the Mount of Temptation",
                unesco="Ancient Jericho/Tell es-Sultan", craft="Dates and bananas of the Jordan Valley", historic=ABC),
    "GZA": dict(known="Gaza City, the largest city in the Gaza Strip", historic=WAR, holy="The Great Mosque of Gaza (badly damaged in 2023)",
                craft="Gaza's fishing port and sumagiyya", camp="Al-Shati (Beach) refugee camp"),
    "NGZ": dict(known="Jabalia and Beit Lahia", camp="Jabalia, the largest refugee camp in Palestine", historic=WAR),
    "DEB": dict(known="Deir al-Balah and its date palms", craft="Dates of Deir al-Balah", camp="Nuseirat, Bureij and Maghazi refugee camps", historic=WAR),
    "KYS": dict(known="Khan Yunis, the second city of the Gaza Strip", camp="Khan Yunis refugee camp", historic=WAR),
    "RFH": dict(known="Rafah and the crossing into Egypt", camp="Rafah refugee camp", historic=WAR),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Arabic and Hebrew"
    _f["region"] = GZ if _c in ("GZA", "NGZ", "DEB", "KYS", "RFH") else WB
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
