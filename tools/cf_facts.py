"""The Central African Republic's 16 prefectures and Bangui (Central_African_Republic_plan.md): the config for
tools/build_country.py and the Learning card facts. **The count built: 17**, the prefectures before the 2020 law: its three
new ones (Mambéré, from Mambéré-Kadéï; Lim-Pendé, from Ouham-Pendé; Ouham-Fafa, from Ouham) aren't drawn by any source yet.
The civil war since 2012: on the cards where it belongs (the country card's line stands).
Card fact fields: see tools/at_facts.py; the CAR's own three: park (forest or wildlife park), ethnic (main ethnic group),
water (river or waterfall). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/cf/wiki/);
facts not found are left out.
Shapes: Natural Earth's 17 (public domain).
Names: French, with and without accents, and English.
Populations: ICASEES's estimates for 2024 by the 20 prefectures (the table in "Prefectures of the Central African
Republic"), the three new ones added back to their old prefectures; they add up to 6,470,307. Areas: the same table, added
back the same way. No games 5 and 6 (no flags).
"""

A3, A2 = "CAF", "CF"
WINDOW = (13.5, 1.0, 28.5, 11.5)      # the CAR and its neighbours, with room for a tall phone screen
DETAIL = (14.4, 2.2, 27.5, 11.1)      # where the high-resolution shoreline (rivers and lakes) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "ICASEES, estimates for 2024", "2024", 6470307
LANDLOCKED = True
FLAGS = "no-flags"
CAP_LL = {"Bossangoa": [17.450, 6.493], "N'Délé": [20.652, 8.409], "Bangui": [18.555, 4.361], "Mobaye": [21.177, 4.319], "Bria": [21.987, 6.537],
          "Obo": [26.489, 5.400], "Berbérati": [15.792, 4.261], "Kaga-Bandoro": [19.180, 6.980], "Sibut": [19.074, 5.719], "Mbaïki": [17.990, 3.868],
          "Bangassou": [22.818, 4.741], "Boali": [18.128, 4.800], "Bouar": [15.596, 5.950], "Bozoum": [16.377, 6.317], "Nola": [16.065, 3.526],
          "Bambari": [20.676, 5.762], "Birao": [22.786, 10.284]}

K = "Prefecture"
_ASCII = str.maketrans("éèïÉ", "eeiE")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Prefecture", f"Préfecture de {name}"] + list(names)) if n != name], capital=seat,
                capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


OU, MB, KO = ["Ouham", "Ouham-Pendé"], ["Mbomou", "Haut-Mbomou"], ["Haute-Kotto", "Basse-Kotto"]
PARTS = {
    "BGF": dict(name="Bangui", names=["Bangui Commune"], capital="Bangui", pop=1464921, area=67, kind="Autonomous commune (the capital)"),
    "MB": P("Mbomou", "Bangassou", 267647, 61150, notTypo=["Haut-Mbomou"]),
    "BK": P("Basse-Kotto", "Mobaye", 393276, 17604, "Lower Kotto", notTypo=["Haute-Kotto"]),
    "KG": P("Kémo", "Sibut", 197538, 17204),
    "NM": P("Nana-Mambéré", "Bouar", 371863, 26600, notTypo=["Mambéré-Kadéï"]),
    "AC": P("Ouham", "Bossangoa", 329645 + 239157, 50250 + 32530, notTypo=["Ouham-Pendé"]),
    "SE": P("Sangha-Mbaéré", "Nola", 152675, 19412),
    "LB": P("Lobaye", "Mbaïki", 361289, 19235),
    "MP": P("Ombella-M'Poko", "Boali", 292618, 31835, "Ombella-Mpoko", capAlt=["Bimbo"]),
    "OP": P("Ouham-Pendé", "Bozoum", 254649 + 469545, 32100 + 13210, notTypo=["Ouham"]),
    "HM": P("Haut-Mbomou", "Obo", 59225, 55530, "Upper Mbomou", notTypo=["Mbomou"]),
    "UK": P("Ouaka", "Bambari", 459412, 49900),
    "HK": P("Haute-Kotto", "Bria", 144289, 86650, "Upper Kotto", notTypo=["Basse-Kotto"]),
    "BB": P("Bamingui-Bangoran", "N'Délé", 85472, 58200, capAlt=["Ndélé", "Ndele"]),
    "VK": P("Vakaga", "Birao", 89189, 46500),
    "KB": P("Nana-Grébizi", "Kaga-Bandoro", 232205, 19996),
    "HS": P("Mambéré-Kadéï", "Berbérati", 281286 + 324406, 30203 + 15740, notTypo=["Nana-Mambéré"]),
}

FACTS = {
    "BGF": dict(demonym="Central African", dialect="Sango, spoken by almost all, and French", dish="Gozo (cassava paste) with ngunza (cassava-leaf stew)", drink="Mocaf beer and palm wine",
                club="DFC 8ème Arrondissement and Olympic Real de Bangui", landmark="Notre-Dame Cathedral and the Boganda monument",
                historic="Founded by the French in 1889 on the Ubangi", known="The capital, on the Ubangi facing the DR Congo", water="The Ubangi and its rapids",
                ethnic="Every group (Gbaya, Banda, Mandja, Yakoma...)"),
    "LB": dict(person="Barthélemy Boganda, the founding father, born at Bobangui (1910)", known="Mbaïki and the Lobaye forest", ethnic="Mbaka and the Aka (BaAka)", water="Lobaye"),
    "SE": dict(unesco="Sangha Trinational", park="Dzanga-Sangha, where forest elephants gather at Dzanga Bai", known="Nola and Bayanga", ethnic="Aka (BaAka)", water="Sangha"),
    "MP": dict(water="The Boali falls", known="Boali, Bimbo and the farmland round Bangui", ethnic="Banda and Mbaka"),
    "MB": dict(known="Bangassou on the Mbomou, by the DR Congo", historic="The sultanate of Bangassou", ethnic="Nzakara and Yakoma", water="Mbomou"),
    "HM": dict(known="Obo, in the far south-east, hit by the Lord's Resistance Army", park="The Chinko reserve's savanna and forest", ethnic="Zande"),
    "BK": dict(known="Mobaye on the Ubangi", ethnic="Yakoma and Sango", water="Ubangi"),
    "UK": dict(known="Bambari, the centre's main town", ethnic="Banda", water="Ouaka"),
    "KG": dict(known="Sibut, on the road north from Bangui", ethnic="Banda"),
    "KB": dict(known="Kaga-Bandoro and the savanna of the centre", ethnic="Banda and Mandja"),
    "HK": dict(known="Bria, the diamond town of the east", ethnic="Banda"),
    "BB": dict(unesco="Manovo-Gounda St Floris National Park", park="Bamingui-Bangoran National Park", known="Ndélé, once the capital of the sultanate of Dar al-Kuti",
               ethnic="Runga and Gula"),
    "VK": dict(known="Birao, in the far north-east by Chad and Sudan", ethnic="Gula and Kara"),
    "AC": dict(known="Bossangoa and Batangafo (Ouham-Fafa since 2020)", ethnic="Gbaya", water="Ouham"),
    "OP": dict(known="Bozoum and Paoua (Lim-Pendé since 2020), the cotton country", ethnic="Gbaya"),
    "NM": dict(known="Bouar, the north-west's main town", landmark="The Bouar megaliths (tazunu), standing stones thousands of years old", ethnic="Gbaya"),
    "HS": dict(known="Berbérati and Carnot (Mambéré since 2020), diamond and timber towns", ethnic="Gbaya", water="Mambéré and Kadéï"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
