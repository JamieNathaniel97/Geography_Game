"""Mauritania's 15 regions (Mauritania_plan.md): the config for tools/build_country.py and the Learning card facts. The 12
old regions and Nouakchott's three (split in 2014). Western Sahara is outside the country (on the disputes layer, grey on
Morocco's map).
Card fact fields: see tools/at_facts.py; Mauritania's own three: caravan (desert town or caravan heritage), group (main
group), coast (fishing, iron ore or the coast). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/mr/wiki/); facts not found are left out.
Shapes: OpenStreetMap's 15 (osm/admin4.geojson, ODbL: credited); fitted to Natural Earth's outline (FILL_A3). geoBoundaries'
regions are CC BY-SA (not used).
Names: English and French spellings (Hodh Ech Chargui / Hodh El Chargui, Guidimaka / Guidimakha...); Arabic on the cards.
Populations and areas: ANSADE, the 2023 census (the table in "Regions of Mauritania"; Tagant's from it, missing in Wikidata);
they add up to 4,927,532. No games 5 and 6 (the regions have no flags).
"""

A3, A2 = "MRT", "MR"
WINDOW = (-19.5, 13.0, -3.0, 28.5)    # Mauritania and its neighbours, with room for a tall phone screen
DETAIL = (-17.2, 14.6, -4.7, 27.4)    # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "ANSADE, 2023 census (by region)", "2023", 4927532
FLAGS = "no-flags"
FILL_A3 = True
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"MR-{c}"] for c in
              ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "13", "14", "15"]})
CAP_LL = {"Néma": [-7.250, 16.617], "Ayoun el Atrous": [-9.617, 16.667], "Kiffa": [-11.400, 16.617], "Kaédi": [-13.500, 16.150], "Aleg": [-13.917, 17.050],
          "Rosso": [-15.800, 16.500], "Atar": [-13.050, 20.517], "Nouadhibou": [-17.030, 20.930], "Tidjikja": [-11.417, 18.550], "Sélibaby": [-12.183, 15.150],
          "Zouérat": [-12.467, 22.733], "Akjoujt": [-14.383, 19.750], "Tevragh Zeina": [-15.990, 18.105], "Dar Naim": [-15.930, 18.115], "Arafat": [-15.955, 18.045]}

K = "Region"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Region"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


NKC = ["Nouakchott-Ouest", "Nouakchott-Nord", "Nouakchott-Sud"]
PARTS = {
    "01": P("Hodh Ech Chargui", "Néma", 625643, 182700, "Hodh El Chargui", "Hodh Ech Chargi", notTypo=["Hodh El Gharbi"]),
    "02": P("Hodh El Gharbi", "Ayoun el Atrous", 403091, 53400, "Hodh el Gharbi", capAlt=["Aioun", "Ayoun"], notTypo=["Hodh Ech Chargui"]),
    "03": P("Assaba", "Kiffa", 451804, 36600),
    "04": P("Gorgol", "Kaédi", 442490, 13600, capAlt=["Kaedi"]),
    "05": P("Brakna", "Aleg", 391310, 33000),
    "06": P("Trarza", "Rosso", 323903, 67800),
    "07": P("Adrar", "Atar", 71623, 235000),
    "08": P("Dakhlet Nouadhibou", "Nouadhibou", 184459, 23090, "Nouadhibou"),
    "09": P("Tagant", "Tidjikja", 114760, 98340, capAlt=["Tidjika"]),
    "10": P("Guidimaka", "Sélibaby", 363075, 10300, "Guidimakha", capAlt=["Selibaby"]),
    "11": P("Tiris Zemmour", "Zouérat", 79129, 252900, "Tiris Zemour", capAlt=["Zouerat", "Zouérate"]),
    "12": P("Inchiri", "Akjoujt", 29484, 46800),
    "13": P("Nouakchott-Ouest", "Tevragh Zeina", 204881, 146, "Nouakchott Ouest", "Nouakchott West", "West Nouakchott", capAlt=["Tevragh-Zeina"], notTypo=NKC[1:]),
    "14": P("Nouakchott-Nord", "Dar Naim", 614465, 306, "Nouakchott Nord", "Nouakchott North", "North Nouakchott", capAlt=["Dar-Naim", "Dar Naïm"], notTypo=[NKC[0], NKC[2]]),
    "15": P("Nouakchott-Sud", "Arafat", 627415, 252, "Nouakchott Sud", "Nouakchott South", "South Nouakchott", notTypo=NKC[:2]),
}

