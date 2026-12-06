"""Burkina Faso's 17 regions (Burkina_Faso_plan.md): the config for tools/build_country.py and the Learning card facts.
**The count built: 17**, the regions of the July 2025 decree, with their new local-language names (the old ones accepted
too). The 17 are made of whole provinces, so they're dissolved from geoBoundaries' 45 provinces (ADM2; no source draws the
17 yet, and the 13 old regions are out of date): Sourou split off Boucle du Mouhoun (now Bankui), the Est made Goulmou,
Sirba and Tapoa, the Sahel made Liptako and Soum; the other nine renamed. The 2022 coups and the jihadist conflict: the
country card's government line ("Military junta"), nothing drawn.
Card fact fields: see tools/at_facts.py; Burkina Faso's own three: ethnic (main ethnic group), kingdom (traditional
kingdom or chief), craft (craft, film or festival). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/bf/wiki/); facts not found are left out.
Shapes: geoBoundaries BFA ADM2 (CC BY 4.0: credited), the 45 provinces dissolved into the 17; fitted to Natural Earth's
outline (FILL_A3).
Populations: INSD, the 2019 census by province (provisional, the table in "Provinces of Burkina Faso"), added up for each
region; they add up to 20,487,979 (the final national total is 20,505,155). Areas: the decree's table in "Regions of Burkina
Faso". No games 5 and 6 (the regions have no flags).
"""

A3, A2 = "BFA", "BF"
WINDOW = (-7.5, 7.5, 4.5, 17.0)       # Burkina Faso and its neighbours, with room for a tall phone screen
DETAIL = (-5.6, 9.3, 2.5, 15.2)       # where the high-resolution shoreline (lakes and rivers) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INSD, 2019 census by province (provisional), added up by region", "2019", 20487979
LANDLOCKED = True
FLAGS = "no-flags"
FILL_A3 = True

# the 2019 census by province (the names as in geoBoundaries' file)
PROV = {"Bale": 297367, "Bam": 473955, "Banwa": 345749, "Bazega": 280793, "Bougouriba": 153606, "Boulgou": 736559, "Boulkiemde": 689184, "Comoe": 632695,
        "Ganzourgou": 481794, "Gnagna": 675897, "Gourma": 437242, "Houet": 1509377, "Ioba": 265876, "Kadiogo": 3032668, "Kenedougou": 399836, "Komonjdjari": 105584,
        "Kompienga": 117672, "Kossi": 355655, "Koulpelogo": 361586, "Kouritenga": 479930, "Kourweogo": 181202, "Leraba": 179367, "Loroum": 198178, "Mouhoun": 391325,
        "Nahouri": 195608, "Namentenga": 512529, "Nayala": 223090, "Noumbiel": 98883, "Oubritenga": 314514, "Oudalan": 158146, "Passore": 457781, "Poni": 355665,
        "Sanguie": 391520, "Sanmatenga": 885642, "Seno": 404104, "Sissili": 336972, "Soum": 363633, "Sourou": 284947, "Tapoa": 605110, "Tuy": 329162,
        "Yagha": 169024, "Yatenga": 824994, "Ziro": 241663, "Zondoma": 239955, "Zoundweogo": 311940}
# the 17 regions: their provinces
REG = {"01": ["Bale", "Banwa", "Mouhoun"], "SRU": ["Kossi", "Nayala", "Sourou"], "02": ["Comoe", "Leraba"], "03": ["Kadiogo"],
       "04": ["Boulgou", "Koulpelogo", "Kouritenga"], "05": ["Bam", "Namentenga", "Sanmatenga"], "06": ["Boulkiemde", "Sanguie", "Sissili", "Ziro"],
       "07": ["Bazega", "Nahouri", "Zoundweogo"], "08": ["Gourma", "Kompienga"], "SIR": ["Gnagna", "Komonjdjari"], "TAP": ["Tapoa"],
       "09": ["Houet", "Kenedougou", "Tuy"], "10": ["Loroum", "Passore", "Yatenga", "Zondoma"], "11": ["Ganzourgou", "Kourweogo", "Oubritenga"],
       "12": ["Oudalan", "Seno", "Yagha"], "SOM": ["Soum"], "13": ["Bougouriba", "Ioba", "Noumbiel", "Poni"]}
