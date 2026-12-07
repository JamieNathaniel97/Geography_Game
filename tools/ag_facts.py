"""Antigua and Barbuda's 6 parishes and 2 dependencies (Antigua_and_Barbuda_plan.md): the config for tools/build_country.py and the
Learning card facts. Antigua's 6 parishes, Barbuda and Redonda (uninhabited, run from St John's), the dependencies as ovals.
Card fact fields: see tools/at_facts.py; the country's own three: beach (beach, bay or reef), heritage (historic site), isle
(island life). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/ag/wiki/); facts not
found are left out.
Shapes: Natural Earth's 8 (public domain; geoBoundaries' ATG ADM1 agrees).
Names: English, "Saint" and "St." both accepted.
Populations: the Statistics Division, the 2011 census (as listed in "Parishes and dependencies of Antigua and Barbuda", citing
the census profile; no 2021 parish figures found); they add up to 85,567, the census total. Redonda has no residents.
Areas: measured from the shapes.
Seats: St John's (and Parham and Codrington) are clear; the other parishes have no single seat in the sources and sit out
the capitals games, as does Redonda. No games 5 and 6 (no flags).
"""

A3, A2 = "ATG", "AG"
WINDOW = (-62.5, 16.85, -61.55, 17.8)
DETAIL = (-62.4, 16.88, -61.62, 17.75)
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Division, 2011 census", "2011", 85567
FLAGS = "no-flags"
CONT = "North America"
ISLES = [("10", (-61.8, 17.63), 0.13, 0.14), ("11", (-62.345, 16.94), 0.03, 0.03)]   # Barbuda and Redonda
CAP_LL = {"St. John's": [-61.846, 17.121], "Parham": [-61.765, 17.084], "Codrington": [-61.823, 17.637]}

K = "Parish"


def P(name, seat, pop, area, *names, capAlt=(), kind=K, **kw):
    alt = [name.replace("Saint ", "St. "), name.replace("Saint ", "St ")] if name.startswith("Saint ") else []
    return dict(name=name, names=alt + [f"{name} Parish"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, kind=kind, **kw)


PARTS = {
    "04": P("Saint John", "St. John's", 51737, 76, capAlt=["Saint John's", "St John's"]),
    "06": P("Saint Paul", "", 8128, 51),
    "03": P("Saint George", "", 8055, 28),
    "05": P("Saint Mary", "", 7341, 58),
    "07": P("Saint Peter", "Parham", 5325, 32),
    "08": P("Saint Philip", "", 3347, 38),
    "10": P("Barbuda", "Codrington", 1634, 170, kind="Dependency"),
    "11": P("Redonda", "", 0, 2, kind="Dependency (uninhabited)"),
}

FACTS = {
    "04": dict(demonym="Antiguan or Barbudan", dialect="English (official); Antiguan Creole", dish="Fungie (cornmeal) and pepperpot, the national dish", drink="English Harbour rum and Wadadli beer",
               club="SAP FC and Parham FC", landmark="St John's Cathedral and Heritage Quay", historic="Independence from Britain in 1981", known="St John's, the capital and cruise port",
               beach="Dickenson Bay and the north-west beaches", person="Viv Richards, the cricketer, whose name the national stadium carries", festival="Antigua Carnival (late July–August)"),
    "06": dict(known="English Harbour and Falmouth on the south coast", heritage="Nelson's Dockyard, the Georgian naval base (UNESCO)", unesco="Antigua Naval Dockyard and Related Archaeological Sites",
               beach="Pigeon Point and Galleon Beach", festival="Antigua Sailing Week"),
    "08": dict(known="The east of the island", heritage="Betty's Hope, a sugar plantation of 1650 with restored windmills", beach="Half Moon Bay and Devil's Bridge, a sea arch"),
    "05": dict(known="The south-west and its beaches", beach="Darkwood Beach", high="Boggy Peak (Mount Obama), 402 m, the highest point"),
    "07": dict(known="Parham, the first English town", heritage="St Peter's Church, Parham"),
    "03": dict(known="V. C. Bird International Airport and the inland villages", heritage="Fort George ruins"),
    "10": dict(known="Codrington on Barbuda", isle="Barbuda's pink-sand beaches and the Codrington Lagoon's frigatebird colony, among the largest", historic="Evacuated after Hurricane Irma (2017)"),
    "11": dict(known="Redonda, an uninhabited rock 56 km south-west of Antigua", isle="Its guano was mined until 1914; a whimsical 'Kingdom of Redonda' was proclaimed by a novelist"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
