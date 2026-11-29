"""Morocco's regions north of the internationally recognised border with Western Sahara (Morocco_plan.md): the config for
tools/build_country.py and the Learning card facts. Card fact fields: see tools/at_facts.py; Morocco's own three: amazigh
(Amazigh / Berber area), medina (a medina or kasbah), dish (a famous dish). Written from general knowledge and the
downloaded Wikipedia articles (tools/downloads/ma/wiki/); facts not found are left out. Local names in Arabic and
Tamazight (Tifinagh script, from Wikidata).
Shapes: geoBoundaries' ADM1 (the 12 regions of 2015; OpenStreetMap-derived, ODbL: "© OpenStreetMap contributors" on the
map) cut at the internationally recognised border with Western Sahara, the parallel 27°40'N (CUT): Dakhla-Oued Ed-Dahab
is wholly south of it and left out; Laâyoune-Sakia El Hamra keeps only its part north of it (round Tarfaya); Guelmim-Oued
Noun loses its small part south of it. 11 parts.
Western Sahara (decided 2026-11-27) is disputed grey, untappable as a part, in two areas with their own dispute cards
(data/disputes.json): the Moroccan-controlled area west of the berm (light grey) and the Sahrawi-controlled zone east of it
(darker grey); the berm and the territory's edges are dotted.
Populations: the 2024 census (High Commission for Planning, HCP; via Wikidata); the Laâyoune part is Tarfaya province's
16,228. They add up to 36,173,565, Morocco's 36,828,330 less the two regions in Western Sahara (with Tarfaya added back).
No games 5 and 6: the regions have no official flags.
"""

A3, A2 = "MAR", "MA"
CONT = "Africa"
WINDOW = (-19.5, 20.0, 2.5, 37.5)     # Morocco, Western Sahara and their neighbours, with room for a tall phone screen
DETAIL = (-13.3, 27.6, -1.0, 35.95)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "HCP, 2024 census (the regions north of Western Sahara)", "2024", 36173565
FLAGS = "no-flags"
WS = (-18.0, 20.0, -8.667, 27.667)    # Western Sahara, south of 27°40'N and west of 8°40'W
CUT = [WS]
SHAPES = dict(file="geoboundaries/MAR_ADM1.geojson", name="shapeName", skip=["Dakhla-Oued Ed-Dahab"], groups={
    "01": ["Tangier-Tetouan-Al Hoceima"], "02": ["Oriental"], "03": ["Fez-Meknes"], "04": ["Rabat-Salé-Kenitra"], "05": ["Béni Mellal-Khénifra"],
    "06": ["Casablanca-Settat"], "07": ["Marrakech-Safi"], "08": ["Drâa-Tafilalet"], "09": ["Souss-Massa"], "10": ["Guelmim-Oued Noun"],
    "11": ["Laâyoune-Sakia El Hamra"]})
DISPUTED = [dict(ne="W. Sahara", grey="T-WSS", name="Western Sahara (Sahrawi-controlled)", shade=True),
            dict(ne="Morocco", brk="W. Sahara", grey="T-WSM", name="Western Sahara (Moroccan-controlled)")]
CAP_LL = {"Tarfaya": [-12.926, 27.939], "Errachidia": [-4.426, 31.932], "Guelmim": [-10.057, 28.987], "Béni Mellal": [-6.349, 32.337]}

K = "Region"


