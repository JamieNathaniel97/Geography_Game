"""São Tomé and Príncipe's 6 districts and Príncipe (Sao_Tome_and_Principe_plan.md): the config for tools/build_country.py
and the Learning card facts. The 6 districts of São Tomé and the Autonomous Region of Príncipe (Pagué).
Card fact fields: see tools/at_facts.py; the country's own three: peak (volcanic peak or forest), roca (cocoa plantation),
beach (beach or island). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/st/wiki/);
facts not found are left out.
Shapes: geoBoundaries STP ADM2 (ODbL: credited), the 7; fitted to Natural Earth's outline (FILL_A3).
Names: Portuguese, with and without accents, and English.
Populations: INE, the 2024 census (the districts table in "Districts of São Tomé and Príncipe"); they add up to 209,607.
Areas: the same table. No games 5 and 6 (no flags).
"""

A3, A2 = "STP", "ST"
WINDOW = (6.1, -0.35, 7.9, 1.95)      # both islands, with room for a tall phone screen
DETAIL = (6.4, -0.1, 7.5, 1.75)       # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INE, 2024 census", "2024", 209607
FLAGS = "no-flags"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/STP_ADM2.geojson", name="shapeName", groups={"01": ["Água Grande"], "02": ["Cantagalo"], "03": ["Caué"], "04": ["Lemba"],
              "05": ["Lobata"], "06": ["Mé-zóxi"], "P": ["Pagué"]})
CAP_LL = {"São Tomé": [6.733, 0.336], "Santana": [6.746, 0.253], "São João dos Angolares": [6.643, 0.133], "Neves": [6.552, 0.360], "Guadalupe": [6.637, 0.382],
          "Trindade": [6.683, 0.297], "Santo António": [7.418, 1.639]}

K = "District"
_ASCII = str.maketrans("áéóÁ", "aeoA")


def P(name, seat, pop, area, *names, capAlt=(), kind=K, **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} District", f"Distrito de {name}"] + list(names)) if n != name], capital=seat,
                capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": kind, **kw})


PARTS = {
    "01": P("Água Grande", "São Tomé", 80647, 16.5),
    "06": P("Mé-Zóchi", "Trindade", 50697, 122, "Me-Zochi", "Mé-Zóxi"),
    "05": P("Lobata", "Guadalupe", 23086, 105),
    "02": P("Cantagalo", "Santana", 20794, 119),
    "04": P("Lembá", "Neves", 17129, 229.5, "Lemba"),
    "P": P("Príncipe", "Santo António", 9830, 142, "Principe", "Autonomous Region of Príncipe", "Pagué", "Região Autónoma do Príncipe", kind="Autonomous region"),
    "03": P("Caué", "São João dos Angolares", 7424, 267),
}

FACTS = {
    "01": dict(demonym="Santomean", dialect="Portuguese, and Forro, a creole", dish="Calulu (fish and greens stew)", drink="Palm wine and cocoa-pulp juice",
               club="Sporting Praia Cruz and Vitória do Riboque", landmark="The Cathedral of Our Lady of Grace and the Fort of São Sebastião, now the national museum",
               historic="São Tomé, settled by the Portuguese in 1493", known="São Tomé city, the capital"),
    "06": dict(known="Trindade and the cool central highlands", roca="Roça Monte Café, a coffee and cocoa estate with a museum"),
    "05": dict(known="Guadalupe and the dry north", beach="The Lagoa Azul's clear water", roca="Roça Agostinho Neto, one of the largest plantations"),
    "04": dict(known="Neves, the fishing port", peak="The rainforest of Obô Natural Park", roca="Roça Diogo Vaz"),
    "03": dict(peak="Pico Cão Grande, a needle of volcanic rock rising about 300 m from the forest", beach="Ilhéu das Rolas, on the Equator",
               known="São João dos Angolares and the wild south"),
    "02": dict(known="Santana and the east coast", roca="Roça Água Izé, once one of the great cocoa estates", beach="Santana's beaches"),
    "P": dict(wonder="The whole island is a UNESCO biosphere reserve", roca="Roça Sundy, where the 1919 eclipse confirmed Einstein's relativity",
              beach="Banana Beach and the Bom Bom islet", known="Santo António, the island's small capital"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
