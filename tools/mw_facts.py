"""Malawi's 28 districts (Malawi_plan.md): the config for tools/build_country.py and the Learning card facts. The plan's
default: the 28 districts, with the 3 regions (Northern, Central, Southern) as a region filter. Likoma (Likoma and
Chizumulu, islands in Mozambique's waters of the lake) gets an island oval. Lake Malawi's northern dispute (with Tanzania)
is on the disputes layer.
Card fact fields: see tools/at_facts.py; Malawi's own three: lake (lake, mountain or plateau), ethnic (main ethnic group),
crop (tea, tobacco or other crop); region (the region filter, not shown as a fact). Written from general knowledge and the
downloaded Wikipedia articles (tools/downloads/mw/wiki/); facts not found are left out.
Shapes: Natural Earth's 28 (public domain); Karonga filed under Chitipa's code there (NE_FIX picks it by its centre).
Names: English.
Populations and areas: NSO, the 2018 census (the districts table in "Districts of Malawi"); they add up to 17,563,749.
No games 5 and 6 (no flags).
"""

A3, A2 = "MWI", "MW"
WINDOW = (31.0, -17.6, 37.4, -8.7)    # Malawi and its neighbours, with room for a tall phone screen
DETAIL = (32.6, -17.2, 36.0, -9.3)    # where the high-resolution shoreline (Lake Malawi) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "NSO, 2018 census", "2018", 17563749
LANDLOCKED = True
FLAGS = "no-flags"
NE_FIX = {("MW-CT", "Chitipa"): lambda r: "KR" if r.geometry.centroid.x > 33.8 else "CT"}
ISLES = [("LK", (34.65, -12.15), 0.16, 0.13)]   # Likoma and Chizumulu
CAP_LL = {"Dowa": [33.917, -13.654], "Kasungu": [33.483, -13.033], "Rumphi": [33.857, -11.019], "Balaka": [34.959, -14.979], "Chikwawa": [34.801, -16.035],
          "Thyolo": [35.140, -16.068], "Likoma": [34.734, -12.066], "Chitipa": [33.270, -9.702], "Neno": [34.654, -15.398], "Phalombe": [35.654, -15.806], "Ntchisi": [33.913, -13.376]}

K = "District"
N, C, S = "Northern Region", "Central Region", "Southern Region"
REG = {}


