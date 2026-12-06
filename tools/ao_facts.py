"""Angola's 21 provinces of 2025 (Angola_plan.md): the config for tools/build_country.py and the Learning card facts.
The 2024 law (in force from 5 September 2024) split Moxico (Moxico, Moxico Leste), Cuando Cubango (Cuando, Cubango) and
Luanda (Luanda, Icolo e Bengo): 21 provinces, built as in force. Cabinda is an exclave, drawn where it is (no inset); its
separatist claim is a plain line on its card.
Card fact fields: see tools/at_facts.py; Angola's own three: oil (oil, diamonds or coffee), ethnic (main ethnic group),
music (music or dance: semba, kizomba, kuduro). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ao/wiki/); facts not found are left out.
Shapes: OpenStreetMap's provinces (osm/admin4.geojson, ODbL: credited) have 20 of the 21; Icolo e Bengo isn't mapped
with a code yet, but its outline is the one hole left among them in Angola (17,004 km² measured; its article gives
17,150), so it is Natural Earth's outline of Angola less the 20 (written with them to tools/downloads/ao/provinces_2025.geojson
on first use); then fitted to that outline (FILL_A3).
Populations and areas: INE, the final results of the 2024 census (the provinces' table in "Provinces of Angola"); they add
up to 36,604,681. No games 5 and 6 (the provinces' flags aren't on Commons).
"""
import pathlib as _pl

A3, A2 = "AGO", "AO"
WINDOW = (9.5, -19.5, 25.5, -3.5)     # Angola, Cabinda and the neighbours, with room for a tall phone screen
DETAIL = (11.4, -18.1, 24.1, -4.3)    # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INE, 2024 census (final results)", "2024", 36604681
FLAGS = "no-flags"
FILL_A3 = True

_f = _pl.Path(__file__).resolve().parent / "downloads" / "ao" / "provinces_2025.geojson"
if not _f.exists():
    import geopandas as _gpd
    from shapely.ops import unary_union as _uu
    _o4 = _gpd.read_file(_f.parent / "osm" / "admin4.geojson")
    _a0 = _gpd.read_file(_f.parent.parent / "ne10" / "ne_10m_admin_0_countries.geojson")
    _ao = _a0[_a0["ADM0_A3"] == "AGO"].geometry.iloc[0]
    _gap = _ao.difference(_uu(list(_o4.geometry)))
    _icb = max(getattr(_gap, "geoms", [_gap]), key=lambda p: p.area)
    _rows = [{"code": r["ISO3166-2"].split("-")[1], "geometry": r.geometry} for _, r in _o4.iterrows()] + [{"code": "ICB", "geometry": _icb}]
    _gpd.GeoDataFrame(_rows, crs=_o4.crs).to_file(_f, driver="GeoJSON")

CODES = ["BGO", "BGU", "BIE", "CAB", "CDO", "CGO", "CNN", "CNO", "CUS", "HUA", "HUI", "ICB", "LUA", "LNO", "LSU", "MAL", "MOX", "MLE", "NAM", "UIG", "ZAI"]
SHAPES = dict(file="provinces_2025.geojson", name="code", groups={c: [c] for c in CODES})
CAP_LL = {"Caxito": [13.664, -8.578], "Benguela": [13.407, -12.578], "Cuíto": [16.933, -12.383], "Cabinda": [12.200, -5.550], "Mavinga": [20.354, -15.792],
          "N'dalatando": [14.912, -9.297], "Sumbe": [13.840, -11.206], "Menongue": [17.691, -14.659], "Ondjiva": [15.733, -17.067], "Huambo": [15.739, -12.776],
          "Lubango": [13.492, -14.917], "Catete": [13.689, -9.098], "Luanda": [13.234, -8.838], "Dundo": [20.833, -7.383], "Saurimo": [20.400, -9.650],
          "Malanje": [16.341, -9.545], "Luena": [19.917, -11.783], "Cazombo": [22.917, -11.883], "Moçâmedes": [12.152, -15.196], "Uíge": [15.061, -7.609],
          "M'banza-Kongo": [14.243, -6.267]}

