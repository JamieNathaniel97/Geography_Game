"""Côte d'Ivoire's 14 districts (Cote_d_Ivoire_plan.md): the config for tools/build_country.py and the Learning card facts.
The default decided 2026-12-02: the 14 districts, the top level since 2011 (12, and the autonomous districts of Abidjan
and Yamoussoukro); the 31 regions are downloaded for a second set later. Yamoussoukro is the capital, Abidjan the largest
city: both cards say so.
Card fact fields: see tools/at_facts.py; Côte d'Ivoire's own three: cocoa (cocoa or coffee), ethnic (main ethnic group),
music (music or mask tradition). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ci/wiki/); facts not found are left out.
Shapes: geoBoundaries CIV ADM1 (CC BY 4.0, World Bank/OCHA: credited).
Names: French, with and without accents, and English.
Populations and areas: INS, the 2014 census (the districts' table in "Districts of Ivory Coast"); they add up to the
national total, 22,671,331. (The 2021 census was downloaded for only a few regions, so the 2014 one keeps the districts
comparable.) No games 5 and 6 (the districts have no symbols).
"""

A3, A2 = "CIV", "CI"
WINDOW = (-10.5, 2.0, -0.5, 13.5)     # Côte d'Ivoire and its neighbours, with room for a tall phone screen
DETAIL = (-8.7, 4.3, -2.4, 10.8)      # where the high-resolution shoreline (lagoons, Lake Kossou) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INS, 2014 census", "2014", 22671331
FLAGS = "no-flags"
FILL_A3 = True   # (geoBoundaries' borders and Natural Earth's differ: fitted to the outline, no white slivers)
SHAPES = dict(file="geoboundaries/CIV_ADM1.geojson", name="shapeName", groups={
    "AB": ["District Autonome D'Abidjan"], "YM": ["District Autonome De Yamoussoukro"], "BS": ["Bas-Sassandra"], "CM": ["Comoe"],
    "DN": ["Denguele"], "GD": ["Goh-Djiboua"], "LC": ["Lacs"], "LG": ["Lagunes"], "MG": ["Montagnes"], "SM": ["Sassandra-Marahoue"],
    "SV": ["Savanes"], "VB": ["Valle Du Bandama"], "WR": ["Woroba"], "ZZ": ["Zanzan"]})
CAP_LL = {"Abidjan": [-4.008, 5.360], "Yamoussoukro": [-5.276, 6.827], "San-Pédro": [-6.637, 4.748], "Abengourou": [-3.496, 6.730],
          "Odienné": [-7.564, 9.510], "Gagnoa": [-5.951, 6.131], "Dimbokro": [-4.706, 6.646], "Dabou": [-4.377, 5.326], "Man": [-7.554, 7.412],
          "Daloa": [-6.452, 6.877], "Korhogo": [-5.629, 9.458], "Bouaké": [-5.031, 7.690], "Séguéla": [-6.673, 7.961], "Bondoukou": [-2.800, 8.040]}

K = "District"
_ASCII = str.maketrans("éèêôÉ", "eeeoE")


def P(name, fr, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} District", fr, fr.translate(_ASCII)] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "AB": dict(name="Abidjan", names=["Abidjan Autonomous District", "District Autonome d'Abidjan"], capital="Abidjan", pop=4707404, area=2119,
               kind="Autonomous district (the largest city)"),
    "YM": dict(name="Yamoussoukro", names=["Yamoussoukro Autonomous District", "District Autonome de Yamoussoukro", "Yamusukro"], capital="Yamoussoukro",
               capAlt=["Yamusukro"], pop=355573, area=3500, kind="Autonomous district (the capital)"),
    "BS": P("Bas-Sassandra", "District du Bas-Sassandra", "San-Pédro", 2280548, 25800, "Lower Sassandra", capAlt=["San Pedro"]),
    "CM": P("Comoé", "District du Comoé", "Abengourou", 1203052, 14173),
    "DN": P("Denguélé", "District du Denguélé", "Odienné", 289779, 20997),
    "GD": P("Gôh-Djiboua", "District du Gôh-Djiboua", "Gagnoa", 1605286, 17580, "Goh Djiboua"),
    "LC": P("Lacs", "District des Lacs", "Dimbokro", 1258604, 28500, "Lakes", "Lakes District"),
    "LG": P("Lagunes", "District des Lagunes", "Dabou", 1478047, 23280, "Lagoons", "Lagoons District"),
    "MG": P("Montagnes", "District des Montagnes", "Man", 2371920, 31050, "Mountains", "Mountains District"),
    "SM": P("Sassandra-Marahoué", "District du Sassandra-Marahoué", "Daloa", 2293304, 23940, "Sassandra Marahoue"),
    "SV": P("Savanes", "District des Savanes", "Korhogo", 1607497, 40210, "Savannas", "Savannas District"),
    "VB": P("Vallée du Bandama", "District de la Vallée du Bandama", "Bouaké", 1440826, 28518, "Bandama Valley", "Vallee du Bandama"),
    "WR": P("Woroba", "District du Woroba", "Séguéla", 845139, 31088),
    "ZZ": P("Zanzan", "District du Zanzan", "Bondoukou", 934352, 38251),
}

