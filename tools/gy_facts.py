"""Guyana's 10 regions (Guyana_plan.md): the config for tools/build_country.py and the Learning card facts.
Venezuela's claim to Guayana Esequiba (everything west of the Essequibo; grey on Venezuela's map since v10): here the six
regions there are Guyana's, and the disputes layer adds the claim to their cards in Learning mode. The Tigri area (the New
River Triangle, held by Guyana, claimed by Suriname) is part of East Berbice-Corentyne, likewise.
Card fact fields: see tools/at_facts.py; Guyana's own three: falls (waterfall, river or savannah), ethnic (main people), gold
(oil, gold, sugar or bauxite). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/gy/wiki/);
facts not found are left out.
Shapes: geoBoundaries GUY ADM1 (from OpenStreetMap: ODbL, credited), the 10; fitted to Natural Earth's outline (FILL_A3).
Natural Earth's 10 have the wrong names on the wrong shapes (its "Mahaica-Berbice" is East Berbice-Corentyne's size): not used.
Names: English.
Populations: the Bureau of Statistics, the 2022 census (preliminary, by region; via citypopulation.de); they add up to 878,674,
the census total (which counts 102,466 people not reached and 13,535 in institutions). Areas: the same source.
No games 5 and 6 (no flags).
"""

A3, A2 = "GUY", "GY"
WINDOW = (-62.0, 0.9, -56.2, 8.7)     # Guyana and its neighbours, with room for a tall phone screen
DETAIL = (-61.5, 1.1, -56.4, 8.6)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Bureau of Statistics, 2022 census (preliminary)", "2022", 878674
FLAGS = "no-flags"
CONT = "South America"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/GUY_ADM1.geojson", name="shapeISO", groups={c: [f"GY-{c}"] for c in ["BA", "PM", "ES", "DE", "CU", "PT", "UT", "MA", "EB", "UD"]})
CAP_LL = {"Mabaruma": [-59.783, 8.200], "Anna Regina": [-58.500, 7.267], "Vreed en Hoop": [-58.183, 6.800], "Paradise": [-58.017, 6.733], "Bartica": [-58.617, 6.400],
          "Mahdia": [-59.150, 5.267], "Lethem": [-59.800, 3.383], "Fort Wellington": [-57.600, 6.400], "New Amsterdam": [-57.517, 6.250], "Linden": [-58.300, 6.000]}

K = "Region"


def P(num, name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"Region {num}", f"{name} Region", f"Region {num} ({name})"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": f"Region {num}", **kw})


PARTS = {
    "DE": P(4, "Demerara-Mahaica", "Paradise", 347759, 2232, "Demerara Mahaica"),
    "ES": P(3, "Essequibo Islands-West Demerara", "Vreed en Hoop", 143884, 3755, "Essequibo Islands West Demerara", "West Demerara"),
    "EB": P(6, "East Berbice-Corentyne", "New Amsterdam", 114574, 36234, "East Berbice Corentyne", "Berbice"),
    "MA": P(5, "Mahaica-Berbice", "Fort Wellington", 57667, 4190, "Mahaica Berbice"),
    "PM": P(2, "Pomeroon-Supenaam", "Anna Regina", 56469, 6195, "Pomeroon Supenaam"),
    "UD": P(10, "Upper Demerara-Berbice", "Linden", 45499, 17040, "Upper Demerara Berbice"),
    "BA": P(1, "Barima-Waini", "Mabaruma", 38956, 20339, "Barima Waini"),
    "CU": P(7, "Cuyuni-Mazaruni", "Bartica", 30324, 47213, "Cuyuni Mazaruni"),
    "UT": P(9, "Upper Takutu-Upper Essequibo", "Lethem", 29944, 57750, "Upper Takutu Upper Essequibo", "Rupununi"),
    "PT": P(8, "Potaro-Siparuni", "Mahdia", 13598, 20051, "Potaro Siparuni"),
}

ESS = "West of the Essequibo: part of Guayana Esequiba, claimed by Venezuela (the case is before the International Court of Justice)"
FACTS = {
    "DE": dict(demonym="Guyanese", dialect="English (official); Guyanese Creole", dish="Pepperpot (meat stewed in cassareep), the national dish, and cook-up rice", drink="El Dorado rum (Demerara rum)",
               club="Fruta Conquerors", landmark="St George's Cathedral, one of the tallest wooden churches, and Stabroek Market", ethnic="Afro-Guyanese and Indo-Guyanese",
               historic="Independence from Britain in 1966; a republic since 1970", known="Georgetown, the capital, below sea level behind its sea wall", gold="Demerara sugar"),
    "PT": dict(known="Mahdia and the Pakaraima mountains", falls="Kaieteur Falls, a single drop of 226 m, among the most powerful in the world", gold="Gold and diamond mining",
               ethnic="Amerindian (Patamona, Macushi)", historic=ESS),
    "UT": dict(known="Lethem and the Rupununi savannahs, on the Brazilian border", falls="The Rupununi savannahs and the Kanuku mountains", ethnic="Amerindian (Macushi, Wapishana, Wai-Wai)",
               historic=ESS),
    "CU": dict(known="Bartica, gateway to the interior", falls="The Mazaruni and Cuyuni rivers and Mount Roraima on the borders", gold="Gold and diamonds", high="Mount Roraima, 2,810 m",
               historic=ESS),
    "BA": dict(known="Mabaruma and the north-west coast", falls="Shell Beach, where four kinds of sea turtle nest", ethnic="Amerindian (Warao, Carib, Arawak)", historic=ESS),
    "PM": dict(known="Anna Regina and the Essequibo coast", gold="Rice from the Essequibo coast", historic=ESS),
    "ES": dict(known="Vreed en Hoop and the islands of the Essequibo mouth", gold="Sugar estates of West Demerara", historic=ESS + " (the islands and the west bank)"),
    "EB": dict(known="New Amsterdam and the Corentyne coast", ethnic="Indo-Guyanese", gold="Sugar and rice", historic="The Tigri area (New River Triangle) in the south, held by Guyana, claimed by Suriname"),
    "MA": dict(known="Fort Wellington and the coastal villages", gold="Rice and cattle"),
    "UD": dict(known="Linden, the bauxite town", gold="Bauxite, mined since 1916", falls="The Demerara and Berbice rivers"),
}
for _c, _f in FACTS.items():
    _f["local"] = PARTS[_c]["names"][0]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
