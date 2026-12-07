"""The Marshall Islands' 24 municipalities (Marshall_Islands_plan.md): the config for tools/build_country.py and the Learning card
facts. The atolls and islands (decided by the user 2026-12-04), each an oval, with the two chains, Ratak (sunrise) and Ralik
(sunset), as the region filter (card fact `chain`). No capital games (`noCaps`): each municipality is its atoll. Bikini's
nuclear tests: a line on its card (the municipality is "Bikini and Kili": geoBoundaries' shape is Bikini Atoll; the people
live on Kili and Ejit since 1946).
Card fact fields: see tools/at_facts.py; the batch's three for every small Pacific state: reef (atoll, lagoon or reef), history
(World War II or nuclear history, or an ancient site), life (island life or the threat from the sea). Written from general
knowledge and the downloaded Wikipedia articles (tools/downloads/mh/wiki/); facts not found are left out.
Shapes: geoBoundaries MHL ADM1 (from OpenStreetMap: ODbL, credited), the 24 (Natural Earth has the 2 chains).
Names: English (the Marshallese spellings), with the other spellings.
Populations: the 2021 census (the Economic Policy, Planning and Statistics Office with SPC; as listed in "Municipalities of the
Marshall Islands", citing it); they add up to 42,478. Areas: the same table. No games 5 and 6.
"""

A3, A2 = "MHL", "MH"
WINDOW = (160.6, 4.2, 172.6, 14.9)
DETAIL = (160.8, 4.4, 172.4, 14.8)
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Office with SPC, 2021 census", "2021", 42478
FLAGS = "no-flags"
CONT = "Oceania"
FILL_A3 = False
NO_GREY = True
DETAIL_LAND = "parts"
SHAPES = dict(file="geoboundaries/MHL_ADM1.geojson", name="shapeName", groups={n: [n] for n in [
    "Kwajalein", "Kili", "Rongelap", "Likiep", "Lib", "Namu", "Ailinglaplap", "Ailuk", "Arno", "Aur", "Ebon", "Enewetak", "Jabat", "Lae", "Majuro", "Mejit",
    "Namdrik", "Ujae", "Utirik", "Wotho", "Jaluit", "Mili", "Maloelap", "Wotje"]})
ISLES = [("Kwajalein", (167.28, 9.06), 0.52, 0.39), ("Kili", (165.55, 11.58), 0.09, 0.11), ("Rongelap", (166.87, 11.16), 0.09, 0.09), ("Likiep", (169.15, 9.93), 0.21, 0.17),
         ("Lib", (167.38, 8.31), 0.09, 0.09), ("Namu", (168.22, 7.96), 0.10, 0.26), ("Ailinglaplap", (168.76, 7.44), 0.26, 0.21), ("Ailuk", (169.92, 10.34), 0.32, 0.38),
         ("Arno", (171.74, 7.11), 0.24, 0.20), ("Aur", (171.16, 8.31), 0.09, 0.09), ("Ebon", (168.71, 4.61), 0.11, 0.09), ("Enewetak", (161.65, 10.72), 0.75, 1.00),
         ("Jabat", (168.98, 7.76), 0.09, 0.09), ("Lae", (166.25, 8.94), 0.28, 0.27), ("Majuro", (171.21, 7.11), 0.23, 0.11), ("Mejit", (170.87, 10.28), 0.09, 0.09),
         ("Namdrik", (168.11, 5.62), 0.09, 0.09), ("Ujae", (165.76, 8.93), 0.09, 0.09), ("Utirik", (169.41, 12.92), 0.50, 1.76), ("Wotho", (166.01, 10.10), 0.09, 0.13),
         ("Jaluit", (169.57, 6.02), 0.20, 0.29), ("Mili", (171.94, 6.05), 0.28, 0.22), ("Maloelap", (171.04, 8.80), 0.25, 0.15), ("Wotje", (170.24, 9.45), 0.09, 0.09)]
CAP_LL = {}

K = "Atoll"
RT, RL = "Ratak", "Ralik"


def P(name, pop, area, chain, *names, kind=K, **kw):
    return dict(name=name, names=[f"{name} Atoll"] + list(names), capital="", capAlt=[], pop=pop, area=area, kind=kind, **kw), chain


