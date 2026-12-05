"""Algeria's 69 wilayas (provinces) since the 2025 law (Algeria_plan.md): the config for tools/build_country.py and the
Learning card facts. Card fact fields: see tools/at_facts.py; Algeria's own three: region (the Tell, the High Plateaus, the
Sahara, Kabylie...), amazigh (Amazigh / Berber area), ruins (Roman or ancient ruins). The local name is the wilaya's name
in Arabic and Tamazight (Tifinagh), from OpenStreetMap. Written from general knowledge and the downloaded Wikipedia
articles (tools/downloads/dz/wiki/); facts not found are left out.
Shapes: OpenStreetMap's wilayas (tools/downloads/dz/osm/admin4.geojson; ODbL: "© OpenStreetMap contributors" on the map),
68 of the 69: El Aricha (DZ-63, 2025) isn't mapped as a wilaya yet, so it's made from its two daïras (El Aricha and Sidi
Djilali, its 4 communes by the law; osm/admin6.geojson) and cut from Tlemcen. Written to
tools/downloads/dz/wilayas69.geojson on first use; cut to Natural Earth's outline (CLIP_A3) and carved (CARVE).
Populations: the 2008 census (ONS), the last: the 48 wilayas of then (via City Population), less the 21 wilayas made from
them in 2019 and 2025 (their 2008 populations, the sums of their communes, from their Wikipedia articles); they add up to
the 2008 total, 34,080,030. Areas: worked out from the shapes (most articles give the areas before the splits). No games
5 and 6 (no wilaya flags).
"""
import pathlib as _pl
import re as _re

A3, A2 = "DZA", "DZ"
CONT = "Africa"
WINDOW = (-14.0, 15.5, 16.5, 39.5)    # Algeria, the Mediterranean and the Sahara round it, with room for a tall phone screen
DETAIL = (-9.2, 18.4, 12.5, 38.0)     # where the high-resolution shoreline was cut (wide enough that the detail level loads round Algiers)
POP_SOURCE, POP_YEAR, TOTAL = "ONS, 2008 census (the last), by the wilayas of 2025", "2008", 34080030
FLAGS = "no-flags"
CLIP_A3 = True
CARVE = True

_D = _pl.Path(__file__).resolve().parent / "downloads" / "dz"
_F = _D / "wilayas69.geojson"
if not _F.exists():
    import geopandas as _gpd
    from shapely.ops import unary_union as _uu
    _a = _gpd.read_file(_D / "osm" / "admin4.geojson")[["ISO3166-2", "name", "geometry"]]
    _d = _gpd.read_file(_D / "osm" / "admin6.geojson")
    _ar = _uu(list(_d[_d["name:fr"].isin(["Daïra d'El Aricha", "Daïra Sidi Djilali"])].geometry))
    _a.loc[_a["ISO3166-2"] == "DZ-13", "geometry"] = _a[_a["ISO3166-2"] == "DZ-13"].geometry.difference(_ar)
    _new = _gpd.GeoDataFrame([{"ISO3166-2": "DZ-63", "name": "العريشة ⵍⴻⵄⵔⵉⵛⴰ", "geometry": _ar}], crs=_a.crs)
    _gpd.pd.concat([_a, _new], ignore_index=True).to_file(_F, driver="GeoJSON")

import geopandas as _gpd2  # noqa: E402
_W = _gpd2.read_file(_F)
_AREA = {r["ISO3166-2"][3:]: round(a / 1e6) for r, a in zip(_W.to_dict("records"), _W.to_crs(6933).area)}
_LOCAL = {}
for _r in _W.to_dict("records"):  # the Arabic and the Tifinagh words of OpenStreetMap's name (its Latin dropped)
    _ara = " ".join(w for w in _r["name"].split() if _re.search(r"[؀-ۿ]", w))
    _tfn = " ".join(w for w in _r["name"].split() if _re.search(r"[ⴰ-⵿]", w))
    _LOCAL[_r["ISO3166-2"][3:]] = " · ".join(x for x in (_ara, _tfn) if x)

SHAPES = dict(file="wilayas69.geojson", name="ISO3166-2", groups={f"{i:02d}": [f"DZ-{i:02d}"] for i in range(1, 70)})

