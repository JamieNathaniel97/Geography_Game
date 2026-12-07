"""Suriname's 10 districts (Suriname_plan.md): the config for tools/build_country.py and the Learning card facts.
The Tigri area (the New River Triangle, held by Guyana, claimed by Suriname) is Guyana's grey land here, with its dispute card
from the disputes layer in Learning mode, drawn as held (as Nepal's Kalapani); the Lawa headwaters (claimed from French
Guiana) are a line on Sipaliwini's card.
Card fact fields: see tools/at_facts.py; Suriname's own three: forest (rainforest or river), ethnic (main people), gold (gold,
bauxite or rice). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/sr/wiki/); facts not
found are left out.
Shapes: Natural Earth's 10 (public domain; geoBoundaries' SUR ADM1 agrees).
Names: Dutch (the official language), with the English forms.
Populations: the General Bureau of Statistics (ABS), the 2012 census (13 August; via citypopulation.de: the latest by district
there); they add up to 541,638, the census total. Areas: measured from the shapes.
Seats: Sipaliwini has none (it's run from Paramaribo): it sits out the capitals games. No games 5 and 6 (no flags).
"""

A3, A2 = "SUR", "SR"
WINDOW = (-58.4, 1.6, -53.6, 6.2)     # Suriname and its neighbours, with room for a tall phone screen
DETAIL = (-57.2, 1.8, -53.9, 6.1)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "General Bureau of Statistics, 2012 census", "2012", 541638
FLAGS = "no-flags"
CONT = "South America"
ISLES = [("PM", (-55.2, 5.83), 0.08)]   # a circle for Paramaribo
CAP_LL = {"Brokopondo": [-54.983, 5.067], "Nieuw Amsterdam": [-55.083, 5.883], "Totness": [-56.317, 5.883], "Albina": [-54.050, 5.500], "Nieuw Nickerie": [-56.983, 5.950],
          "Onverwacht": [-55.183, 5.583], "Paramaribo": [-55.200, 5.833], "Groningen": [-55.467, 5.800], "Lelydorp": [-55.233, 5.700]}

K = "District"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} District", f"District {name}"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "PM": P("Paramaribo", "Paramaribo", 240924, 146, kind="Capital (district)"),
    "WA": P("Wanica", "Lelydorp", 118222, 435),
    "SI": P("Sipaliwini", "", 37065, 111564),
    "NI": P("Nickerie", "Nieuw Nickerie", 34233, 5167, capAlt=["New Nickerie"]),
    "CM": P("Commewijne", "Nieuw Amsterdam", 31420, 2111, capAlt=["New Amsterdam"]),
    "PR": P("Para", "Onverwacht", 24700, 5754),
    "MA": P("Marowijne", "Albina", 18294, 4598, "Maroni"),
    "SA": P("Saramacca", "Groningen", 17480, 3901),
    "BR": P("Brokopondo", "Brokopondo", 15909, 7667),
    "CR": P("Coronie", "Totness", 3391, 3780),
}

FACTS = {
    "PM": dict(demonym="Surinamese", dialect="Dutch (official); Sranan Tongo, Sarnami Hindustani, Javanese and Maroon languages", dish="Roti, pom (a chicken and root-vegetable bake) and moksi alesi",
               drink="Borgoe rum and Parbo beer", club="SV Robinhood and SV Transvaal", landmark="The wooden St Peter and Paul Cathedral and Fort Zeelandia",
               unesco="The historic inner city of Paramaribo", ethnic="Hindustani, Creole, Javanese and Maroon people side by side; a mosque and a synagogue next to each other",
               historic="A Dutch colony (traded for New Amsterdam, now New York, in 1667) until independence in 1975", known="Paramaribo, the capital and port"),
    "SI": dict(known="The rainforest interior, most of the country, home of the Maroons and Indigenous peoples", forest="The Central Suriname Nature Reserve (UNESCO)",
               unesco="Central Suriname Nature Reserve", ethnic="Maroons (Saramaka, Ndyuka...) and Indigenous peoples (Trio, Wayana...)", gold="Small-scale gold mining",
               historic="The Lawa headwaters, claimed from French Guiana, and the Tigri area (held by Guyana), both claimed by Suriname", high="Julianatop, 1,286 m"),
    "BR": dict(known="The Brokopondo reservoir, one of the largest man-made lakes", forest="The Brownsberg Nature Park above the lake", gold="The Rosebel gold mine",
               company="The Afobaka dam (1964), built for the bauxite smelter"),
    "MA": dict(known="Albina on the Marowijne (Maroni) river, the border with French Guiana", forest="Galibi's beaches, where leatherback turtles nest", ethnic="Maroons and Indigenous peoples"),
    "CM": dict(known="Nieuw Amsterdam and the old plantations", historic="The Commewijne plantations and Fort Nieuw-Amsterdam"),
    "NI": dict(known="Nieuw Nickerie, the rice district", gold="Rice from the polders of Nickerie"),
    "WA": dict(known="Lelydorp and the suburbs south of Paramaribo", ethnic="Hindustani and Javanese"),
    "PR": dict(known="Onverwacht and the savannahs south of the capital", gold="Bauxite, long Suriname's main export"),
    "SA": dict(known="Groningen on the Saramacca river", forest="The Saramacca river"),
    "CR": dict(known="Totness, the least populated district", forest="The coastal swamps and coconut groves"),
}
for _c, _f in FACTS.items():
    _f["local"] = PARTS[_c]["names"][1]
    _f["lang"] = "Dutch"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