assert sorted(p for v in REG.values() for p in v) == sorted(PROV)
SHAPES = dict(file="geoboundaries/BFA_ADM2.geojson", name="shapeName", groups=REG)
CAP_LL = {"Dédougou": [-3.461, 12.463], "Tougan": [-3.067, 13.067], "Banfora": [-4.758, 10.633], "Ouagadougou": [-1.520, 12.370], "Tenkodogo": [-0.370, 11.780],
          "Kaya": [-1.084, 13.092], "Koudougou": [-2.363, 12.253], "Manga": [-1.073, 11.664], "Fada N'Gourma": [0.349, 12.062], "Bogandé": [-0.138, 12.969],
          "Diapaga": [1.789, 12.071], "Bobo-Dioulasso": [-4.297, 11.178], "Ouahigouya": [-2.421, 13.583], "Ziniaré": [-1.298, 12.582], "Dori": [-0.034, 14.035],
          "Djibo": [-1.631, 14.102], "Gaoua": [-3.183, 10.333]}

K = "Region"
_ASCII = str.maketrans("éèôÉ", "eeoE")


def P(code, name, old, seat, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    nm = [plain, f"{name} Region", f"Région du {name}"] + ([old, f"{old} Region"] if old else []) + list(names)
    return dict(name=name, names=[n for n in dict.fromkeys(nm) if n != name], capital=seat,
                capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat],
                pop=sum(PROV[p] for p in REG[code]), area=area, **{"kind": K, **kw})


PARTS = {
    "03": P("03", "Kadiogo", "Centre", "Ouagadougou", 2869, capAlt=["Ouaga"]),
    "01": P("01", "Bankui", "", "Dédougou", 19722),
    "SRU": P("SRU", "Sourou", "", "Tougan", 14611),
    "02": P("02", "Tannounyan", "Cascades", "Banfora", 18424),
    "04": P("04", "Nakambé", "Centre-Est", "Tenkodogo", 14710),
    "05": P("05", "Kuilsé", "Centre-Nord", "Kaya", 19677),
    "06": P("06", "Nando", "Centre-Ouest", "Koudougou", 21752),
    "07": P("07", "Nazinon", "Centre-Sud", "Manga", 11457),
    "08": P("08", "Goulmou", "", "Fada N'Gourma", 18143, capAlt=["Fada", "Fada N'gourma", "Fada Ngourma"]),
    "SIR": P("SIR", "Sirba", "", "Bogandé", 13513),
    "TAP": P("TAP", "Tapoa", "", "Diapaga", 14572),
    "09": P("09", "Guiriko", "Hauts-Bassins", "Bobo-Dioulasso", 25343, "Gwiriko", capAlt=["Bobo Dioulasso", "Bobo"]),
    "10": P("10", "Yaadga", "Nord", "Ouahigouya", 16414),
    "11": P("11", "Oubri", "Plateau-Central", "Ziniaré", 8545, "Plateau Central"),
    "12": P("12", "Liptako", "", "Dori", 23155),
    "SOM": P("SOM", "Soum", "", "Djibo", 12205),
    "13": P("13", "Djôrô", "Sud-Ouest", "Gaoua", 16153, "Djoro"),
}
PARTS["01"]["names"] += ["Boucle du Mouhoun"]  # (most of the old region: Sourou was split off)
PARTS["08"]["names"] += ["Est"]                # (the old Est's heart: Sirba and Tapoa were split off)
PARTS["12"]["names"] += ["Sahel"]              # (the old Sahel's heart: Soum was split off)