# the 48 wilayas' 2008 census (ONS, via City Population), less the wilayas made from them (their communes' 2008 sums)
_OLD = {"01": 399714, "02": 1002088, "03": 455602, "04": 621612, "05": 1119791, "06": 912577, "07": 721356, "08": 270061, "09": 1002937, "10": 695583,
        "11": 176637, "12": 648703, "13": 949135, "14": 846823, "15": 1127607, "16": 2988145, "17": 1092184, "18": 636948, "19": 1489979, "20": 330641,
        "21": 898680, "22": 604744, "23": 609499, "24": 482430, "25": 938475, "26": 819932, "27": 737118, "28": 990591, "29": 784073, "30": 558558,
        "31": 1454078, "32": 228624, "33": 52333, "34": 628475, "35": 802083, "36": 408414, "37": 49149, "38": 294476, "39": 647548, "40": 386683,
        "41": 438127, "42": 591010, "43": 766886, "44": 766013, "45": 192891, "46": 371239, "47": 363598, "48": 726180}
_NEW = {"49": ("01", 122019), "50": ("01", 20930), "51": ("07", 174219), "52": ("08", 50163), "53": ("11", 50392), "54": ("11", 11202),
        "55": ("30", 247221), "56": ("33", 17618), "57": ("39", 162267), "58": ("47", 57276),
        "59": ("03", 175843), "60": ("05", 179210), "61": ("07", 43110), "62": ("12", 98441), "63": ("13", 30614), "64": ("14", 120131),
        "65": ("17", 251038), "66": ("17", 220069), "67": ("26", 246920), "68": ("28", 384045), "69": ("32", 43277)}
_POP = dict(_OLD)
for _c, (_from, _p) in _NEW.items():
    _POP[_c] = _p
    _POP[_from] -= _p

_N = {"01": "Adrar", "02": "Chlef", "03": "Laghouat", "04": "Oum El Bouaghi", "05": "Batna", "06": "Béjaïa", "07": "Biskra", "08": "Béchar", "09": "Blida",
      "10": "Bouïra", "11": "Tamanrasset", "12": "Tébessa", "13": "Tlemcen", "14": "Tiaret", "15": "Tizi Ouzou", "16": "Algiers", "17": "Djelfa", "18": "Jijel",
      "19": "Sétif", "20": "Saïda", "21": "Skikda", "22": "Sidi Bel Abbès", "23": "Annaba", "24": "Guelma", "25": "Constantine", "26": "Médéa",
      "27": "Mostaganem", "28": "M'Sila", "29": "Mascara", "30": "Ouargla", "31": "Oran", "32": "El Bayadh", "33": "Illizi", "34": "Bordj Bou Arréridj",
      "35": "Boumerdès", "36": "El Tarf", "37": "Tindouf", "38": "Tissemsilt", "39": "El Oued", "40": "Khenchela", "41": "Souk Ahras", "42": "Tipaza",
      "43": "Mila", "44": "Aïn Defla", "45": "Naâma", "46": "Aïn Témouchent", "47": "Ghardaïa", "48": "Relizane", "49": "Timimoun",
      "50": "Bordj Badji Mokhtar", "51": "Ouled Djellal", "52": "Béni Abbès", "53": "In Salah", "54": "In Guezzam", "55": "Touggourt", "56": "Djanet",
      "57": "El M'Ghair", "58": "El Menia", "59": "Aflou", "60": "Barika", "61": "El Kantara", "62": "Bir El Ater", "63": "El Aricha", "64": "Ksar Chellala",
      "65": "Aïn Oussera", "66": "Messaad", "67": "Ksar El Boukhari", "68": "Bou Saâda", "69": "El Abiodh Sidi Cheikh"}
_ALT = {"10": ["Bouira"], "16": ["Alger", "El Djazaïr", "Algiers Province"], "34": ["Bordj Bou Arreridj"], "36": ["El Taref"], "42": ["Tipasa"], "45": ["Naama"],
        "47": ["Ghardaia"], "49": ["Timimoune"], "50": ["Bordj Baji Mokhtar"], "52": ["Beni Abbes"], "58": ["El Meniaa", "El Ménéa"], "65": ["Aïn Oussara", "Ain Oussera"],
        "68": ["Bou Saada", "Boussaâda"], "28": ["Msila"], "57": ["El Meghaier", "El Mghair"], "22": ["Sidi Bel Abbes"], "02": ["Ech Cheliff"]}