FACTS = {
    "AB": dict(local="District Autonome d'Abidjan", demonym="Abidjanais", dish="Attiéké (cassava couscous) with grilled fish, and alloco (fried plantain)",
               drink="Bangui (palm wine) and gnamakoudji (ginger juice)", festival="FEMUA (the Anoumabo urban music festival)", club="ASEC Mimosas and Africa Sports",
               landmark="The Plateau's skyline, the Saint Paul Cathedral and Banco National Park", historic="The capital from 1934 to 1983, still the seat of government in practice",
               known="West Africa's business hub, 'the Manhattan of Africa' on the Ébrié Lagoon, and the biggest port", company="Port of Abidjan, Orange Côte d'Ivoire and SIFCA",
               person="Didier Drogba (footballer, born in Abidjan)", cocoa="The Port of Abidjan ships much of the world's cocoa", ethnic="Every group: Akan, Mandé, Krou and Gur",
               music="Coupé-décalé and zouglou, born in Abidjan's nightclubs"),
    "YM": dict(local="District Autonome de Yamoussoukro", landmark="The Basilica of Our Lady of Peace, one of the largest churches in the world",
               historic="Félix Houphouët-Boigny's home village, made the capital in 1983", person="Félix Houphouët-Boigny (first president, born near Yamoussoukro)",
               known="The capital, its basilica and the presidential palace's crocodile lakes", ethnic="Baoulé", cocoa="Cocoa farms of the Baoulé country"),
    "SM": dict(local="District du Sassandra-Marahoué", known="Daloa, the cocoa heartland and the Marahoué National Park", cocoa="The cocoa heartland round Daloa",
               ethnic="Bété and Gouro", music="Gouro masks (Zaouli dance, UNESCO intangible heritage)"),
    "BS": dict(local="District du Bas-Sassandra", wonder="Taï National Park, the largest remnant of West Africa's rainforest", unesco="Taï National Park",
               known="San-Pédro, the world's biggest cocoa port, and Taï's rainforest", company="Port of San-Pédro", cocoa="San-Pédro's cocoa exports", ethnic="Krou and Bété"),
    "MG": dict(local="District des Montagnes", high="Mount Nimba (1,752 m), the highest point, on the Guinea border", wonder="Mount Nimba and the Dents de Man", unesco="Mount Nimba Strict Nature Reserve (shared with Guinea)",
               known="Man's mountains and waterfalls, and the Dan masks", ethnic="Dan (Yacouba) and Wè (Guéré)", music="Dan masks and stilt dancers", cocoa="Coffee and cocoa of the west"),
    "VB": dict(local="District de la Vallée du Bandama", known="Bouaké, the second city, and its cotton and textiles", city="Bouaké", ethnic="Baoulé",
               music="Baoulé masks (Goli dance) and gold weights"),
    "SV": dict(local="District des Savanes", known="Korhogo's woven cloth and paintings, and the northern savanna", ethnic="Senufo",
               music="Senufo masks and the Poro society", landmark="Korhogo's painted cloth (toiles de Korhogo)"),
    "ZZ": dict(local="District du Zanzan", wonder="Comoé National Park, one of West Africa's largest", unesco="Comoé National Park",
               known="Comoé National Park and Bondoukou's mosques", ethnic="Abron and Lobi"),
    "CM": dict(local="District du Comoé", landmark="Grand-Bassam's colonial quarter", unesco="Historic Town of Grand-Bassam",
               historic="Grand-Bassam, the first colonial capital (1893-1896)", known="Grand-Bassam's beaches and old French town, and Abengourou's Agni kingdom",
               ethnic="Agni (Anyi)", cocoa="Cocoa round Abengourou", music="The Abissa festival of the N'zima (Grand-Bassam)"),
    "LG": dict(local="District des Lagunes", known="The lagoons west of Abidjan, palm oil and rubber", ethnic="Adjoukrou, Ébrié and Alladian"),
    "GD": dict(local="District du Gôh-Djiboua", known="Gagnoa and Divo, cocoa towns", ethnic="Bété and Dida", cocoa="Cocoa round Gagnoa and Divo", music="Bété music (Ernesto Djédjé's ziglibithy)"),
    "LC": dict(local="District des Lacs", wonder="Lake Kossou, the largest lake, made by the Kossou dam", known="Lake Kossou and the Baoulé country", ethnic="Baoulé", cocoa="Cocoa and coffee"),
    "WR": dict(local="District du Woroba", known="Séguéla's diamonds and the Mandé north-west", ethnic="Malinké (Mandé)"),
    "DN": dict(local="District du Denguélé", known="Odienné and the empty north-west, on the Guinea and Mali borders", ethnic="Malinké"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
