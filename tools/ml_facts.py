"""Mali's 19 regions and Bamako (Mali_plan.md): the config for tools/build_country.py and the Learning card facts. The count
built: the 19 regions of the 2012 law, brought in step by step (Taoudénit and Ménaka from 2016, the rest by 2023), and the
Bamako Capital District: 20 parts, all in force and drawn in OpenStreetMap (the alternative, the 8 old regions and Bamako,
isn't current). Northern Mali's conflict and the 2024 exit from ECOWAS: a plain line on the country card.
Card fact fields: see tools/at_facts.py; Mali's own three: empire (old empire or trading city), ethnic (main ethnic group),
music (music tradition). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/ml/wiki/);
facts not found are left out.
Shapes: OpenStreetMap's 20 (osm/admin4.geojson, ODbL: credited); fitted to Natural Earth's outline (FILL_A3).
Names: French, with and without accents, and English; Bambara on the cards where found.
Populations and areas: INSTAT, the 2022 census (RGPH-5; the regions' table in "Regions of Mali"); they add up to
22,671,478 (the census report's national total is 22,395,489: the table's regional figures are used). No games 5 and 6 (the
regions have no flags).
"""

A3, A2 = "MLI", "ML"
WINDOW = (-14.5, 7.0, 7.0, 27.5)      # Mali and its neighbours, with room for a tall phone screen
DETAIL = (-12.3, 10.1, 4.3, 25.0)     # where the high-resolution shoreline (the Niger and its inner delta) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INSTAT, 2022 census (RGPH-5, by region)", "2022", 22671478
LANDLOCKED = True
FLAGS = "no-flags"
FILL_A3 = True
CARVE = True   # (OpenStreetMap's Koulikoro region has no hole for Bamako: the capital is cut out of it)
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"ML-{c}"] for c in
              ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "BKO"]})
CAP_LL = {"Bamako": [-8.000, 12.650], "Kayes": [-11.433, 14.450], "Koulikoro": [-7.567, 12.867], "Sikasso": [-5.667, 11.317], "Ségou": [-6.267, 13.433],
          "Mopti": [-4.200, 14.483], "Timbuktu": [-3.000, 16.767], "Gao": [-0.050, 16.267], "Kidal": [1.400, 18.433], "Ménaka": [2.400, 15.917],
          "Taoudenni": [-3.983, 22.683], "Nioro du Sahel": [-9.600, 15.233], "Kita": [-9.483, 13.033], "Dioïla": [-6.783, 12.500], "Nara": [-7.283, 15.167],
          "Bougouni": [-7.483, 11.417], "Koutiala": [-5.467, 12.383], "San": [-4.900, 13.300], "Douentza": [-2.950, 15.000], "Bandiagara": [-3.617, 14.350]}

K = "Region"
_ASCII = str.maketrans("éèïÉ", "eeiE")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Region", f"Région de {name}"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "BKO": dict(name="Bamako", names=["Bamako Capital District", "District de Bamako", "Bamakɔ"], capital="Bamako", pop=4227569, area=252, kind="Capital district"),
    "1": P("Kayes", "Kayes", 1840329, 63210),
    "2": P("Koulikoro", "Koulikoro", 2255157, 47040),
    "3": P("Sikasso", "Sikasso", 1533123, 20800),
    "4": P("Ségou", "Ségou", 2455263, 52100),
    "5": P("Mopti", "Mopti", 935579, 26550),
    "6": P("Timbuktu", "Timbuktu", 974278, 206000, "Tombouctou", capAlt=["Tombouctou"]),
    "7": P("Gao", "Gao", 727517, 94846),
    "8": P("Kidal", "Kidal", 83192, 151430),
    "9": P("Ménaka", "Ménaka", 318876, 78100),
    "10": P("Taoudénit", "Taoudenni", 100358, 292000, "Taoudeni", capAlt=["Taoudénit"]),
    "11": P("Nioro", "Nioro du Sahel", 678061, 23350, capAlt=["Nioro"]),
    "12": P("Kita", "Kita", 681671, 35680),
    "13": P("Dioïla", "Dioïla", 675965, 12330),
    "14": P("Nara", "Nara", 307777, 31250),
    "15": P("Bougouni", "Bougouni", 1570979, 15964),
    "16": P("Koutiala", "Koutiala", 1169882, 14600),
    "17": P("San", "San", 820807, 14200),
    "18": P("Douentza", "Douentza", 446179, 23310),
    "19": P("Bandiagara", "Bandiagara", 868916, 24850),
}
NEW = "One of the regions of the 2012 law, in force since 2023"

