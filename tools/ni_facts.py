"""Nicaragua's 15 departments and 2 autonomous regions (Nicaragua_plan.md): the config for tools/build_country.py and the
Learning card facts. The Corn Islands (South Caribbean Coast) have an island oval. The San Andrés dispute with Colombia (the
ICJ's 2012 ruling): a line on the South Caribbean card, not drawn. Zelaya Central (a proposed department) isn't in force:
not a part.
Card fact fields: see tools/at_facts.py; Nicaragua's own three: volcano (volcano or lake), colonial (colonial city), coast
(people of the Caribbean coast). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ni/wiki/); facts not found are left out.
Populations and areas: INIDE's estimates for 2023 (the departments' table in "Departments of Nicaragua"; Wikidata has the
2005 census); they add up to 6,803,888. No games 5 and 6 (15 of 17 flags on Commons; shown on their cards).
"""

A3, A2 = "NIC", "NI"
WINDOW = (-89.0, 9.0, -81.0, 16.5)    # Nicaragua, the Corn Islands and the neighbours, with room for a tall phone screen
DETAIL = (-87.8, 10.6, -82.6, 15.1)   # where the high-resolution shoreline (the lakes and the coasts) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INIDE, estimates for 2023", "2023", 6803888
FLAGS = "flags"
FIT_LIGHT = True   # (Natural Earth's departments cover Lakes Nicaragua and Managua: cut to the high-resolution land)
ISLES = [("AS", "hull", None, (-83.2, 12.0, -82.9, 12.4))]
CAP_LL = {"Boaco": [-85.660, 12.472], "Jinotepe": [-86.200, 11.850], "Chinandega": [-87.131, 12.629], "Juigalpa": [-85.367, 12.100], "Estelí": [-86.354, 13.092],
          "Granada": [-85.956, 11.930], "Jinotega": [-86.000, 13.091], "León": [-86.878, 12.435], "Somoto": [-86.583, 13.483], "Managua": [-86.251, 12.136],
          "Masaya": [-86.094, 11.974], "Matagalpa": [-85.917, 12.917], "Ocotal": [-86.475, 13.633], "Rivas": [-85.833, 11.433], "San Carlos": [-84.783, 11.117],
          "Bilwi": [-83.383, 14.033], "Bluefields": [-83.767, 12.013]}

K = "Department"
_ASCII = str.maketrans("áéíóúñÁÉÍÓÚ", "aeiounAEIOU")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Department", f"Departamento de {name}"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


AR = "Autonomous region"
PARTS = {
    "MN": P("Managua", "Managua", 1585801, 3465, notTypo=[]),
    "AN": dict(name="North Caribbean Coast", names=["North Caribbean Coast Autonomous Region", "RACCN", "Región Autónoma de la Costa Caribe Norte", "North Atlantic", "RAAN",
                                                    "Atlántico Norte", "Costa Caribe Norte"], capital="Bilwi", capAlt=["Puerto Cabezas"], pop=563088, area=33106, kind=AR,
               notTypo=["South Caribbean Coast"]),
    "AS": dict(name="South Caribbean Coast", names=["South Caribbean Coast Autonomous Region", "RACCS", "Región Autónoma de la Costa Caribe Sur", "South Atlantic", "RAAS",
                                                    "Atlántico Sur", "Costa Caribe Sur"], capital="Bluefields", pop=434270, area=27260, kind=AR, notTypo=["North Caribbean Coast"]),
    "BO": P("Boaco", "Boaco", 188809, 4177),
    "CA": P("Carazo", "Jinotepe", 200894, 1081),
    "CI": P("Chinandega", "Chinandega", 445784, 4822),
    "CO": P("Chontales", "Juigalpa", 193827, 6481),
    "ES": P("Estelí", "Estelí", 233077, 2230),
    "GR": P("Granada", "Granada", 219244, 1040),
    "JI": P("Jinotega", "Jinotega", 499289, 9222),
    "LE": P("León", "León", 426850, 5138),
    "MD": P("Madriz", "Somoto", 181328, 1708),
    "MS": P("Masaya", "Masaya", 409265, 611),
    "MT": P("Matagalpa", "Matagalpa", 613262, 6804),
    "NS": P("Nueva Segovia", "Ocotal", 282800, 3491),
    "RI": P("Rivas", "Rivas", 185514, 2162),
    "SJ": P("Río San Juan", "San Carlos", 140786, 7541),
}

