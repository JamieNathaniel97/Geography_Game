"""Guinea's 7 regions and Conakry (Guinea_plan.md): the config for tools/build_country.py and the Learning card facts. The
2021 coup: nothing drawn (the country card's government line).
Card fact fields: see tools/at_facts.py; Guinea's own three: highland (river source or highland), ethnic (main ethnic
group), mining (bauxite or other mining). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/gn/wiki/); facts not found are left out.
Shapes: geoBoundaries GIN ADM1 (WFP, OCHA; CC BY 3.0 IGO: credited), the 8.
Names: French, with and without accents, and English.
Populations: INS, the 2025 census (the regions table in "Regions of Guinea", via citypopulation.de; newer than the plan's
2014 census); they add up to 17,521,167. Areas: the same table. No games 5 and 6 (the regions have no flags).
"""

A3, A2 = "GIN", "GN"
WINDOW = (-15.5, 6.5, -7.0, 13.2)     # Guinea and its neighbours, with room for a tall phone screen
DETAIL = (-15.2, 7.1, -7.6, 12.8)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INS, 2025 census", "2025", 17521167
FLAGS = "no-flags"
SHAPES = dict(file="geoboundaries/GIN_ADM1.geojson", name="shapeISO", groups={c: [f"GN-{c}"] for c in ["B", "C", "D", "F", "K", "L", "M", "N"]})
CAP_LL = {"Boké": [-14.293, 10.940], "Conakry": [-13.712, 9.509], "Faranah": [-10.742, 10.041], "Kankan": [-9.306, 10.385], "Kindia": [-12.863, 10.057],
          "Labé": [-12.283, 11.318], "Mamou": [-12.091, 10.375], "Nzérékoré": [-8.818, 7.756]}

K = "Region"
_ASCII = str.maketrans("éÉ", "eE")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Region", f"Région de {name}"] + list(names)) if n != name], capital=seat,
                capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "C": dict(name="Conakry", names=["Conakry Special Zone", "Zone spéciale de Conakry"], capital="Conakry", pop=3407327, area=450, kind="Special zone (the capital)"),
    "B": P("Boké", "Boké", 1628656, 31186),
    "D": P("Kindia", "Kindia", 2275620, 28873),
    "F": P("Faranah", "Faranah", 1460931, 35581),
    "K": P("Kankan", "Kankan", 4110215, 72145),
    "L": P("Labé", "Labé", 1239897, 22869),
    "M": P("Mamou", "Mamou", 916535, 17074),
    "N": P("Nzérékoré", "Nzérékoré", 2481986, 37658, "N'Zérékoré", capAlt=["N'Zérékoré"]),
}

FUTA = "the Imamate of Futa Jallon"
FACTS = {
    "C": dict(demonym="Guinean", dialect="Susu, Pular and Maninka; French", dish="Rice with peanut sauce or leaf sauce (sauce feuille)", drink="Ginger juice (gnamakoudji) and bissap",
              club="Horoya AC and Hafia FC", landmark="The Grand Mosque and the Palais du Peuple", wonder="The Îles de Los, off the capital's shore",
              known="The capital, on the Kaloum peninsula", ethnic="Susu, with every group"),
    "B": dict(known="Boké, the port of Kamsar and the bauxite boom", ethnic="Susu, Baga, Nalu and Landuma", mining="Bauxite at Sangarédi and Kamsar: Guinea has the world's biggest reserves"),
    "D": dict(wonder="The Voile de la Mariée (Bride's Veil) waterfall", known="Kindia, Guinea's fruit garden, and Mount Gangan", ethnic="Susu", mining="Bauxite at Débélé"),
    "L": dict(highland="The Fouta Djallon highlands, the 'water tower of West Africa'", historic=f"Labé, the chief province of {FUTA}", known="Labé, the Fouta Djallon's main town",
              ethnic="Fula (Peul)"),
    "M": dict(historic=f"Timbo, capital of {FUTA} (18th–19th centuries)", highland="The Fouta Djallon plateau, where the Bafing (the Senegal river) rises",
              known="Mamou, the gateway to the Fouta Djallon", ethnic="Fula (Peul)"),
    "F": dict(highland="The source of the Niger, near the Sierra Leone border", wonder="Haut Niger National Park", known="Faranah and the Niger's upper reaches", river="Niger",
              person="Ahmed Sékou Touré, the first president, born in Faranah (1922)", ethnic="Maninka and Kissi"),
    "K": dict(known="Kankan, the second city and the Maninka heartland", historic="Samori Touré's Wassoulou Empire (1878–1898)", river="Niger and Milo", ethnic="Maninka (Malinke)",
              mining="Gold at Siguiri"),
    "N": dict(high="Mount Nimba (1,752 m), Guinea's highest", unesco="Mount Nimba Strict Nature Reserve", wonder="The tool-using chimpanzees of Bossou",
              known="Nzérékoré and the forest region", ethnic="Kpelle (Guerzé), Toma and Kono", mining="Iron ore in the Simandou range, one of the world's richest deposits"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
