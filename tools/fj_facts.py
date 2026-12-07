"""Fiji's 14 provinces and Rotuma (Fiji_plan.md): the config for tools/build_country.py and the Learning card facts.
The 4 divisions (Central, Eastern, Northern, Western) are the region filter (card fact `division`); Rotuma (a dependency, in
the Eastern division) is in an inset; the scattered Lau and Lomaiviti groups get ovals. The 180th meridian runs through Lau,
Cakaudrove and Macuata: the map runs on past it (longitudes up to 181.8°E), centred on 179°E.
Card fact fields: see tools/at_facts.py; Fiji's own three: reef (island, beach or reef), heritage (Fijian or Indo-Fijian
heritage), industry (sugar, tourism or rugby). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/fj/wiki/); facts not found are left out.
Shapes: geoBoundaries FJI ADM2 (CC BY: credited), the 15, joined across the 180th meridian by tools/fj_provinces.py. Natural
Earth has 5 (the old divisions).
Names: English (the Fijian spellings).
Populations: the Fiji Bureau of Statistics, the 2017 census (17 September; via citypopulation.de); they add up to 884,887,
the census total. Areas: measured from the shapes.
Seats: the provincial offices where the sources are clear; Naitasiri, Namosi, Rewa and Tailevu sit out the capitals games.
No games 5 and 6 (no flags).
"""

A3, A2 = "FJI", "FJ"
WINDOW = (176.3, -21.0, 182.2, -15.3)
DETAIL = (176.5, -20.8, 182.0, -15.5)
POP_SOURCE, POP_YEAR, TOTAL = "Fiji Bureau of Statistics, 2017 census", "2017", 884887
FLAGS = "no-flags"
CONT = "Oceania"
DETAIL_LAND = "parts"   # (the shoreline file stops at 180°)
SHAPES = dict(file="provinces.geojson", name="name", groups={
    "C01": ["Naitasiri"], "C02": ["Namosi"], "C03": ["Rewa"], "C04": ["Serua"], "C05": ["Tailevu"], "E01": ["Kadavu"], "E02": ["Lau"], "E03": ["Lomaiviti"],
    "N01": ["Bua"], "N02": ["Cakaudrove"], "N03": ["Macuata"], "W01": ["Ba"], "W02": ["Nadroga-Navosa"], "W03": ["Ra"], "R": ["Rotuma"]})
INSETS = [dict(codes=["R"], box=(176.95, -12.58, 177.2, -12.42), scale=2.5, to=(177.3, -15.95), part_box=True, pad=0.12)]
ISLES = [("E02", (180.95, -17.35), 0.45, 0.4), ("E02", (181.2, -18.25), 0.3, 0.3), ("E02", (181.3, -19.2), 0.42, 0.5), ("E02", (181.35, -20.65), 0.13, 0.13),
         ("E03", (179.05, -17.75), 0.3, 0.42)]
CAP_LL = {"Ba": [177.670, -17.533], "Nabouwalu": [178.700, -16.990], "Savusavu": [179.340, -16.780], "Vunisea": [178.160, -19.050], "Tubou": [181.167, -18.224],
          "Levuka": [178.830, -17.680], "Labasa": [179.390, -16.430], "Sigatoka": [177.514, -18.140], "Rakiraki": [178.150, -17.380], "Navua": [178.170, -18.220],
          "Ahau": [177.070, -12.500]}

K = "Province"
CE, EA, NO, WE = "Central", "Eastern", "Northern", "Western"


def P(name, seat, pop, area, division, *names, capAlt=(), kind=K, **kw):
    return dict(name=name, names=[f"{name} Province"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, kind=kind, **kw), division


_P = {
    "W01": P("Ba", "Ba", 247685, 3216, WE),
    "C01": P("Naitasiri", "", 177771, 1668, CE),
    "C03": P("Rewa", "", 108074, 342, CE),
    "N03": P("Macuata", "Labasa", 65978, 2282, NO),
    "C05": P("Tailevu", "", 64544, 1125, CE),
    "W02": P("Nadroga-Navosa", "Sigatoka", 58940, 2672, WE, "Nadroga Navosa", "Nadroga"),
    "N02": P("Cakaudrove", "Savusavu", 50447, 3247, NO),
    "W03": P("Ra", "Rakiraki", 30416, 1396, WE),
    "C04": P("Serua", "Navua", 20010, 847, CE),
    "E03": P("Lomaiviti", "Levuka", 15657, 486, EA),
    "N01": P("Bua", "Nabouwalu", 15489, 1605, NO),
    "E01": P("Kadavu", "Vunisea", 10869, 860, EA),
    "E02": P("Lau", "Tubou", 9539, 500, EA, "Lau Islands", "Lau Group"),
    "C02": P("Namosi", "", 7885, 608, CE),
    "R": P("Rotuma", "Ahau", 1583, 44, EA, kind="Dependency"),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "C03": dict(demonym="Fijian", dialect="English, Fijian and Fiji Hindi (all official)", dish="Kokoda (raw fish in coconut milk) and lovo, the earth-oven feast", drink="Kava (yaqona) and Fiji Bitter",
                club="Rewa FC", landmark="Suva's Fiji Museum and the Parliament", historic="Ceded to Britain in 1874; independent since 1970; coups in 1987, 2000 and 2006",
                known="Suva, the capital, the largest city in the South Pacific islands", industry="The Fiji national rugby sevens team, Olympic champions in 2016 and 2021"),
    "W01": dict(known="Lautoka, Nadi and the dry west of Viti Levu", industry="Sugar mills of Lautoka and Ba, and Nadi International Airport", reef="The Yasawa and Mamanuca islands' resorts"),
    "N03": dict(known="Labasa on Vanua Levu", heritage="The Indo-Fijian sugar towns", industry="The Labasa sugar mill"),
    "N02": dict(known="Savusavu and Taveuni, the 'Garden Island'", reef="The Rainbow Reef and the Great White Wall, famous dives", heritage="The 180th meridian crosses Taveuni"),
    "E03": dict(known="Levuka on Ovalau, the old capital", unesco="Levuka Historical Port Town", heritage="Levuka, where the Deed of Cession was signed (1874)"),
    "E02": dict(known="The Lau islands, the far east", heritage="The Tongan influence of the Lau chiefs, and Lakeba", reef="Vanua Balavu's Bay of Islands"),
    "W02": dict(known="Sigatoka and the Coral Coast", heritage="The Sigatoka Sand Dunes, with ancient Lapita pottery", reef="The Coral Coast resorts"),
    "C01": dict(known="Nausori and the interior of Viti Levu", reef="The Wainimala and Wainibuka rivers"),
    "C05": dict(known="The east of Viti Levu", heritage="Bau island, seat of the Vunivalu of Bau, the most powerful chiefs"),
    "W03": dict(known="Rakiraki in the north of Viti Levu", heritage="The Nakauvadra range, the legendary home of Degei, the serpent god", reef="Nananu-i-Ra island"),
    "C04": dict(known="Navua and Pacific Harbour", reef="Beqa Lagoon's shark dive", heritage="The firewalkers of Beqa"),
    "N01": dict(known="Nabouwalu on Vanua Levu", reef="Yadua Taba, home of the crested iguana"),
    "E01": dict(known="Vunisea on Kadavu", reef="The Great Astrolabe Reef"),
    "C02": dict(known="The mountains of Namosi", reef="The Upper Navua gorge"),
    "R": dict(known="Ahau on Rotuma, a Polynesian island 465 km north", heritage="Rotuman language and culture, unlike Fiji's"),
}
for _c, _f in FACTS.items():
    _f["division"] = _P[_c][1]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
