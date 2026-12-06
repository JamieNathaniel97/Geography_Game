"""Kyrgyzstan's 7 regions and the cities of Bishkek and Osh (Kyrgyzstan_plan.md): the config for tools/build_country.py and
the Learning card facts. The enclaves inside Kyrgyzstan (Uzbekistan's Sokh and Shakhimardan, Tajikistan's Vorukh) aren't
parts: they are their own countries' grey land.
Card fact fields: see tools/at_facts.py; Kyrgyzstan's own three: lake (lake or mountain), nomad (nomadic tradition), silk
(Silk Road heritage). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/kg/wiki/);
facts not found are left out.
Shapes: OpenStreetMap's 9 (osm/admin4.geojson, fetched at build time; ODbL: credited), the only source with both cities;
fitted to Natural Earth's outline (FILL_A3), which leaves the enclaves to their countries.
Names: English, the other transliterations (Chui, Ysyk-Köl, Jalal-Abad...) and Kyrgyz Cyrillic.
Populations: the National Statistical Committee, 1 January 2025 (via Wikidata); they add up to 7,281,800. Areas: the
regions' articles. Games 5 and 6 use the flags (all 9 on Commons).
"""

A3, A2 = "KGZ", "KG"
WINDOW = (66.0, 34.5, 83.0, 46.5)     # Kyrgyzstan and its neighbours, with room for a tall phone screen
DETAIL = (69.2, 39.1, 80.3, 43.3)     # where the high-resolution shoreline (Issyk-Kul, Song-Kul, Toktogul) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "National Statistical Committee, 1 January 2025 (via Wikidata)", "2025", 7281800
LANDLOCKED = True
FLAGS = "flags"
FILL_A3 = True
CARVE = True   # (OpenStreetMap's Chüy and Osh regions have no holes for Bishkek and Osh: the cities are cut out of them)
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"KG-{c}"] for c in ["B", "C", "GB", "GO", "J", "N", "O", "T", "Y"]})
CAP_LL = {"Batken": [70.819, 40.063], "Bishkek": [74.590, 42.875], "Osh": [72.798, 40.528], "Jalal-Abad": [72.993, 40.933], "Naryn": [75.991, 41.429],
          "Talas": [72.243, 42.522], "Karakol": [78.394, 42.491]}

K = "Region"