FACTS = {
    "BKO": dict(local="Bamakɔ", demonym="Malian", dialect="Bambara (Bamanankan), the lingua franca; French", dish="Tô (millet porridge) and riz au gras (jollof-like rice)",
                drink="Bissap (hibiscus) and ginger juice", festival="The Bamako Encounters, the African photography biennale", club="Stade Malien and Djoliba AC",
                landmark="The National Museum, the Grand Market and the Niger bridges", historic="Bamako, a small town that became the French capital (1908)",
                known="The capital on the Niger, one of Africa's fastest-growing cities", company="Orange Mali and Banque de Développement du Mali",
                empire="The old Mali Empire's heartland lay just upriver", ethnic="Bambara, with every group", music="Salif Keita, Amadou & Mariam and the griots of the Mandé"),
    "6": dict(local="Tumbutu", landmark="The Djinguereber Mosque and Timbuktu's manuscripts", unesco="Timbuktu", historic="Timbuktu, a centre of Islamic learning and the trans-Saharan trade (14th-16th centuries)",
              known="Timbuktu, its mud mosques and its manuscripts", empire="Timbuktu, under the Mali and Songhai empires", ethnic="Tuareg, Songhai and Moors", music="Desert blues (Ali Farka Touré, Tinariwen)",
              river="Niger"),
    "5": dict(landmark="The Great Mosque of Djenné, the largest mud-brick building", unesco="Old Towns of Djenné", known="Djenné's mosque, Mopti's port on the Niger and the inner delta",
              empire="Djenné-Djenno, one of the oldest cities south of the Sahara", ethnic="Fulani, Bozo and Bambara", music="", river="Niger and Bani (the inner delta)",
              festival="The Crépissage, the yearly re-plastering of Djenné's mosque"),
    "19": dict(landmark="The Bandiagara Escarpment's cliff villages", unesco="Cliff of Bandiagara (Land of the Dogons)", known=f"{NEW}: the Dogon country", ethnic="Dogon",
               music="Dogon masked dances (dama)", empire="The Tellem cliff dwellings, before the Dogon"),
    "7": dict(landmark="The Tomb of Askia", unesco="Tomb of Askia", historic="Gao, capital of the Songhai Empire (15th-16th centuries)", known="Gao, the Askia's tomb and the Niger bend",
              empire="The Songhai Empire of Sonni Ali and Askia Muhammad", ethnic="Songhai and Tuareg", river="Niger"),
    "4": dict(known="Ségou, the Bambara kingdom's capital, and its river festival", festival="The Festival sur le Niger (February)", historic="Ségou, capital of the Bambara Empire (18th-19th centuries)",
              empire="The Bambara Empire of Ségou", ethnic="Bambara", music="The Festival sur le Niger's concerts", river="Niger", company="Office du Niger (rice irrigation)"),
    "1": dict(known="Kayes, the hottest town, and the Senegal river", river="Senegal", empire="The Ghana Empire's lands to the north", ethnic="Soninke and Khassonké",
              landmark="Médine's fort and the Félou and Gouina falls"),
    "2": dict(known="Koulikoro, the Niger river port, and the farmland round Bamako", empire="Kangaba, the Mali Empire's first capital (Sundiata Keita)", ethnic="Bambara and Malinké",
              river="Niger", music="The Kamablon of Kangaba, a sacred house re-roofed every seven years (UNESCO intangible heritage)"),
    "3": dict(known="Sikasso, 'the city of the Kénédougou', and the green, fruit-growing south", ethnic="Senufo", empire="The Kénédougou kingdom's Tata (walls) of Sikasso",
              music="Balafon music of the Senufo (UNESCO intangible heritage)"),
    "15": dict(known=f"{NEW}: Bougouni, gold and cotton", ethnic="Bambara and Fulani", company="Gold mines (Morila, Kalana)"),
    "16": dict(known=f"{NEW}: Koutiala, the cotton capital", ethnic="Minianka and Bambara"),
    "13": dict(known=f"{NEW}: Dioïla, cotton and gold", ethnic="Bambara"),
    "11": dict(known=f"{NEW}: Nioro du Sahel and the Sahel's herders", ethnic="Soninke, Fulani and Moors", empire="The Kaarta kingdom"),
    "12": dict(known=f"{NEW}: Kita and the Manding mountains", ethnic="Malinké"),
    "14": dict(known=f"{NEW}: Nara, near the Mauritanian border", ethnic="Soninke, Fulani and Moors", empire="Koumbi Saleh, capital of the Ghana Empire, is across the border"),
    "17": dict(known=f"{NEW}: San and the Bani river", ethnic="Bobo and Bambara", river="Bani"),
    "18": dict(known=f"{NEW}: Douentza and the Gourma's elephants", ethnic="Fulani and Dogon", wonder="The Gourma's desert elephants and the Hombori mountains (Hand of Fatima)"),
    "8": dict(known="Kidal, the Tuareg Adrar des Ifoghas, and the north's rebellions", ethnic="Tuareg", music="Tinariwen, the Tuareg desert-blues band, formed by fighters from Kidal",
              wonder="The Adrar des Ifoghas mountains"),
    "9": dict(known="Ménaka, created in 2016, on the Niger border", ethnic="Tuareg and Fulani"),
    "10": dict(known="Taoudénit, the empty far north and its salt mines, created in 2016", ethnic="Moors and Tuareg", empire="The Taoudenni salt caravans (the azalai)"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