NEW = "One of the regions of the July 2025 decree"
FACTS = {
    "03": dict(demonym="Burkinabè", dialect="Mooré, Dioula and Fulfulde; French", dish="Tô (millet or sorghum porridge) with sauce, and riz gras", drink="Dolo (millet beer) and bissap",
               club="Étoile Filante and ASFA Yennenga", festival="FESPACO, Africa's biggest film festival (every two years)", landmark="The Place des Cinéastes and the Mogho Naba's palace",
               known="The capital, Ouagadougou ('Ouaga'); formerly the Centre region", company="SONABEL and Air Burkina", historic="The Mossi kingdom of Ouagadougou",
               ethnic="Mossi, with every group", kingdom="The Mogho Naba, king of the Mossi, and his Friday morning ceremony", craft="SIAO, the international arts and crafts fair"),
    "09": dict(kingdom="The Gwiriko kingdom of the Ouattara (18th century), which gave the region its name", landmark="The Grand Mosque of Bobo-Dioulasso (mud brick, about 1893)",
               known="Bobo-Dioulasso, the second city, and its old quarter (Kibidwé); formerly Hauts-Bassins", ethnic="Bobo and Dioula",
               craft="The National Culture Week (Semaine Nationale de la Culture), every two years", company="SOFITEX, the cotton company"),
    "13": dict(unesco="Ruins of Loropéni", known="Gaoua and the Lobi country; formerly Sud-Ouest", ethnic="Lobi, Dagara and Birifor", craft="The djoro, the Lobi initiation that gave the region its name"),
    "02": dict(wonder="The Karfiguéla falls (the Banfora cascades) and the Sindou Peaks", known="Banfora, its sugar cane and waterfalls; formerly Cascades", company="SN-SOSUCO, the sugar company",
               ethnic="Senufo, Turka and Gouin"),
    "04": dict(river="Nakambé (White Volta)", known="Tenkodogo and the Bissa country; formerly Centre-Est", ethnic="Bissa and Mossi", kingdom="Tenkodogo, one of the oldest Mossi kingdoms"),
    "05": dict(known="Kaya, its leatherwork, and families displaced by the conflict; formerly Centre-Nord", wonder="Lake Bam, the largest natural lake", ethnic="Mossi", craft="Kaya's leatherwork"),
    "06": dict(known="Koudougou, the third city; formerly Centre-Ouest", ethnic="Gurunsi (Lyele, Nuni) and Mossi"),
    "07": dict(known="Manga, Pô and the Kassena country; formerly Centre-Sud", wonder="The elephants of the Nazinga game ranch", ethnic="Kassena and Mossi",
               craft="The painted houses of the Kassena at Tiébélé"),
    "11": dict(known="Ziniaré and the Laongo granite sculpture park; formerly Plateau-Central", ethnic="Mossi", kingdom="Oubri, grandson of Ouédraogo and founder of the kingdom of Ouagadougou",
               craft="The Laongo granite sculpture symposium"),
    "10": dict(known="Ouahigouya, capital of the Yatenga kingdom; formerly Nord", ethnic="Mossi and Fulani", kingdom="The Mossi kingdom of Yatenga, ruled from Ouahigouya"),
    "01": dict(known="Dédougou and the cotton country of the Mouhoun's bend (most of the old Boucle du Mouhoun)", river="Mouhoun (Black Volta)", ethnic="Bwa and Marka",
               craft="FESTIMA, the festival of masks at Dédougou"),
    "SRU": dict(known=f"{NEW}: Tougan and the Sourou valley's irrigated farms", river="Sourou", ethnic="San (Samo) and Marka"),
    "08": dict(known="Fada N'Gourma, the gateway to the east (the heart of the old Est)", ethnic="Gourmantché", kingdom="The Gulmu kingdom of the Gourmantché, at Fada N'Gourma"),
    "SIR": dict(known=f"{NEW}: Bogandé and the Gnagna", ethnic="Gourmantché and Fulani"),
    "TAP": dict(known=f"{NEW}: Diapaga and W National Park", unesco="W-Arly-Pendjari Complex", wonder="W and Arly National Parks, with elephants and lions", ethnic="Gourmantché"),
    "12": dict(known="Dori and Gorom-Gorom in the Sahel, hit by jihadist attacks (the heart of the old Sahel)", historic="The Fulani emirate of Liptako (19th century), at Dori",
               ethnic="Fulani and Tuareg", craft="Gorom-Gorom's Thursday market"),
    "SOM": dict(known=f"{NEW}: Djibo, besieged in the jihadist conflict", ethnic="Fulani"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
