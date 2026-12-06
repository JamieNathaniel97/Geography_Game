"""Senegal's 14 regions (Senegal_plan.md): the config for tools/build_country.py and the Learning card facts. The Gambia sits
inside: its own country, grey, not a part. Casamance's separatist conflict: a plain line on the Ziguinchor and Sédhiou
cards. Card fact fields: see tools/at_facts.py; Senegal's own three: ethnic (main ethnic group), music (music or
wrestling), trade (fishing, groundnuts or other trade). Written from general knowledge and the downloaded Wikipedia
articles (tools/downloads/sn/wiki/); facts not found are left out.
Names: French, with and without accents, and English; Wolof on the cards where found.
Populations: ANSD, the 2023 census (via Wikidata; the list article's Diourbel figure is older); they add up to 18,032,474,
one more than the published national total (TOTAL_TOL). Areas: the regions' table. No games 5 and 6 (the regions have no
flags).
"""

A3, A2 = "SEN", "SN"
WINDOW = (-19.5, 9.0, -9.5, 19.5)     # Senegal, the Gambia and the neighbours, with room for a tall phone screen
DETAIL = (-17.6, 12.2, -11.3, 16.7)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "ANSD, 2023 census (via Wikidata)", "2023", 18032473
TOTAL_TOL = 1
FLAGS = "no-flags"
CAP_LL = {"Dakar": [-17.447, 14.693], "Diourbel": [-16.233, 14.655], "Fatick": [-16.411, 14.339], "Kaffrine": [-15.551, 14.106], "Kaolack": [-16.073, 14.147],
          "Kédougou": [-12.175, 12.556], "Kolda": [-14.950, 12.883], "Louga": [-16.217, 15.617], "Matam": [-13.256, 15.656], "Saint-Louis": [-16.489, 16.018],
          "Sédhiou": [-15.557, 12.708], "Tambacounda": [-13.668, 13.771], "Thiès": [-16.926, 14.791], "Ziguinchor": [-16.272, 12.583]}

K = "Region"
_ASCII = str.maketrans("éèÉ", "eeE")


def P(name, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Region", f"Région de {name}"] + list(names)) if n != name], capital=name,
                capAlt=[c for c in dict.fromkeys([plain] + list(capAlt)) if c != name], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "DK": P("Dakar", 3896564, 547),
    "DB": P("Diourbel", 2080811, 4824),
    "FK": P("Fatick", 908858, 6849),
    "KA": P("Kaffrine", 821287, 11262),
    "KL": P("Kaolack", 1338671, 5357),
    "KE": P("Kédougou", 245288, 16800),
    "KD": P("Kolda", 916513, 13771),
    "LG": P("Louga", 1127119, 24889),
    "MT": P("Matam", 833657, 29445),
    "SL": P("Saint-Louis", 1204863, 19241, "Saint Louis", "St. Louis", "Ndar", capAlt=["Saint Louis", "Ndar"]),
    "SE": P("Sédhiou", 590784, 7341),
    "TC": P("Tambacounda", 988193, 42364),
    "TH": P("Thiès", 2467523, 6670, "Thies"),
    "ZG": P("Ziguinchor", 612343, 7352),
}

