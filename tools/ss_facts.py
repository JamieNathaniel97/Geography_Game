"""South Sudan's 10 states and 2 administrative areas (South_Sudan_plan.md): the config for tools/build_country.py and the
Learning card facts. The 10 states and the administrative areas restored in 2020: Greater Pibor and Ruweng as parts;
Abyei (claimed by both Sudans, on the disputes layer) grey with its dispute card, as on Sudan's map. So 12 tappable parts.
The Ilemi Triangle (administered by Kenya, on the disputes layer) is outside the parts. Independence (2011) and the civil
war: the country card stands.
Card fact fields: see tools/at_facts.py; South Sudan's own three: wild (wetland or wildlife), ethnic (main ethnic group), oil
(river or oil). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/ss/wiki/); facts not
found are left out.
Shapes: geoBoundaries SSD ADM2 (OCHA, 2020; CC BY 3.0 IGO: credited), the 78 counties dissolved into the 10 states (by
geoBoundaries' ADM1) and the 2 areas (Greater Pibor: Pibor and Pochalla counties, from Jonglei; Ruweng: Pariang and
Abiemnhom, from Unity); fitted to Natural Earth's outline (FILL_A3). Ruweng's area (the table leaves it blank) measured from
its two counties, 11,377 km², and taken off Unity's.
Names: English.
Populations and areas: the Southern Sudan Centre for Census, Statistics and Evaluation's 2010 projections (Statistical
Yearbook 2010, from the 2008 census, the last; the table in "States of South Sudan", Jonglei's and Unity's without the
areas); the 12 add up to 8,923,553 (Abyei's 124,390 left out). Games 5 and 6 off (the 10 state flags show on their cards; the
two areas have none).
"""

A3, A2 = "SDS", "SS"   # (Natural Earth's code for South Sudan; the app's row has the ISO code, SSD)
WINDOW = (23.0, 2.5, 36.5, 13.0)      # South Sudan and its neighbours, with room for a tall phone screen
DETAIL = (24.0, 3.4, 36.0, 12.3)      # where the high-resolution shoreline (the Nile, the Sudd) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "SSCCSE, 2010 projections (from the 2008 census)", "2010", 8923553
LANDLOCKED = True
FILL_A3 = True
SHAPES = dict(file="geoboundaries/SSD_ADM2.geojson", name="shapeName", groups={
    "BN": ["Aweil Centre", "Aweil East", "Aweil North", "Aweil South", "Aweil West"],
    "BW": ["Jur River", "Raga", "Wau"],
    "EC": ["Juba", "Kajo-keji", "Lainya", "Morobo", "Terekeka", "Yei"],
    "EE": ["Budi", "Ikotos", "Kapoeta East", "Kapoeta North", "Kapoeta South", "Lafon", "Magwi", "Torit"],
    "EW": ["Ezo", "Ibba", "Maridi", "Mundri East", "Mundri West", "Mvolo", "Nagero", "Nzara", "Tambura", "Yambio"],
    "JG": ["Akobo", "Ayod", "Bor South", "Canal/Pigi", "Duk", "Fangak", "Nyirol", "Twic East", "Uror"],
    "PI": ["Pibor", "Pochalla"],
    "LK": ["Awerial", "Cueibet", "Rumbek Centre", "Rumbek East", "Rumbek North", "Wulu", "Yirol East", "Yirol West"],
    "NU": ["Baliet", "Fashoda", "Longochuk", "Luakpiny/Nasir", "Maban", "Maiwut", "Malakal", "Manyo", "Melut", "Panyikang", "Renk", "Ulang"],
    "UY": ["Guit", "Koch", "Leer", "Mayendit", "Mayom", "Panyijiar", "Rubkona"],
    "RW": ["Abiemnhom", "Pariang"],
    "WR": ["Gogrial East", "Gogrial West", "Tonj East", "Tonj North", "Tonj South", "Twic"]})
DISPUTED = [dict(dispute="D-02", grey="T-ABY", name="Abyei", cut=True)]
CAP_LL = {"Aweil": [27.400, 8.767], "Wau": [28.004, 7.703], "Juba": [31.582, 4.851], "Torit": [32.567, 4.413], "Yambio": [28.395, 4.570],
          "Bor": [31.559, 6.207], "Rumbek": [29.686, 6.808], "Malakal": [31.660, 9.533], "Bentiu": [29.787, 9.233], "Kuajok": [27.990, 8.310],
          "Pibor": [33.130, 6.800], "Pariang": [29.980, 9.920]}

