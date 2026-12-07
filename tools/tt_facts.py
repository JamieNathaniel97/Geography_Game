"""Trinidad and Tobago's 14 municipalities and Tobago (Trinidad_and_Tobago_plan.md): the config for tools/build_country.py and
the Learning card facts. Trinidad's 2 cities, 5 boroughs and 9 regional corporations (here 14, as the census lists them) and
Tobago (the Tobago House of Assembly; Natural Earth's East and West Tobago merged). Circles for Port of Spain, Arima and San
Fernando.
Card fact fields: see tools/at_facts.py; Trinidad and Tobago's own three: carnival (carnival, steelpan or calypso), nature,
oil (oil, gas or industry). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/tt/wiki/);
facts not found are left out.
Shapes: Natural Earth's 16, Tobago's two merged (public domain; geoBoundaries' 14 leave out Arima).
Names: English.
Populations: the Central Statistical Office, the 2011 census (the latest: the next was delayed; as listed in "Regional
corporations and municipalities of Trinidad and Tobago" and on Wikidata for Tobago); they add up to 1,328,019, the census
total. Areas: the same source. No games 5 and 6 (no flags).
"""

A3, A2 = "TTO", "TT"
WINDOW = (-62.1, 9.95, -60.4, 11.45)  # both islands, with room for a tall phone screen
DETAIL = (-62.0, 10.0, -60.45, 11.4)
POP_SOURCE, POP_YEAR, TOTAL = "Central Statistical Office, 2011 census", "2011", 1328019
FLAGS = "no-flags"
CONT = "North America"
MERGE = {"TOB": ["ETO", "WTO"]}
ISLES = [("POS", (-61.51, 10.66), 0.035), ("ARI", (-61.28, 10.635), 0.03), ("SFO", (-61.46, 10.28), 0.035)]
CAP_LL = {"Port of Spain": [-61.512, 10.657], "San Fernando": [-61.462, 10.279], "Chaguanas": [-61.411, 10.517], "Arima": [-61.283, 10.637], "Point Fortin": [-61.680, 10.177],
          "Petit Valley": [-61.553, 10.699], "Siparia": [-61.509, 10.143], "Couva": [-61.462, 10.423], "Rio Claro": [-61.180, 10.306], "Penal": [-61.464, 10.169],
          "Princes Town": [-61.380, 10.270], "San Juan": [-61.453, 10.650], "Sangre Grande": [-61.131, 10.587], "Tunapuna": [-61.389, 10.652], "Scarborough": [-60.737, 11.183]}

K = "Regional corporation"


def P(name, seat, pop, area, *names, capAlt=(), kind=K, **kw):
    return dict(name=name, names=list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, kind=kind, **kw)


PARTS = {
    "TUP": P("Tunapuna-Piarco", "Tunapuna", 215119, 510, "Tunapuna–Piarco", "Tunapuna Piarco"),
    "CTT": P("Couva-Tabaquite-Talparo", "Couva", 178410, 723, "Couva–Tabaquite–Talparo", "Couva Tabaquite Talparo"),
    "SJL": P("San Juan-Laventille", "San Juan", 157258, 239, "San Juan–Laventille", "San Juan Laventille"),
    "DMN": P("Diego Martin", "Petit Valley", 102957, 126, kind="Borough"),
    "PRT": P("Princes Town", "Princes Town", 102375, 620),
    "PED": P("Penal-Debe", "Penal", 89392, 246, "Penal–Debe", "Penal Debe"),
    "SIP": P("Siparia", "Siparia", 86949, 495, kind="Borough"),
    "CHA": P("Chaguanas", "Chaguanas", 83516, 59, kind="Borough"),
    "SGE": P("Sangre Grande", "Sangre Grande", 75766, 927),
    "TOB": P("Tobago", "Scarborough", 60874, 300, "Tobago House of Assembly", kind="Island (the Tobago House of Assembly)"),
    "SFO": P("San Fernando", "San Fernando", 48838, 19, kind="City"),
    "POS": P("Port of Spain", "Port of Spain", 37074, 12, "Port-of-Spain", capAlt=["Port-of-Spain"], kind="City (the capital)"),
    "RCM": P("Rio Claro-Mayaro", "Rio Claro", 35650, 814, "Mayaro–Rio Claro", "Mayaro-Rio Claro", "Rio Claro Mayaro"),
    "ARI": P("Arima", "Arima", 33606, 12, kind="Borough"),
    "PTF": P("Point Fortin", "Point Fortin", 20235, 25, kind="Borough"),
}

FACTS = {
    "POS": dict(demonym="Trinidadian and Tobagonian (Trini)", dialect="English (official); Trinidadian Creole", dish="Doubles (curried chickpeas in fried bread) and roti", drink="Rum punch and sorrel",
                club="Defence Force and W Connection (in Point Lisas)", landmark="The Queen's Park Savannah and the Magnificent Seven mansions", carnival="Carnival Monday and Tuesday, with the Savannah's parade of the bands",
                festival="Carnival, before Lent", historic="Independence from Britain in 1962; a republic since 1976", known="Port of Spain, the capital and port", oil="The Port of Spain waterfront and its towers"),
    "SJL": dict(known="San Juan and Laventille, east of the capital", carnival="Laventille, where the steelpan was born in the 1930s"),
    "TUP": dict(known="Tunapuna, Piarco airport and the University of the West Indies at St Augustine", nature="The Asa Wright Nature Centre in the Northern Range", oil="Piarco International Airport"),
    "CTT": dict(known="Couva and Point Lisas", oil="The Point Lisas industrial estate: ammonia, methanol and steel"),
    "SIP": dict(known="Siparia and La Brea", nature="The Pitch Lake at La Brea, the largest natural asphalt lake", oil="Asphalt from the Pitch Lake, used on roads round the world"),
    "TOB": dict(known="Scarborough and Tobago's beaches", nature="Buccoo Reef and the Main Ridge, the oldest protected rainforest in the western hemisphere (1776)", carnival="The Tobago Heritage Festival"),
    "SGE": dict(known="Sangre Grande and the wild north-east", nature="Matura Beach, where leatherback turtles nest"),
    "SFO": dict(known="San Fernando, the industrial capital of the south", nature="San Fernando Hill", oil="The oil refinery town of Pointe-à-Pierre nearby"),
    "CHA": dict(known="Chaguanas, the largest borough", carnival="Chutney soca and the Indo-Trinidadian heritage of central Trinidad"),
    "PTF": dict(known="Point Fortin, the gas town of the south-west", oil="Atlantic LNG's liquefied natural gas plant"),
    "RCM": dict(known="Rio Claro and Mayaro's long beach", oil="Offshore oil and gas fields off Mayaro"),
    "PRT": dict(known="Princes Town in the south", nature="The Devil's Woodyard mud volcano"),
    "PED": dict(known="Penal and Debe", dish="Debe's doubles and Indian sweets"),
    "DMN": dict(known="Diego Martin and the north-west peninsula", nature="Maracas Bay and its bake and shark", carnival="The Chaguaramas boardwalk and the islands of the Bocas"),
    "ARI": dict(known="Arima, the 'Royal Borough'", historic="The Santa Rosa First Peoples Community of the Indigenous Caribs"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
