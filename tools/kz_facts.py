"""Kazakhstan's 17 regions (oblystar) and its 3 cities of republican significance (Kazakhstan_plan.md): the config for
tools/build_country.py and the Learning card facts. Card fact fields: see tools/at_facts.py; Kazakhstan's own three:
land (steppe, desert or mountains), mineral (mineral resource), heritage (nomadic heritage or space site). The local
name is the Kazakh name in Cyrillic (Wikidata), on the card; names typed in Latin or Cyrillic count. Written from general
knowledge and the downloaded Wikipedia articles (tools/downloads/kz/wiki/); facts not found are left out.
Shapes: OpenStreetMap's regions (tools/downloads/kz/osm/admin4.geojson, ODbL: "© OpenStreetMap contributors" on the map),
the only source with the 2022 regions (Abai, Jetisu, Ulytau); cut to Natural Earth's outline of Kazakhstan (CLIP_A3:
OpenStreetMap's run out into the Caspian). Baikonur (leased to Russia until 2050) is Natural Earth's own unit, so it's a
grey hole in Kyzylorda Region with the disputes layer's card; Kyzylorda's card mentions it.
Populations: the Bureau of National Statistics' estimates for 1 January 2026 (via City Population,
tools/downloads/kz/stat/); they add up to the national total, 20,499,822. Areas: the regions' articles. No games 5 and 6
(the regions have emblems, not flags: 6 flags and 18 emblems on Commons).
"""

A3, A2 = "KAZ", "KZ"
CONT = "Asia"
WINDOW = (38.0, 28.0, 97.0, 64.0)     # Kazakhstan, the Caspian and its neighbours, with room for a tall phone screen
DETAIL = (46.4, 40.5, 87.4, 55.5)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Bureau of National Statistics, 1 January 2026", "2026", 20499822
FLAGS = "no-flags"
CLIP_A3 = True
CARVE = True                          # (OpenStreetMap's Akmola, Almaty and Turkistan regions overlap their cities)
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"KZ-{c}"] for c in (
    "10", "11", "15", "19", "23", "27", "31", "33", "35", "39", "43", "47", "55", "59", "61", "62", "63", "71", "75", "79")})
CAP_LL = {"Semey": [80.227, 50.411], "Kokshetau": [69.389, 53.283], "Aktobe": [57.167, 50.283], "Konaev": [77.081, 43.867], "Atyrau": [51.883, 47.117],
          "Oral": [51.367, 51.233], "Taraz": [71.367, 42.900], "Taldykorgan": [78.367, 45.017], "Karaganda": [73.100, 49.833], "Kostanay": [63.633, 53.217],
          "Kyzylorda": [65.509, 44.853], "Aktau": [51.167, 43.650], "Pavlodar": [76.967, 52.300], "Petropavl": [69.150, 54.867], "Turkistan": [68.250, 43.300],
          "Zhezkazgan": [67.714, 47.783], "Oskemen": [82.617, 49.983], "Astana": [71.446, 51.180], "Almaty": [76.946, 43.238], "Shymkent": [69.596, 42.317]}

K = "Region"