K = "State"


def P(name, seat, pop, area, *names, capAlt=(), kind=K, **kw):
    return dict(name=name, names=[n for n in [f"{name} State"] + list(names) if n != name], capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": kind, **kw})


EQ, BG = ["Central Equatoria", "Eastern Equatoria", "Western Equatoria"], ["Northern Bahr el Ghazal", "Western Bahr el Ghazal"]
AA = "Administrative area"
PARTS = {
    "EC": P("Central Equatoria", "Juba", 1193130, 43033, notTypo=[e for e in EQ if e != "Central Equatoria"]),
    "EE": P("Eastern Equatoria", "Torit", 962719, 73472, notTypo=[e for e in EQ if e != "Eastern Equatoria"]),
    "EW": P("Western Equatoria", "Yambio", 658863, 79343, notTypo=[e for e in EQ if e != "Western Equatoria"]),
    "BN": P("Northern Bahr el Ghazal", "Aweil", 820834, 30543, notTypo=["Western Bahr el Ghazal"]),
    "BW": P("Western Bahr el Ghazal", "Wau", 358692, 91076, notTypo=["Northern Bahr el Ghazal"]),
    "LK": P("Lakes", "Rumbek", 782504, 43595),
    "WR": P("Warrap", "Kuajok", 1044217, 45567, capAlt=["Kwajok"]),
    "JG": P("Jonglei", "Bor", 1228824, 80926),
    "UY": P("Unity", "Bentiu", 399105, 37836 - 11377),
    "NU": P("Upper Nile", "Malakal", 1013629, 77283),
    "PI": P("Greater Pibor", "Pibor", 214676, 41962, "Greater Pibor Administrative Area", "Pibor", kind=AA),
    "RW": P("Ruweng", "Pariang", 246360, 11377, "Ruweng Administrative Area", capAlt=["Panrieng"], kind=AA),
}

FACTS = {
    "EC": dict(demonym="South Sudanese", dialect="English and Juba Arabic; Bari", dish="Kisra (sorghum pancake) with mulah (stew), and asida",
               drink="Ginger tea, and merissa (sorghum beer)", club="Al-Malakia and Atlabara", landmark="John Garang's Mausoleum",
               historic="Independence, declared in Juba on 9 July 2011", known="Juba, the capital, on the White Nile", ethnic="Bari", oil="The White Nile at Juba"),
    "JG": dict(wild="The Sudd, one of the world's largest wetlands", known="Bor, and the Jonglei Canal, dug in the 1980s and never finished", ethnic="Dinka and Nuer",
               person="John Garang, leader of the liberation movement, born in Twic East"),
    "PI": dict(wild="The antelope migration of Boma and Badingilo, one of the largest on Earth", known="Pibor and Boma National Park", ethnic="Murle"),
    "UY": dict(known="Bentiu and the western edge of the Sudd; one of the largest UN camps for the displaced", ethnic="Nuer", oil="The oil fields round Bentiu"),
    "RW": dict(known="Pariang, on the Sudan border", ethnic="Padang Dinka", oil="The northern oil fields near the Heglig border"),
    "NU": dict(known="Malakal, where the Sobat meets the White Nile", historic="The Shilluk Kingdom, whose reth reigns at Fashoda", ethnic="Shilluk, Dinka and Nuer",
               oil="The Paloch oil fields near Melut"),
    "BN": dict(known="Aweil and its rice scheme", ethnic="Dinka"),
    "BW": dict(known="Wau, the second city", landmark="Wau's St Mary's Cathedral", ethnic="Fertit peoples, Luo and Dinka"),
    "WR": dict(known="Kuajok and Gogrial", person="Salva Kiir Mayardit, president since 2011, from Gogrial", ethnic="Dinka"),
    "LK": dict(known="Rumbek and its cattle camps", ethnic="Dinka"),
    "EW": dict(known="Yambio and the forests by the DR Congo and the Central African Republic", historic="The Zande kingdom of Gbudwe", ethnic="Zande"),
    "EE": dict(high="Mount Kinyeti (3,187 m) in the Imatong Mountains, South Sudan's highest", wild="Kidepo Game Reserve",
               known="Torit, the Imatong Mountains and Kapoeta; the Ilemi Triangle, administered by Kenya, lies beyond its south-eastern edge",
               ethnic="Toposa, Lotuko and Acholi"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