def P(name, cyr, seat, pop, area, *names, capAlt=(), **kw):
    short = name.replace(" Region", "")
    return dict(name=name, names=[short, cyr, cyr.replace(" облусу", ""), f"{short} Oblast"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "GB": dict(name="Bishkek", names=["Бишкек", "Frunze", "Bishkek City"], capital="Bishkek", capAlt=["Бишкек", "Frunze"], pop=1191000, area=127, kind="City (the capital)",
               notTypo=["Chüy Region"]),
    "GO": dict(name="Osh", names=["Ош", "Osh City"], capital="Osh", capAlt=["Ош"], pop=375400, area=182, kind="City of republican significance", notTypo=["Osh Region"]),
    "C": dict(name="Chüy Region", names=["Chüy", "Chui Region", "Chuy Region", "Chui", "Chuy", "Чүй облусу", "Чүй"], capital="Bishkek",
              capNote="Bishkek (its offices are in the capital, which isn't part of the region)", pop=1102100, area=20200, kind=K),
    "O": dict(name="Osh Region", names=["Ош облусу", "Osh Oblast"], capital="Osh", capNote="Osh (its offices are in Osh city, a separate part)",
              pop=1514900, area=29200, kind=K, notTypo=["Osh"]),
    "B": P("Batken Region", "Баткен облусу", "Batken", 594700, 17048),
    "J": P("Jalal-Abad Region", "Жалал-Абад облусу", "Jalal-Abad", 1358500, 33700, "Jalalabad", "Djalal-Abad", capAlt=["Jalalabad", "Жалал-Абад"]),
    "N": P("Naryn Region", "Нарын облусу", "Naryn", 314900, 45200),
    "T": P("Talas Region", "Талас облусу", "Talas", 280500, 11400),
    "Y": P("Issyk-Kul Region", "Ысык-Көл облусу", "Karakol", 549800, 43100, "Ysyk-Köl", "Issyk Kul", "Ysyk-Kol"),
}

FACTS = {
    "GB": dict(local="Бишкек (Bishkek)", demonym="Bishkeker", dish="Beshbarmak (noodles with boiled meat) and plov", drink="Kymyz (fermented mare's milk) and Maksym",
               club="FC Dordoi Bishkek and Alga", landmark="Ala-Too Square, the Manas statue and Osh Bazaar", historic="Pishpek, a Kokand fortress (1825); Frunze in Soviet times (1926-1991)",
               known="The capital, leafy and Soviet-planned, under the Kyrgyz Ala-Too range", company="Kyrgyz Telecom and Optima Bank", lake="The Ala-Archa gorge just south",
               nomad="The Manas epic (UNESCO intangible heritage) and the Kyrgyz National Philharmonic", silk="The Dordoi bazaar, Central Asia's great trading market"),
    "GO": dict(local="Ош (Osh)", landmark="Sulaiman-Too, a sacred mountain in the city", unesco="Sulaiman-Too Sacred Mountain", historic="Osh, over 3,000 years old, a Silk Road town of the Fergana Valley",
               known="Osh, the 'southern capital', its bazaar and Sulaiman-Too", dialect="Uzbek, spoken by many", club="Alay Osh", lake="Sulaiman-Too",
               silk="The Jayma bazaar, on the Silk Road for 2,000 years"),
    "C": dict(local="Чүй облусу (Chüy)", wonder="Ala Archa National Park", landmark="The Burana Tower, a 9th-11th-century minaret", unesco="Silk Roads: the Chang'an-Tianshan Corridor (Burana, Ak-Beshim, Krasnaya Rechka)",
              historic="Balasagun, capital of the Kara-Khanids", known="The farmland round the capital, Burana Tower and Ala Archa", lake="Ala Archa's peaks and glaciers",
              silk="The Burana Tower and Suyab (Ak-Beshim), Silk Road cities"),
    "O": dict(local="Ош облусу (Osh)", high="Lenin Peak (7,134 m) on the Tajik border", wonder="The Alay valley and Lenin Peak", known="The Fergana Valley's south, cotton and the Alay mountains",
              dialect="Uzbek, spoken by many", lake="Lenin Peak (Ibn Sina Peak)", nomad="Yaks and yurts in the Alay valley", silk="The road over the Taldyk pass to Kashgar"),
    "B": dict(local="Баткен облусу (Batken)", known="The south-west, with the enclaves of Uzbekistan and Tajikistan and apricot orchards", lake="The Turkestan range",
              silk="The Fergana Valley's southern road", nomad="Herders in the Turkestan range"),
    "J": dict(local="Жалал-Абад облусу (Jalal-Abad)", wonder="Arslanbob's walnut forest, the world's largest", landmark="Sary-Chelek lake and reserve",
              known="Arslanbob's walnuts, Sary-Chelek and the Toktogul reservoir", company="Toktogul hydroelectric station", lake="Sary-Chelek and the Toktogul reservoir",
              nomad="Walnut harvest camps in Arslanbob", silk="The Fergana Valley's northern road"),
    "N": dict(local="Нарын облусу (Naryn)", landmark="Tash Rabat, a 15th-century stone caravanserai", known="Song-Kul's summer pastures, Tash Rabat and the road to China (Torugart)",
              lake="Song-Kul, a high mountain lake (3,016 m)", nomad="Yurt camps on Song-Kul's summer pastures", silk="Tash Rabat caravanserai on the route to Kashgar"),
    "T": dict(local="Талас облусу (Talas)", landmark="The Manas Ordo complex, the legendary hero's mausoleum", historic="The Battle of Talas (751), where Arab and Chinese armies met",
              known="Manas's homeland in legend, and beans", lake="The Talas Ala-Too range", nomad="The Manas epic", silk="The Battle of Talas (751) on the Silk Road"),
    "Y": dict(local="Ысык-Көл облусу (Ysyk-Köl)", wonder="Issyk-Kul, the world's second-largest mountain lake, which never freezes", landmark="Jeti-Ögüz's red rocks and Karakol's wooden mosque",
              high="Jengish Chokusu (Pobeda Peak, 7,439 m), Kyrgyzstan's highest", known="Issyk-Kul's beaches, the World Nomad Games and Karakol", festival="The World Nomad Games (Cholpon-Ata)",
              company="Kumtor gold mine", lake="Issyk-Kul", nomad="Eagle hunting (berkutchi) and kok-boru at the World Nomad Games", silk="The Cholpon-Ata petroglyphs and Issyk-Kul's Silk Road towns"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
