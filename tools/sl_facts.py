"""Sierra Leone's 16 districts (Sierra_Leone_plan.md): the config for tools/build_country.py and the Learning card facts.
The districts since 2017 (Falaba split from Koinadugu, Karene from Bombali and Port Loko), the Western Area's two among
them; the 5 provinces (North West made in 2018) as a region filter. The civil war (1991–2002) and the diamonds: on the
cards where they belong.
Card fact fields: see tools/at_facts.py; Sierra Leone's own three: beach (beach, island or peninsula), ethnic (main ethnic
group), mining (diamonds or other mining); province (the region filter, not shown as a fact). Written from general
knowledge and the downloaded Wikipedia articles (tools/downloads/sl/wiki/); facts not found are left out.
Shapes: tools/sl_districts.py's districts16.geojson: OpenStreetMap's 15 districts (ODbL: credited), with Falaba cut out of
Koinadugu from geoBoundaries' chiefdoms (CC BY 4.0: credited): its five whole chiefdoms (two newer ones carved from Nieni
and Sengbe aren't drawn anywhere, so Falaba is drawn about 1,900 km² too small); fitted to Natural Earth's outline (FILL_A3).
Names: English.
Populations: Statistics Sierra Leone, the 2021 mid-term census (by district, via citypopulation.de; the results were
disputed, and differ markedly from 2015's in places: Western Area Urban 1,055,964 then, 609,174 in 2021); they add up to
7,548,702. Areas: the districts table in "Districts of Sierra Leone". No games 5 and 6 (the districts have no flags).
"""

A3, A2 = "SLE", "SL"
WINDOW = (-14.2, 6.3, -9.6, 10.6)     # Sierra Leone and its neighbours, with room for a tall phone screen
DETAIL = (-13.4, 6.8, -10.2, 10.1)    # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Sierra Leone, 2021 mid-term census", "2021", 7548702
FLAGS = "no-flags"
FILL_A3 = True
_N = {"KL": "Kailahun", "KE": "Kenema", "KN": "Kono", "BM": "Bombali", "FA": "Falaba", "KO": "Koinadugu", "TO": "Tonkolili", "KM": "Kambia", "KR": "Karene",
      "PL": "Port Loko", "BO": "Bo", "BN": "Bonthe", "MY": "Moyamba", "PU": "Pujehun"}
SHAPES = dict(file="districts16.geojson", name="name", groups={**{c: [f"{n} District"] for c, n in _N.items()}, "WR": ["Western Area Rural"], "WU": ["Western Area Urban"]})
CAP_LL = {"Bendugu": [-10.991, 9.439], "Kailahun": [-10.574, 8.277], "Kenema": [-11.190, 7.877], "Koidu": [-10.971, 8.644], "Makeni": [-12.044, 8.882], "Kabala": [-11.553, 9.589],
          "Magburaka": [-11.949, 8.723], "Kambia": [-12.918, 9.126], "Kamakwie": [-12.241, 9.497], "Port Loko": [-12.787, 8.767], "Bo": [-11.738, 7.965],
          "Bonthe": [-12.505, 7.526], "Moyamba": [-12.432, 8.160], "Pujehun": [-11.719, 7.358], "Waterloo": [-13.071, 8.339], "Freetown": [-13.234, 8.484]}

K = "District"
E, N, NW, S, W = "Eastern Province", "Northern Province", "North West Province", "Southern Province", "Western Area"


