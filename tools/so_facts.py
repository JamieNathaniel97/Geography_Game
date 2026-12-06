"""Somalia's 18 regions (Somalia_plan.md): the config for tools/build_country.py and the Learning card facts. Decided by the
user on 2026-12-04: the 18 regions (pre-1991, still official and used for statistics), with Somaliland as a region filter
and a line on its regions' cards; the federal member states as a second set later. Somaliland (Awdal, Woqooyi Galbeed,
Togdheer, Sanaag, Sool) declared independence in 1991 and is recognised by almost no one (Israel recognised it in 2025);
it's on the disputes layer.
Card fact fields: see tools/at_facts.py; Somalia's own three: coast (coast, port or old city), clan (clan family or ancient
site), livestock (livestock, frankincense or fishing); status (the region filter: Somaliland or Federal Somalia, not shown
as a fact). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/so/wiki/); facts not
found are left out.
Shapes: geoBoundaries SOM ADM1 (from OpenStreetMap: ODbL, credited), the 18; fitted to Natural Earth's outline (FILL_A3).
Names: English and Somali spellings; Arabic on the cards.
Populations: OCHA's estimates for 2025 (the subnational population statistics, with the national statistics office; the
table in "Regions of Somalia"; no census since 1975); they add up to 19,280,850. Areas: measured from the shapes (no table
gives them). No games 5 and 6 (no flags).
"""

A3, A2 = "SOM", "SO"
WINDOW = (40.0, -2.5, 52.0, 12.5)     # Somalia and its neighbours, with room for a tall phone screen
DETAIL = (40.9, -1.8, 51.5, 12.1)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "OCHA, estimates for 2025 (no census since 1975)", "2025", 19280850
FILL_A3 = True
ALSO_A3 = ["SOL"]   # (Natural Earth keeps Somaliland apart: part of the outline, not a grey neighbour)
FLAGS = "no-flags"
SHAPES = dict(file="geoboundaries/SOM_ADM1.geojson", name="shapeISO", groups={c: [f"SO-{c}"] for c in
              ["AW", "BK", "BN", "BR", "BY", "GA", "GE", "HI", "JD", "JH", "MU", "NU", "SA", "SD", "SH", "SO", "TO", "WO"]})
CAP_LL = {"Borama": [43.183, 9.936], "Hudur": [43.887, 4.121], "Mogadishu": [45.343, 2.041], "Bosaso": [49.182, 11.284], "Baidoa": [43.650, 3.115],
          "Dusmareb": [46.384, 5.535], "Garbahaarey": [42.220, 3.327], "Beledweyne": [45.203, 4.736], "Bu'ale": [42.081, 0.896], "Kismayo": [42.545, -0.358],
          "Galkayo": [47.430, 6.769], "Garowe": [48.483, 8.406], "Erigavo": [47.368, 10.618], "Jowhar": [45.500, 2.780], "Merca": [44.767, 1.713],
          "Las Anod": [47.356, 8.477], "Burao": [45.533, 9.522], "Hargeisa": [44.065, 9.560]}

K = "Region"
SL, FED = "Somaliland", "Federal Somalia"


def P(name, seat, pop, area, status, *names, capAlt=(), **kw):
    return dict(name=name, names=[n for n in dict.fromkeys([f"{name} Region"] + list(names)) if n != name], capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                status=status, **{"kind": K, **kw})


JUB, SHA = ["Middle Juba", "Lower Juba"], ["Middle Shabelle", "Lower Shabelle"]
PARTS = {
    "BN": P("Banaadir", "Mogadishu", 3262129, 200, FED, "Banadir", "Benadir", capAlt=["Muqdisho", "Xamar"], kind="Region (the capital)"),
    "WO": P("Woqooyi Galbeed", "Hargeisa", 1492506, 28100, SL, "Waqooyi Galbeed", "Maroodi Jeex", "Northwest", capAlt=["Hargeysa"]),
    "SH": P("Lower Shabelle", "Merca", 1642667, 25700, FED, "Shabeellaha Hoose", "Lower Shebelle", capAlt=["Marka"], notTypo=["Middle Shabelle"]),
    "MU": P("Mudug", "Galkayo", 1516035, 58900, FED, capAlt=["Gaalkacyo"]),
    "BY": P("Bay", "Baidoa", 1286787, 43900, FED, "Baay", capAlt=["Baydhabo"]),
    "BR": P("Bari", "Bosaso", 1270552, 68200, FED, capAlt=["Boosaaso"]),
    "JH": P("Lower Juba", "Kismayo", 1194276, 48000, FED, "Jubbada Hoose", capAlt=["Kismaayo"], notTypo=["Middle Juba"]),
    "SD": P("Middle Shabelle", "Jowhar", 1044872, 18500, FED, "Shabeellaha Dhexe", "Middle Shebelle", capAlt=["Jawhar"], notTypo=["Lower Shabelle"]),
    "GE": P("Gedo", "Garbahaarey", 1005924, 45300, FED, capAlt=["Garbahare"]),
    "TO": P("Togdheer", "Burao", 887450, 34100, SL, capAlt=["Burco"]),
    "GA": P("Galguduud", "Dusmareb", 837916, 50700, FED, "Galgaduud", capAlt=["Dhusamareb"]),
    "AW": P("Awdal", "Borama", 655894, 15900, SL, capAlt=["Boorama"]),
    "NU": P("Nugal", "Garowe", 651464, 27500, FED, "Nugaal", capAlt=["Garoowe"]),
    "SO": P("Sool", "Las Anod", 566053, 37300, SL, capAlt=["Laascaanood"]),
    "BK": P("Bakool", "Hudur", 560267, 25700, FED, capAlt=["Xuddur"]),
    "HI": P("Hiran", "Beledweyne", 520517, 34600, FED, "Hiiraan", capAlt=["Beledweyn", "Baladweyne"]),
    "JD": P("Middle Juba", "Bu'ale", 443507, 18800, FED, "Jubbada Dhexe", capAlt=["Bu'aale", "Buale"], notTypo=["Lower Juba"]),
    "SA": P("Sanaag", "Erigavo", 442034, 53900, SL, capAlt=["Ceerigaabo"]),
}
STATUS = {c: p.pop("status") for c, p in PARTS.items()}
SLL = "Claimed by Somaliland, which declared independence in 1991 and is recognised by almost no one (Israel recognised it in 2025)"

