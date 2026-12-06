"""Oman's 11 governorates (muhafazat) (Oman_plan.md): the config for tools/build_country.py and the Learning card facts.
The second spare of jobs/overnight_v14.md (decided 2026-12-02). Musandam and its Madha exclave are drawn where they are
(Natural Earth has both in Musandam), with no inset: the map's window reaches them.
Card fact fields: see tools/at_facts.py; Oman's own three: fort, frankincense (frankincense or dhow heritage), wadi (wadi
or mountain). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/om/wiki/); facts not
found are left out.
Shapes: Natural Earth's 11 (current; two of its codes are the old ones: NE_FIX).
Names: English with the other transliterations (Batinah, Dakhiliyah, Dhahirah, Sharqiyah...); Arabic on the cards.
Populations: the 2020 census (NCSI, via Wikidata); they add up to the national total, 4,471,148. Areas: measured from the
map's shapes (the published table's figures don't add up). No games 5 and 6 (the governorates have no flags).
"""

A3, A2 = "OMN", "OM"
WINDOW = (48.5, 14.5, 62.0, 27.5)     # Oman and its neighbours, with room for a tall phone screen
DETAIL = (51.8, 16.6, 59.9, 26.5)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "NCSI, 2020 census (via Wikidata)", "2020", 4471148
FLAGS = "no-flags"
NE_FIX = {("OM-BA", "Al Batnah North"): "BS", ("OM-SH", "Ash Sharqiyah South"): "SJ"}
CAP_LL = {"Muscat": [58.405, 23.588], "Sohar": [56.709, 24.342], "Rustaq": [57.424, 23.391], "Al Buraimi": [55.789, 24.251],
          "Nizwa": [57.531, 22.933], "Ibri": [56.515, 23.226], "Ibra": [58.531, 22.691], "Sur": [59.529, 22.566],
          "Haima": [56.276, 19.959], "Salalah": [54.092, 17.015], "Khasab": [56.247, 26.180]}

K = "Governorate"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    short = name.replace(" Governorate", "")
    return dict(name=name, names=[short] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "MA": P("Muscat Governorate", "Muscat", 1302440, 4622, "Masqat", capAlt=["Masqat"]),
    "BS": P("Al Batinah North Governorate", "Sohar", 784681, 7824, "North Batinah", "Batinah North", "Shamal al-Batinah", capAlt=["Suhar"]),
    "BJ": P("Al Batinah South Governorate", "Rustaq", 465550, 4309, "South Batinah", "Batinah South", "Janub al-Batinah", capAlt=["Ar Rustaq"]),
    "BU": P("Al Buraimi Governorate", "Al Buraimi", 121802, 5652, "Buraimi", "Al Buraymi", capAlt=["Buraimi", "Al Buraymi"]),
    "DA": P("Ad Dakhiliyah Governorate", "Nizwa", 478501, 31515, "Dakhiliyah", "Ad Dakhliyah", "Al Dakhiliyah", "Interior"),
    "ZA": P("Ad Dhahirah Governorate", "Ibri", 213043, 28941, "Dhahirah", "Al Dhahirah", "Adh Dhahirah", "Az Zahirah"),
    "SS": P("Ash Sharqiyah North Governorate", "Ibra", 271822, 15986, "North Sharqiyah", "Sharqiyah North", "Shamal ash-Sharqiyah"),
    "SJ": P("Ash Sharqiyah South Governorate", "Sur", 315445, 17436, "South Sharqiyah", "Sharqiyah South", "Janub ash-Sharqiyah"),
    "WU": P("Al Wusta Governorate", "Haima", 52344, 65057, "Wusta", "Al Wusta", capAlt=["Hayma"]),
    "ZU": P("Dhofar Governorate", "Salalah", 416458, 128194, "Dhofar", "Zufar", "Dhufar"),
    "MU": P("Musandam Governorate", "Khasab", 49062, 1678, "Musandam", "Ru'us al-Jibal"),
}