KSOUR = "Ancient Ksour of Ouadane, Chinguetti, Tichitt and Oualata"
MOORS = "Moors (Beidane and Haratine), speaking Hassaniya Arabic"
FACTS = {
    "13": dict(local="نواكشوط الغربية", demonym="Mauritanian", dialect="Hassaniya Arabic; Pulaar, Soninke and Wolof; French", dish="Thieboudienne (fish and rice) and méchoui (roast lamb)",
               drink="Mint tea, poured in three rounds (atai)", club="ASC Tevragh-Zeïna", landmark="The Saudi Mosque and the National Museum",
               historic="Nouakchott, built from a small village as the new capital from 1958", known="Tevragh Zeina, Ksar and Sebkha: the capital's government quarter and old town",
               company="Mauritania Airlines and Mauritel", group="Every group of the country", coast="The fishermen's beach at Sebkha, lined with hundreds of painted pirogues"),
    "14": dict(local="نواكشوط الشمالية", known="Dar Naim, Teyarett and Toujounine, the capital's fast-growing north", group="Every group of the country"),
    "15": dict(local="نواكشوط الجنوبية", known="Arafat, El Mina and Riyad, the capital's most populous south", group="Every group of the country",
               coast="The Port of Friendship (Port de l'Amitié), Nouakchott's deep-water port, built with China (1986)"),
    "08": dict(local="داخلة نواذيبو", unesco="Banc d'Arguin National Park", wonder="Banc d'Arguin's flats, with millions of wintering birds, and Cap Blanc's monk seals",
               known="Nouadhibou, the fishing capital, and its ship graveyard", company="SNIM, the iron-ore company", group=MOORS,
               coast="Nouadhibou's fishing port and the iron-ore terminal, where the ore train ends", caravan="The Imraguen, who fish Banc d'Arguin with the help of dolphins"),
    "07": dict(local="أدرار", unesco=KSOUR, wonder="The Richat Structure, the 'Eye of the Sahara'", landmark="Chinguetti's Friday mosque",
               known="Atar, Chinguetti's libraries and the Adrar plateau's dunes and palm groves", caravan="Chinguetti and Ouadane, old caravan towns with libraries of manuscripts",
               group=MOORS, historic="The Almoravids, who set out from the western Sahara in the 11th century"),
    "11": dict(local="تيرس زمور", high="Kediet ej Jill (915 m), Mauritania's highest", known="Zouérat's iron mines and the iron ore train", company="SNIM's iron-ore mines at Zouérat and F'Derick",
               coast="Iron ore from Zouérat, carried to Nouadhibou on one of the world's longest trains", group=MOORS),
    "09": dict(local="تكانت", unesco=KSOUR, caravan="Tichitt, an old caravan town of stone houses", historic="Dhar Tichitt, stone villages built some 4,000 years ago",
               known="Tidjikja and Tichitt on the Tagant plateau", group=MOORS),
    "01": dict(local="الحوض الشرقي", unesco=KSOUR, caravan="Oualata, a caravan town with painted houses", historic="Koumbi Saleh, probably the capital of the Ghana Empire",
               known="Néma, Oualata, and the Mbera camp for refugees from Mali", group=MOORS),
    "02": dict(local="الحوض الغربي", known="Ayoun el Atrous and the Sahel's herders", group=MOORS),
    "03": dict(local="لعصابة", known="Kiffa, a market town famous for its glass beads", group=MOORS),
    "04": dict(local="كوركول", known="Kaédi, farming the Senegal river's floodplain", river="Senegal and Gorgol", group="Haalpulaar (Fulani) and Moors"),
    "05": dict(local="لبراكنة", known="Aleg, Boghé and the Senegal river valley", river="Senegal", group="Moors and Haalpulaar"),
    "06": dict(local="الترارزه", known="Rosso, the ferry to Senegal, and the Senegal delta", river="Senegal", wonder="Diawling National Park, wetlands of the Senegal delta",
               group="Moors and Wolof"),
    "10": dict(local="غيديماغا", known="Sélibaby, the greenest corner, on the borders with Senegal and Mali", river="Senegal", group="Soninke"),
    "12": dict(local="إينشيري", known="Akjoujt and its copper and gold mine, in the least-populated region", company="The Guelb Moghrein copper and gold mine at Akjoujt", group=MOORS),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
