"""Djibouti's 5 regions and the city of Djibouti (Djibouti_plan.md): the config for tools/build_country.py and the Learning
card facts.
Card fact fields: see tools/at_facts.py; Djibouti's own three: salt (salt lake or volcanic landscape), group (main group),
port (port or shipping). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/dj/wiki/);
facts not found are left out.
Shapes: Natural Earth's 6 (public domain; geoBoundaries' agree).
Names: French and English.
Populations: INSTAD, the 2024 census (final figures, via citypopulation.de); they add up to 1,066,809. Areas: the regions
table in "Regions of Djibouti". No games 5 and 6 (no flags).
"""

A3, A2 = "DJI", "DJ"
WINDOW = (41.4, 10.4, 43.9, 12.9)     # Djibouti and its neighbours, with room for a tall phone screen
DETAIL = (41.7, 10.9, 43.5, 12.8)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INSTAD, 2024 census", "2024", 1066809
FLAGS = "no-flags"
CAP_LL = {"Djibouti": [43.145, 11.588], "Ali Sabieh": [42.712, 11.156], "Arta": [42.849, 11.526], "Dikhil": [42.373, 11.104], "Tadjoura": [42.885, 11.786],
          "Obock": [43.290, 11.963]}

K = "Region"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Region", f"Région de {name}"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "DJ": dict(name="Djibouti", names=["Djibouti City", "Djibouti-Ville", "Ville de Djibouti"], capital="Djibouti", capAlt=["Djibouti City"], pop=767250, area=200,
               kind="City (the capital)"),
    "AS": P("Ali Sabieh", "Ali Sabieh", 76414, 2400, "Ali-Sabieh", capAlt=["Ali-Sabieh"]),
    "AR": P("Arta", "Arta", 48922, 1800),
    "DI": P("Dikhil", "Dikhil", 66196, 7200),
    "TA": P("Tadjourah", "Tadjoura", 60645, 7100, "Tadjoura", capAlt=["Tadjourah"]),
    "OB": P("Obock", "Obock", 47382, 4700),
}

FACTS = {
    "DJ": dict(demonym="Djiboutian", dialect="Somali and Afar; French and Arabic (official)", dish="Skoudehkaris (spiced rice with lamb)", drink="Spiced tea and coffee",
               landmark="The Hamoudi Mosque (1906) and Place Menelik", historic="Founded by the French in 1888 as the capital of French Somaliland",
               known="Djibouti City, home to seven in ten Djiboutians, and the foreign military bases (France, the United States, China, Japan)",
               group="Somali (Issa) and Afar, with every group", port="The ports of Djibouti and Doraleh, Ethiopia's main gateway to the sea"),
    "AS": dict(known="Ali Sabieh, on the railway to Ethiopia", group="Somali (Issa)"),
    "AR": dict(known="Arta, a cool hill town above the Gulf of Tadjoura", wonder="Whale sharks off Arta's beach (November to February)", group="Somali (Issa) and Afar"),
    "DI": dict(salt="Lake Abbe, with its smoking limestone chimneys", known="Dikhil and Lake Abbe, by the Ethiopian border", group="Afar and Somali (Issa)"),
    "TA": dict(salt="Lake Assal, 155 m below sea level, the lowest point in Africa", high="Moussa Ali (2,028 m), Djibouti's highest", wonder="The Day forest, a rare juniper forest in the Goda mountains",
               known="Tadjoura, the oldest town, with its white houses", group="Afar"),
    "OB": dict(known="Obock, where the French first settled (1862)", wonder="The Sept Frères islands' coral reefs", group="Afar"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