K = "Province"
_ASCII = str.maketrans("íçâéÍ", "icaeI")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Province", f"Província de {name}", f"Província do {name}"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "LUA": P("Luanda", "Luanda", 8816297, 1655),
    "ICB": P("Icolo e Bengo", "Catete", 1372670, 17223, "Ícolo e Bengo", "Icolo and Bengo", notTypo=["Bengo"]),
    "BGO": P("Bengo", "Caxito", 716335, 20300, notTypo=["Icolo e Bengo"]),
    "BGU": P("Benguela", "Benguela", 2597638, 39124),
    "BIE": P("Bié", "Cuíto", 2264874, 70745, capAlt=["Kuito"]),
    "CAB": P("Cabinda", "Cabinda", 903370, 7290),
    "CDO": P("Cuando", "Mavinga", 138770, 109346, "Kuando", notTypo=["Cubango"]),
    "CGO": P("Cubango", "Menongue", 570447, 91466, "Kubango", notTypo=["Cuando"]),
    "CNO": P("Cuanza Norte", "N'dalatando", 659097, 20426, "Kwanza Norte", capAlt=["Ndalatando"], notTypo=["Cuanza Sul"]),
    "CUS": P("Cuanza Sul", "Sumbe", 2327981, 55554, "Kwanza Sul", notTypo=["Cuanza Norte"]),
    "CNN": P("Cunene", "Ondjiva", 1806417, 77156, "Kunene"),
    "HUA": P("Huambo", "Huambo", 2691902, 33296, notTypo=["Huíla"]),
    "HUI": P("Huíla", "Lubango", 3302866, 78897, notTypo=["Huambo"]),
    "LNO": P("Lunda Norte", "Dundo", 1742217, 99197, notTypo=["Lunda Sul"]),
    "LSU": P("Lunda Sul", "Saurimo", 893936, 82443, notTypo=["Lunda Norte"]),
    "MAL": P("Malanje", "Malanje", 1298250, 87136, "Malange", capAlt=["Malange"]),
    "MOX": P("Moxico", "Luena", 574253, 126432, notTypo=["Moxico Leste"]),
    "MLE": P("Moxico Leste", "Cazombo", 411074, 75421, "East Moxico", notTypo=["Moxico"]),
    "NAM": P("Namibe", "Moçâmedes", 815708, 57170, capAlt=["Namibe"]),
    "UIG": P("Uíge", "Uíge", 2017921, 62920),
    "ZAI": P("Zaire", "M'banza-Kongo", 682658, 37327, capAlt=["Mbanza Kongo"]),
}
NEW = "One of the three provinces made by the 2024 law (in force from September 2024)"