CAP_LL = {"Timimoun": [0.233, 29.263], "Bordj Badji Mokhtar": [0.950, 21.330], "Ouled Djellal": [5.067, 34.417], "Béni Abbès": [-2.167, 30.133],
          "In Salah": [2.467, 27.197], "In Guezzam": [5.767, 19.567], "Touggourt": [6.067, 33.100], "Djanet": [9.484, 24.553], "El M'Ghair": [5.917, 33.950],
          "El Menia": [2.883, 30.583], "Aflou": [2.100, 34.117], "Barika": [5.367, 35.383], "El Kantara": [5.700, 35.217], "Bir El Ater": [8.067, 34.750],
          "El Aricha": [-1.267, 34.217], "Ksar Chellala": [2.317, 35.217], "Aïn Oussera": [2.900, 35.450], "Messaad": [3.500, 34.167],
          "Ksar El Boukhari": [2.750, 35.883], "Bou Saâda": [4.183, 35.217], "El Abiodh Sidi Cheikh": [0.533, 32.900], "Illizi": [8.483, 26.483],
          "Tindouf": [-8.150, 27.667], "Naâma": [-0.317, 33.267], "El Bayadh": [1.017, 33.683], "Adrar": [-0.283, 27.867], "Tamanrasset": [5.522, 22.785],
          "Algiers": [3.059, 36.754], "Boumerdès": [3.477, 36.766], "El Tarf": [8.314, 36.767], "Tissemsilt": [1.811, 35.607], "Khenchela": [7.143, 35.436],
          "Tipaza": [2.447, 36.589], "Mila": [6.264, 36.450], "Aïn Defla": [1.968, 36.264], "Aïn Témouchent": [-1.140, 35.297], "Relizane": [0.556, 35.737]}
_REG = {c: "The Sahara" for c in ("01", "08", "11", "30", "33", "37", "39", "47", "49", "50", "52", "53", "54", "55", "56", "57", "58")}
_REG.update({c: "The High Plateaus" for c in ("03", "05", "12", "14", "17", "20", "28", "32", "34", "38", "40", "45", "59", "60", "62", "64", "65", "66", "67", "68", "69", "63")})
_REG.update({c: "The Saharan Atlas and the Ziban oases" for c in ("07", "51", "61")})
_REG.update({c: "Kabylie, in the Tell" for c in ("06", "10", "15")})

K = "Province (wilaya)"
PARTS = {}
for _c in sorted(_N):
    _n = _N[_c]
    PARTS[_c] = dict(name=_n, names=[f"{_n} Province", f"Wilaya de {_n}", f"Wilaya d'{_n}", f"{_n} wilaya"] + _ALT.get(_c, []), capital=_n,
                     capAlt=_ALT.get(_c, []), pop=_POP[_c], area=_AREA[_c], kind=K + (" since 2025" if int(_c) >= 59 else " since 2019" if int(_c) >= 49 else ""))
PARTS["16"]["kind"] = "Capital province (wilaya)"
PARTS["43"]["notTypo"] = PARTS["28"]["names"][:] + ["M'Sila", "Msila"]
PARTS["28"]["notTypo"] = PARTS["43"]["names"][:] + ["Mila"]