_P = {
    "Majuro": P("Majuro", 23156, 10, RT, kind="Atoll (the capital)"),
    "Kwajalein": P("Kwajalein", 9789, 16, RL, "Kwajalein Atoll"),
    "Jaluit": P("Jaluit", 1409, 11, RL),
    "Ailinglaplap": P("Ailinglaplap", 1175, 15, RL),
    "Arno": P("Arno", 1141, 13, RT),
    "Wotje": P("Wotje", 816, 8, RT),
    "Namu": P("Namu", 525, 6, RL),
    "Mili": P("Mili", 497, 16, RT),
    "Ebon": P("Ebon", 469, 6, RL),
    "Kili": P("Bikini and Kili", 415, 1, RL, "Bikini", "Kili", "Kili/Bikini/Ejit", "Bikini Atoll"),
    "Maloelap": P("Maloelap", 395, 10, RT),
    "Aur": P("Aur", 317, 6, RT),
    "Ujae": P("Ujae", 310, 2, RL),
    "Namdrik": P("Namdrik", 299, 3, RL, "Namorik"),
    "Enewetak": P("Enewetak", 296, 6, RL, "Enewetak and Ujelang", "Eniwetok"),
    "Likiep": P("Likiep", 288, 10, RT),
    "Utirik": P("Utirik", 264, 2, RT, "Utrik"),
    "Ailuk": P("Ailuk", 235, 5, RT),
    "Mejit": P("Mejit", 230, 2, RT, "Mejit Island", kind="Island"),
    "Lib": P("Lib", 156, 1, RL, "Lib Island", kind="Island"),
    "Lae": P("Lae", 133, 1, RL),
    "Wotho": P("Wotho", 88, 4, RL),
    "Jabat": P("Jabat", 75, 1, RL, "Jabat Island", kind="Island"),
    "Rongelap": P("Rongelap", 0, 8, RL),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "Majuro": dict(demonym="Marshallese", dialect="Marshallese and English", dish="Breadfruit, pandanus and fish", drink="Coconut water", landmark="The Nitijela (parliament) building",
                   historic="Independent since 1986, in free association with the United States", known="Majuro, the capital atoll and its long road",
                   life="Most of the land is under 3 m above the sea: rising seas threaten the atolls", reef="Majuro's lagoon"),
    "Kwajalein": dict(known="Ebeye, among the most crowded islands, and Kwajalein, the US missile test range", reef="Kwajalein, among the largest lagoons in the world",
                      history="The Battle of Kwajalein (1944)"),
    "Kili": dict(known="Bikini Atoll, and Kili and Ejit, where the people were moved in 1946", history="23 US nuclear tests at Bikini (1946–58), among them Castle Bravo (1954)",
                 unesco="Bikini Atoll Nuclear Test Site"),
    "Enewetak": dict(known="Enewetak and Ujelang", history="43 US nuclear tests (1948–58), and the Runit Dome, where the waste is buried"),
    "Rongelap": dict(known="Rongelap, left empty after the fallout from Castle Bravo (1954)", history="Its people were evacuated in 1985"),
    "Jaluit": dict(known="Jaluit, the old colonial capital", history="The German and then Japanese administrative centre"),
    "Mili": dict(known="Mili atoll", history="Japanese wartime ruins, and a possible landing place of Amelia Earhart (1937)"),
    "Wotje": dict(known="Wotje atoll", history="Japanese wartime fortifications"),
    "Maloelap": dict(known="Maloelap atoll", history="Taroa's Japanese airbase ruins"),
    "Arno": dict(known="Arno, close to Majuro", life="Arno's handicrafts and fishing"),
    "Ailinglaplap": dict(known="Ailinglaplap, the traditional home of the Ralik chiefs", life="Copra (dried coconut)"),
    "Utirik": dict(known="Utirik and the uninhabited Bikar and Bokak to the north", history="Also hit by the fallout from Castle Bravo (1954)"),
    "Likiep": dict(known="Likiep, settled by German and Portuguese traders", history="The De Brum house"),
    "Namdrik": dict(known="Namdrik, a small atoll with a Ramsar wetland"),
    "Namu": dict(known="Namu atoll"), "Ebon": dict(known="Ebon, the southernmost atoll"), "Aur": dict(known="Aur atoll"),
    "Ujae": dict(known="Ujae atoll"), "Ailuk": dict(known="Ailuk atoll"), "Mejit": dict(known="Mejit, a single island"),
    "Lib": dict(known="Lib, a single island"), "Lae": dict(known="Lae atoll"), "Wotho": dict(known="Wotho atoll"), "Jabat": dict(known="Jabat, the smallest island municipality"),
}
for _c, _f in FACTS.items():
    _f["chain"] = _P[_c][1]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
