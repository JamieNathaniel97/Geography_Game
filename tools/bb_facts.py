"""Barbados's 11 parishes (Barbados_plan.md): the config for tools/build_country.py and the Learning card facts.
A republic since 30 November 2021 (a line on St Michael's card).
Card fact fields: see tools/at_facts.py; Barbados's own three: beach (beach or coast), rum (rum, sugar or cricket), heritage
(historic site). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/bb/wiki/); facts not
found are left out.
Shapes: Natural Earth's 11 (public domain; geoBoundaries' BRB ADM1 agrees).
Names: English, "Saint" and "St." both accepted.
Populations: the Barbados Statistical Service's estimates for 1 August 2021, from the 2010 census (via citypopulation.de; the
2021 census count missed about half the people, so the service's estimates are used); they add up to 269,090. Areas: the
same source.
Seats: the parishes have no official seats; the main town is given where there's one clear choice (Bridgetown, Oistins,
Holetown, Speightstown, Bathsheba, Belleplaine); the others sit out the capitals games. No games 5 and 6 (no flags).
"""

A3, A2 = "BRB", "BB"
WINDOW = (-59.75, 12.98, -59.35, 13.38)
DETAIL = (-59.7, 13.02, -59.4, 13.36)
POP_SOURCE, POP_YEAR, TOTAL = "Barbados Statistical Service, estimates for 2021", "2021", 269090
FLAGS = "no-flags"
CONT = "North America"
CAP_LL = {"Bridgetown": [-59.617, 13.097], "Oistins": [-59.539, 13.064], "Holetown": [-59.638, 13.187], "Speightstown": [-59.643, 13.250], "Bathsheba": [-59.527, 13.215],
          "Belleplaine": [-59.586, 13.246]}

K = "Parish"


def P(name, seat, pop, area, **kw):
    alt = [name.replace("Saint ", "St. "), name.replace("Saint ", "St ")] if name.startswith("Saint ") else []
    return dict(name=name, names=alt + [f"{name} Parish", f"Parish of {name}"], capital=seat, capAlt=[], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "08": P("Saint Michael", "Bridgetown", 77394, 38),
    "01": P("Christ Church", "Oistins", 51184, 60),
    "10": P("Saint Philip", "", 32130, 60),
    "04": P("Saint James", "Holetown", 24819, 34),
    "03": P("Saint George", "", 21940, 45),
    "11": P("Saint Thomas", "", 14130, 34),
    "09": P("Saint Peter", "Speightstown", 13565, 31),
    "07": P("Saint Lucy", "", 11136, 35),
    "05": P("Saint John", "", 10417, 35),
    "06": P("Saint Joseph", "Bathsheba", 6698, 27),
    "02": P("Saint Andrew", "Belleplaine", 5677, 33),
}

FACTS = {
    "08": dict(demonym="Barbadian (Bajan)", dialect="English (official); Bajan Creole", dish="Cou-cou and flying fish, the national dish", drink="Mount Gay rum and Banks beer",
               club="Barbados Defence Force SC", landmark="Parliament Buildings, among the oldest in the Commonwealth", unesco="Historic Bridgetown and its Garrison",
               heritage="The Garrison Savannah and George Washington House (1751)", historic="A republic since 30 November 2021; independent since 1966",
               known="Bridgetown, the capital and port", rum="Kensington Oval, home of West Indies cricket", person="Rihanna, born in Saint Michael"),
    "01": dict(known="Oistins and the south coast resorts", beach="Accra and Dover beaches", heritage="The Oistins Fish Fry on Friday nights", company="Grantley Adams International Airport"),
    "04": dict(known="Holetown, where the English landed in 1627", beach="The 'Platinum Coast' of the west", heritage="St James Parish Church, among the oldest (1628)"),
    "09": dict(known="Speightstown, once 'Little Bristol'", rum="The Mount Gay rum distillery's estate", beach="Mullins Bay"),
    "06": dict(known="Bathsheba on the Atlantic coast", beach="The Soup Bowl, Bathsheba's surf break", heritage="Andromeda Botanic Gardens and Hunte's Gardens"),
    "07": dict(known="The rugged north", beach="The Animal Flower Cave in the cliffs", rum="The St Nicholas Abbey plantation (1658), now a rum distillery", heritage="St Nicholas Abbey, a Jacobean mansion"),
    "10": dict(known="The flat south-east", beach="Crane Beach", heritage="Sunbury Plantation House", rum="Foursquare rum distillery"),
    "05": dict(known="The hills of the east", heritage="St John's Parish Church above the Atlantic", beach="Bath Beach"),
    "02": dict(known="Belleplaine and the Scotland District", high="Mount Hillaby, 340 m, the highest point", beach="Barclays Park on the Atlantic"),
    "11": dict(known="The green interior", heritage="Harrison's Cave, a limestone cave reached by tram", rum="Sugar estates of the interior"),
    "03": dict(known="The fertile central valley", heritage="Gun Hill Signal Station and its lion statue (1868)"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