def P(name, seat, pop, area, prov, *names, capAlt=(), kind=K, **kw):
    return dict(name=name, names=[f"{name} District"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, prov=prov, **{"kind": kind, **kw})


PARTS = {
    "KL": P("Kailahun", "Kailahun", 550435, 3940, E),
    "KE": P("Kenema", "Kenema", 772472, 6345, E),
    "KN": P("Kono", "Koidu", 620703, 5391, E, capAlt=["Koidu Town", "Sefadu"]),
    "BM": P("Bombali", "Makeni", 387236, 3876, N),
    "FA": P("Falaba", "Bendugu", 166205, 7423, N, capAlt=["Mongo"]),
    "KO": P("Koinadugu", "Kabala", 206133, 4951, N),
    "TO": P("Tonkolili", "Magburaka", 557257, 6288, N),
    "KM": P("Kambia", "Kambia", 367699, 3031, NW),
    "KR": P("Karene", "Kamakwie", 290313, 5828, NW),
    "PL": P("Port Loko", "Port Loko", 528038, 5719, NW),
    "BO": P("Bo", "Bo", 756975, 5463, S),
    "BN": P("Bonthe", "Bonthe", 297561, 3547, S),
    "MY": P("Moyamba", "Moyamba", 346771, 7012, S),
    "PU": P("Pujehun", "Pujehun", 429574, 4179, S),
    "WR": P("Western Area Rural", "Waterloo", 662156, 1228, W, "Western Rural", "Rural Western Area", notTypo=["Western Area Urban"]),
    "WU": P("Western Area Urban", "Freetown", 609174, 82, W, "Western Urban", "Freetown", "Urban Western Area", notTypo=["Western Area Rural"]),
}
for _p in PARTS.values():   # (the province goes to the card's facts, for the region filter)
    _p.pop("prov")

PROV = {"KL": E, "KE": E, "KN": E, "BM": N, "FA": N, "KO": N, "TO": N, "KM": NW, "KR": NW, "PL": NW, "BO": S, "BN": S, "MY": S, "PU": S, "WR": W, "WU": W}
FACTS = {
    "WU": dict(demonym="Sierra Leonean", dialect="Krio, the lingua franca; English", dish="Cassava leaves (plasas) with rice, and groundnut soup", drink="Ginger beer and poyo (palm wine)",
               club="East End Lions and Mighty Blackpool", landmark="The site of the Cotton Tree (felled by a storm in 2023) and the National Railway Museum",
               historic="Freetown, founded in 1792 for freed slaves from Nova Scotia", known="Freetown, the capital, its harbour and Fourah Bay College (1827)",
               ethnic="Krio, Temne, Limba and every group", beach="Lumley Beach"),
    "WR": dict(beach="The Freetown peninsula's beaches: River No. 2, Tokeh and Bureh", wonder="The Western Area Peninsula National Park's rainforest",
               landmark="Tacugama Chimpanzee Sanctuary", known="Waterloo and the fast-growing towns round Freetown", ethnic="Temne, Krio and Limba"),
    "PL": dict(known="Port Loko and Lungi, home of the international airport", ethnic="Temne", mining="Iron ore shipped from Pepel"),
    "KM": dict(known="Kambia on the Great Scarcies, by the Guinea border", river="Great Scarcies", ethnic="Temne and Susu"),
    "KR": dict(known="Kamakwie, the district made in 2017", ethnic="Limba, Temne and Loko"),
    "BM": dict(known="Makeni, the north's biggest city", person="Ernest Bai Koroma, president from 2007 to 2018, from Makeni", ethnic="Temne and Limba"),
    "TO": dict(known="Magburaka and the Bumbuna dam", ethnic="Temne", mining="Iron ore in the Tonkolili hills"),
    "KO": dict(known="Kabala, the cattle and hill country of the north", ethnic="Kuranko and Fula"),
    "FA": dict(known="Bendugu, the district made in 2017 from northern Koinadugu; Falaba, an old Yalunka capital", ethnic="Yalunka, Kuranko and Fula"),
    "KL": dict(known="Kailahun, where the civil war began (1991)", ethnic="Mende and Kissi"),
    "KE": dict(wonder="Gola Rainforest National Park", known="Kenema, the east's main city, a diamond and timber town", ethnic="Mende", mining="Diamonds at Tongo Field"),
    "KN": dict(known="Koidu, the diamond capital, at the heart of the war's 'blood diamonds'", ethnic="Kono", mining="Diamonds, mined since the 1930s"),
    "BO": dict(known="Bo, the second city, and Bo School (1906)", ethnic="Mende"),
    "BN": dict(beach="Sherbro Island and the Turtle Islands", known="Bonthe town on Sherbro Island", ethnic="Sherbro and Mende", mining="Rutile, mined by Sierra Rutile"),
    "MY": dict(known="Moyamba and the coast round Shenge", ethnic="Mende and Sherbro", mining="Bauxite at Mokanji"),
    "PU": dict(known="Pujehun, in the far south by Liberia", wonder="Tiwai Island, an island of rainforest in the Moa river, rich in primates", ethnic="Mende"),
}
for _c, _f in FACTS.items():
    _f["province"] = PROV[_c]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
