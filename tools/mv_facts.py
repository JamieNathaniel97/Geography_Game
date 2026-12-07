"""The Maldives' 20 administrative atolls and Malé (Maldives_plan.md): the config for tools/build_country.py and the Learning
card facts. The other cities (Addu, Fuvahmulah, Kulhudhuffushi, Thinadhoo) are islands inside their atolls, not drawn apart
(Addu City is the whole of Seenu atoll; Fuvahmulah City the whole of Gnaviyani): built as drawn, recorded. Each atoll gets
an oval, since the islands are specks at the whole-country scale.
Card fact fields: see tools/at_facts.py; the Maldives' own three: reef (reef, dive site or resort), life (island life),
built (what's built there). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/mv/wiki/);
facts not found are left out.
Shapes: Natural Earth's 21 (public domain; it gives Malé Meemu's code: NE_FIX). geoBoundaries' MDV ADM1 is mixed up (Baa
and North Ari are single islets, Raa spreads over Baa): not used.
Names: the official letter-names (Haa Alif, Kaafu...), with the geographic names (Malé Atoll, North Ari...); Dhivehi (Thaana
script, Noto Sans Thaana) on the cards.
Populations: the National Bureau of Statistics, the 2022 census (13 September; via citypopulation.de), the inhabited islands
of each atoll; they add up to 448,819 (the census total, 515,132, also counts 66,313 people on resort and industrial
islands, not in any atoll's figure). Areas: measured from the shapes, which are coarse at this size (Malé's
takes in its reef and lagoon): approximate. No games 5 and 6 (no flags).
"""

A3, A2 = "MDV", "MV"
WINDOW = (71.4, -1.0, 74.6, 7.4)      # the whole chain, with room for a tall phone screen
DETAIL = (72.5, -0.8, 73.9, 7.2)      # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "National Bureau of Statistics, 2022 census (inhabited islands)", "2022", 448819
FLAGS = "no-flags"
CONT = "Asia"
FILL_A3 = False
CAP_LL = {"Malé": [73.509, 4.175], "Hithadhoo": [73.089, -0.603], "Kulhudhuffushi": [73.067, 6.626], "Thulusdhoo": [73.649, 4.373], "Ungoofaaru": [73.022, 5.668],
          "Fonadhoo": [73.500, 1.833], "Dhidhdhoo": [73.114, 6.889], "Funadhoo": [73.283, 6.133], "Thinadhoo": [72.996, 0.531], "Manadhoo": [73.411, 5.763],
          "Eydhafushi": [73.070, 5.103], "Mahibadhoo": [72.976, 3.754], "Veymandoo": [73.093, 2.185], "Vilingili": [73.435, 0.756], "Fuvahmulah": [73.424, -0.293],
          "Naifaru": [73.366, 5.444], "Rasdhoo": [72.991, 4.263], "Kudahuvadhoo": [72.900, 2.667], "Muli": [73.581, 2.922], "Nilandhoo": [72.891, 3.056],
          "Felidhoo": [73.547, 3.472]}   # (Wikidata's coordinates; Gaafu Alif's Vilingili approximate)
NE_FIX = {("MV-12", "Malé"): "MLE"}
# an oval round each atoll (centre and half-widths from its islands, padded)
ISLES = [("01", (73.17, -0.635), 0.12, 0.1), ("29", (73.44, -0.29), 0.06, 0.06), ("28", (73.16, 0.355), 0.27, 0.2), ("27", (73.43, 0.615), 0.13, 0.28),
         ("00", (72.825, 3.67), 0.18, 0.22), ("26", (73.52, 4.62), 0.22, 0.36), ("02", (72.84, 4.22), 0.19, 0.27), ("20", (72.995, 5.115), 0.18, 0.28),
         ("03", (73.485, 5.395), 0.2, 0.2), ("13", (72.95, 5.72), 0.1, 0.3), ("24", (73.08, 6.265), 0.24, 0.24), ("05", (73.415, 1.945), 0.23, 0.22),
         ("08", (73.145, 2.355), 0.28, 0.25), ("17", (72.945, 2.825), 0.13, 0.2), ("12", (73.48, 2.94), 0.17, 0.22), ("14", (72.94, 3.195), 0.15, 0.16),
         ("04", (73.63, 3.43), 0.17, 0.12), ("MLE", (73.50, 4.20), 0.06, 0.05), ("25", (73.415, 5.84), 0.08, 0.18), ("23", (72.925, 6.6), 0.3, 0.24),
         ("07", (73.045, 6.965), 0.22, 0.2)]

