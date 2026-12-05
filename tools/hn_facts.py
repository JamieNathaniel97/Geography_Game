"""Honduras's 18 departments (Honduras_plan.md): the config for tools/build_country.py and the Learning card facts. The Bay
Islands (Roatán, Utila, Guanaja) have one tappable oval; the far Swan Islands are left in with no oval.
Card fact fields: see tools/at_facts.py; Honduras's own three: maya (Maya site or Garifuna heritage), reef (reef, island or
beach), banana (coffee or banana history). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/hn/wiki/); facts not found are left out.
Populations: INE, the 2013 census, the last (the departments' table in "Departments of Honduras" and Wikidata); they add
up to 8,303,340, 431 short of the published total, 8,303,771 (the sources' own gap, in El Paraíso: TOTAL_TOL). Areas: the
same table. No games 5 and 6 (7 flags and 4 coats of arms of 18 on Commons; shown on their cards).
"""

A3, A2 = "HND", "HN"
WINDOW = (-91.5, 11.0, -81.5, 19.5)   # Honduras, the Bay and Swan Islands, and the neighbours, with room for a tall phone screen
DETAIL = (-89.4, 12.9, -83.1, 17.5)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INE, 2013 census", "2013", 8303771
TOTAL_TOL = 431
FLAGS = "flags"
ISLES = [("IB", (-86.3, 16.33), 0.55, 0.24)]
CAP_LL = {"La Ceiba": [-86.793, 15.759], "Roatán": [-86.535, 16.317], "Choluteca": [-87.192, 13.300], "Trujillo": [-85.957, 15.917],
          "Comayagua": [-87.637, 14.452], "Santa Rosa de Copán": [-88.779, 14.767], "San Pedro Sula": [-88.025, 15.505], "Yuscarán": [-86.851, 13.944],
          "Tegucigalpa": [-87.207, 14.072], "Puerto Lempira": [-83.776, 15.264], "La Esperanza": [-88.177, 14.311], "La Paz": [-87.672, 14.320],
          "Gracias": [-88.582, 14.590], "Nueva Ocotepeque": [-89.183, 14.433], "Juticalpa": [-86.219, 14.665], "Santa Bárbara": [-88.233, 14.917],
          "Nacaome": [-87.493, 13.531], "Yoro": [-87.135, 15.140]}

K = "Department"
_ASCII = str.maketrans("áéíóúÁÉÍÓÚ", "aeiouAEIOU")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=list(dict.fromkeys([plain, f"{name} Department", f"Departamento de {name}"] + list(names)))[0 if plain != name else 1:],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "FM": P("Francisco Morazán", "Tegucigalpa", 1508906, 8580, "Morazán", capAlt=["Tegucigalpa M.D.C."]),
    "AT": P("Atlántida", "La Ceiba", 436252, 4372),
    "IB": P("Bay Islands", "Roatán", 62557, 236, "Islas de la Bahía", "Islas de la Bahia", capAlt=["Coxen Hole"]),
    "CH": P("Choluteca", "Choluteca", 437618, 4397),
    "CL": P("Colón", "Trujillo", 309926, 8276),
    "CM": P("Comayagua", "Comayagua", 493466, 5120),
    "CP": P("Copán", "Santa Rosa de Copán", 371057, 3239),
    "CR": P("Cortés", "San Pedro Sula", 1562394, 3911),
    "EP": P("El Paraíso", "Yuscarán", 444507, 7218),
    "GD": P("Gracias a Dios", "Puerto Lempira", 90765, 15876, "La Mosquitia", "Mosquitia", notTypo=["Gracias"]),
    "IN": P("Intibucá", "La Esperanza", 232553, 3126),
    "LP": P("La Paz", "La Paz", 198926, 2534),
    "LE": P("Lempira", "Gracias", 321179, 4285, notTypo=["Gracias a Dios"]),
    "OC": P("Ocotepeque", "Nueva Ocotepeque", 146030, 1630, capAlt=["Ocotepeque"]),
    "OL": P("Olancho", "Juticalpa", 520761, 24057),
    "SB": P("Santa Bárbara", "Santa Bárbara", 421337, 5024),
    "VA": P("Valle", "Nacaome", 174511, 1665),
    "YO": P("Yoro", "Yoro", 570595, 7781),
}