FACTS = {
    "DK": dict(local="Région de Dakar (Ndakaaru)", demonym="Dakarois", dish="Thiéboudienne (fish and rice), the national dish, and yassa", drink="Bissap (hibiscus) and café Touba",
               festival="Dak'Art, the Dakar Biennale of African art", club="ASC Jaraaf and Génération Foot", landmark="The African Renaissance Monument and the House of Slaves on Gorée",
               unesco="Island of Gorée", historic="Dakar, capital of French West Africa (1902-1960)", known="The capital on the Cap-Vert peninsula, Africa's westernmost point, and Lake Retba's pink water",
               company="Sonatel (Orange Senegal) and the Port of Dakar", person="Youssou N'Dour (singer, born in Dakar)", wonder="Lake Retba (Lac Rose), pink with algae",
               ethnic="Wolof and Lebou", music="Mbalax, Youssou N'Dour's music, and laamb wrestling in its arenas", trade="The Port of Dakar and Soumbédioune's fishing canoes"),
    "TH": dict(local="Région de Thiès", landmark="The Bandia reserve and the resorts of Saly", known="Thiès, the railway town, Saly's beaches and Mbour's fishing port", city="Mbour",
               ethnic="Wolof and Serer", music="Laamb wrestling", trade="Mbour and Kayar's fishing, and phosphates at Taïba", company="Industries Chimiques du Sénégal (phosphates)"),
    "DB": dict(local="Région de Diourbel", landmark="The Great Mosque of Touba", historic="Touba, founded by Cheikh Amadou Bamba (1887), holy city of the Mouride brotherhood",
               festival="The Grand Magal of Touba, a pilgrimage of millions", known="Touba, Senegal's second city, and the Mourides", city="Touba", ethnic="Wolof",
               trade="Groundnuts of the old 'peanut basin'"),
    "KL": dict(local="Région de Kaolack", known="Kaolack's salt pans and groundnut trade, and the Sine-Saloum's edge", ethnic="Wolof and Serer", trade="Groundnuts and salt (Kaolack's market, one of West Africa's largest)"),
    "FK": dict(local="Région de Fatick", wonder="The Saloum Delta's mangroves and islands", unesco="Saloum Delta", known="The Saloum Delta and Joal-Fadiouth's shell island",
               person="Léopold Sédar Senghor (first president and poet, born in Joal)", ethnic="Serer", music="Serer wrestling and the Sine's griots", trade="Fishing and oysters in the delta"),
    "KA": dict(local="Région de Kaffrine", known="A newer region (2008) of groundnuts and millet", ethnic="Wolof", trade="Groundnuts"),
    "LG": dict(local="Région de Louga", known="The Ferlo's herders and the north's savanna", ethnic="Wolof and Fula (Pulaar)", trade="Livestock and groundnuts"),
    "SL": dict(local="Région de Saint-Louis", landmark="Saint-Louis's island town and the Faidherbe Bridge", unesco="Island of Saint-Louis and the Djoudj National Bird Sanctuary",
               historic="Saint-Louis, the French colonial capital (1659-1902)", known="Saint-Louis's old town, its jazz festival and the Djoudj's pelicans",
               festival="The Saint-Louis Jazz Festival", ethnic="Wolof and Fula", trade="Guet Ndar's fishing fleet and rice of the Senegal river valley", river="Senegal"),
    "MT": dict(local="Région de Matam", known="The Senegal river valley and the Fouta Toro", ethnic="Fula (Toucouleur)", trade="Livestock and remittances from abroad", river="Senegal"),
    "TC": dict(local="Région de Tambacounda", wonder="Niokolo-Koba National Park (shared with Kédougou)", unesco="Niokolo-Koba National Park",
               known="The largest region, the east's savanna and Niokolo-Koba", ethnic="Fula and Mandinka", trade="Cotton"),
    "KE": dict(local="Région de Kédougou", wonder="The Dindéfélo waterfall and the Bassari hills",
               unesco="Bassari Country: Bassari, Fula and Bedik cultural landscapes", known="Gold mining, the Bassari and Bedik villages and the Dindéfélo falls",
               ethnic="Fula, Bassari and Bedik", trade="Gold (Sabodala)"),
    "KD": dict(local="Région de Kolda", known="Upper Casamance's farms and forests", ethnic="Fula", trade="Cotton and rice"),
    "SE": dict(local="Région de Sédhiou", known="Middle Casamance, on the Casamance river; touched by the separatist conflict", ethnic="Mandinka and Balanta", trade="Rice and cashew", river="Casamance"),
    "ZG": dict(local="Région de Ziguinchor", wonder="The Casamance's mangroves and Cap Skirring's beaches", known="Lower Casamance: Cap Skirring, the Diola and a separatist conflict since 1982",
               ethnic="Diola (Jola)", music="Diola initiation rites and the bougarabou drum", trade="Rice, cashew and fishing", river="Casamance"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
