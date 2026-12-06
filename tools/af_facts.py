"""Afghanistan's 34 provinces (Afghanistan_plan.md): the config for tools/build_country.py and the Learning card facts.
Unchanged since 2004. The Taliban have governed since 2021: a plain line on the country card. The Durand Line with
Pakistan: a line on the card, not drawn.
Card fact fields: see tools/at_facts.py; Afghanistan's own three: ethnic (main ethnic group), silk (ancient or Silk Road
site), mountain (mountain range or pass). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/af/wiki/); facts not found are left out.
Shapes: Natural Earth's 34 (current). It files Panjshir under Parwan's code and Daykundi under Uruzgan's, so those two are
told apart by place (NE_FIX); and its codes for Paktia and Paktika are the wrong way round against the names (the shapes
are right), so the parts are named by place.
Names: English with the other spellings (Hilmand, Hirat, Jowzjan, Sar-e Pol...); Pashto and Dari (Arabic script) on the cards.
Populations and areas: the National Statistics and Information Authority's estimates for 2024 (the provinces' table in
"Provinces of Afghanistan"); they add up to 34,195,527. No games 5 and 6 (the provinces have no flags).
"""

A3, A2 = "AFG", "AF"
WINDOW = (57.5, 26.5, 77.0, 41.5)     # Afghanistan and its neighbours, with room for a tall phone screen
DETAIL = (60.4, 29.3, 75.0, 38.5)     # where the high-resolution shoreline (the lakes and rivers) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "NSIA, estimates for 2024", "2024", 34195527
LANDLOCKED = True
FLAGS = "no-flags"
NE_FIX = {("AF-PAR", "Parwan"): lambda r: "PAN" if r.geometry.centroid.x > 69.5 else "PAR",
          ("AF-URU", "Uruzgan"): lambda r: "DAY" if r.geometry.centroid.y > 33.3 else "URU"}
CAP_LL = {"Fayzabad": [70.580, 37.116], "Qala i Naw": [63.132, 34.985], "Pul-e Khumri": [68.708, 35.945], "Mazar-i-Sharif": [67.110, 36.709],
          "Bamyan": [67.827, 34.821], "Nili": [66.143, 33.723], "Farah": [62.117, 32.374], "Maymana": [64.783, 35.917], "Ghazni": [68.420, 33.549],
          "Chaghcharan": [65.250, 34.517], "Lashkar Gah": [64.367, 31.583], "Herat": [62.204, 34.348], "Sheberghan": [65.750, 36.667], "Kabul": [69.178, 34.528],
          "Kandahar": [65.710, 31.613], "Mahmud-i-Raqi": [69.333, 35.017], "Khost": [69.920, 33.339], "Asadabad": [71.150, 34.867], "Kunduz": [68.861, 36.729],
          "Mehtar Lam": [70.200, 34.650], "Pul-i-Alam": [69.017, 33.983], "Jalalabad": [70.449, 34.434], "Zaranj": [61.883, 30.960], "Parun": [70.917, 35.417],
          "Gardez": [69.222, 33.598], "Sharana": [68.733, 33.183], "Bazarak": [69.517, 35.317], "Charikar": [69.169, 35.013], "Aybak": [68.017, 36.267],
          "Sar-e Pol": [65.933, 36.217], "Taloqan": [69.533, 36.733], "Tarinkot": [65.867, 32.633], "Maidan Shar": [68.867, 34.400], "Qalat": [66.900, 32.100]}

