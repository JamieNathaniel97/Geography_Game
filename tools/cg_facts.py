"""The Republic of the Congo's 12 departments (Republic_of_the_Congo_plan.md): the config for tools/build_country.py and the
Learning card facts. **The count built: 12**, the departments before 2024, Brazzaville and Pointe-Noire among them: the
three added in 2024 (Congo-Oubangui from Cuvette and Likouala, Nkéni-Alima from Plateaux, Djoué-Léfini from Pool) aren't
drawn by any source yet.
Card fact fields: see tools/at_facts.py; the Congo's own three: nature (river or forest), ethnic (main ethnic group), trade
(oil, timber or other trade). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/cg/wiki/); facts not found are left out.
Shapes: OpenStreetMap's 12 (osm/admin4.geojson, ODbL: credited); fitted to Natural Earth's outline (FILL_A3).
Names: French, with and without accents, and English.
Populations: INS, the 2023 census (RGPH-5): on the 12 departments' boundaries as Wikidata gives them, which are the new
departments added back together (Plateaux = Plateaux + Nkéni-Alima, Pool = Pool + Djoué-Léfini, Cuvette and Likouala =
Cuvette, Likouala and Congo-Oubangui), with Brazzaville's, Pointe-Noire's and Kouilou's from the departments table; they add
up to the national 6,142,180. Areas: the table's, the new departments added back. No games 5 and 6 (no flags).
"""

A3, A2 = "COG", "CG"
WINDOW = (10.0, -6.0, 19.8, 4.2)      # the Congo and its neighbours, with room for a tall phone screen
DETAIL = (11.1, -5.1, 18.7, 3.8)      # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INS, 2023 census (RGPH-5)", "2023", 6142180
FLAGS = "no-flags"
FILL_A3 = True
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"CG-{c}"] for c in ["11", "12", "13", "14", "15", "16", "2", "5", "7", "8", "9", "BZV"]})
CAP_LL = {"Madingou": [13.550, -4.154], "Kinkala": [14.761, -4.361], "Ouésso": [16.049, 1.614], "Djambala": [14.754, -2.545], "Ewo": [14.820, -0.872],
          "Sibiti": [13.350, -3.682], "Loango": [11.818, -4.652], "Impfondo": [18.065, 1.618], "Owando": [15.908, -0.481], "Dolisie": [12.666, -4.199],
          "Brazzaville": [15.283, -4.266], "Pointe-Noire": [11.863, -4.778]}

K = "Department"
_ASCII = str.maketrans("éÉ", "eE")


def P(name, seat, pop, area, *names, capAlt=(), kind=K, **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Department"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": kind, **kw})


CUV = ["Cuvette", "Cuvette-Ouest"]
PARTS = {
    "BZV": dict(name="Brazzaville", names=["Brazzaville Department", "Département de Brazzaville"], capital="Brazzaville", pop=2145783, area=588, kind="Department (the capital)"),
    "16": dict(name="Pointe-Noire", names=["Pointe Noire", "Pointe-Noire Department", "Département de Pointe-Noire"], capital="Pointe-Noire", capAlt=["Pointe Noire"],
               pop=1398812, area=288, kind=K),
    "5": P("Kouilou", "Loango", 119162, 13103),
    "9": P("Niari", "Dolisie", 334863, 25942, capAlt=["Loubomo"]),
    "2": P("Lékoumou", "Sibiti", 100559, 20950),
    "11": P("Bouenza", "Madingou", 363850, 12265),
    "12": P("Pool", "Kinkala", 394532, 33955),
    "14": P("Plateaux", "Djambala", 283421, 38400),
    "8": P("Cuvette", "Owando", 316599, 48250, notTypo=["Cuvette-Ouest"]),
    "15": P("Cuvette-Ouest", "Ewo", 119328, 26600, "West Cuvette", "Cuvette Ouest", notTypo=["Cuvette"]),
    "13": P("Sangha", "Ouésso", 209701, 55800),
    "7": P("Likouala", "Impfondo", 355570, 66044),
}

FACTS = {
    "BZV": dict(demonym="Congolese", dialect="Lingala and Kituba; French", dish="Saka-saka (cassava leaves) and chicken in palm-nut sauce", drink="Ngok' beer and palm wine",
                club="CARA Brazzaville and Étoile du Congo", landmark="The Basilica of Sainte-Anne and the Nabemba Tower",
                historic="Founded by Pierre Savorgnan de Brazza (1880); capital of Free France in 1940",
                known="The capital, facing Kinshasa across the Congo: the two closest capital cities in the world", nature="Congo, and its rapids",
                ethnic="Lari (Kongo) and Teke, with every group"),
    "16": dict(known="Pointe-Noire, the oil capital and the only deep-water port", landmark="Pointe-Noire's railway station (1934), the end of the Congo-Ocean line",
               company="TotalEnergies Congo", ethnic="Vili, with every group", trade="Offshore oil and the port of Pointe-Noire"),
    "5": dict(historic="The Kingdom of Loango, ruled from Diosso", landmark="Loango's slave-trade memorial and the Diosso gorges", wonder="Conkouati-Douli National Park",
              nature="Kouilou", ethnic="Vili"),
    "9": dict(known="Dolisie, the third city, on the Congo-Ocean railway", club="AC Léopards de Dolisie", ethnic="Kongo (Yombe, Bembe)", trade="Timber and the Niari valley's farms"),
    "2": dict(known="Sibiti and the forests of the south", ethnic="Teke", trade="Timber"),
    "11": dict(known="Madingou and Nkayi, the sugar town", wonder="The Bouenza falls", ethnic="Kongo (Bembe)", trade="Sugar at Nkayi"),
    "12": dict(known="Kinkala and the hills round Brazzaville; the Pool conflict (2016–2017)", ethnic="Lari (Kongo)"),
    "14": dict(known="Djambala and the Batéké plateaux", historic="The Teke kingdom of the Makoko, who signed a treaty with de Brazza in 1880", nature="Léfini", ethnic="Teke"),
    "8": dict(known="Owando and Oyo", person="Denis Sassou Nguesso, president, from Oyo", nature="Alima and the Congo", ethnic="Mbochi"),
    "15": dict(wonder="Odzala-Kokoua National Park's lowland gorillas", known="Ewo and Odzala-Kokoua", ethnic="Mbochi and Kota"),
    "13": dict(unesco="Sangha Trinational", nature="Sangha", known="Ouésso and the Nouabalé-Ndoki forest", ethnic="Bantu peoples and the Aka (BaAka)", trade="Timber"),
    "7": dict(known="Impfondo on the Ubangi and the swamp forests", wonder="The Lac Télé swamps, home of the legend of Mokele-mbembe", nature="Ubangi",
              ethnic="Aka (BaAka) and river peoples"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