K = "Atoll"


def P(name, geo, seat, pop, area, dv, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Atoll", geo] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), dv


_P = {
    "MLE": P("Malé", "Malé City", "Malé", 211908, 34.9, "މާލެ", "Male", "Maale", "Male City", capAlt=["Male", "Maale"], kind="Capital city"),
    "01": P("Addu", "Seenu", "Hithadhoo", 25062, 11.9, "އައްޑުއަތޮޅު", "Addu City", "Seenu Atoll", "Addu Atoll", capAlt=["Addu City"]),
    "23": P("Haa Dhaalu", "South Thiladhunmathi", "Kulhudhuffushi", 22440, 9.7, "ތިލަދުންމަތީ ދެކުނުބުރި", "Haa Dhaal"),
    "26": P("Kaafu", "Malé Atoll", "Thulusdhoo", 17749, 2.9, "މާލެއަތޮޅު", "Male Atoll", "Kaaf"),
    "13": P("Raa", "North Maalhosmadulu", "Ungoofaaru", 17581, 3.2, "މާޅޮސްމަޑުލު އުތުރުބުރި", capAlt=["Un'goofaaru"]),
    "05": P("Laamu", "Hadhdhunmathi", "Fonadhoo", 14699, 6.7, "ހައްދުންމަތި", "Laam"),
    "07": P("Haa Alif", "North Thiladhunmathi", "Dhidhdhoo", 14623, 7.9, "ތިލަދުންމަތީ އުތުރުބުރި", "Haa Alifu", capAlt=["Dhihdhoo"]),
    "24": P("Shaviyani", "North Miladhunmadulu", "Funadhoo", 13698, 3.2, "މިލަދުންމަޑުލު އުތުރުބުރި"),
    "28": P("Gaafu Dhaalu", "South Huvadhu", "Thinadhoo", 12758, 2.5, "ހުވަދުއަތޮޅު ދެކުނުބުރި", "Gaaf Dhaal"),
    "25": P("Noonu", "South Miladhunmadulu", "Manadhoo", 12503, 2.4, "މިލަދުންމަޑުލު ދެކުނުބުރި", "Noon"),
    "20": P("Baa", "South Maalhosmadulu", "Eydhafushi", 10631, 1.4, "މާޅޮސްމަޑުލު ދެކުނުބުރި"),
    "00": P("Alif Dhaalu", "South Ari", "Mahibadhoo", 10540, 3.1, "އަރިއަތޮޅު ދެކުނުބުރި", "Alifu Dhaalu", "South Ari Atoll"),
    "08": P("Thaa", "Kolhumadulu", "Veymandoo", 10260, 5.1, "ކޮޅުމަޑުލު"),
    "27": P("Gaafu Alif", "North Huvadhu", "Vilingili", 9190, 1.2, "ހުވަދުއަތޮޅު އުތުރުބުރި", "Gaafu Alifu", capAlt=["Villingili", "Vilin'gili"]),
    "29": P("Gnaviyani", "Fuvahmulah", "Fuvahmulah", 9177, 1.3, "ފުވައްމުލައް", "Fuvahmulah City", "Fuammulah", capAlt=["Fuammulah"]),
    "03": P("Lhaviyani", "Faadhippolhu", "Naifaru", 8992, 4.1, "ފާދިއްޕޮޅު"),
    "02": P("Alif Alif", "North Ari", "Rasdhoo", 8017, 2.5, "އަރިއަތޮޅު އުތުރުބުރި", "Alifu Alifu", "North Ari Atoll"),
    "17": P("Dhaalu", "South Nilandhe", "Kudahuvadhoo", 6637, 1.7, "ނިލަންދެއަތޮޅު ދެކުނުބުރި", "Dhaal"),
    "12": P("Meemu", "Mulakatholhu", "Muli", 5490, 1.4, "މުލަކަތޮޅު", "Meem"),
    "14": P("Faafu", "North Nilandhe", "Nilandhoo", 4869, 1.6, "ނިލަންދެއަތޮޅު އުތުރުބުރި", "Faaf"),
    "04": P("Vaavu", "Felidhu", "Felidhoo", 1995, 0.2, "ފެލިދެއަތޮޅު", "Vaav"),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "MLE": dict(demonym="Maldivian", dialect="Dhivehi; English widely used", dish="Garudhiya (tuna broth) and mas huni (tuna and coconut)", drink="Raa (palm toddy, from the coconut palm)",
                club="Maziya and New Radiant", landmark="The Old Friday Mosque (Hukuru Miskiy, 1658), built of coral stone", built="Velana International Airport on Hulhulé, and Hulhumalé, a new island built from the lagoon",
                historic="A sultanate for 800 years; independence from British protection in 1965; a republic since 1968", known="Malé, one of the most densely built cities in the world",
                life="Boduberu drumming and dance"),
    "26": dict(known="The atoll round Malé, with the first resorts (1972)", reef="Banana Reef and the Kaafu dive sites", life="Maafushi, where guesthouses opened the islands to visitors in 2009"),
    "01": dict(known="Addu, the southernmost atoll and the second city", built="Gan, a British air base until 1976, now an airport", life="The Addu dialect of Dhivehi"),
    "20": dict(known="Baa, a UNESCO biosphere reserve", reef="Hanifaru Bay, where manta rays gather in their hundreds"),
    "00": dict(known="South Ari", reef="Whale sharks all year round, and resorts with underwater restaurants"),
    "02": dict(known="North Ari", reef="Maaya Thila and the hammerhead sharks of Rasdhoo"),
    "29": dict(known="Fuvahmulah, a single large island and its own atoll", reef="Tiger sharks, seen all year", life="Its freshwater lakes, rare in the Maldives"),
    "23": dict(known="Kulhudhuffushi, the northern city", built="Hanimaadhoo's international airport"),
    "07": dict(known="Haa Alif, the northernmost atoll", historic="Utheemu, birthplace of Sultan Muhammad Thakurufaanu, who drove out the Portuguese (1573)"),
    "28": dict(known="Thinadhoo, the city of the south Huvadhu", life="Fishing for skipjack and yellowfin tuna, by pole and line"),
    "27": dict(known="North Huvadhu", life="Pole-and-line tuna fishing"),
    "05": dict(known="Laamu, with the longest road in the country (the link road)", historic="Ruined Buddhist stupas from before Islam (1153)"),
    "13": dict(known="Raa", built="Ungoofaaru's harbour", life="Boat-building at Alifushi"),
    "03": dict(known="Lhaviyani", built="Felivaru's tuna cannery"),
    "24": dict(known="Shaviyani", life="Coir rope-making from coconut husk"),
    "25": dict(known="Noonu", reef="The atoll's luxury resorts"),
    "08": dict(known="Thaa", life="Fishing villages"),
    "12": dict(known="Meemu", life="Fishing and farming islands"),
    "14": dict(known="Faafu", historic="Nilandhoo's Aasaari Miskiy, one of the oldest mosques"),
    "17": dict(known="Dhaalu", life="Goldsmiths and bronze-casters of Rinbudhoo and Hulhudheli"),
    "04": dict(known="Vaavu, the least populated atoll", reef="The Fotteyo and Miyaru Kandu channels, with grey reef sharks"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Dhivehi"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