_FACTS = {
    "06": dict(dialect="Kabyle Tamazight", wonder="Gouraya National Park", landmark="Béjaïa's Casbah and Cap Carbon lighthouse",
               known="Béjaïa, Kabylie's port, and its mountains", amazigh="Kabylie: Kabyle is spoken by most", ruins="Saldae, Roman Béjaïa"),
    "15": dict(dialect="Kabyle Tamazight", wonder="Djurdjura National Park", high="Lalla Khedidja (2,308 m), in the Djurdjura", known="The heart of Kabylie: mountain villages, olives and figs",
               festival="Yennayer, the Amazigh New Year", amazigh="Kabylie, the largest Amazigh-speaking region", person="Lounès Matoub (Kabyle singer)"),
    "10": dict(dialect="Kabyle Tamazight", wonder="Djurdjura (south side)", known="Bouïra and the Djurdjura's southern slopes", amazigh="Kabylie (west)"),
    "16": dict(dish="Couscous and chorba", club="MC Alger and USM Alger", landmark="The Casbah of Algiers and Notre-Dame d'Afrique", unesco="The Kasbah of Algiers",
               known="The capital, 'Alger la Blanche', on its bay", company="Sonatrach (oil and gas) and Air Algérie", person="Albert Camus (writer, born near Annaba; grew up in Algiers)",
               region="The Tell (the coast)"),
    "31": dict(club="MC Oran", landmark="Santa Cruz Fort and chapel above the city", known="Oran, Algeria's second city and the home of raï music", festival="The Oran raï festival",
               region="The Tell (the west coast)", amazigh=""),
    "25": dict(landmark="Constantine's bridges over the Rhumel gorge", known="'The city of bridges', on a rock above a gorge", historic="Cirta, capital of Numidia",
               region="The Tell (the east)", ruins="Cirta, the Numidian capital, and Tiddis"),
    "05": dict(wonder="The Aurès mountains", landmark="Timgad, a Roman town laid out on a grid", unesco="Timgad", known="The Aurès, the Chaoui people and Timgad",
               amazigh="The Aurès: Chaoui Tamazight", ruins="Timgad and Lambaesis"),
    "19": dict(landmark="Djémila's Roman ruins", unesco="Djémila", known="Sétif and Djémila", ruins="Djémila (Cuicul), a Roman town in the mountains", region="The High Plateaus"),
    "42": dict(landmark="Tipaza's Roman ruins by the sea and the Royal Mausoleum of Mauretania", unesco="Tipasa", known="Tipaza's ruins and beaches", ruins="Tipasa, Punic and Roman",
               region="The Tell (the coast)"),
    "13": dict(landmark="The Great Mosque of Tlemcen and Mansourah's ruins", known="Tlemcen, 'the pearl of the Maghreb', and Andalusian music", historic="The Zayyanid kingdom (13th–16th century)",
               region="The Tell (the west)", ruins="Mansourah, a Marinid fortress town"),
    "23": dict(landmark="The Basilica of St Augustine and Hippo's ruins", known="Annaba, steel (El Hadjar) and St Augustine's Hippo", person="St Augustine (bishop of Hippo)",
               ruins="Hippo Regius", region="The Tell (the east coast)"),
    "47": dict(landmark="The five walled towns of the M'zab valley", unesco="M'Zab Valley", known="The M'zab valley's Ibadi towns", amazigh="The Mozabite (Tumzabt) speakers",
               region="The Sahara"),
    "56": dict(wonder="The Tassili n'Ajjer, with thousands of rock paintings", unesco="Tassili n'Ajjer", known="The Tassili's rock art and Tuareg country", amazigh="The Tuareg (Tamahaq)",
               region="The Sahara", ruins="Prehistoric rock art of the Tassili n'Ajjer"),
    "11": dict(high="Mount Tahat (2,908 m), Algeria's highest point, in the Hoggar", wonder="The Hoggar mountains and Assekrem", known="The Hoggar and Tuareg culture",
               amazigh="The Tuareg (Tamahaq)", region="The Sahara (the Hoggar)"),
    "30": dict(known="Ouargla's oasis and the Hassi Messaoud oil field", company="Hassi Messaoud oil field (Sonatrach)", region="The Sahara"),
    "39": dict(known="El Oued, 'the town of a thousand domes', and dates", wonder="The Grand Erg Oriental dunes", region="The Sahara (the Souf)"),
    "07": dict(known="Biskra, 'the queen of the Ziban', and Deglet Nour dates", region="The Ziban oases"),
    "61": dict(wonder="The El Kantara gorge, 'the mouth of the Sahara'", known="The gorge where the Aurès opens onto the Sahara", region="The Saharan Atlas"),
    "37": dict(known="Tindouf, the Sahrawi refugee camps and iron ore (Gara Djebilet)", region="The Sahara"),
    "68": dict(known="Bou Saâda, 'the city of happiness', and its oasis painted by Étienne Dinet", region="The High Plateaus (the Hodna)"),
    "63": dict(known="El Aricha's steppe and sheep farms; the newest wilaya (2026)", region="The High Plateaus"),
}
FACTS = {c: {"local": _LOCAL.get(c, ""), **({"region": _REG[c]} if c in _REG else {}), **_FACTS.get(c, {})} for c in PARTS}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