FACTS = {
    "LUA": dict(local="Província de Luanda", demonym="Luandense (Kaluanda)", dish="Muamba de galinha (chicken in palm oil) and funge", drink="Cuca beer",
                festival="The Luanda Carnival on the Marginal", club="Petro de Luanda and Primeiro de Agosto", landmark="The Fortress of São Miguel and the Agostinho Neto mausoleum",
                historic="Founded by the Portuguese in 1576, the capital and slave port of Portuguese Angola", known="The capital, one of the most expensive cities in the world, and its Marginal seafront",
                company="Sonangol (the state oil company) and TAAG Angola Airlines", oil="Sonangol's headquarters; the offshore oil fields",
                ethnic="Mbundu, with every group", music="Semba and kuduro, born in Luanda's musseques"),
    "ICB": dict(local="Província de Icolo e Bengo", wonder="Quiçama National Park", known=f"{NEW}, cut from Luanda: Catete, Quiçama National Park and the Kwanza river",
                person="Agostinho Neto (first president, born in Kaxicane, Icolo e Bengo)", ethnic="Mbundu", oil="Sugar and farms on the Bengo and Kwanza", music="Semba"),
    "BGO": dict(local="Província do Bengo", known="Caxito and the Dande river", ethnic="Mbundu", oil="Coffee in the Dembos hills"),
    "BGU": dict(local="Província de Benguela", landmark="Lobito's port and Baía Azul", known="Benguela and Lobito, the Benguela Railway's port", company="Lobito port and the Benguela Railway (CFB)",
                ethnic="Ovimbundu", music="The Benguela carnival"),
    "BIE": dict(local="Província do Bié", known="Cuíto, the central plateau and the war's sieges", ethnic="Ovimbundu (Bieno)", oil="Maize and beans on the plateau"),
    "CAB": dict(local="Província de Cabinda", wonder="The Maiombe forest", known="The exclave north of the Congo River, most of Angola's oil, and a separatist claim (FLEC)",
                oil="Offshore oil: about half of Angola's", ethnic="Bakongo (Woyo, Yombe)", company="Cabinda Gulf Oil Company (Chevron)"),
    "CDO": dict(local="Província do Cuando", wonder="Luengue-Luiana and Mavinga national parks (part of KAZA)", known=f"{NEW}, from Cuando Cubango; Mavinga and the KAZA wildlife area",
                ethnic="Nganguela and San"),
    "CGO": dict(local="Província do Cubango", known=f"{NEW}, from Cuando Cubango; Menongue and the Cuito Cuanavale battle site (1987-1988)", historic="The Battle of Cuito Cuanavale (1987-1988)",
                ethnic="Nganguela", oil="Timber and farming"),
    "CNO": dict(local="Província do Cuanza Norte", wonder="Kalandula Falls on the Lucala, among Africa's largest", known="N'dalatando and coffee", ethnic="Mbundu", oil="Robusta coffee"),
    "CUS": dict(local="Província do Cuanza Sul", known="Sumbe, Porto Amboim and the coffee of Gabela", ethnic="Ovimbundu and Mbundu", oil="Gabela coffee"),
    "CNN": dict(local="Província do Cunene", known="Ondjiva, the Namibian border and the Ruacaná falls", ethnic="Ovambo (Kwanyama)", oil="Cattle herding"),
    "HUA": dict(local="Província do Huambo", known="Huambo, the central plateau's city, once Nova Lisboa", ethnic="Ovimbundu", oil="Maize and potatoes", historic="Huambo, planned as Nova Lisboa, the intended capital"),
    "HUI": dict(local="Província da Huíla", wonder="The Tundavala Gap and the Serra da Leba road", landmark="The Christ the King statue over Lubango", known="Lubango, the Tundavala Gap and the Serra da Leba's hairpins",
                ethnic="Nyaneka-Nkhumbi and Ovimbundu", oil="Cattle and farming"),
    "LNO": dict(local="Província da Lunda Norte", known="Diamonds, Dundo and the Lunda chiefs", oil="Diamonds (the Lulo and Cuango fields)", ethnic="Chokwe and Lunda",
                music="Chokwe masks (Mwana Pwo)"),
    "LSU": dict(local="Província da Lunda Sul", known="Saurimo and the Catoca diamond mine, one of the world's largest", company="Catoca diamond mine", oil="Diamonds (Catoca)", ethnic="Chokwe and Lunda"),
    "MAL": dict(local="Província de Malanje", wonder="Kalandula Falls and the Black Rocks of Pungo Andongo", known="The giant sable antelope of Cangandala and the Black Rocks", ethnic="Mbundu",
                historic="Queen Nzinga of Ndongo and Matamba (17th century)", oil="Cotton and cassava"),
    "MOX": dict(local="Província do Moxico", known="Luena and the Zambezi's upper reaches; split in 2024", river="Zambezi", ethnic="Chokwe, Luvale and Lunda", oil="Timber and honey"),
    "MLE": dict(local="Província do Moxico Leste", known=f"{NEW}, from Moxico; Cazombo and the far east", river="Zambezi", ethnic="Luvale and Lunda"),
    "NAM": dict(local="Província do Namibe", wonder="Iona National Park and the Namib desert's welwitschia", landmark="The Arco lagoon and Moçâmedes's bay", known="The Namib desert, Iona and fishing",
                ethnic="Herero and Mucubal", oil="Fishing and marble"),
    "UIG": dict(local="Província do Uíge", known="Coffee country of the north, and Uíge city", ethnic="Bakongo", oil="Coffee (once Angola was the world's fourth exporter)"),
    "ZAI": dict(local="Província do Zaire", landmark="M'banza-Kongo's cathedral ruins (Kulumbimbi)", unesco="Mbanza Kongo, Vestiges of the Capital of the former Kingdom of Kongo",
                historic="M'banza-Kongo, capital of the Kingdom of Kongo", known="M'banza-Kongo, Soyo's oil and gas, and the Congo river's mouth", company="Angola LNG (Soyo)",
                oil="Soyo's oil and liquefied natural gas", ethnic="Bakongo"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