def P(name, seat, pop, area, ar, zgh, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Region"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, local=f"{ar} · {zgh}", **{"kind": K, **kw})


_P = {
    "01": P("Tanger-Tetouan-Al Hoceima", "Tangier", 4030222, 15090, "طنجة تطوان الحسيمة", "ⵜⴰⵎⵏⴰⴹⵜ ⵏ ⵟⴰⵏⵊⴰ ⵜⵉⵟⵟⴰⵡⵉⵏ ⵍⵃⵓⵙⵉⵎⴰ",
            "Tangier-Tetouan-Al Hoceima", "Tanger-Tétouan-Al Hoceïma", "Tangier-Tetouan", capAlt=["Tanger"]),
    "02": P("Oriental", "Oujda", 2294665, 90130, "الشرق", "ⵜⴰⵎⵏⴰⴹⵜ ⵏ ⵓⴳⵎⵓⴹ", "L'Oriental", "Eastern Region", "Ach-Charq"),
    "03": P("Fès-Meknès", "Fez", 4467911, 40075, "فاس-مكناس", "ⵜⴰⵎⵏⴰⴹⵜ ⵏ ⴼⴰⵙ ⵎⴽⵏⴰⵙ", "Fez-Meknes", "Fes-Meknes", capAlt=["Fès", "Fes"]),
    "04": P("Rabat-Salé-Kénitra", "Rabat", 5132639, 18194, "الرباط سلا القنيطرة", "ⵜⴰⵎⵏⴰⴹⵜ ⵏ ⵕⵕⴱⴰⵟ ⵙⵍⴰ ⵇⵏⵉⵟⵔⴰ", "Rabat-Sale-Kenitra", "Rabat-Salé-Kenitra"),
    "05": P("Béni Mellal-Khénifra", "Béni Mellal", 2525801, 28374, "بني ملال-خنيفرة", "ⵜⴰⵎⵏⴰⴹⵜ ⵏ ⴱⵏⵉ ⵎⵍⵍⴰⵍ ⵅⵏⵉⴼⵔⴰ", "Beni Mellal-Khenifra", capAlt=["Beni Mellal"]),
    "06": P("Casablanca-Settat", "Casablanca", 7688967, 19448, "الدار البيضاء سطات", "ⵜⴰⵎⵏⴰⴹⵜ ⵏ ⵜⴰⴷⴷⴰⵔⵜ ⵜⵓⵎⵍⵉⵍⵜ ⵥⵟⵟⴰⵜ", "Casablanca"),
    "07": P("Marrakech-Safi", "Marrakech", 4892393, 39167, "مراكش-آسفي", "ⵜⴰⵎⵏⴰⴹⵜ ⵏ ⵎⵕⵕⴰⴽⵛ ⴰⵙⴼⵉ", "Marrakesh-Safi", capAlt=["Marrakesh"]),
    "08": P("Drâa-Tafilalet", "Errachidia", 1655623, 88836, "درعة-تافيلالت", "ⴷⵔⴰ ⵜⴰⴼⵉⵍⴰⵍⵜ", "Draa-Tafilalet"),
    "09": P("Souss-Massa", "Agadir", 3020431, 53789, "سوس-ماسة", "ⵜⴰⵎⵏⴰⴹⵜ ⵏ ⵙⵓⵙ ⵎⴰⵙⵙⵜ", "Sous-Massa"),
    "10": P("Guelmim-Oued Noun", "Guelmim", 448685, 42218, "كلميم-واد نون", "ⵜⴰⵎⵏⴰⴹⵜ ⵏ ⴳⵍⵎⵉⵎ ⵡⴰⴷ ⵏⵓⵏ", "Guelmim-Oued Noun", "Guelmim Oued Noun", capAlt=["Goulimine"]),
    "11": P("Laâyoune-Sakia El Hamra", "Tarfaya", 16228, 7774, "العيون-الساقية الحمراء", "ⵜⴰⵎⵏⴰⴹⵜ ⵏ ⵍⵄⵢⵓⵏ ⵜⴰⵔⴳⴰ ⵜⴰⵣⴳⴳⵯⴰⵖⵜ", "Laayoune-Sakia El Hamra", "Tarfaya",
            kind="Region (its part north of Western Sahara)", capNote="the main town of the region's part outside Western Sahara (its seat, Laâyoune, is in Western Sahara)"),
}
PARTS = {k: {kk: vv for kk, vv in v.items() if kk != "local"} for k, v in _P.items()}

FACTS = {k: dict(local=_P[k]["local"], **f) for k, f in {
    "01": dict(amazigh="The Rif (Riffian, Tarifit)", dish="Bissara and fresh fish", club="Ittihad Tanger", landmark="Chefchaouen's blue town and the Strait of Gibraltar",
               unesco="The Medina of Tétouan", known="Tangier, the Strait of Gibraltar and blue Chefchaouen", medina="Chefchaouen and Tétouan's white medina",
               company="Tanger Med, Africa's biggest port, and Renault's Tangier plant"),
    "02": dict(amazigh="The eastern Rif (Tarifit) and the Beni Snassen", known="Oujda, the Algerian border and the Mediterranean resorts of Saïdia", medina="Oujda's medina",
               dish="Berkoukes (pasta stew)"),
    "03": dict(amazigh="The Middle Atlas (Tamazight)", dish="Pastilla (pigeon pie)", landmark="Bab Boujloud and the Chouara tanneries", unesco="The Medina of Fez, Meknes, and Volubilis",
               known="Fez, the spiritual capital, and imperial Meknes", medina="Fes el-Bali, the world's largest car-free urban area", historic="Volubilis, a Roman city"),
    "04": dict(amazigh="The Zemmour", landmark="The Hassan Tower and the Kasbah of the Udayas", unesco="Rabat, Modern Capital and Historic City", club="AS FAR and FUS Rabat",
               known="Rabat, the capital, and Kenitra's car factories", medina="The Kasbah of the Udayas", dish="Rfissa"),
    "05": dict(amazigh="The Middle and High Atlas", wonder="The Ouzoud waterfalls", known="The Ouzoud falls, phosphates at Khouribga and orange groves", medina="Kasbah Ras el Ain",
               company="OCP's Khouribga phosphate mines"),
    "06": dict(amazigh="Few: mostly Arabic-speaking", landmark="The Hassan II Mosque, with the world's tallest minaret", club="Raja and Wydad Casablanca",
               unesco="The Portuguese City of Mazagan (El Jadida)", known="Casablanca, Morocco's business capital and biggest city", medina="Casablanca's old medina",
               company="OCP, Royal Air Maroc and Attijariwafa Bank", city="Casablanca", dish="Couscous on Fridays"),
    "07": dict(amazigh="The High Atlas (Tashelhit)", dish="Tanjia (slow-cooked beef jar)", landmark="Jemaa el-Fnaa and the Koutoubia Mosque",
               unesco="The Medina of Marrakesh and the Medina of Essaouira", high="Toubkal (4,167 m), North Africa's highest peak", known="Marrakech, Essaouira and the High Atlas",
               medina="Marrakech's medina and Jemaa el-Fnaa"),
    "08": dict(amazigh="The Drâa and the Atlas (Tamazight)", unesco="The Ksar of Aït Ben Haddou", wonder="The Erg Chebbi dunes at Merzouga and the Todgha Gorge",
               known="Desert kasbahs, Merzouga's dunes and film studios at Ouarzazate", medina="Aït Ben Haddou's ksar", dish="Madfouna (Berber pizza)"),
    "09": dict(amazigh="The Souss (Tashelhit), the heart of Amazigh Morocco", dish="Amlou (argan, almond and honey paste)", unesco="The Argan forest (biosphere reserve)",
               known="Agadir's beaches, argan oil and Taroudant's walls", medina="Taroudant's ramparts", company="Argan oil cooperatives"),
    "10": dict(amazigh="The Anti-Atlas and Sahrawi Hassani", known="The camel market of Guelmim, 'the gateway to the desert', and Sidi Ifni", medina="Guelmim's old ksar"),
    "11": dict(amazigh="Sahrawi (Hassaniya Arabic)", known="Tarfaya, the Saint-Exupéry museum and the Aéropostale airfield", medina="Casa del Mar, a Spanish trading fort off Tarfaya"),
}.items()}