FACTS = {
    "MN": dict(demonym="Nicaraguan (Nica)", dish="Gallo pinto, vigorón and nacatamal", drink="Flor de Caña rum and pinolillo (cornmeal-cacao drink)",
               festival="The Santo Domingo festival (August)", landmark="The old cathedral and Tiscapa lagoon",
               historic="Managua, the capital since 1852, rebuilt after the 1972 earthquake", known="The capital on Lake Managua (Xolotlán) and its crater lagoons",
               company="Banco Lafise and Flor de Caña's parent, Grupo Pellas", volcano="Lake Managua, the Tiscapa and Apoyeque crater lagoons", colonial="Managua's old cathedral, ruined in 1972"),
    "GR": dict(landmark="Granada's cathedral and colourful colonial streets, and the Isletas of Lake Nicaragua", historic="Granada, founded in 1524, one of the oldest colonial cities in the Americas",
               known="Granada's colonial city and the Mombacho volcano", volcano="Mombacho volcano and Lake Nicaragua's 365 isletas", colonial="Granada (1524)"),
    "LE": dict(landmark="León Cathedral, the largest in Central America", unesco="León Cathedral and the Ruins of León Viejo", historic="León, the colonial capital and the liberal city",
               known="León's cathedral, its universities and volcano-boarding on Cerro Negro", person="Rubén Darío (poet, raised in León)", volcano="Cerro Negro (volcano boarding) and Momotombo",
               colonial="León and the ruins of León Viejo (1524)"),
    "MS": dict(wonder="The Masaya volcano's lava lake", landmark="The Masaya market's crafts", known="'The city of flowers', crafts, and the Masaya volcano's glowing crater",
               volcano="Masaya volcano and the Laguna de Apoyo", colonial="Masaya's churches", festival="San Jerónimo's festival, the longest in Nicaragua"),
    "RI": dict(wonder="Ometepe island's twin volcanoes in Lake Nicaragua", known="Ometepe, San Juan del Sur's beaches and surfing", volcano="Concepción and Maderas on Ometepe",
               colonial="Rivas, scene of the 1855-1856 battles with William Walker", city="San Juan del Sur"),
    "CI": dict(high="San Cristóbal volcano (1,745 m), the highest", known="Chinandega's farms, Corinto port and the Cosigüina volcano", volcano="San Cristóbal and Cosigüina volcanoes",
               company="Port of Corinto", colonial="El Viejo's basilica"),
    "CA": dict(known="Jinotepe, coffee and the Pacific beaches", colonial="Diriamba's El Güegüense dance (UNESCO intangible heritage)",
               festival="The Güegüense, a satirical colonial dance-drama"),
    "ES": dict(known="Estelí's cigar factories and the Miraflor reserve", club="Real Estelí", volcano="The Tisey reserve's hills", colonial="Estelí's cathedral"),
    "MT": dict(known="Coffee, Matagalpa's 'Pearl of the North', and cloud forests", volcano="Selva Negra's cloud forest", colonial="Matagalpa's cathedral", drink="Matagalpa coffee"),
    "JI": dict(known="Coffee, Lake Apanás and the mountains of the north", volcano="Lake Apanás", drink="Jinotega coffee, Nicaragua's biggest crop region"),
    "NS": dict(known="Ocotal, pine forests and the Honduran border", volcano="The Dipilto mountains' pines"),
    "MD": dict(wonder="Somoto Canyon", known="Somoto Canyon and its rock pools", volcano="Somoto Canyon on the Coco river's source"),
    "BO": dict(known="Boaco's cattle and the 'city of two floors'", volcano="The Boaco hills"),
    "CO": dict(known="Juigalpa, cattle and pre-Columbian statues", volcano="The Amerrisque hills", colonial="Juigalpa's Gregorio Aguilar museum of stone statues"),
    "SJ": dict(wonder="Indio Maíz reserve and the Solentiname islands", landmark="El Castillo, a Spanish fort on the San Juan river", known="The San Juan river to the Caribbean, El Castillo and Solentiname's painters",
               volcano="Lake Nicaragua's southern shore", colonial="El Castillo de la Inmaculada Concepción (1675)", river="San Juan"),
    "AN": dict(dialect="Miskito, the main language", known="Bilwi (Puerto Cabezas), the Miskito coast and the Mining Triangle (Siuna, Rosita, Bonanza)",
               wonder="Bosawás Biosphere Reserve", unesco="", coast="Miskito, Mayangna and Creole", company="The Mining Triangle's gold mines"),
    "AS": dict(dialect="Creole English, Miskito, Rama and Garifuna", known="Bluefields, Pearl Lagoon and the Corn Islands; San Andrés's dispute with Colombia (ICJ, 2012)",
               landmark="The Corn Islands' beaches", coast="Creole, Garifuna, Rama and Miskito", festival="Palo de Mayo (the May Pole festival) in Bluefields"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
