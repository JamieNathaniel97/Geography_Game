"""Belize's 6 districts (Belize_plan.md): the config for tools/build_country.py and the Learning card facts.
Guatemala's claim (about half of Belize; before the International Court of Justice since 2019) is a line on the country card;
the Sapodilla Cayes (claimed by Honduras and Guatemala too) are drawn by the disputes layer with their card.
Card fact fields: see tools/at_facts.py; Belize's own three: reef (reef, caye or blue hole), maya (Maya site), ethnic (main
people). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/bz/wiki/); facts not found
are left out.
Shapes: Natural Earth's 6 (public domain; geoBoundaries' BLZ ADM1 agrees).
Names: English, with the Spanish.
Populations: the Statistical Institute of Belize's estimates for 1 July 2025 (via citypopulation.de; newer than the 2022
census); they add up to 417,633 (the national 417,634 differs by rounding). Areas: measured from the shapes.
No games 5 and 6 (no flags).
"""

A3, A2 = "BLZ", "BZ"
WINDOW = (-89.6, 15.7, -87.3, 18.6)   # Belize, the reef and the neighbours, with room for a tall phone screen
DETAIL = (-89.3, 15.85, -87.4, 18.55) # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistical Institute of Belize, estimates for 1 July 2025", "2025", 417633
FLAGS = "no-flags"
CONT = "North America"
CAP_LL = {"Belize City": [-88.197, 17.499], "San Ignacio": [-89.069, 17.156], "Corozal Town": [-88.390, 18.394], "Orange Walk Town": [-88.563, 18.081],
          "Dangriga": [-88.217, 16.967], "Punta Gorda": [-88.807, 16.098]}

K = "District"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} District", f"Distrito de {name}"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "BZ": P("Belize", "Belize City", 118555, 3553, "Belize District"),
    "CY": P("Cayo", "San Ignacio", 105566, 5250, capAlt=["San Ignacio Town"]),
    "OW": P("Orange Walk", "Orange Walk Town", 56356, 4714, capAlt=["Orange Walk"]),
    "SC": P("Stann Creek", "Dangriga", 51879, 2459, capAlt=["Dangriga Town"]),
    "CZL": P("Corozal", "Corozal Town", 46451, 1974, capAlt=["Corozal"]),
    "TOL": P("Toledo", "Punta Gorda", 38826, 4350, capAlt=["PG"]),
}

FACTS = {
    "BZ": dict(demonym="Belizean", dialect="English (official); Belizean Kriol and Spanish", dish="Rice and beans with stewed chicken", drink="Belikin beer and seaweed shake",
               club="Verdes FC (in Cayo) and Belize Defence Force FC", landmark="The Swing Bridge in Belize City", reef="The Great Blue Hole, a sinkhole 300 m across, off Lighthouse Reef",
               unesco="The Belize Barrier Reef Reserve System", maya="Altun Ha, whose jade head of the sun god is on the banknotes", ethnic="Kriol and Mestizo",
               historic="British Honduras until independence in 1981; Guatemala's claim is before the International Court of Justice", known="Belize City and Ambergris Caye (San Pedro)"),
    "CY": dict(known="San Ignacio and Belmopan, the capital since 1970", maya="Caracol, once larger than today's Belize City, and Xunantunich", reef="The Actun Tunichil Muknal cave, with Maya remains",
               ethnic="Mestizo, with Mennonites at Spanish Lookout"),
    "TOL": dict(known="Punta Gorda and the deep south", maya="Lubaantun and Nim Li Punit", ethnic="Maya (Q'eqchi' and Mopan) and Garifuna", reef="The Sapodilla Cayes, also claimed by Honduras and Guatemala"),
    "SC": dict(known="Dangriga and Placencia", ethnic="Garifuna, whose language, dance and music are UNESCO heritage", reef="Glover's Reef and the Placencia peninsula",
               festival="Garifuna Settlement Day (19 November)", wonder="The Cockscomb Basin, the world's first jaguar reserve"),
    "OW": dict(known="Orange Walk Town and the sugar cane fields", maya="Lamanai, reached by boat up the New River", ethnic="Mestizo, with Mennonites at Shipyard and Blue Creek"),
    "CZL": dict(known="Corozal Town on the bay, by the Mexican border", maya="Cerros and Santa Rita", ethnic="Mestizo"),
}
for _c, _f in FACTS.items():
    _f["local"] = PARTS[_c]["names"][1]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
