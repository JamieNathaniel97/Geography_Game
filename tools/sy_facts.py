"""Syria's 14 governorates (Syria_plan.md): the config for tools/build_country.py and the Learning card facts.
The Golan Heights (held by Israel since 1967, annexed in 1981; most countries see it as occupied Syrian land) are grey,
untappable, and open their dispute card, drawn as held (as Nepal's Kalapani): Natural Earth's disputed area, cut out of
Quneitra. The fall of the Assad government (December 2024): a plain line on Damascus's card, no areas of control drawn.
Card fact fields: see tools/at_facts.py; Syria's own three: ancient (ancient or Crusader site), nature (river or
mountain), souk (souk, craft or food). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/sy/wiki/); facts not found are left out.
Shapes: geoBoundaries SYR ADM1 (CC BY: credited), the 14; fitted to Natural Earth's outline (FILL_A3).
Names: English, with the other spellings; Arabic on the cards.
Populations: the Central Bureau of Statistics' estimates for mid-2021 (via citypopulation.de; no census since 2004, and the
figures since the war began in 2011 are uncertain); they add up to 22,922,000 (the national
total, 22,923,000, differs by rounding). Areas: the same source (Quneitra without
the Golan). No games 5 and 6 (no flags).
"""

A3, A2 = "SYR", "SY"
WINDOW = (34.6, 31.6, 42.8, 37.6)     # Syria and its neighbours, with room for a tall phone screen
DETAIL = (35.4, 32.2, 42.5, 37.4)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Central Bureau of Statistics, estimates for mid-2021", "2021", 22922000
FLAGS = "no-flags"
CONT = "Asia"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/SYR_ADM1.geojson", name="shapeName", groups={"DI": ["Damascus"], "HL": ["Aleppo"], "RD": ["Rural Damascus"], "HI": ["Homs"],
              "HM": ["Hama"], "LA": ["Lattakia"], "ID": ["Idleb"], "HA": ["Al-Hasakeh"], "DY": ["Deir-ez-Zor"], "TA": ["Tartous"], "RA": ["Ar-Raqqa"],
              "DR": ["Dar'a"], "SU": ["As-Sweida"], "QU": ["Quneitra"]})
DISPUTED = [dict(ne="Golan Heights", grey="T-GOL", name="Golan Heights")]
ISLES = [("DI", (36.29, 33.51), 0.12)]   # a circle for Damascus
CAP_LL = {"Damascus": [36.292, 33.513], "Aleppo": [37.161, 36.202], "Homs": [36.724, 34.731], "Hama": [36.750, 35.133], "Latakia": [35.783, 35.517],
          "Idlib": [36.633, 35.933], "Al-Hasakah": [40.750, 36.483], "Deir ez-Zor": [40.141, 35.336], "Tartus": [35.886, 34.889], "Raqqa": [39.017, 35.950],
          "Daraa": [36.106, 32.618], "As-Suwayda": [36.567, 32.700], "Quneitra": [35.824, 33.126]}

K = "Governorate"


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Governorate"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), local