def P(code, name, pop, area, region, *names, capAlt=(), **kw):
    REG[code] = region
    return dict(name=name, names=[f"{name} District"] + list(names), capital=name, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {c: P(c, *a) for c, a in {
    "DE": ("Dedza", 830512, 3754, C), "DO": ("Dowa", 772569, 3077, C), "KS": ("Kasungu", 842953, 8017, C), "LI": ("Lilongwe", 2626901, 6211, C),
    "MC": ("Mchinji", 602305, 3131, C), "NK": ("Nkhotakota", 393077, 4338, C), "NU": ("Ntcheu", 659608, 3251, C), "NI": ("Ntchisi", 317069, 1709, C),
    "SA": ("Salima", 478346, 2151, C), "CT": ("Chitipa", 234927, 4334, N), "KR": ("Karonga", 365028, 3416, N), "LK": ("Likoma", 14527, 20, N),
    "MZ": ("Mzimba", 1161456, 10473, N), "NB": ("Nkhata Bay", 284681, 4182, N), "RU": ("Rumphi", 229161, 4560, N), "BA": ("Balaka", 438379, 2142, S),
    "BL": ("Blantyre", 1251484, 2025, S), "CK": ("Chikwawa", 564684, 4878, S), "CR": ("Chiradzulu", 356875, 761, S), "MH": ("Machinga", 735438, 3582, S),
    "MG": ("Mangochi", 1148611, 6729, S), "MU": ("Mulanje", 684107, 2005, S), "MW": ("Mwanza", 130949, 756, S), "NS": ("Nsanje", 299168, 1945, S),
    "TH": ("Thyolo", 721456, 1666, S), "PH": ("Phalombe", 429450, 1323, S), "ZO": ("Zomba", 851737, 2405, S), "NE": ("Neno", 138291, 1561, S),
}.items()}
PARTS["NK"]["notTypo"] = ["Nkhata Bay"]
PARTS["NB"]["notTypo"] = ["Nkhotakota"]
PARTS["NU"]["notTypo"] = ["Ntchisi"]
PARTS["NI"]["notTypo"] = ["Ntcheu"]

CHEWA = "Chewa"
FACTS = {
    "LI": dict(demonym="Malawian", dialect="Chichewa and English", dish="Nsima (maize porridge) with chambo fish or relish", drink="Chibuku (sorghum beer) and Carlsberg 'greens'",
               club="Silver Strikers and Civo United", landmark="The Parliament building and the Kamuzu Mausoleum", historic="Lilongwe, made the capital in 1975",
               known="The capital", ethnic=CHEWA, crop="Tobacco, sold on the Lilongwe auction floors"),
    "BL": dict(known="Blantyre, the commercial capital, founded by Scottish missionaries (1876)", landmark="St Michael and All Angels Church (1891)",
               club="Nyasa Big Bullets and Mighty Wanderers", company="Press Corporation and Illovo Sugar Malawi", ethnic="Chewa, Lomwe and Yao"),
    "ZO": dict(lake="The Zomba Plateau", historic="Zomba, the colonial capital until 1975", known="Zomba and the university's Chancellor College", ethnic="Yao and Lomwe"),
    "MU": dict(high="Sapitwa Peak on Mount Mulanje (3,002 m), Malawi's highest", lake="The Mulanje massif", known="Mulanje town and its tea estates", ethnic="Lomwe",
               crop="Tea, grown on the slopes of Mulanje"),
    "TH": dict(known="Thyolo's tea country", ethnic="Lomwe", crop="Tea and macadamia nuts"),
    "MG": dict(unesco="Lake Malawi National Park (Cape Maclear)", lake="Lake Malawi's southern shore and Lake Malombe", known="Mangochi, Monkey Bay and Cape Maclear", ethnic="Yao"),
    "NB": dict(lake="Nkhata Bay's coves on Lake Malawi", known="Nkhata Bay, a lakeside port", ethnic="Tonga"),
    "LK": dict(lake="Likoma and Chizumulu, islands in Mozambique's waters of Lake Malawi", landmark="St Peter's Cathedral (1911), one of the largest in Africa",
               known="The islands' fishing villages", ethnic="Nyanja"),
    "MZ": dict(known="Mzuzu, the north's main city, and the Ngoni heartland", city="Mzuzu", lake="The Viphya plateau", ethnic="Ngoni and Tumbuka"),
    "RU": dict(lake="The Nyika Plateau", wonder="Nyika National Park's wild flowers and zebras", known="Rumphi and the Livingstonia mission", ethnic="Tumbuka"),
    "KR": dict(known="Karonga and its dinosaur fossils (Malawisaurus)", lake="Lake Malawi's northern shore", ethnic="Ngonde"),
    "CT": dict(known="Chitipa, by the borders with Zambia and Tanzania", ethnic="Lambya"),
    "KS": dict(wonder="Kasungu National Park", person="Hastings Kamuzu Banda, the first president, born near Kasungu", ethnic=CHEWA, crop="Tobacco"),
    "NK": dict(wonder="Nkhotakota Wildlife Reserve", historic="Nkhotakota, an old slave-trade port, where Livingstone met the Jumbe (1863)", lake="The lake shore", ethnic=CHEWA),
    "SA": dict(lake="Senga Bay on Lake Malawi", known="Salima and Senga Bay's beaches", ethnic=CHEWA),
    "DE": dict(unesco="Chongoni Rock-Art Area", known="Dedza and its pottery", ethnic=CHEWA),
    "DO": dict(known="Dowa and the Dzaleka refugee camp", ethnic=CHEWA, crop="Tobacco"),
    "MC": dict(known="Mchinji, on the border with Zambia", ethnic=CHEWA, crop="Tobacco and groundnuts"),
    "NI": dict(wonder="Ntchisi Forest Reserve", ethnic=CHEWA),
    "NU": dict(known="Ntcheu, on the Mozambique border", ethnic="Ngoni"),
    "BA": dict(known="Balaka, a railway town", ethnic="Yao and Ngoni"),
    "MH": dict(wonder="Liwonde National Park's elephants and rhinos on the Shire", known="Liwonde and Machinga", river="Shire", ethnic="Yao"),
    "CK": dict(wonder="Lengwe National Park and Majete Wildlife Reserve", river="Shire", ethnic="Sena and Mang'anja", crop="Sugar at Nchalo"),
    "CR": dict(known="Chiradzulu mountain and the Chilembwe rising (1915)", person="John Chilembwe, who led the 1915 rising against colonial rule", ethnic="Lomwe and Yao"),
    "MW": dict(known="Mwanza, on the border with Mozambique", ethnic="Mang'anja"),
    "NE": dict(known="Neno, the district made from Mwanza in 2003", ethnic="Ngoni"),
    "NS": dict(known="Nsanje in the far south and the Elephant Marsh", river="Shire", ethnic="Sena"),
    "PH": dict(known="Phalombe, below the northern side of Mount Mulanje", ethnic="Lomwe"),
}
for _c, _f in FACTS.items():
    _f["region"] = REG[_c]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