def P(short, kk, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=f"{short} Region", names=[short, kk, kk.replace(" облысы", ""), f"{short} Oblast", f"{short} oblysy"] + list(names), capital=cap,
                capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


def C(name, kk, pop, area, *names):
    return dict(name=name, names=[f"{name} city", kk] + list(names), capital=name, capAlt=[kk], pop=pop, area=area, kind="City of republican significance")


PARTS = {
    "10": P("Abai", "Абай облысы", "Semey", 595720, 185500, "Abay", capAlt=["Semei", "Semipalatinsk"]),
    "11": P("Akmola", "Ақмола облысы", "Kokshetau", 789608, 146219, "Aqmola", capAlt=["Kokshetaw", "Kökshetau"]),
    "15": P("Aktobe", "Ақтөбе облысы", "Aktobe", 955970, 300629, "Aqtobe", "Aktöbe", capAlt=["Aqtobe", "Aktöbe"]),
    "19": P("Almaty", "Алматы облысы", "Konaev", 1596532, 105411, capAlt=["Qonayev", "Kunayev", "Qonaev"], notTypo=["Almaty"]),
    "23": P("Atyrau", "Атырау облысы", "Atyrau", 716071, 118631),
    "27": P("West Kazakhstan", "Батыс Қазақстан облысы", "Oral", 695649, 151339, "Batys Qazaqstan", capAlt=["Uralsk"]),
    "31": P("Jambyl", "Жамбыл облысы", "Taraz", 1215656, 144264, "Zhambyl"),
    "33": P("Jetisu", "Жетісу облысы", "Taldykorgan", 687701, 118500, "Zhetisu", "Zhetysu", capAlt=["Taldyqorgan"]),
    "35": P("Karaganda", "Қарағанды облысы", "Karaganda", 1131353, 239046, "Qaragandy", capAlt=["Qaragandy"]),
    "39": P("Kostanay", "Қостанай облысы", "Kostanay", 821473, 196001, "Qostanay", capAlt=["Qostanay"]),
    "43": P("Kyzylorda", "Қызылорда облысы", "Kyzylorda", 846312, 226019, "Qyzylorda", capAlt=["Qyzylorda"]),
    "47": P("Mangystau", "Маңғыстау облысы", "Aktau", 819824, 165642, "Mangghystau", "Mangistau", capAlt=["Aqtau"]),
    "55": P("Pavlodar", "Павлодар облысы", "Pavlodar", 745243, 124800),
    "59": P("North Kazakhstan", "Солтүстік Қазақстан облысы", "Petropavl", 514132, 97993, "Soltustik Qazaqstan", capAlt=["Petropavlovsk"]),
    "61": P("Turkistan", "Түркістан облысы", "Turkistan", 2149205, 117249, "Turkestan", capAlt=["Turkestan"]),
    "62": P("Ulytau", "Ұлытау облысы", "Zhezkazgan", 219049, 188936, capAlt=["Jezkazgan"]),
    "63": P("East Kazakhstan", "Шығыс Қазақстан облысы", "Oskemen", 718995, 97726, "Shygys Qazaqstan", capAlt=["Ust-Kamenogorsk", "Öskemen"]),
    "71": C("Astana", "Астана", 1639176, 810, "Nur-Sultan", "Akmola city", "Tselinograd"),
    "75": C("Almaty", "Алматы", 2348103, 752, "Alma-Ata"),
    "79": C("Shymkent", "Шымкент", 1294050, 1170, "Chimkent"),
}
PARTS["75"]["notTypo"] = ["Almaty Region"]
PARTS["19"]["names"] = [n for n in PARTS["19"]["names"] if n not in ("Almaty", "Алматы")]  # (the city's)

FACTS = {
    "10": dict(local="Абай облысы", known="Semey, Abai Kunanbayev's homeland, and the former Soviet nuclear test site", person="Abai Kunanbayev (poet, born here)",
               landmark="The Polygon memorial to the Semipalatinsk nuclear test site", land="Steppe and the Kazakh Uplands", mineral="Coal and gold",
               heritage="Abai's home and the 456 Soviet nuclear tests (1949–1989)"),
    "11": dict(local="Ақмола облысы", wonder="Burabay (Borovoe) lakes and pine forests", known="Wheat farms and the Burabay resort", land="Steppe and the Burabay hills",
               mineral="Gold and uranium", heritage="The Virgin Lands campaign (1950s)"),
    "15": dict(local="Ақтөбе облысы", known="Oil, chromium and Kazakhstan's largest region", land="Steppe and desert", mineral="Chromium (most of the world's reserves outside South Africa) and oil",
               heritage="The Kazakh Khanate's Junior Zhuz lands"),
    "19": dict(local="Алматы облысы", wonder="Charyn Canyon and the Altyn-Emel park's 'singing dune'", known="Charyn Canyon, Lake Kapchagay and the Tian Shan foothills", high="Khan Tengri (7,010 m), Kazakhstan's highest point",
               land="Mountains (the Tian Shan) and steppe", mineral="", heritage="The Tamgaly petroglyphs", unesco="The Petroglyphs of Tamgaly"),
    "23": dict(local="Атырау облысы", river="Ural (the boundary between Europe and Asia)", known="Oil: the Tengiz and Kashagan fields", company="Tengizchevroil",
               land="Desert and the Caspian lowland, below sea level", mineral="Oil and gas: Tengiz and Kashagan", heritage="Saraychik, a Golden Horde capital"),
    "27": dict(local="Батыс Қазақстан облысы", river="Ural", known="Oral, Karachaganak gas field and the Ural River", company="Karachaganak Petroleum",
               land="Steppe", mineral="Gas (Karachaganak)", heritage="The Bokey Horde (Inner Horde)"),
    "31": dict(local="Жамбыл облысы", landmark="The Aisha Bibi mausoleum", unesco="Silk Roads: the Chang'an–Tianshan corridor (Akyrtas, Kulan)", known="Taraz, one of Kazakhstan's oldest cities",
               land="Steppe, desert and the Tian Shan foothills", mineral="Phosphorite", heritage="Taraz, on the Silk Road for 2,000 years"),
    "33": dict(local="Жетісу облысы", wonder="Lake Balkhash (east) and the Zhetysu Alatau", known="'Seven rivers', orchards and the Chinese border", land="Mountains and steppe",
               heritage="Zhetysu (Semirechye), the 'land of seven rivers'"),
    "35": dict(local="Қарағанды облысы", wonder="Lake Balkhash and the Karkaraly mountains", known="Coal mining and the Karlag Gulag camps", company="ArcelorMittal Temirtau (now Qarmet)",
               land="Steppe and the Kazakh Uplands", mineral="Coal and copper (Balkhash)", heritage="Karlag, a vast Soviet labour camp"),
    "39": dict(local="Қостанай облысы", known="Wheat, iron ore and the Turgai steppe", land="Steppe", mineral="Iron ore (Sokolov-Sarbai)", heritage="The Virgin Lands campaign"),
    "43": dict(local="Қызылорда облысы", river="Syr Darya", wonder="The Aral Sea's northern part, recovering since the Kokaral dam",
               known="The Syr Darya, rice and the Baikonur Cosmodrome (leased to Russia)", land="Desert", mineral="Oil",
               heritage="Baikonur Cosmodrome: Sputnik (1957) and Yuri Gagarin (1961) launched from here"),
    "47": dict(local="Маңғыстау облысы", wonder="The Bozzhyra canyons and the Ustyurt plateau", known="Aktau on the Caspian, oil and underground mosques",
               land="Desert and the Ustyurt plateau", mineral="Oil and uranium", heritage="The underground mosques of Beket-Ata"),
    "55": dict(local="Павлодар облысы", river="Irtysh", wonder="Bayanaul National Park", known="Aluminium, coal (Ekibastuz) and the Irtysh", company="Aluminium of Kazakhstan",
               land="Steppe", mineral="Coal (Ekibastuz, one of the world's largest open-pit mines) and aluminium"),
    "59": dict(local="Солтүстік Қазақстан облысы", known="Wheat, lakes and the Russian border", land="Forest-steppe with many lakes", mineral="", heritage="The Botai culture, the first horse domestication (5,500 years ago)"),
    "61": dict(local="Түркістан облысы", landmark="The Mausoleum of Khoja Ahmed Yasawi", unesco="The Mausoleum of Khoja Ahmed Yasawi and the Western Tien-Shan",
               known="Turkistan's mausoleum, Otrar and cotton", land="Desert and the Tian Shan foothills", heritage="Otrar, a Silk Road city destroyed by Genghis Khan (1219)"),
    "62": dict(local="Ұлытау облысы", known="The Ulytau mountains, the Kazakh 'golden cradle', and Zhezkazgan's copper", land="Steppe and the Ulytau hills",
               mineral="Copper (Zhezkazgan)", heritage="Ulytau, where the khans of the Golden Horde gathered"),
    "63": dict(local="Шығыс Қазақстан облысы", high="Belukha (4,506 m), on the Russian border", wonder="The Altai mountains and Lake Markakol",
               unesco="The Golden Mountains of Altai (shared)", known="The Altai, metals (zinc, lead) and the Irtysh", company="Kazzinc",
               land="Mountains (the Altai)", mineral="Zinc, lead and titanium", heritage="The Berel burial mounds of the Scythians"),
    "71": dict(local="Астана", landmark="The Baiterek tower and Khan Shatyr", known="The capital since 1997, with futuristic buildings on the steppe", club="FC Astana",
               land="Steppe", heritage="Built up as capital since 1997 (Akmola, then Astana, Nur-Sultan 2019–2022)"),
    "75": dict(local="Алматы", dish="Beshbarmak and Almaty apples ('father of apples')", club="FC Kairat", landmark="Medeu skating rink and Kok Tobe",
               wonder="The Zailiysky Alatau mountains and the Big Almaty Lake", known="The largest city and capital until 1997, under the Tian Shan",
               land="Mountains (the Tian Shan foothills)", heritage="The capital until 1997, and the home of the apple"),
    "79": dict(local="Шымкент", known="Kazakhstan's third city, in the warm south", land="Steppe and the Tian Shan foothills", heritage="An old Silk Road town"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
