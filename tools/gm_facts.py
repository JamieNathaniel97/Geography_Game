"""The Gambia's 8 local government areas (The_Gambia_plan.md): the config for tools/build_country.py and the Learning card
facts. **The count built: 8**, the LGAs the 2024 census reports by: the City of Banjul, Kanifing Municipality and the six
of the former five divisions (Central River is two LGAs, Kuntaur and Janjanbureh). The plan said 7; there are 8. The river
runs through them all; Senegal surrounds the country (Senegal's map has it as a hole).
Card fact fields: see tools/at_facts.py; the Gambia's own three: river (stretch: river island or stretch), ethnic (main ethnic
group), tourism (birds, beaches or tourism). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/gm/wiki/); facts not found are left out.
Shapes: geoBoundaries GMB ADM1 (the World Bank's, CC BY 4.0: credited), the 8 LGAs.
Names: the LGAs' names, with their regions' (West Coast, North Bank...).
Populations: GBoS, the 2024 census (the preliminary report, table 5: total population by LGA); they add up to 2,422,712.
Areas: the regions table in "Subdivisions of the Gambia"; Banjul's, Kanifing's, Kuntaur's and Janjanbureh's from the census
report's densities (table 3). No games 5 and 6 (the LGAs have no flags).
"""

A3, A2 = "GMB", "GM"
WINDOW = (-17.2, 12.2, -13.4, 14.6)   # the Gambia and the Senegal round it, with room for a tall phone screen
DETAIL = (-16.9, 13.0, -13.7, 13.9)   # where the high-resolution shoreline (the river) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "GBoS, 2024 census (preliminary report, by LGA)", "2024", 2422712
FLAGS = "no-flags"
SHAPES = dict(file="geoboundaries/GMB_ADM1.geojson", name="shapeName", groups={"B": ["Banjul"], "K": ["Kanifing"], "W": ["Brikama"], "L": ["Mansakonko"],
              "N": ["Kerewan"], "KU": ["Kuntaur"], "M": ["Janjanbureh"], "U": ["Basse"]})
CAP_LL = {"Banjul": [-16.578, 13.454], "Kanifing": [-16.674, 13.447], "Brikama": [-16.647, 13.271], "Mansa Konko": [-15.537, 13.443], "Kerewan": [-16.089, 13.489],
          "Kuntaur": [-14.889, 13.672], "Janjanbureh": [-14.766, 13.536], "Basse Santa Su": [-14.214, 13.310]}

K = "Local government area"


def P(name, seat, pop, area, *names, capAlt=(), kind=K, **kw):
    return dict(name=name, names=[f"{name} LGA"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": kind, **kw})


PARTS = {
    "B": P("Banjul", "Banjul", 26461, 12, "City of Banjul", "Banjul City", kind="City (the capital)"),
    "K": P("Kanifing", "Kanifing", 379348, 76, "Kanifing Municipality", "Serrekunda", kind="Municipality"),
    "W": P("Brikama", "Brikama", 1151128, 1764, "West Coast", "West Coast Region", "Western Division", "Western"),
    "L": P("Mansakonko", "Mansa Konko", 90624, 1618, "Mansa Konko", "Lower River", "Lower River Region", capAlt=["Mansakonko"]),
    "N": P("Kerewan", "Kerewan", 248475, 2256, "North Bank", "North Bank Region"),
    "KU": P("Kuntaur", "Kuntaur", 118104, 1460, notTypo=["Kanifing"]),
    "M": P("Janjanbureh", "Janjanbureh", 147412, 1430, "Georgetown", capAlt=["Georgetown"]),
    "U": P("Basse", "Basse Santa Su", 261160, 2070, "Upper River", "Upper River Region", capAlt=["Basse"]),
}

FACTS = {
    "B": dict(demonym="Gambian", dialect="Mandinka, Wolof, Fula and others; English", dish="Domoda (peanut stew) and benachin (one-pot rice)", drink="Wonjo (hibiscus) and baobab juice",
              club="Real de Banjul", landmark="Arch 22, the gateway to the city, and the Albert Market", historic="Bathurst, founded by the British on St Mary's Island (1816)",
              known="The capital, on St Mary's Island at the river's mouth", ethnic="Wolof, with every group", stretch="The Gambia's mouth, crossed by the Banjul–Barra ferry"),
    "K": dict(known="Serrekunda, the biggest town, and the coast's resorts", city="Serrekunda", landmark="The Kachikally crocodile pool at Bakau", ethnic="Mandinka, Wolof and Fula",
              tourism="Kololi and the Senegambia strip's hotels and beaches"),
    "W": dict(known="Brikama and the fast-growing Kombos, home to nearly half of all Gambians", ethnic="Mandinka, Jola and Fula",
              tourism="Tanji's fishing beach and bird reserve, and the Abuko nature reserve"),
    "L": dict(wonder="Kiang West National Park", known="Mansa Konko and Soma, on the road across the river", ethnic="Mandinka",
              stretch="The wide lower river, lined with mangroves", tourism="Tendaba's camp and boat trips into the mangroves"),
    "N": dict(unesco="Kunta Kinteh Island and Related Sites", landmark="Juffureh, the home village of Kunta Kinteh in Alex Haley's Roots", known="Kerewan, Barra and Juffureh",
              ethnic="Wolof and Mandinka", tourism="Juffureh and the river's slave-trade history"),
    "KU": dict(unesco="Stone Circles of Senegambia (Wassu)", known="Kuntaur, Wassu's stone circles and the chimpanzees", ethnic="Fula, Wolof and Mandinka",
               stretch="The Baboon Islands of River Gambia National Park, a refuge for rescued chimpanzees"),
    "M": dict(known="Janjanbureh, once Georgetown, the Gambia's second-oldest town", ethnic="Fula and Mandinka",
              stretch="Janjanbureh (MacCarthy) Island, an old colonial town in mid-river", tourism="Birdwatching along the river"),
    "U": dict(known="Basse Santa Su, the up-river market town", ethnic="Serahule (Soninke) and Fula", stretch="The upper river, near the Senegal border"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
