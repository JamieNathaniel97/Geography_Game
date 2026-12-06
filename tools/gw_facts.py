"""Guinea-Bissau's 8 regions and Bissau (Guinea-Bissau_plan.md): the config for tools/build_country.py and the Learning card
facts. Bissau is an autonomous sector (SAB). Bolama region is Bolama and the Bijagós islands.
Card fact fields: see tools/at_facts.py; Guinea-Bissau's own three: island (island or archipelago), ethnic (main ethnic
group), crop (cashews or other crop). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/gw/wiki/); facts not found are left out.
Shapes: Natural Earth's 9 (public domain; geoBoundaries' are ODbL).
Names: Portuguese, with and without accents, and English.
Populations: INE Guiné-Bissau's projections for 2026 (Relatório de apresentação das projeções da população 2014–2063,
November 2022, table 14), from the 2009 census; they add up to 1,890,252. Areas: the regions table in "Regions of
Guinea-Bissau". No games 5 and 6 (the regions have no flags).
"""

A3, A2 = "GNB", "GW"
WINDOW = (-17.2, 10.2, -13.0, 13.4)   # Guinea-Bissau and its neighbours, with room for a tall phone screen
DETAIL = (-16.8, 10.8, -13.6, 12.7)   # where the high-resolution shoreline (the Bijagós) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INE Guiné-Bissau, projections for 2026 (from the 2009 census)", "2026", 1890252
FLAGS = "no-flags"
CAP_LL = {"Bafatá": [-14.662, 12.167], "Quinhámel": [-15.853, 11.883], "Bissau": [-15.598, 11.864], "Bolama": [-15.477, 11.577], "Cacheu": [-16.165, 12.274],
          "Gabú": [-14.222, 12.283], "Farim": [-15.180, 12.484], "Buba": [-14.996, 11.588], "Catió": [-15.254, 11.283]}

K = "Region"
_ASCII = str.maketrans("áéíóú", "aeiou")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Region", f"Região de {name}"] + list(names)) if n != name], capital=seat,
                capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "BS": dict(name="Bissau", names=["Autonomous Sector of Bissau", "Setor Autónomo de Bissau", "SAB"], capital="Bissau", pop=476154, area=78, kind="Autonomous sector (the capital)"),
    "BA": P("Bafatá", "Bafatá", 261989, 5981),
    "BM": P("Biombo", "Quinhámel", 121354, 839, capAlt=["Quinhamel"]),
    "BL": P("Bolama", "Bolama", 42342, 2624, "Bolama-Bijagós", "Bolama/Bijagós", "Bijagós"),
    "CA": P("Cacheu", "Cacheu", 241385, 5175),
    "GA": P("Gabú", "Gabú", 268227, 9150, capAlt=["Gabu"]),
    "OI": P("Oio", "Farim", 280702, 5403),
    "QU": P("Quinara", "Buba", 79202, 3138),
    "TO": P("Tombali", "Catió", 118897, 3377, capAlt=["Catio"]),
}

FACTS = {
    "BS": dict(demonym="Bissau-Guinean", dialect="Guinea-Bissau Creole (Kriol), spoken by most; Portuguese", dish="Jollof rice and caldo de mancarra (peanut stew)",
               drink="Cashew wine and palm wine", club="Sporting Clube de Bissau and Benfica de Bissau", landmark="The Fortaleza de São José da Amura and the Pidjiguiti memorial",
               historic="The Pidjiguiti massacre of striking dockworkers (1959), which set off the independence struggle", known="The capital, on the Geba estuary",
               company="The Port of Bissau", ethnic="Every group (Balanta, Fula, Papel and more)"),
    "BL": dict(wonder="Orango's saltwater hippos and the green turtles of Poilão", island="The Bijagós Archipelago, a UNESCO biosphere reserve of some 88 islands",
               historic="Bolama, capital of Portuguese Guinea until 1941", known="Bolama's ruined colonial town and the Bijagós islands", ethnic="Bijagó"),
    "BM": dict(known="Quinhámel and the Papel country beside Bissau", ethnic="Papel", crop="Cashews and rice"),
    "CA": dict(historic="Cacheu, a Portuguese trading post (and slave port) from 1588", wonder="The Cacheu River Mangroves Natural Park", known="Cacheu, São Domingos and Varela's beaches",
               ethnic="Manjaco and Felupe (Jola)", crop="Cashews"),
    "OI": dict(known="Farim, Mansôa and Bissorã", ethnic="Balanta and Mandinka", crop="Cashews and rice"),
    "BA": dict(known="Bafatá, on the Geba river", person="Amílcar Cabral, leader of the independence struggle, born here in 1924", river="Geba", ethnic="Fula and Mandinka"),
    "GA": dict(historic="Kaabu, the Mandinka empire (13th–19th centuries), ruled from Kansala", known="Gabú, the east's main town", ethnic="Fula"),
    "QU": dict(known="Buba and the Cufada lagoons", wonder="Lagoas de Cufada Natural Park", ethnic="Biafada and Balanta"),
    "TO": dict(known="Catió, the rice granary of the south", wonder="The chimpanzees of the Cantanhez forest", ethnic="Balanta and Nalu", crop="Rice in the coastal paddies"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
