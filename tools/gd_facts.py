"""Grenada's 6 parishes and Carriacou and Petite Martinique (Grenada_plan.md): the config for tools/build_country.py and the
Learning card facts. The dependency of Carriacou and Petite Martinique gets an oval.
Card fact fields: see tools/at_facts.py; Grenada's own three: spice (spice: nutmeg, cocoa, mace), beach (beach, reef or falls),
heritage (historic site). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/gd/wiki/);
facts not found are left out.
Shapes: Natural Earth's 7 (public domain; geoBoundaries' are CC BY-SA: not used).
Names: English, "Saint" and "St." both accepted.
Populations: the Central Statistics Office, the 2022 census (preliminary; via citypopulation.de); they add up to 108,279 (the
census total, 109,021, also counts 690 people in institutions and 52 homeless). Areas: the same source.
Seats: St David has no main town in the sources: it sits out the capitals games. No games 5 and 6 (no flags).
"""

A3, A2 = "GRD", "GD"
WINDOW = (-61.95, 11.95, -61.2, 12.6)
DETAIL = (-61.85, 11.98, -61.35, 12.56)
POP_SOURCE, POP_YEAR, TOTAL = "Central Statistics Office, 2022 census", "2022", 108279
FLAGS = "no-flags"
CONT = "North America"
ISLES = [("10", (-61.45, 12.48), 0.07, 0.07)]   # Carriacou and Petite Martinique
CAP_LL = {"St. George's": [-61.745, 12.058], "Grenville": [-61.623, 12.122], "Gouyave": [-61.727, 12.166], "Victoria": [-61.708, 12.190], "Sauteurs": [-61.640, 12.218],
          "Hillsborough": [-61.459, 12.481]}

K = "Parish"


def P(name, seat, pop, area, *names, capAlt=(), kind=K, **kw):
    alt = [name.replace("Saint ", "St. "), name.replace("Saint ", "St ")] if name.startswith("Saint ") else []
    return dict(name=name, names=alt + [f"{name} Parish"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, kind=kind, **kw)


PARTS = {
    "03": P("Saint George", "St. George's", 44777, 65, capAlt=["Saint George's", "St George's"]),
    "01": P("Saint Andrew", "Grenville", 24755, 99),
    "02": P("Saint David", "", 14443, 44),
    "06": P("Saint Patrick", "Sauteurs", 7846, 42),
    "04": P("Saint John", "Gouyave", 7773, 35),
    "10": P("Carriacou and Petite Martinique", "Hillsborough", 4747, 34, "Carriacou", "Petite Martinique", kind="Dependency"),
    "05": P("Saint Mark", "Victoria", 3938, 25),
}

FACTS = {
    "03": dict(demonym="Grenadian", dialect="English (official); Grenadian Creole", dish="Oil down (breadfruit and salt meat in coconut milk), the national dish", drink="Rum and nutmeg punch",
               club="Paradise FC", landmark="Fort George above St George's harbour", beach="Grand Anse Beach and the Molinere underwater sculpture park",
               historic="Independence in 1974; the revolution of 1979 and the US invasion of 1983", known="St George's, the capital, round its horseshoe harbour", spice="The spice market of St George's"),
    "01": dict(known="Grenville, the second town, on the east coast", spice="The Grenville nutmeg processing station", beach="The Pearls airstrip of the old airport"),
    "06": dict(known="Sauteurs, the northern town", heritage="Leapers' Hill, where the Kalinago leapt rather than surrender to the French (1651)", spice="Belmont Estate, a cocoa plantation", beach="Levera Beach, where leatherbacks nest"),
    "04": dict(known="Gouyave, the fishing town", spice="The Gouyave nutmeg station", festival="Fish Friday at Gouyave"),
    "02": dict(known="St David, the south-east parish", beach="La Sagesse beach and the bays of the south coast", spice="Westerhall rum estate"),
    "05": dict(known="Victoria, in the smallest parish", high="Mount St Catherine, 840 m, the highest point", beach="Tufton Hall waterfall"),
    "10": dict(known="Hillsborough on Carriacou, and Petite Martinique", beach="Sandy Island and Paradise Beach", heritage="Carriacou's boat-building and the Big Drum dance", festival="The Carriacou Regatta"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
