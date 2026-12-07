"""Singapore's 5 planning regions (Singapore_plan.md): the config for tools/build_country.py and the Learning card facts.
Singapore has no states or provinces; the 5 regions of the Urban Redevelopment Authority's plan (Central, East, North,
North-East, West) are the official top level (the batch file's default); the 55 planning areas are for a second set later.
The "capital" of each is its regional centre in the Master Plan (Downtown, Tampines, Woodlands, Seletar, Jurong East).
Card fact fields: see tools/at_facts.py; Singapore's own three: icon (landmark), food (hawker centre or food), heritage
(neighbourhood or heritage area). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/sg/wiki/); facts not found are left out.
Shapes: geoBoundaries SGP ADM1 (from OpenStreetMap: ODbL, credited), the 5; fitted to Natural Earth's outline (FILL_A3).
Names: English, with the Malay; Chinese, Malay and Tamil on the cards.
Populations: the Department of Statistics, the resident population (citizens and permanent residents) at June 2025, by
planning area (via citypopulation.de), summed by region; they add up to 4,204,530 (the national 4,204,520 differs by
rounding to tens). The 1,906,660 non-residents aren't counted by area. Areas: measured from the shapes. No games 5 and 6.
"""

A3, A2 = "SGP", "SG"
WINDOW = (103.58, 1.18, 104.1, 1.49)  # Singapore and the Johor coast, with room for a tall phone screen
DETAIL = (103.6, 1.2, 104.08, 1.48)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Department of Statistics, residents, June 2025", "2025", 4204530
FLAGS = "no-flags"
CONT = "Asia"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/SGP_ADM1.geojson", name="shapeName", groups={"C": ["CENTRAL REGION"], "E": ["EAST REGION"], "N": ["NORTH REGION"],
              "NE": ["NORTH-EAST REGION"], "W": ["WEST REGION"]})
CAP_LL = {"Downtown Core": [103.852, 1.287], "Tampines": [103.945, 1.353], "Woodlands": [103.786, 1.437], "Seletar": [103.870, 1.403], "Jurong East": [103.742, 1.333]}

K = "Planning region"


def P(name, seat, pop, area, zh, ms, ta, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Region", ms] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, "capNote": f"{seat} (the regional centre)", **kw}), f"{zh} · {ms} · {ta}"


_P = {
    "C": P("Central", "Downtown Core", 975310, 136.4, "中区", "Wilayah Tengah", "மத்திய வட்டாரம்", capAlt=["Downtown", "the Downtown Core"]),
    "NE": P("North-East", "Seletar", 974650, 136.1, "东北区", "Wilayah Timur Laut", "வடகிழக்கு வட்டாரம்", "North East", "Northeast"),
    "W": P("West", "Jurong East", 944480, 257.1, "西区", "Wilayah Barat", "மேற்கு வட்டாரம்", "Western", capAlt=["Jurong", "Jurong Lake District"]),
    "E": P("East", "Tampines", 710690, 113.0, "东区", "Wilayah Timur", "கிழக்கு வட்டாரம்", "Eastern"),
    "N": P("North", "Woodlands", 599400, 139.4, "北区", "Wilayah Utara", "வடக்கு வட்டாரம்", "Northern"),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "C": dict(demonym="Singaporean", dialect="English, Malay, Mandarin and Tamil (all official); Singlish", dish="Hainanese chicken rice and chilli crab", drink="Kopi and the Singapore Sling",
              club="Lion City Sailors", icon="Marina Bay Sands and the Merlion", food="Lau Pa Sat and Maxwell Food Centre", heritage="Chinatown, Little India and Kampong Glam",
              unesco="The Singapore Botanic Gardens", historic="Founded as a British trading post by Stamford Raffles in 1819; independent since 1965",
              known="The Downtown Core and the Central Business District", company="DBS Bank and Singapore Airlines (at Changi)", wonder="Gardens by the Bay's Supertrees",
              festival="Chinese New Year in Chinatown"),
    "E": dict(known="Tampines, Bedok and Changi Airport", icon="Changi Airport's Jewel and its indoor waterfall", food="Old Airport Road and Bedok food centres",
              heritage="Katong and Joo Chiat, the Peranakan quarter with its shophouses"),
    "N": dict(known="Woodlands and the causeway to Malaysia", icon="Singapore Zoo, the Night Safari and Bird Paradise at Mandai", heritage="Sembawang's old naval base houses",
              wonder="The Sungei Buloh wetlands and the Central Catchment's rainforest"),
    "NE": dict(known="Sengkang, Punggol and Ang Mo Kio's housing estates", icon="Punggol Waterway", heritage="Pulau Ubin, the last kampong (village) island",
               food="Chomp Chomp Food Centre in Serangoon Gardens"),
    "W": dict(known="Jurong, the industrial heartland, and the universities", icon="The Chinese and Japanese Gardens at Jurong Lake", company="Jurong Island's refineries and chemical plants",
              heritage="Jurong Lake District", food="Clementi and Jurong West hawker centres"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Chinese, Malay and Tamil"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
