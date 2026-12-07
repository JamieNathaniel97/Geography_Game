"""The Bahamas' islands and island groups (The_Bahamas_plan.md): the config for tools/build_country.py and the Learning card facts.
The census counts people by island (New Providence and 18 islands or groups), not by the 31 local government districts, so
the parts are those 19 (a judgement call: the batch file said "check the count, build what's drawn"): geoBoundaries' 32
districts dissolved into them (Abaco's six, Andros' four, Eleuthera's three, Grand Bahama's three with Freeport, Exuma's
two). Each small island gets an oval.
Card fact fields: see tools/at_facts.py; the Bahamas' own three: reef (beach, blue hole or reef), story (island history),
trade (tourism or fishing). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/bs/wiki/);
facts not found are left out.
Shapes: geoBoundaries BHS ADM1 (CC BY: credited), the 32 dissolved into 19 by tools/bs_islands.py (which also corrects its
Harbour Island and Spanish Wells labels).
Names: English.
Populations: the Department of Statistics, the 2022 census (4 April; via citypopulation.de); they add up to 398,165, the
census total. Areas: measured from the shapes.
Seats: Wikidata's coordinates; Acklins' and the Berry Islands' seats aren't settled in the sources: they sit out the
capitals games. No games 5 and 6 (no flags).
"""

A3, A2 = "BHS", "BS"
WINDOW = (-80.0, 20.6, -72.0, 27.5)   # the whole chain, with room for a tall phone screen
DETAIL = (-79.4, 20.8, -72.6, 27.3)
POP_SOURCE, POP_YEAR, TOTAL = "Department of Statistics, 2022 census", "2022", 398165
FLAGS = "no-flags"
CONT = "North America"
FILL_A3 = False
SHAPES = dict(file="islands.geojson", name="code", groups={k: [k] for k in ["AB", "AK", "AN", "BY", "BI", "CI", "CK", "EL", "EX", "GB", "HI", "IN", "LI", "MG", "NP", "RI", "RC", "SS", "SW"]})
ISLES = [("SW", (-76.815, 25.52), 0.07, 0.05), ("HI", (-76.635, 25.5), 0.04), ("BI", (-79.27, 25.7), 0.12, 0.13), ("BY", (-77.8, 25.6), 0.2, 0.22),
         ("RI", (-75.7, 22.4), 0.18, 0.3), ("RC", (-74.84, 23.67), 0.12, 0.08), ("SS", (-74.48, 24.05), 0.12, 0.12), ("CK", (-74.2, 22.75), 0.25, 0.18),
         ("AK", (-73.95, 22.35), 0.22, 0.28), ("MG", (-73.0, 22.38), 0.2, 0.12), ("NP", (-77.38, 25.04), 0.18, 0.1)]
CAP_LL = {"Marsh Harbour": [-77.067, 26.533], "Andros Town": [-77.789, 24.721], "Alice Town": [-79.298, 25.717], "Arthur's Town": [-75.728, 24.654],
          "Colonel Hill": [-74.217, 22.767], "Governor's Harbour": [-76.243, 25.195], "George Town": [-75.770, 23.505], "Freeport": [-78.660, 26.520],
          "Dunmore Town": [-76.636, 25.502], "Matthew Town": [-73.667, 20.950], "Clarence Town": [-74.983, 23.100], "Abraham's Bay": [-72.962, 22.375],
          "Nassau": [-77.339, 25.078], "Duncan Town": [-75.730, 22.190], "Port Nelson": [-74.841, 23.650], "Cockburn Town": [-74.530, 24.051],
          "Spanish Wells": [-76.761, 25.546]}

K = "Island"


def P(name, seat, pop, area, *names, capAlt=(), kind=K, **kw):
    return dict(name=name, names=list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, kind=kind, **kw)