K = "Province"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Province", f"Wilayat-e {name}"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "KAB": P("Kabul", "Kabul", 5966395, 4524),
    "BDS": P("Badakhshan", "Fayzabad", 1130535, 44836, capAlt=["Faizabad"]),
    "BDG": P("Badghis", "Qala i Naw", 575212, 20794, capAlt=["Qala-e-Naw", "Qala e Naw"]),
    "BGL": P("Baghlan", "Pul-e Khumri", 1093013, 18255, capAlt=["Pul-i-Khumri", "Puli Khumri"]),
    "BAL": P("Balkh", "Mazar-i-Sharif", 1560365, 16186, capAlt=["Mazar-e Sharif", "Mazar"]),
    "BAM": P("Bamyan", "Bamyan", 531344, 18029, "Bamiyan", capAlt=["Bamiyan"]),
    "DAY": P("Daykundi", "Nili", 553372, 17501, "Daikundi", "Daykondi"),
    "FRA": P("Farah", "Farah", 604420, 49339),
    "FYB": P("Faryab", "Maymana", 1192381, 20798, capAlt=["Meymaneh"]),
    "GHA": P("Ghazni", "Ghazni", 1461703, 22461),
    "GHO": P("Ghor", "Chaghcharan", 833304, 36657, capAlt=["Firozkoh", "Firuzkoh"]),
    "HEL": P("Helmand", "Lashkar Gah", 1552838, 58305, "Hilmand"),
    "HER": P("Herat", "Herat", 2332654, 55869, "Hirat"),
    "JOW": P("Jowzjan", "Sheberghan", 648804, 11293, "Jawzjan", "Juzjan", capAlt=["Shibirghan"]),
    "KAN": P("Kandahar", "Kandahar", 1532662, 54845, "Qandahar"),
    "KAP": P("Kapisa", "Mahmud-i-Raqi", 523201, 1908, capAlt=["Mahmud Raqi"]),
    "KHO": P("Khost", "Khost", 682333, 4235, "Khowst"),
    "KNR": P("Kunar", "Asadabad", 535488, 4926, "Konar"),
    "KDZ": P("Kunduz", "Kunduz", 1233223, 8081, "Kondoz"),
    "LAG": P("Laghman", "Mehtar Lam", 528879, 3978, capAlt=["Mihtarlam"]),
    "LOG": P("Logar", "Pul-i-Alam", 465698, 4568, capAlt=["Pul-e Alam"]),
    "NAN": P("Nangarhar", "Jalalabad", 1840831, 7641),
    "NIM": P("Nimruz", "Zaranj", 197513, 42410, "Nimroz"),
    "NUR": P("Nuristan", "Parun", 175507, 9267),
    "PKA": P("Paktia", "Gardez", 830994, 5583, "Paktya", "Paktiya", notTypo=["Paktika"]),
    "PIA": P("Paktika", "Sharana", 656430, 19516, notTypo=["Paktia"]),
    "PAN": P("Panjshir", "Bazarak", 182054, 3772, "Panjsher"),
    "PAR": P("Parwan", "Charikar", 792273, 5715, "Parvan"),
    "SAM": P("Samangan", "Aybak", 552763, 13438, capAlt=["Samangan"]),
    "SAR": P("Sar-e Pol", "Sar-e Pol", 666737, 16386, "Sari Pul", "Sar-i-Pul"),
    "TAK": P("Takhar", "Taloqan", 1175306, 12459),
    "URU": P("Uruzgan", "Tarinkot", 467659, 11474, "Oruzgan"),
    "WAR": P("Wardak", "Maidan Shar", 707486, 10348, "Maidan Wardak"),
    "ZAB": P("Zabul", "Qalat", 412150, 17472),
}