FACTS = {
    "FM": dict(local="Departamento de Francisco Morazán", demonym="Capitalino (Tegucigalpa)", dish="Baleadas (tortillas with beans and cream) and plato típico",
               drink="Coffee and horchata", club="Club Olimpia and Motagua", landmark="Tegucigalpa's cathedral and the Valle de Ángeles colonial village",
               historic="Tegucigalpa, a silver-mining town, capital since 1880", person="Francisco Morazán (Central American federal president, born in Tegucigalpa)",
               known="The capital, Tegucigalpa and Comayagüela, and La Tigra's cloud forest", company="Banco Atlántida and Hondutel",
               maya="", reef="", banana="Coffee farms in the hills round the capital", wonder="La Tigra National Park"),
    "CR": dict(local="Departamento de Cortés", known="San Pedro Sula, the industrial capital, and Puerto Cortés, Central America's biggest port", club="Real España and Marathón",
               company="The maquila (garment) factories and Puerto Cortés", city="San Pedro Sula", landmark="Omoa's Spanish fort (San Fernando)",
               banana="The banana boom's railways reached San Pedro Sula", reef="Omoa's beaches", maya="Garifuna villages near Puerto Cortés"),
    "AT": dict(local="Departamento de Atlántida", festival="The Carnaval de La Ceiba (May)", wonder="Pico Bonito National Park and Cuero y Salado's manatees",
               known="La Ceiba, 'the girlfriend of Honduras', Tela's beaches and the Cangrejal river", club="Club Deportivo Victoria and Vida",
               maya="Garifuna villages of Tela (Triunfo de la Cruz)", reef="Tela's beaches and Punta Sal", banana="Standard Fruit (Dole) built La Ceiba; Tela was the United Fruit port"),
    "IB": dict(local="Departamento de Islas de la Bahía", dialect="Bay Islands English, spoken by most islanders", wonder="The Mesoamerican Barrier Reef",
               landmark="West Bay beach on Roatán and Utila's dive sites", historic="Pirates' haven; British until 1861", known="Diving, whale sharks at Utila and cruise ships at Roatán",
               reef="The Mesoamerican Barrier Reef, the world's second largest", maya="Garifuna at Punta Gorda, Roatán, their first landing (1797)"),
    "CH": dict(local="Departamento de Choluteca", river="Choluteca", known="The hot southern plain, melons and shrimp farms on the Gulf of Fonseca",
               landmark="The Choluteca bridge, left on dry land when Hurricane Mitch moved the river (1998)", reef="The Gulf of Fonseca's mangroves"),
    "CL": dict(local="Departamento de Colón", landmark="Trujillo's Fortress of Santa Bárbara", historic="Columbus landed at Trujillo in 1502, his first landing on the American mainland",
               known="Trujillo, the Aguán valley's palm oil and Garifuna towns", maya="Garifuna towns (Santa Fe, Santa Rosa de Aguán)", reef="Trujillo Bay's beaches",
               banana="The Aguán valley's banana and palm-oil plantations"),
    "CM": dict(local="Departamento de Comayagua", landmark="Comayagua Cathedral, with one of the world's oldest working clocks", historic="Comayagua, the colonial capital until 1880",
               known="Comayagua's colonial centre, the Palmerola air base and its Holy Week carpets", festival="Holy Week sawdust carpets (alfombras)",
               banana="Coffee from the Montecillos hills (Marcala's neighbour)", maya="Lenca villages"),
    "CP": dict(local="Departamento de Copán", landmark="Copán's ruins: the Hieroglyphic Stairway and the stelae", unesco="Maya Site of Copán",
               historic="Copán, a great Maya city (5th-9th centuries)", known="The Copán ruins, Santa Rosa's cigars and coffee", drink="Copán coffee",
               maya="Copán, the 'Athens of the Maya world'", banana="Coffee and Santa Rosa de Copán's tobacco"),
    "EP": dict(local="Departamento de El Paraíso", known="Danlí's cigars and the Nicaraguan border", festival="The Danlí Corn Festival (August)", banana="Coffee and Danlí's cigar factories"),
    "GD": dict(local="Departamento de Gracias a Dios", dialect="Miskito, spoken by most", wonder="The Río Plátano Biosphere Reserve", unesco="Río Plátano Biosphere Reserve",
               known="La Mosquitia: rainforest, lagoons and no roads to the rest of the country", maya="Ciudad Blanca, the 'Lost City of the Monkey God' (found 2015)",
               reef="The Caratasca lagoon"),
    "IN": dict(local="Departamento de Intibucá", dialect="Lenca heritage (the language is gone)", known="La Esperanza, the highest city, and its Lenca people", maya="Lenca heritage", banana="Potatoes and strawberries of the highlands"),
    "LP": dict(local="Departamento de La Paz", known="Marcala's prized coffee and Lenca villages", maya="Lenca villages", banana="Marcala coffee, Honduras's first with a designation of origin"),
    "LE": dict(local="Departamento de Lempira", high="Cerro Las Minas (2,870 m), Honduras's highest, in Celaque National Park", wonder="Celaque National Park's cloud forest",
               historic="Named after Lempira, the Lenca chief who fought the Spanish", person="Lempira (Lenca leader, died 1537; the currency is named after him)",
               known="Gracias, the first Spanish capital of Central America's audiencia, and Celaque", maya="Lenca pottery and the Guancascos festivals"),
    "OC": dict(local="Departamento de Ocotepeque", known="The 'Trifinio' where Honduras, Guatemala and El Salvador meet", wonder="Montecristo-Trifinio's cloud forest"),
    "OL": dict(local="Departamento de Olancho", demonym="Olanchano", known="The largest department: cattle ranches, forests and the 'Texas of Honduras'",
               wonder="Sierra de Agalta National Park", landmark="The Cuevas de Talgua (the 'Caves of the Glowing Skulls')", historic="Talgua's 3,000-year-old ossuaries"),
    "SB": dict(local="Departamento de Santa Bárbara", known="Jipijapa palm hats and baskets, coffee and Lake Yojoa's west shore", wonder="Lake Yojoa, the largest lake",
               banana="Coffee and the jipijapa crafts"),
    "VA": dict(local="Departamento de Valle", known="Amapala, a port on Tigre Island in the Gulf of Fonseca", reef="Amapala and the Gulf of Fonseca islands"),
    "YO": dict(local="Departamento de Yoro", known="The 'rain of fish' (Lluvia de Peces), said to fall every year", festival="The Festival de la Lluvia de Peces",
               banana="Banana plantations of El Progreso, a United Fruit town", city="El Progreso"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