FACTS = {
    "BN": dict(local="بنادير", demonym="Somali", dialect="Somali (Maxaa and Maay); Arabic", dish="Bariis iskukaris (spiced rice) with goat, and canjeero (pancakes)",
               drink="Spiced tea (shaah) and camel milk", club="Elman FC and Horseed FC", landmark="The Arba'a Rukun Mosque (1269) and Lido Beach",
               historic="Mogadishu, an Indian Ocean trading city from the 10th century", known="Mogadishu, the capital", company="Hormuud Telecom",
               coast="Mogadishu's port and Lido Beach", clan="Every clan family"),
    "WO": dict(local="وقويي جالبيد", known=f"Hargeisa, Somaliland's capital, and the port of Berbera. {SLL}", clan="Laas Geel's cave paintings, at least 5,000 years old",
               coast="Berbera, on the Gulf of Aden", livestock="Livestock shipped from Berbera to Arabia", company="Dahabshiil, the money-transfer company"),
    "AW": dict(local="أودال", known=f"Borama and Zeila. {SLL}", coast="Zeila, an ancient port on the Gulf of Aden", clan="The Gadabuursi and the Issa (Dir)"),
    "TO": dict(local="توغدير", known=f"Burao, Somaliland's second city. {SLL}", clan="Isaaq", livestock="Burao's livestock market, one of the largest in the Horn of Africa"),
    "SA": dict(local="سناج", high="Shimbiris (2,416 m), Somalia's highest", known=f"Erigavo and the Cal Madow mountains; its east is contested with Puntland. {SLL}",
               livestock="Frankincense from the Cal Madow"),
    "SO": dict(local="صول", known=f"Las Anod, fought over by Somaliland and the SSC-Khatumo administration since 2023. {SLL}", clan="Dhulbahante (Darod)",
               livestock="Camels and goats"),
    "BR": dict(local="باري", known="Bosaso, Puntland's port", coast="Cape Guardafui, the tip of the Horn of Africa", clan="Majeerteen (Darod)",
               livestock="Frankincense, harvested in the Bari mountains"),
    "NU": dict(local="نوجال", known="Garowe, Puntland's capital", coast="Eyl, an old fishing town", clan="Majeerteen (Darod)", livestock="Camels"),
    "MU": dict(local="مدج", known="Galkayo, divided between Puntland and Galmudug", historic="The Sultanate of Hobyo (19th century)", coast="Hobyo, the old sultanate's port",
               clan="Darod and Hawiye"),
    "GA": dict(local="جلجدود", known="Dusmareb, capital of Galmudug", clan="Hawiye", livestock="Camels and goats"),
    "HI": dict(local="هيران", known="Beledweyne on the Shabelle, often flooded", river="Shabelle", clan="Hawiye"),
    "SD": dict(local="شبيلي الوسطى", known="Jowhar, capital of Hirshabelle", river="Shabelle", clan="Hawiye (Abgaal)"),
    "SH": dict(local="شبيلي السفلى", coast="Merca and Barawa, old towns of the Swahili coast", known="Afgooye and the Shabelle's farmland", river="Shabelle",
               clan="Digil-Mirifle and Hawiye"),
    "BY": dict(local="باي", known="Baidoa, capital of South West State", clan="Rahanweyn (Digil-Mirifle)", livestock="Livestock and sorghum"),
    "BK": dict(local="بكول", known="Hudur and Wajid, by the Ethiopian border", clan="Rahanweyn (Digil-Mirifle)"),
    "GE": dict(local="جدو", known="Garbahaarey, Luuq and Doolow, by Kenya and Ethiopia", river="Juba", clan="Marehan (Darod)"),
    "JD": dict(local="جوبا الوسطى", known="Bu'ale and Jilib, long held by al-Shabaab", river="Juba", clan="Hawiye and Somali Bantu farmers"),
    "JH": dict(local="جوبا السفلى", known="Kismayo, capital of Jubaland", coast="Kismayo's port and the Bajuni islands", river="Juba", clan="Ogaden (Darod) and others"),
}
for _c, _f in FACTS.items():
    _f["status"] = STATUS[_c]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
