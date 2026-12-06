"""Benin's 12 departments (Benin_plan.md): the config for tools/build_country.py and the Learning card facts. Porto-Novo is
the capital, Cotonou the seat of government (both on the country card already).
Card fact fields: see tools/at_facts.py; Benin's own three: kingdom (old kingdom), vodun (Vodun site or festival), ethnic
(main ethnic group). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/bj/wiki/);
facts not found are left out.
Shapes: Natural Earth's 12 (public domain; geoBoundaries' are the same).
Names: French, with and without accents, and English.
Populations: INStaD, the 2013 census (RGPH-4; the table in "Departments of Benin"): the latest official figures by
department (INStaD's revised projections, 2022, are national only); they add up to 9,983,884 (the census's national
total is 10,008,749). Areas: the same table. No games 5 and 6 (the departments have no flags).
"""

A3, A2 = "BEN", "BJ"
WINDOW = (-0.5, 5.6, 5.0, 12.8)       # Benin and its neighbours, with room for a tall phone screen
DETAIL = (0.7, 6.1, 3.9, 12.5)        # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INStaD, 2013 census (RGPH-4)", "2013", 9983884
FLAGS = "no-flags"
CAP_LL = {"Kandi": [2.938, 11.134], "Natitingou": [1.383, 10.304], "Allada": [2.151, 6.665], "Parakou": [2.630, 9.337], "Dassa-Zoumé": [2.183, 7.750],
          "Aplahoué": [1.680, 6.933], "Djougou": [1.666, 9.708], "Cotonou": [2.418, 6.365], "Lokossa": [1.717, 6.639], "Porto-Novo": [2.628, 6.497],
          "Pobè": [2.665, 6.980], "Abomey": [1.991, 7.183]}

K = "Department"
_ASCII = str.maketrans("éèÉ", "eeE")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Department"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII).replace("è", "e")] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "AL": P("Alibori", "Kandi", 868046, 26242),
    "AK": P("Atakora", "Natitingou", 769337, 20499, "Atacora"),
    "AQ": P("Atlantique", "Allada", 1396548, 3233, "Atlantic"),
    "BO": P("Borgou", "Parakou", 1202095, 25856),
    "CO": P("Collines", "Dassa-Zoumé", 716558, 13931, "Hills", capAlt=["Dassa"]),
    "KO": P("Kouffo", "Aplahoué", 741895, 2404, "Couffo"),
    "DO": P("Donga", "Djougou", 542605, 11126),
    "LI": P("Littoral", "Cotonou", 678874, 79),
    "MO": P("Mono", "Lokossa", 495307, 1605),
    "OU": P("Ouémé", "Porto-Novo", 1096850, 1281, capAlt=["Porto Novo"]),
    "PL": P("Plateau", "Pobè", 624146, 3264, capAlt=["Pobe"]),
    "ZO": P("Zou", "Abomey", 851623, 5243),
}

WAP = "W-Arly-Pendjari Complex"
FACTS = {
    "OU": dict(demonym="Beninese", dialect="Gun, Fon and Yoruba; French", dish="Amiwo (red maize paste) and pâte with sauce", drink="Sodabi (palm spirit) and tchoukoutou (sorghum beer)",
               landmark="Porto-Novo's Great Mosque, in the Afro-Brazilian style, and the royal palace of Honmè", known="Porto-Novo, the official capital, on its lagoon",
               kingdom="The Kingdom of Porto-Novo (Hogbonou)", vodun="The Zangbeto, Porto-Novo's masked night guardians", ethnic="Gun and Yoruba"),
    "LI": dict(known="Cotonou, the seat of government and biggest city", landmark="The Dantokpa market, one of West Africa's biggest", company="The Port of Cotonou",
               club="Requins de l'Atlantique", ethnic="Fon, with every group"),
    "AQ": dict(landmark="The Door of No Return on Ouidah's beach", historic="Ouidah, a slave-trading port from the 17th century", wonder="Ganvié, the stilt village on Lake Nokoué",
               known="Ouidah, Allada and Ganvié", kingdom="The Kingdom of Allada, from which Dahomey and Porto-Novo came", vodun="Ouidah's Python Temple and the Vodun festival (10 January)",
               ethnic="Fon and Aïzo"),
    "ZO": dict(unesco="Royal Palaces of Abomey", known="Abomey, Dahomey's royal capital, and its women warriors (the Agojie)", kingdom="The Kingdom of Dahomey, ruled from Abomey (about 1600 to 1894)",
               ethnic="Fon"),
    "MO": dict(known="Lokossa and Grand-Popo's beaches", river="Mono", wonder="The Bouche du Roy, where the Mono meets the sea", ethnic="Adja and Mina"),
    "KO": dict(known="Aplahoué and Dogbo on the Adja plateau", ethnic="Adja"),
    "PL": dict(known="Pobè and Kétou, an old Yoruba kingdom", kingdom="The Yoruba kingdom of Kétou", vodun="The Gèlèdè masks of the Yoruba", ethnic="Yoruba (Nago) and Holli"),
    "CO": dict(known="Dassa-Zoumé's hills (the 41 hills) and its Marian shrine", landmark="The pilgrimage to Our Lady of Arigbo at Dassa", ethnic="Yoruba (Nago) and Mahi"),
    "BO": dict(known="Parakou, the north's main city", kingdom="The Bariba kingdom of Nikki, and its Gaani festival", ethnic="Bariba and Fulani"),
    "AL": dict(unesco=WAP + " (W National Park)", wonder="W National Park's elephants", known="Kandi, Malanville's market on the Niger, and the cotton fields", river="Niger",
               ethnic="Bariba, Dendi and Fulani"),
    "AK": dict(unesco=WAP + " (Pendjari National Park)", wonder="Pendjari National Park's lions and elephants", known="Natitingou and the Tata Somba, fortified houses of earth",
               ethnic="Betammaribe (Somba)"),
    "DO": dict(high="Mont Sokbaro (658 m), Benin's highest", known="Djougou, an old caravan town", ethnic="Yom and Lokpa"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