_P = {
    "HL": P("Aleppo", "Aleppo", 4118000, 18500, "محافظة حلب", "Halab", capAlt=["Halab"]),
    "RD": P("Rif Dimashq", "Damascus", 3372000, 18032, "محافظة ريف دمشق", "Rural Damascus", "Damascus Countryside", "Rif Dimashq Governorate", capAlt=["Dimashq"],
            notTypo=["Damascus"]),
    "HM": P("Hama", "Hama", 2147000, 8883, "محافظة حماة", "Hamah", capAlt=["Hamah"]),
    "DI": P("Damascus", "Damascus", 2103000, 105, "محافظة دمشق", "Dimashq", capAlt=["Dimashq"], kind="Capital city (governorate)"),
    "HA": P("Al-Hasakah", "Al-Hasakah", 1865000, 23334, "محافظة الحسكة", "Hasakah", "Al Hasakah", "Hasakeh", "Al-Hasakeh", capAlt=["Hasakah", "Al Hasakah"]),
    "HI": P("Homs", "Homs", 1790000, 42223, "محافظة حمص", "Hims", capAlt=["Hims"]),
    "LA": P("Latakia", "Latakia", 1346000, 2297, "محافظة اللاذقية", "Lattakia", "Al-Ladhiqiyah", capAlt=["Lattakia", "Al-Ladhiqiyah"]),
    "DY": P("Deir ez-Zor", "Deir ez-Zor", 1267000, 33060, "محافظة دير الزور", "Deir ez Zor", "Deir-ez-Zor", "Dayr az-Zawr", "Deir Ezzor", capAlt=["Deir ez Zor", "Dayr az-Zawr"]),
    "ID": P("Idlib", "Idlib", 1172000, 6097, "محافظة إدلب", "Idleb", capAlt=["Idleb"]),
    "TA": P("Tartus", "Tartus", 1172000, 1892, "محافظة طرطوس", "Tartous", "Tartous Governorate", capAlt=["Tartous", "Tortosa"]),
    "DR": P("Daraa", "Daraa", 966000, 3730, "محافظة درعا", "Dar'a", "Deraa", capAlt=["Dar'a", "Deraa"]),
    "RA": P("Raqqa", "Raqqa", 940000, 19616, "محافظة الرقة", "Ar-Raqqah", "Ar-Raqqa", "Al-Raqqa", capAlt=["Ar-Raqqah", "Al-Raqqa"]),
    "SU": P("As-Suwayda", "As-Suwayda", 540000, 5550, "محافظة السويداء", "Suwayda", "Sweida", "As-Sweida", capAlt=["Suwayda", "Sweida"]),
    "QU": P("Quneitra", "Quneitra", 124000, 685, "محافظة القنيطرة", "Al-Qunaytirah", "Kuneitra", capAlt=["Al-Qunaytirah"],
            capNote="Quneitra (in ruins since 1974; the offices are at Madinat al-Baath)"),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "DI": dict(demonym="Syrian; Damascene", dialect="Levantine (Damascene) Arabic", dish="Kibbeh, fattoush and shawarma", drink="Jallab and Arabic coffee",
               club="Al-Wahda SC and Al-Jaish", landmark="The Umayyad Mosque (715)", historic="The fall of the Assad government in December 2024, after 13 years of civil war",
               unesco="The Ancient City of Damascus", known="Damascus, the capital, one of the oldest continuously inhabited cities",
               souk="The Souq al-Hamidiyya and Damascus brocade"),
    "HL": dict(known="Aleppo, long Syria's largest city and trading centre", ancient="The Citadel of Aleppo", unesco="The Ancient City of Aleppo",
               souk="Aleppo soap (olive and laurel oil) and the covered souks", historic="The battle of Aleppo (2012–2016)", club="Al-Ittihad"),
    "HI": dict(known="Homs, Syria's third city, and the desert east to Palmyra", ancient="Palmyra, the caravan city of Queen Zenobia (UNESCO)",
               unesco="Palmyra and the Krak des Chevaliers", landmark="The Krak des Chevaliers, the great Crusader castle", club="Al-Karamah"),
    "HM": dict(known="Hama and its wooden water wheels (norias) on the Orontes", nature="The Orontes (Asi)", ancient="Apamea's colonnaded street"),
    "LA": dict(known="Latakia, Syria's main port", ancient="Ugarit, where one of the first alphabets was found", nature="The coastal mountains and Kassab",
               landmark="The Citadel of Salah ad-Din (UNESCO, with the Krak)", club="Tishreen and Hutteen"),
    "TA": dict(known="Tartus, the port, and Arwad, Syria's only inhabited island", ancient="The Crusader cathedral of Tortosa and Arwad's walls"),
    "ID": dict(known="Idlib and its olive groves", ancient="The Dead Cities, abandoned Byzantine villages (UNESCO)",
               souk="Olives and olive oil"),
    "RD": dict(known="The countryside around Damascus, from the Ghouta to the Qalamoun mountains", nature="Mount Hermon (2,814 m), on the Lebanese border",
               ancient="Maaloula, a village where Western Aramaic is still spoken", high="Mount Hermon, 2,814 m"),
    "DY": dict(known="Deir ez-Zor and the Euphrates valley in the east", nature="The Euphrates", ancient="Dura-Europos and Mari"),
    "RA": dict(known="Raqqa, on the Euphrates", nature="The Euphrates and Lake Assad, behind the Tabqa Dam", historic="Raqqa, capital of Harun al-Rashid (796–809)"),
    "HA": dict(known="The north-east, its wheat and oil, and the Kurdish towns of Qamishli and Hasakah", nature="The Khabur river"),
    "DR": dict(known="Daraa and the Hauran plain's wheat", ancient="Bosra's Roman theatre (UNESCO)", unesco="The Ancient City of Bosra",
               historic="The protests of March 2011 that began the uprising"),
    "SU": dict(known="As-Suwayda and the black basalt of Jabal al-Arab, home of the Druze", ancient="Shahba (Philippopolis), the Roman emperor Philip's town",
               souk="Grapes and apples of Jabal al-Arab"),
    "QU": dict(known="Quneitra, destroyed in 1974 and left as it was", historic="Most of the governorate's land is in the Golan, held by Israel since 1967"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
