"""Qatar's 8 municipalities (Qatar_plan.md): the config for tools/build_country.py and the Learning card facts.
Al-Shahaniya (2014, out of Al Rayyan) among them.
Card fact fields: see tools/at_facts.py; Qatar's own three: museum (landmark or museum), desert (desert, inland sea or coast),
gas (gas, pearling or the 2022 World Cup's stadiums). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/qa/wiki/); facts not found are left out.
Shapes: geoBoundaries QAT ADM1 (CC BY: credited), the 8; fitted to Natural Earth's outline (FILL_A3; Natural Earth has 7, before Al-Shahaniya).
Names: English, with the other spellings; Arabic on the cards.
Populations: the Planning and Statistics Authority, the 2020 census (31 December; via citypopulation.de); they add up to
2,846,118, the census total. Areas: measured from the shapes.
Seats: Al Daayen's isn't in the sources: it sits out the capitals games. No games 5 and 6 (no flags).
"""

A3, A2 = "QAT", "QA"
WINDOW = (50.5, 24.4, 51.8, 26.25)    # Qatar and its neighbours, with room for a tall phone screen
DETAIL = (50.7, 24.45, 51.7, 26.2)    # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Planning and Statistics Authority, 2020 census", "2020", 2846118
FLAGS = "no-flags"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/QAT_ADM1.geojson", name="shapeName", groups={"DA": ["Doha"], "RA": ["Al Rayyan"], "WA": ["Al Wakra"], "US": ["Umm Slal"],
              "KH": ["Al Khor and Al Thakhira"], "MS": ["Al Shamal"], "ZA": ["Al Daayen"], "SH": ["Al Sheehaniya"]})
CAP_LL = {"Doha": [51.531, 25.286], "Al Rayyan": [51.424, 25.292], "Al Wakrah": [51.603, 25.171], "Umm Salal Mohammed": [51.404, 25.415],
          "Al Khor": [51.497, 25.684], "Madinat ash Shamal": [51.205, 26.129], "Al-Shahaniya": [51.212, 25.371]}

K = "Municipality"


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Municipality"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), local


_P = {
    "DA": P("Doha", "Doha", 1186023, 169, "بلدية الدوحة", "Ad Dawhah", capAlt=["Ad Dawhah"]),
    "RA": P("Al Rayyan", "Al Rayyan", 826786, 2449, "بلدية الريان", "Ar Rayyan", "Rayyan", capAlt=["Ar Rayyan"]),
    "WA": P("Al Wakrah", "Al Wakrah", 265102, 2549, "بلدية الوكرة", "Al Wakra", "Wakrah", capAlt=["Al Wakra"]),
    "SH": P("Al-Shahaniya", "Al-Shahaniya", 161240, 3322, "بلدية الشيحانية", "Al Sheehaniya", "Ash Shahaniyah", "Shahaniya", capAlt=["Al Sheehaniya"]),
    "US": P("Umm Salal", "Umm Salal Mohammed", 149701, 324, "بلدية أم صلال", "Umm Slal", capAlt=["Umm Salal"]),
    "KH": P("Al Khor", "Al Khor", 140453, 1608, "بلدية الخور والذخيرة", "Al Khor and Al Thakhira", "Al Khawr", capAlt=["Al Khawr"]),
    "ZA": P("Al Daayen", "", 100083, 278, "بلدية الظعاين", "Ad Daayen", "Daayen"),
    "MS": P("Al Shamal", "Madinat ash Shamal", 16730, 855, "بلدية الشمال", "Ash Shamal", "Shamal", capAlt=["Al Shamal"]),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "DA": dict(demonym="Qatari", dialect="Gulf Arabic; English widely used", dish="Machboos and harees", drink="Karak tea and Arabic coffee", club="Al Sadd",
               museum="The Museum of Islamic Art and the National Museum (the 'desert rose')", landmark="The Corniche and the West Bay towers", known="Doha, the capital, home to most of the people",
               historic="Independence from Britain in 1971", company="Qatar Airways and QatarEnergy", gas="Stadium 974, built of shipping containers for the 2022 World Cup"),
    "RA": dict(known="Al Rayyan and Education City", museum="Education City and the Qatar National Library", gas="Khalifa International and Education City stadiums (2022 World Cup)",
               club="Al-Rayyan SC"),
    "WA": dict(known="Al Wakrah, the old fishing and pearling town, and Mesaieed", desert="Khor Al Adaid, the 'inland sea' where the dunes meet the water (UNESCO tentative list)",
               gas="Al Janoub Stadium (2022 World Cup) and Mesaieed's industrial city"),
    "KH": dict(known="Al Khor and Ras Laffan", gas="Ras Laffan, the world's largest liquefied natural gas export hub, and Al Bayt Stadium (the 2022 World Cup opening match)",
               desert="The Al Thakhira mangroves"),
    "MS": dict(known="Madinat ash Shamal and the far north", museum="Al Zubarah, an 18th-century pearling town (UNESCO)", unesco="Al Zubarah Archaeological Site"),
    "ZA": dict(known="Lusail, the new city on the coast", gas="Lusail Stadium, where the 2022 World Cup final was played", museum="The Katara Towers"),
    "US": dict(known="Umm Salal Mohammed and its fort", museum="Barzan Towers, 19th-century watchtowers"),
    "SH": dict(known="Al-Shahaniya, the camel-racing town", desert="The inland desert and the Al Reem biosphere reserve", museum="Sheikh Faisal Bin Qassim Al Thani Museum"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