FACTS = {
    "KAB": dict(local="کابل (Kabul)", demonym="Kabuli", dish="Kabuli palaw (rice with carrots, raisins and lamb) and mantu", drink="Green tea (chai sabz)",
                festival="Nowruz (the Persian new year) and the kite-flying of Kabul", landmark="Babur's Gardens, the Darul Aman Palace and the Kabul Museum",
                historic="Kabul, capital since 1776; Babur, founder of the Mughal Empire, is buried here", known="The capital in its mountain bowl, home of a sixth of Afghans",
                company="Ariana Afghan Airlines and Roshan", ethnic="Tajik, Pashtun and Hazara", silk="Babur's Gardens (Bagh-e Babur)", mountain="The Hindu Kush foothills and the Paghman range"),
    "BAM": dict(landmark="The empty niches of the Buddhas of Bamyan, destroyed in 2001", unesco="Cultural Landscape and Archaeological Remains of the Bamiyan Valley",
                wonder="Band-e Amir National Park's blue lakes", known="The Bamyan Buddhas' niches, Band-e Amir and the Hazarajat highlands", ethnic="Hazara",
                silk="The Bamyan valley, a Buddhist stop on the Silk Road", mountain="The Koh-i-Baba range"),
    "GHO": dict(landmark="The Minaret of Jam (12th century, 65 m)", unesco="Minaret and Archaeological Remains of Jam", known="The Minaret of Jam in a remote gorge, and the Ghurid dynasty",
                ethnic="Tajik (Aimaq)", silk="The Minaret of Jam, from the Ghurids' lost capital Firozkoh", mountain="The Hindu Kush's western ranges (Selseleh-ye Safid Kuh)"),
    "HER": dict(landmark="The Friday Mosque of Herat and the Citadel (Qala Ikhtiyaruddin)", historic="Herat, capital of the Timurid renaissance (15th century)", city="Herat",
                known="Herat, the western city, its blue-tiled mosque and saffron", ethnic="Tajik and Pashtun", silk="Herat, a Silk Road city since antiquity",
                mountain="The Paropamisus (Safed Koh)", drink="Herat saffron"),
    "BAL": dict(landmark="The Blue Mosque of Mazar-i-Sharif (the Shrine of Ali)", historic="Balkh, 'the mother of cities', ancient Bactra", city="Mazar-i-Sharif",
                known="Mazar-i-Sharif, the northern hub, Balkh's ruins and buzkashi", festival="Nowruz at the Blue Mosque (the Jahenda flag-raising)", ethnic="Tajik, Uzbek and Pashtun",
                silk="Balkh (Bactra), crossroads of the Silk Road", mountain="The Amu Darya plain to Uzbekistan"),
    "KAN": dict(landmark="The Shrine of the Cloak of the Prophet Muhammad", historic="Kandahar, founded by Ahmad Shah Durrani as the first capital of modern Afghanistan (1747)", city="Kandahar",
                known="Kandahar, the Pashtun south's heart, its pomegranates and the Taliban's birthplace", dish="Kandahari pomegranates", ethnic="Pashtun",
                silk="Old Kandahar's Achaemenid and Greek past (Alexandria Arachosia)", mountain="The Registan desert to the south"),
    "HEL": dict(river="Helmand", known="The Helmand valley's farms, opium and the British and US campaigns", ethnic="Pashtun and Baloch", silk="Bost (Lashkari Bazar), the Ghaznavid winter capital",
                mountain="The Dasht-e Margo ('Desert of Death')"),
    "BDS": dict(high="Noshaq (7,492 m), Afghanistan's highest, in the Hindu Kush", wonder="The Wakhan Corridor and Lake Shiva", known="Lapis lazuli mines, the Wakhan Corridor to China and the Pamirs",
                ethnic="Tajik (and Wakhi and Kyrgyz in the Wakhan)", silk="The lapis lazuli of Sar-e Sang, traded for 6,000 years", mountain="The Pamirs, the Hindu Kush and the Wakhan Corridor"),
    "PAN": dict(wonder="The Panjshir valley", known="The Panjshir valley, home of Ahmad Shah Massoud and its resistance", person="Ahmad Shah Massoud (commander, born in Panjshir)",
                ethnic="Tajik", mountain="The Hindu Kush and the Anjoman pass", silk="Emeralds of the Panjshir"),
    "PAR": dict(landmark="Bagram's old airbase", known="Charikar, the Salang Pass road and Bagram", ethnic="Tajik and Pashtun",
                silk="Begram, the ancient Kushan city of Kapisi, and its ivories", mountain="The Salang Pass and tunnel through the Hindu Kush"),
    "NAN": dict(known="Jalalabad, oranges and the road to the Khyber Pass", ethnic="Pashtun", silk="Hadda's Gandharan Buddhist monasteries", mountain="The Spin Ghar (Safed Koh) and the Khyber Pass", city="Jalalabad"),
    "KDZ": dict(river="Amu Darya and Kunduz", known="Kunduz, cotton and rice", ethnic="Pashtun, Uzbek and Tajik", silk="Ai-Khanoum (in Takhar), the Greek city nearby", mountain="The northern plains"),
    "TAK": dict(known="Taloqan and the Amu Darya border with Tajikistan", ethnic="Uzbek and Tajik", silk="Ai-Khanoum, a Greco-Bactrian city (3rd century BC)", mountain="The Hindu Kush's northern slopes"),
    "GHA": dict(landmark="Ghazni's minarets and citadel", historic="Ghazni, capital of the Ghaznavid Empire (Mahmud of Ghazni, 11th century)", known="Ghazni, the old Ghaznavid capital",
                ethnic="Pashtun and Hazara", silk="The Ghaznavid minarets", mountain="The Gul Koh range"),
    "NUR": dict(dialect="Nuristani languages (Kati, Waigali...)", known="Forested valleys, once Kafiristan, converted in 1896", ethnic="Nuristani", mountain="The Hindu Kush's eastern valleys"),
    "KNR": dict(river="Kunar", known="The Kunar valley's forests by the Pakistani border", ethnic="Pashtun and Pashai", mountain="The Hindu Kush and the Korengal valley"),
    "KHO": dict(known="Khost and the Pakistani border", ethnic="Pashtun", mountain="The Sulaiman hills"),
    "PKA": dict(known="Gardez and the Zadran tribes' mountains", ethnic="Pashtun", mountain="The Spin Ghar's southern hills"),
    "PIA": dict(known="The southeastern borderland and its tribes", ethnic="Pashtun", mountain="The Sulaiman range"),
    "DAY": dict(known="A Hazara highland province made in 2004 from Uruzgan", ethnic="Hazara", mountain="The central highlands (Hazarajat)", river="Helmand's upper reaches"),
    "URU": dict(known="Tarinkot and the Pashtun south", ethnic="Pashtun and Hazara", mountain="The central highlands' southern edge"),
    "ZAB": dict(known="Qalat and the highway from Kabul to Kandahar", ethnic="Pashtun", mountain="The Tarnak valley"),
    "FYB": dict(known="Maymana and carpets", ethnic="Uzbek and Turkmen", silk="Turkmen carpet-weaving", mountain="The Band-e Turkestan range"),
    "JOW": dict(known="Sheberghan, gas fields and Tillya Tepe's Bactrian gold", ethnic="Uzbek and Turkmen", silk="Tillya Tepe's Bactrian gold hoard", mountain="The northern steppe"),
    "SAR": dict(known="Sar-e Pol, oil fields and the northern hills", ethnic="Uzbek, Hazara and Pashtun", mountain="The Band-e Turkestan range"),
    "SAM": dict(landmark="Takht-e Rostam, a rock-cut Buddhist stupa", known="Aybak and Takht-e Rostam", ethnic="Uzbek and Tajik", silk="Takht-e Rostam (Buddhist, 4th-5th century)", mountain="The Hindu Kush's northern foothills"),
    "BGL": dict(known="Pul-e Khumri, coal and the Salang road's north side", ethnic="Tajik, Pashtun and Hazara", silk="Surkh Kotal, a Kushan temple", mountain="The Hindu Kush"),
    "BDG": dict(known="Qala i Naw and pistachio forests", ethnic="Tajik (Aimaq) and Pashtun", mountain="The Paropamisus range"),
    "FRA": dict(known="Farah and the Iranian border", ethnic="Pashtun and Tajik", silk="Farah's old citadel, said to be Alexander's", mountain="The Sistan basin"),
    "NIM": dict(known="Zaranj, the Iranian border crossing and the Sistan desert", ethnic="Baloch and Pashtun", mountain="The Dasht-e Margo and the Helmand's lakes (Hamun)"),
    "LAG": dict(known="Mehtar Lam and the Laghman valley's rice and oranges", ethnic="Pashtun and Pashai", mountain="The Hindu Kush foothills"),
    "LOG": dict(landmark="Mes Aynak, a Buddhist city over a copper mine", known="Mes Aynak's Buddhist ruins and copper", ethnic="Pashtun and Tajik", silk="Mes Aynak's monasteries", mountain="The Logar valley's hills"),
    "WAR": dict(known="Maidan Shar and the Kabul–Kandahar highway", ethnic="Pashtun and Hazara", mountain="The Paghman and Koh-i-Baba foothills"),
    "KAP": dict(known="The smallest province, Mahmud-i-Raqi", ethnic="Tajik and Pashtun", mountain="The Hindu Kush foothills"),
}
# the Pashto names from Wikidata (by ISO code: Natural Earth's PKA and PIA are the other way round)
import json as _json, pathlib as _pl
_wd = _json.loads((_pl.Path(__file__).resolve().parent / "downloads" / "af" / "wikidata.json").read_text(encoding="utf8"))
for _c, _f in FACTS.items():
    _iso = {"PKA": "PIA", "PIA": "PKA"}.get(_c, _c)
    _ps = _wd.get(f"AF-{_iso}", {}).get("local", {}).get("ps")
    if _ps and "local" not in _f:
        _f["local"] = f"{_ps} ({PARTS[_c]['name']})"
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
