"""Israel's 6 districts (Israel_plan.md): the config for tools/build_country.py and the Learning card facts.
Within the 1949 armistice lines (the Green Line). The West Bank and Gaza (Natural Earth's disputed areas; Palestine's land on
the world map) and the Golan Heights (held by Israel since 1967; Natural Earth files it in the Northern District: cut out)
are grey, untappable, and open their dispute cards; the Shebaa Farms too (a speck, cut out of the Northern District).
East Jerusalem (annexed in 1980, not recognised by most countries) stays in the Jerusalem District with its edge dotted and
a line on the card.
Card fact fields: see tools/at_facts.py; Israel's own three: holy (holy or historic site), sea (sea, lake or desert), tech
(tech or industry hub). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/il/wiki/);
facts not found are left out.
Shapes: Natural Earth's 6 (public domain; geoBoundaries' ISR ADM1 agrees).
Names: English, with the Hebrew transliterations; Hebrew and Arabic on the cards.
Populations: the Central Bureau of Statistics, the end of 2024 (Regional Statistics, as listed in "Districts of Israel"); the
Northern District less the Golan subdistrict (57,611), which is drawn grey; Jerusalem's counts East Jerusalem. They add up
to 9,408,097 (the Israeli settlements in the West Bank, 514,496, are in no district). Areas: the CBS's (the Northern District
less the Golan subdistrict's 1,154 km²). No games 5 and 6 (no flags).
"""

A3, A2 = "ISR", "IL"
WINDOW = (33.6, 29.3, 36.6, 33.5)     # Israel and its neighbours, with room for a tall phone screen
DETAIL = (34.2, 29.4, 35.9, 33.4)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Central Bureau of Statistics, end of 2024", "2024", 9408097
FLAGS = "no-flags"
CONT = "Asia"
DISPUTED = [dict(ne="West Bank", grey="T-WBK", name="West Bank"), dict(ne="Gaza", grey="T-GAZ", name="Gaza Strip"),
            dict(ne="Golan Heights", grey="T-GOL", name="Golan Heights", cut=True), dict(ne="Shebaa Farms", grey="T-SHB", name="Shebaa Farms", cut=True),
            dict(ne="East Jerusalem", join="JM")]
CAP_LL = {"Jerusalem": [35.217, 31.783], "Nof HaGalil": [35.322, 32.708], "Haifa": [34.990, 32.794], "Ramla": [34.867, 31.929], "Tel Aviv": [34.782, 32.085],
          "Beersheba": [34.791, 31.252]}

K = "District"


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} District"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), local


_P = {
    "M": P("Central", "Ramla", 2409464, 1294, "מחוז המרכז · المنطقة الوسطى", "HaMerkaz", "Central District", "Center"),
    "TA": P("Tel Aviv", "Tel Aviv", 1539096, 172, "מחוז תל אביב · منطقة تل أبيب", "Tel Aviv-Yafo", capAlt=["Tel Aviv-Yafo", "Tel Aviv-Jaffa"]),
    "Z": P("Northern", "Nof HaGalil", 1524089, 3319, "מחוז הצפון · المنطقة الشمالية", "HaZafon", "North", "Northern District", capAlt=["Nazareth Illit", "Upper Nazareth"]),
    "D": P("Southern", "Beersheba", 1444259, 14185, "מחוז הדרום · المنطقة الجنوبية", "HaDarom", "South", "Southern District", capAlt=["Be'er Sheva", "Beer Sheva"]),
    "JM": P("Jerusalem", "Jerusalem", 1331595, 653, "מחוז ירושלים · منطقة القدس", "Yerushalayim", capAlt=["Yerushalayim", "Al-Quds"]),
    "HA": P("Haifa", "Haifa", 1159594, 866, "מחוז חיפה · منطقة حيفا", "Hefa", capAlt=["Hefa"]),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "JM": dict(demonym="Israeli; Jerusalemite", dialect="Hebrew and Arabic", dish="Hummus, falafel and shakshuka", drink="Israeli wine and fresh-squeezed juice",
               club="Beitar Jerusalem and Hapoel Jerusalem", landmark="The Knesset and the Israel Museum",
               holy="The Old City: the Western Wall, the Church of the Holy Sepulchre and the Dome of the Rock (UNESCO)", unesco="The Old City of Jerusalem and its walls",
               historic="East Jerusalem, taken in 1967 and annexed in 1980; most countries don't recognise the annexation",
               known="Jerusalem, which Israel calls its capital (most embassies are in Tel Aviv)"),
    "TA": dict(known="Tel Aviv, the business and nightlife centre, and old Jaffa", landmark="The White City's Bauhaus buildings (UNESCO)", unesco="The White City of Tel Aviv",
               tech="'Silicon Wadi', Israel's start-up and tech hub", club="Maccabi Tel Aviv and Hapoel Tel Aviv", historic="Jaffa's ancient port"),
    "HA": dict(known="Haifa, the port, and the slopes of Mount Carmel", holy="The Bahá'í World Centre and its terraced gardens (UNESCO)",
               unesco="The Bahá'í holy places in Haifa and Western Galilee", tech="The Technion and the Matam tech park", historic="Caesarea's Roman harbour"),
    "Z": dict(known="Galilee, Nazareth and Tiberias", holy="Nazareth's Basilica of the Annunciation and the shrines around the Sea of Galilee",
              sea="The Sea of Galilee (Lake Kinneret)", river="The Jordan", historic="Acre's Crusader city (UNESCO) and Safed, a centre of Kabbalah",
              unesco="The Old City of Acre"),
    "M": dict(known="The coastal plain's towns, from Netanya to Rishon LeZion and Rehovot", tech="The Weizmann Institute in Rehovot and Ben Gurion Airport",
              historic="Ramla, founded by the Umayyads (8th century), the district's seat"),
    "D": dict(known="The Negev desert, Beersheba and Eilat on the Red Sea", sea="The Dead Sea, the lowest point on land (about 430 m below sea level), and the Negev",
              holy="Masada, Herod's fortress above the Dead Sea (UNESCO)", unesco="Masada", wonder="The Ramon Crater (Makhtesh Ramon)",
              tech="The Dead Sea Works (potash) and Beersheba's cyber park"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Hebrew and Arabic"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