FACTS = {
    "MA": dict(local="محافظة مسقط (Muhafazat Masqat)", demonym="Muscati", dish="Shuwa (slow-cooked lamb) and halwa", drink="Kahwa (cardamom coffee) with dates",
               festival="The Muscat Nights festival", club="Al-Seeb and Oman Club", wonder="The Bandar Khayran coves and the Hajar foothills",
               landmark="The Sultan Qaboos Grand Mosque, the Royal Opera House and Al Alam Palace", historic="Muscat, held by Portugal 1507-1650, then the Omani empire's capital",
               known="The capital between mountains and sea, its whitewashed buildings and Mutrah's souq", company="Oman Air and Omantel",
               fort="Al Jalali and Al Mirani forts, guarding Muscat's harbour", frankincense="Mutrah souq's incense and dhows", wadi="Wadi Al Khoud and the Hajar foothills"),
    "BS": dict(local="محافظة شمال الباطنة (Shamal al-Batinah)", landmark="Sohar Fort", historic="Sohar, said to be Sinbad the Sailor's home port, and a copper town since ancient Magan",
               known="Sohar's port and industry, and the Batinah's date and lime farms", company="Sohar Port and Freezone", city="Sohar",
               fort="Sohar Fort", frankincense="Sohar's ancient copper and sea trade (Magan)", wadi="Wadi Hibi and the Batinah plain"),
    "BJ": dict(local="محافظة جنوب الباطنة (Janub al-Batinah)", landmark="Rustaq Fort and Nakhal Fort", known="Its forts, the Nakhal hot springs and the Batinah's coast",
               fort="Nakhal Fort and Rustaq Fort", wadi="Wadi Bani Awf and the Snake Gorge"),
    "BU": dict(local="محافظة البريمي (Muhafazat al-Buraimi)", landmark="Al Khandaq Fort", historic="The Buraimi oasis, shared with Al Ain (UAE)", known="Its oasis on the UAE border",
               fort="Al Khandaq Fort", wadi="The Buraimi oasis's falaj channels"),
    "DA": dict(local="محافظة الداخلية (Muhafazat ad-Dakhiliyah)", high="Jebel Shams (3,009 m), Oman's highest", wonder="Jebel Akhdar's terraces and the Al Hoota Cave",
               landmark="Nizwa Fort and Bahla Fort", unesco="Bahla Fort and the Aflaj Irrigation Systems (Falaj Daris)", historic="Nizwa, the old capital of the Imamate",
               known="Nizwa's fort and Friday goat market, Jebel Akhdar's roses and Misfat al Abriyeen", dish="Halwa from Nizwa",
               fort="Nizwa Fort's great round tower and Jabrin Castle", wadi="Jebel Shams and Wadi Ghul, 'Oman's Grand Canyon'"),
    "ZA": dict(local="محافظة الظاهرة (Muhafazat adh-Dhahirah)", unesco="The Archaeological Sites of Bat, Al-Khutm and Al-Ayn (Bronze Age tombs)",
               historic="Bat's 5,000-year-old beehive tombs", known="Ibri and the Bronze Age tombs of Bat", fort="Ibri's fort", wadi="Wadi Damm and the desert edge"),
    "SS": dict(local="محافظة شمال الشرقية (Shamal ash-Sharqiyah)", wonder="The Wahiba Sands (Sharqiya Sands)", landmark="Ibra's old houses and souq",
               known="The Wahiba Sands' desert camps and Wadi Bani Khalid", wadi="Wadi Bani Khalid's pools"),
    "SJ": dict(local="محافظة جنوب الشرقية (Janub ash-Sharqiyah)", wonder="Ras al-Jinz's nesting green turtles", landmark="Sur's dhow yard and Ras al-Hadd",
               historic="Sur, a dhow-building port for the East African trade", known="Sur's dhows, Wadi Shab and the turtles of Ras al-Jinz",
               fort="Sunaysilah Fort, Sur", frankincense="Sur's dhow-building, still by hand", wadi="Wadi Shab and Wadi Tiwi"),
    "WU": dict(local="محافظة الوسطى (Muhafazat al-Wusta)", wonder="The Arabian Oryx Sanctuary and the Duqm rock garden", known="The empty middle of Oman, Duqm's new port and refinery",
               company="Duqm Refinery and Port of Duqm", wadi="The Jiddat al-Harasis plateau"),
    "ZU": dict(local="محافظة ظفار (Muhafazat Zufar)", dialect="Jibbali and Mehri, Modern South Arabian languages", wonder="The khareef (monsoon) that turns the mountains green, and Wadi Darbat",
               landmark="Al Baleed, Sumhuram and the Wadi Dawkah frankincense trees", unesco="The Land of Frankincense (Al Baleed, Khor Rori, Wadi Dawkah, Shisr)",
               historic="The frankincense trade; the Dhofar Rebellion (1963-1976)", known="Salalah's coconut palms and the summer khareef festival",
               festival="The Salalah Khareef Festival", person="Sultan Qaboos bin Said (born in Salalah)", fort="Taqah Castle and Mirbat Fort",
               frankincense="The world's finest frankincense (Hojari), from Dhofar's Boswellia trees", wadi="Wadi Darbat's waterfalls in the khareef"),
    "MU": dict(local="محافظة مسندم (Muhafazat Musandam)", dialect="Kumzari, an Iranian language spoken only here", wonder="The fjord-like khors ('Norway of Arabia')",
               landmark="Khasab Castle and Khor Ash Sham", known="The exclave on the Strait of Hormuz, its fjords and dolphins, and the Madha exclave inside the UAE",
               fort="Khasab Castle (Portuguese, 17th century)", wadi="Jebel Harim and the Hajar's northern tip"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
