"""Cabo Verde's 10 islands (Cabo_Verde_plan.md): the config for tools/build_country.py and the Learning card facts. The
plan's default: the 10 islands as the parts (9 inhabited and Santa Luzia), not the 22 municipalities (the only official
level, but most are tiny parts of Santiago; downloaded for later). Each island's "capital" is its main town; Santa Luzia,
uninhabited, sits out the capitals games.
Card fact fields: see tools/at_facts.py; Cabo Verde's own three: landscape (volcano, beach or island landscape), music,
trade (fishing, salt or tourism). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/cv/wiki/); facts not found are left out.
Shapes: tools/cv_islands.py's islands10.geojson: geoBoundaries' 22 municipalities (from OpenStreetMap: ODbL, credited)
grouped by island, Santa Luzia split off; fitted to Natural Earth's outline (FILL_A3).
Names: Portuguese, with and without accents; Creole names where they differ.
Populations: INE, the 2021 census by island (via citypopulation.de; São Vicente's includes Santa Luzia, uninhabited); they
add up to 491,233 (the national 491,337 also counts 104 homeless people). Areas: the islands' standard areas. No games 5
and 6 (the municipalities' flags don't make island flags).
"""

A3, A2 = "CPV", "CV"
WINDOW = (-25.8, 14.4, -22.2, 17.6)   # the archipelago, with room for a tall phone screen
DETAIL = (-25.5, 14.7, -22.6, 17.3)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INE, 2021 census", "2021", 491233
FLAGS = "no-flags"
FILL_A3 = True
SHAPES = dict(file="islands10.geojson", name="code", groups={c: [c] for c in ["SA", "SV", "LU", "SN", "SL", "BV", "MA", "ST", "FO", "BR"]})
CAP_LL = {"Porto Novo": [-25.065, 17.019], "Mindelo": [-24.980, 16.886], "Ribeira Brava": [-24.299, 16.616], "Espargos": [-22.946, 16.756], "Sal Rei": [-22.916, 16.178],
          "Porto Inglês": [-23.212, 15.139], "Praia": [-23.513, 14.918], "São Filipe": [-24.497, 14.896], "Nova Sintra": [-24.696, 14.871]}

K = "Island"
MAIN = "The island's main town (islands have no capitals of their own)"
_ASCII = str.maketrans("ãõáéíóúâêô", "aoaeiouaeo")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Island", f"Ilha de {name}"] + list(names)) if n != name], capital=seat, capNote=MAIN if seat else "",
                capAlt=[c for c in dict.fromkeys(([seat.translate(_ASCII)] if seat else []) + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "ST": P("Santiago", "Praia", 273988, 991, "Santiagu", "Santiago Island"),
    "SV": P("São Vicente", "Mindelo", 75845, 227, "Sao Vicente", "Son Visenti", notTypo=["Santo Antão"]),
    "SA": P("Santo Antão", "Porto Novo", 36950, 779, "Santo Antao", "Santu Anton", notTypo=["São Vicente"]),
    "FO": P("Fogo", "São Filipe", 33754, 476),
    "SL": P("Sal", "Espargos", 33615, 216),
    "BV": P("Boa Vista", "Sal Rei", 12798, 620, "Boavista", "Bubista"),
    "SN": P("São Nicolau", "Ribeira Brava", 12306, 343, "Sao Nicolau", "San Nikolau"),
    "MA": P("Maio", "Porto Inglês", 6330, 269, "Mayo", capAlt=["Vila do Maio"]),
    "BR": P("Brava", "Nova Sintra", 5647, 67),
    "LU": P("Santa Luzia", "", 0, 44, "Santa Lucia", kind="Island (uninhabited)"),
}

FACTS = {
    "ST": dict(demonym="Cape Verdean", dialect="Cape Verdean Creole (Kabuverdianu) and Portuguese", dish="Cachupa (maize and bean stew)", drink="Grogue (sugar-cane spirit) and ponche",
               club="Sporting Clube da Praia and Boavista FC (Praia)", unesco="Cidade Velha, Historic Centre of Ribeira Grande",
               historic="Cidade Velha (Ribeira Grande), the first European town in the tropics (1462)", landmark="The Tarrafal prison camp, now a museum",
               known="Praia, the capital, and Assomada's market", music="Batuque and funaná, the island's own rhythms", landscape="The Serra Malagueta and Tarrafal's beach"),
    "SV": dict(known="Mindelo, the cultural capital, and its harbour, Porto Grande", festival="Mindelo's Carnival and the Baía das Gatas music festival",
               music="Morna, and Cesária Évora, the 'barefoot diva', from Mindelo", landscape="Monte Cara, a mountain shaped like a face"),
    "SA": dict(high="Topo da Coroa (1,979 m)", landscape="Green valleys and mountain trails (Paul, Ribeira Grande)", known="Porto Novo, Ribeira Grande and Ponta do Sol",
               trade="Grogue, distilled from the Paul valley's sugar cane"),
    "FO": dict(high="Pico do Fogo (2,829 m), Cabo Verde's highest, an active volcano", landscape="Chã das Caldeiras, the crater plain, rebuilt after the 2014 eruption",
               known="São Filipe's colonial old town", trade="Wine and coffee grown in the crater"),
    "SL": dict(landscape="The Pedra de Lume salt crater", known="Espargos and Santa Maria, the beach resort, with the main international airport",
               trade="Tourism at Santa Maria's beaches, and salt from Pedra de Lume"),
    "BV": dict(landscape="The dunes of the Viana desert", wonder="Loggerhead turtles nesting on its beaches", known="Sal Rei and the long beaches", trade="Beach tourism"),
    "SN": dict(landscape="Monte Gordo Natural Park", known="Ribeira Brava and Tarrafal de São Nicolau", trade="Fishing and tuna canning at Tarrafal"),
    "MA": dict(known="Porto Inglês (Vila do Maio)", landscape="Long, empty beaches", trade="Salt from the salt pans, once shipped by English traders"),
    "BR": dict(known="Nova Sintra, the 'island of flowers'", music="Eugénio Tavares, the poet of the morna, from Brava"),
    "LU": dict(known="Uninhabited, with the islets Branco and Raso: a nature reserve", wonder="The Raso lark, found nowhere else"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