PARTS = {
    "NP": P("New Providence", "Nassau", 296732, 230, kind="Island (the capital)"),
    "GB": P("Grand Bahama", "Freeport", 46740, 1178, capAlt=["Freeport City"]),
    "AB": P("Abaco", "Marsh Harbour", 16695, 1432, "The Abacos", "Abaco Islands", kind="Island group"),
    "EL": P("Eleuthera", "Governor's Harbour", 9104, 463),
    "AN": P("Andros", "Andros Town", 7695, 5655, kind="Island group"),
    "EX": P("Exuma", "George Town", 7287, 394, "Exuma and Cays", "The Exumas", kind="Island group"),
    "LI": P("Long Island", "Clarence Town", 2718, 479),
    "BI": P("Bimini", "Alice Town", 2361, 34, "Biminis", "The Biminis", kind="Island group"),
    "HI": P("Harbour Island", "Dunmore Town", 1843, 5),
    "CI": P("Cat Island", "Arthur's Town", 1570, 369),
    "SW": P("Spanish Wells", "Spanish Wells", 1453, 3, kind="Island group"),
    "BY": P("Berry Islands", "", 1002, 62, "The Berry Islands", kind="Island group"),
    "IN": P("Inagua", "Matthew Town", 831, 1679, "Great Inagua"),
    "SS": P("San Salvador", "Cockburn Town", 819, 155),
    "AK": P("Acklins", "", 676, 494, "Acklins Island"),
    "CK": P("Crooked Island", "Colonel Hill", 293, 332),
    "MG": P("Mayaguana", "Abraham's Bay", 203, 289),
    "RC": P("Rum Cay", "Port Nelson", 87, 91),
    "RI": P("Ragged Island", "Duncan Town", 56, 42, "Ragged Islands", kind="Island group"),
}

FACTS = {
    "NP": dict(demonym="Bahamian", dialect="English (official); Bahamian Creole", dish="Conch salad and cracked conch", drink="The Bahama Mama and Sky Juice",
               club="Bears FC", landmark="Fort Charlotte, the Queen's Staircase and Paradise Island's Atlantis resort", story="Nassau, the pirate republic of Blackbeard and others (1706–1718)",
               trade="Cruise ships and the resorts of Cable Beach and Paradise Island", festival="Junkanoo, the Boxing Day and New Year street parade", historic="Independence from Britain in 1973",
               known="Nassau, the capital, home to three Bahamians in four"),
    "GB": dict(known="Freeport, the second city, and its free trade zone (1955)", reef="Lucayan National Park's underwater caves", trade="The Freeport container port and ship repair"),
    "AB": dict(known="Marsh Harbour and the sailing cays", story="Settled by Loyalists from the United States after 1783", reef="The Elbow Reef lighthouse and the Abaco cays",
               historic="Hurricane Dorian (2019), the strongest to hit the islands"),
    "AN": dict(known="Andros, the largest island, with more water than land", reef="The Andros Barrier Reef and its blue holes", trade="Fresh water shipped to Nassau and bonefishing"),
    "EX": dict(known="George Town and the 365 Exuma Cays", reef="The swimming pigs of Big Major Cay and Thunderball Grotto", trade="The Exuma Cays Land and Sea Park (1958)"),
    "LI": dict(known="Clarence Town and the long, narrow island", reef="Dean's Blue Hole, among the deepest in the world (202 m)"),
    "EL": dict(known="Governor's Harbour and the pink-sand beaches", story="The Eleutheran Adventurers, Puritan settlers from Bermuda (1648)", reef="The Glass Window Bridge between ocean and sound"),
    "SS": dict(known="Cockburn Town", story="Possibly Columbus's first landfall in the Americas (12 October 1492)", reef="Wall diving off the island"),
    "BI": dict(known="Alice Town, 80 km from Florida", story="Ernest Hemingway's fishing base and Prohibition rum-running", trade="Big-game fishing"),
    "IN": dict(known="Matthew Town and the far south", reef="Inagua National Park, home of tens of thousands of West Indian flamingos", trade="Morton Salt's salt pans"),
    "HI": dict(known="Dunmore Town, once the colony's second town", reef="Pink Sands Beach"),
    "SW": dict(known="Spanish Wells, the fishing island off Eleuthera", trade="The crawfish (spiny lobster) fleet"),
    "CI": dict(known="Arthur's Town", high="Mount Alvernia, 63 m, the highest point, with the Hermitage on top", story="Father Jerome's Hermitage (1940)"),
    "BY": dict(known="The Berry Islands' cays", trade="Private islands and fishing"),
    "AK": dict(known="Acklins and its villages", trade="Bonefishing on the Bight of Acklins"),
    "CK": dict(known="Colonel Hill", story="The Crooked Island lighthouse at Bird Rock (1876)"),
    "MG": dict(known="Abraham's Bay, on one of the least-visited islands", reef="Reefs and walls round the island"),
    "RC": dict(known="Port Nelson", story="The wreck of HMS Conqueror (1861)"),
    "RI": dict(known="Duncan Town, on the least populated island group", story="Rebuilt after Hurricane Irma (2017)"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
