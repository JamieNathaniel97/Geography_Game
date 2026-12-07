"""Lebanon's 9 governorates (Lebanon_plan.md): the config for tools/build_country.py and the Learning card facts.
Akkar and Baalbek-Hermel (law of 2003, governors since 2014) and Keserwan-Jbeil (law of 2017, governor since 2020) are
counted. The Shebaa Farms (held by Israel, claimed by Lebanon; the UN treats them as Syrian) are grey, untappable, and
open their dispute card, drawn as held (as Nepal's Kalapani): Natural Earth's disputed area.
Card fact fields: see tools/at_facts.py; Lebanon's own three: ancient (ancient site), cedar (mountain, cedar or grotto),
faith (religious communities, as a plain list where well sourced). Written from general knowledge and the downloaded
Wikipedia articles (tools/downloads/lb/wiki/); facts not found are left out.
Shapes: geoBoundaries LBN ADM1 (public domain), the 9; fitted to Natural Earth's outline (FILL_A3).
Names: English, with the French and other spellings; Arabic on the cards.
Populations: no census since 1932. The Ministry of Public Health's estimates for the end of 2017 (via citypopulation.de;
they count the registered Syrian refugees, not the Palestinian camps); Keserwan-Jbeil is its two districts (Keserwan and
Jbeil), taken out of Mount Lebanon. They add up to 5,416,225. Areas: measured from the shapes (km², rounded).
No games 5 and 6 (no flags).
"""

A3, A2 = "LBN", "LB"
WINDOW = (34.6, 32.7, 37.0, 34.95)    # Lebanon and its neighbours, with room for a tall phone screen
DETAIL = (35.0, 33.0, 36.7, 34.75)    # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Ministry of Public Health, estimates for the end of 2017", "2017", 5416225
FLAGS = "no-flags"
CONT = "Asia"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/LBN_ADM1.geojson", name="shapeName", groups={"AK": ["Aakkâr"], "BH": ["Baalbek-Hermel"], "BA": ["Beyrouth"], "BI": ["Béqaa"],
              "KJ": ["Keserwan-Jbeil"], "JL": ["Mont-Liban"], "NA": ["Nabatîyé"], "AS": ["Liban-Nord"], "JA": ["Liban-Sud"]})
DISPUTED = [dict(ne="Shebaa Farms", grey="T-SHB", name="Shebaa Farms")]
ISLES = [("BA", (35.505, 33.885), 0.05)]   # a circle for Beirut
CAP_LL = {"Halba": [36.080, 34.543], "Baalbek": [36.211, 34.006], "Beirut": [35.502, 33.894], "Zahlé": [35.902, 33.847], "Jounieh": [35.617, 33.981],
          "Baabda": [35.544, 33.834], "Nabatieh": [35.484, 33.378], "Tripoli": [35.849, 34.437], "Sidon": [35.371, 33.563]}

K = "Governorate"


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Governorate"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), local


_P = {
    "JL": P("Mount Lebanon", "Baabda", 1520016, 1203, "محافظة جبل لبنان", "Mont-Liban", "Jabal Lubnan"),
    "AS": P("North", "Tripoli", 790951, 1233, "محافظة الشمال", "North Lebanon", "Liban-Nord", "Ash Shamal", "North Governorate", capAlt=["Trablous", "Tarabulus"]),
    "JA": P("South", "Sidon", 590078, 935, "محافظة الجنوب", "South Lebanon", "Liban-Sud", "Al Janub", "South Governorate", capAlt=["Saida", "Sayda"]),
    "BI": P("Beqaa", "Zahlé", 534342, 1337, "محافظة البقاع", "Bekaa", "Béqaa", "Biqa", capAlt=["Zahle", "Zahleh"]),
    "BH": P("Baalbek-Hermel", "Baalbek", 457932, 2785, "محافظة بعلبك الهرمل", "Baalbek Hermel", "Baalbek-El Hermel", capAlt=["Baalbeck", "Ba'albek"]),
    "BA": P("Beirut", "Beirut", 433249, 22, "محافظة بيروت", "Beyrouth", "Bayrut", capAlt=["Beyrouth"]),
    "AK": P("Akkar", "Halba", 423596, 796, "محافظة عكار", "Aakkar", "Akkâr", capAlt=["Halbā"]),
    "NA": P("Nabatieh", "Nabatieh", 383839, 1107, "محافظة النبطية", "Nabatiyeh", "Nabatîyé", "An Nabatiyah", capAlt=["Nabatiyeh", "Nabatiye"]),
    "KJ": P("Keserwan-Jbeil", "Jounieh", 282222, 759, "محافظة كسروان جبيل", "Keserwan Jbeil", "Kesrouane-Jbeil", "Keserwan-Byblos", capAlt=["Juniyah", "Junieh"]),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "BA": dict(demonym="Lebanese; Beiruti", dialect="Lebanese Arabic; French and English widely spoken", dish="Kibbeh, tabbouleh and the mezze table",
               drink="Arak (aniseed spirit) and Lebanese wine", club="Nejmeh SC and Al Ansar", landmark="The Mohammad Al-Amin Mosque and Martyrs' Square",
               historic="The port explosion of 4 August 2020, which killed more than 200 people", known="Beirut, the capital, and its Corniche and Pigeon Rocks",
               company="Middle East Airlines", faith="Sunni and Shia Muslims, Maronite, Greek Orthodox, Armenian and other Christians, and Druze"),
    "JL": dict(known="The mountains above Beirut, the Chouf and Baabda, seat of the presidential palace", landmark="Beiteddine Palace (19th century) in the Chouf",
               cedar="The Chouf Cedar Reserve, the largest of Lebanon's cedar forests", faith="The heartland of the Maronites and the Druze",
               historic="Deir el Qamar, seat of the emirs of Mount Lebanon"),
    "KJ": dict(known="Jounieh's bay and the mountains of Keserwan", ancient="Byblos (Jbeil), one of the oldest continuously inhabited cities, a UNESCO site",
               cedar="Jeita Grotto, limestone caves with an underground river", landmark="Our Lady of Lebanon at Harissa, above Jounieh's bay",
               unesco="Byblos"),
    "AS": dict(known="Tripoli, Lebanon's second city, and its Mamluk old town", historic="The Citadel of Raymond de Saint-Gilles (Crusader, 12th century)",
               cedar="The Cedars of God at Bsharri, and the Qadisha Valley's monasteries (UNESCO)", unesco="The Qadisha Valley and the Cedars of God",
               person="Khalil Gibran, born in Bsharri", dish="Tripoli's sweets (halawet el jibn)"),
    "JA": dict(known="Sidon and Tyre, the ancient Phoenician ports", ancient="Tyre's Roman hippodrome and colonnaded streets (UNESCO)",
               historic="The Sea Castle of Sidon (Crusader, 13th century)", unesco="Tyre"),
    "BI": dict(known="Zahlé and the Beqaa valley's farms and vineyards", drink="The Beqaa's wines (Ksara, Kefraya)",
               ancient="Anjar, an Umayyad town of the 8th century (UNESCO)", unesco="Anjar"),
    "BH": dict(known="Baalbek and Hermel in the northern Beqaa", ancient="Baalbek's Roman temples of Jupiter and Bacchus (UNESCO)",
               unesco="Baalbek", river="The Orontes (Asi) rises near Hermel"),
    "NA": dict(known="Nabatieh and the hills of Jabal Amel", historic="Beaufort Castle (Qalaat al-Shaqif), Crusader, above the Litani",
               river="The Litani"),
    "AK": dict(known="The farming plain and hills of the far north", cedar="The Qammouaa forest and its cedars and firs"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
