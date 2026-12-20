"""Bahrain's 4 governorates (Bahrain_plan.md): the config for tools/build_country.py and the Learning card facts.
Capital, Muharraq, Northern and Southern (since 2014, when the Central governorate was split up). The Hawar islands (the
International Court of Justice ruled for Bahrain in 2001), in the Southern governorate off Qatar: an oval.
Card fact fields: see tools/at_facts.py; Bahrain's own three: fort (fort or ancient site), pearl (pearling or oil), landmark2
(landmark). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/bh/wiki/); facts not found
are left out.
Shapes: geoBoundaries BHR ADM1 (from OpenStreetMap: ODbL, credited), the 4; fitted to Natural Earth's outline (FILL_A3).
Names: English, with the Arabic on the cards.
Populations: the Information & eGovernment Authority's estimates for 31 December 2024 (via citypopulation.de; the 2020
census is older); they add up to 1,594,654, the national total. Areas: the same source.
Seats: the Northern and Southern governorates have none in the sources: they sit out the capitals games.
Games 5 and 6 use the 4 governorate flags (all on Commons).
"""

A3, A2 = "BHR", "BH"
WINDOW = (50.25, 25.5, 50.9, 26.4)    # Bahrain and the Hawar islands, with room for a tall phone screen
DETAIL = (50.3, 25.53, 50.85, 26.35)  # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Information & eGovernment Authority, 31 December 2024", "2024", 1594654
FILL_A3 = True
SHAPES = dict(file="geoboundaries/BHR_ADM1.geojson", name="shapeName", groups={"13": ["Capital Governorate"], "14": ["Southern Governorate"],
              "15": ["Muharraq Governorate"], "17": ["Northern Governorate"]})
ISLES = [("14", "hull", None, (50.7, 25.55, 50.85, 25.8))]   # the Hawar islands
CAP_LL = {"Manama": [50.586, 26.223], "Muharraq": [50.611, 26.257]}

K = "Governorate"


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Governorate"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), local


_P = {
    "13": P("Capital", "Manama", 550463, 78.7, "محافظة العاصمة", "Capital Governorate", "Manama Governorate", "Al Asimah", capAlt=["Al Manamah"]),
    "17": P("Northern", "", 427165, 145.7, "المحافظة الشمالية", "North", "Ash Shamaliyah"),
    "14": P("Southern", "", 323289, 488.9, "المحافظة الجنوبية", "South", "Al Janubiyah"),
    "15": P("Muharraq", "Muharraq", 293737, 66.7, "محافظة المحرق", "Al Muharraq", capAlt=["Al Muharraq"]),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "13": dict(demonym="Bahraini", dialect="Bahrani and Gulf Arabic; English widely used", dish="Machboos (spiced rice with meat or fish)", drink="Gahwa (cardamom coffee) and karak tea",
               club="Al-Muharraq is the most successful club (in Muharraq); Manama Club", landmark2="The Bahrain World Trade Center and Bab Al Bahrain",
               fort="Qal'at al-Bahrain, the old Dilmun capital and Portuguese fort (UNESCO)", unesco="Qal'at al-Bahrain", known="Manama, the capital and banking centre",
               historic="A British protectorate until independence in 1971", company="Gulf Air and the banks of the Bahrain Financial Harbour"),
    "15": dict(known="Muharraq, the old capital, and Bahrain International Airport", pearl="The Pearling Path, merchants' houses and oyster beds (UNESCO)",
               unesco="Pearling, Testimony of an Island Economy", fort="Arad Fort"),
    "17": dict(known="Hamad Town, Budaiya and the villages of the north-west", fort="The Dilmun burial mounds (UNESCO) and the Barbar Temple",
               unesco="Dilmun Burial Mounds"),
    "14": dict(known="Riffa, Awali and the desert south, with the Hawar islands", landmark2="The Bahrain International Circuit, home of the Grand Prix since 2004, and the Tree of Life",
               pearl="Bahrain's first oil well, Jebel Dukhan (1932), and the Bapco refinery", high="Jebel Dukhan, 134 m", company="Bapco (Bahrain Petroleum Company)",
               wonder="The Hawar islands, a nature reserve of flamingos and cormorants"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
