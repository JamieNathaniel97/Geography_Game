"""Uruguay's 19 departments (Uruguay_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Uruguay's own three: zone (coast or interior), beach (beach or port), gaucho
(gaucho, mate or asado tradition). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/uy/wiki/); facts not found are left out.
Populations: the 2023 census (INE), with the people imputed for homes that didn't answer, as in "Departments of Uruguay"
(Treinta y Tres from Wikidata); they add up to 3,499,450, one short of INE's published 3,499,451 (TOTAL_TOL). Areas: the
same table. No games 5 and 6: 17 of the 19 department flags are on Commons (not Montevideo's or Tacuarembó's); the 17
show on their cards. (All 19 coats of arms are downloaded, in tools/downloads/uy/coats/, if coat-of-arms games are
wanted instead.)
"""

A3, A2 = "URY", "UY"
CONT = "South America"
WINDOW = (-63.5, -40.0, -48.0, -25.0)  # Uruguay, the Río de la Plata and the neighbours, with room for a tall phone screen
DETAIL = (-58.5, -35.1, -53.0, -30.0)  # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INE, 2023 census (with imputed non-respondents)", "2023", 3499451
TOTAL_TOL = 1
CAP_LL = {"Melo": [-54.183, -32.367], "Trinidad": [-56.900, -33.517], "Minas": [-55.233, -34.367], "Fray Bentos": [-58.300, -33.117],
          "Mercedes": [-58.017, -33.250], "San José de Mayo": [-56.713, -34.337], "Florida": [-56.215, -34.099], "Durazno": [-56.517, -33.367],
          "Rocha": [-54.333, -34.483], "Rivera": [-55.550, -30.900], "Artigas": [-56.467, -30.400], "Canelones": [-56.283, -34.533],
          "Treinta y Tres": [-54.383, -33.233], "Tacuarembó": [-55.983, -31.717], "Maldonado": [-54.950, -34.900], "Salto": [-57.967, -31.383],
          "Paysandú": [-58.075, -32.317], "Colonia del Sacramento": [-57.840, -34.471]}

K = "Department"


def P(short, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=short, names=[f"{short} Department", f"Departamento de {short}"] + list(names), capital=cap, capAlt=list(capAlt), pop=pop,
                area=area, **{"kind": K, **kw})


PARTS = {
    "AR": P("Artigas", "Artigas", 77487, 11928),
    "CA": P("Canelones", "Canelones", 608956, 4536),
    "CL": P("Cerro Largo", "Melo", 91025, 13648),
    "CO": P("Colonia", "Colonia del Sacramento", 135797, 6106, capAlt=["Colonia"]),
    "DU": P("Durazno", "Durazno", 62011, 11643),
    "FS": P("Flores", "Trinidad", 26271, 5144),
    "FD": P("Florida", "Florida", 70325, 10417),
    "LA": P("Lavalleja", "Minas", 59175, 10016),
    "MA": P("Maldonado", "Maldonado", 212951, 4793),
    "MO": P("Montevideo", "Montevideo", 1302954, 530),
    "PA": P("Paysandú", "Paysandú", 121843, 13922),
    "RN": P("Río Negro", "Fray Bentos", 57334, 9282),
    "RV": P("Rivera", "Rivera", 109300, 9370),
    "RO": P("Rocha", "Rocha", 80707, 10551),
    "SA": P("Salto", "Salto", 136197, 14163),
    "SJ": P("San José", "San José de Mayo", 119714, 4992, capAlt=["San José"]),
    "SO": P("Soriano", "Mercedes", 83685, 9008),
    "TA": P("Tacuarembó", "Tacuarembó", 96013, 15438),
    "TT": P("Treinta y Tres", "Treinta y Tres", 47705, 9529, "33"),
}

FACTS = {
    "AR": dict(river="Uruguay and Cuareim", known="Amethyst and agate mines, and the border town of Bella Unión", landmark="The amethyst mines of Catalán",
               zone="Interior (the far north)", gaucho="Cattle ranching on the northern estancias"),
    "CA": dict(river="Santa Lucía", known="Wine, farms and Montevideo's suburbs and beaches (the Costa de Oro)", drink="Tannat wine (Canelones makes most of Uruguay's wine)",
               zone="Coast", beach="The Costa de Oro beaches (Atlántida)", city="Las Piedras"),
    "CL": dict(river="Yaguarón and Tacuarí", wonder="Lake Merín (shared with Brazil)", known="Melo, cattle and the border with Brazil", zone="Interior",
               gaucho="Gaucho country on the Brazilian border"),
    "CO": dict(river="Río de la Plata and Uruguay", landmark="Colonia del Sacramento's old Portuguese quarter", unesco="The Historic Quarter of Colonia del Sacramento",
               historic="Colonia, founded by the Portuguese in 1680 across from Buenos Aires", known="Colonia's cobbled old town, cheese and the ferries to Buenos Aires",
               zone="Coast (the Río de la Plata)", beach="Colonia's port, the ferry to Buenos Aires"),
    "DU": dict(river="Yí", festival="Festival del Durazno, Uruguay's biggest music festival", known="The Yí river and the country's centre", zone="Interior (the centre)",
               gaucho="Patria Gaucha-style rural shows"),
    "FS": dict(known="Uruguay's least populous department; the Grutas del Palacio", wonder="Grutas del Palacio, a geopark of sandstone caves",
               unesco="Grutas del Palacio UNESCO Global Geopark", zone="Interior"),
    "FD": dict(river="Santa Lucía", historic="Florida, where independence from Brazil was declared (25 August 1825)", landmark="The Piedra Alta, site of the declaration",
               known="The 1825 declaration of independence and dairy farms", zone="Interior", gaucho="Dairy and cattle farms"),
    "LA": dict(high="Cerro Arequita and the Sierras de Minas", wonder="Cerro Arequita and Salto del Penitente waterfall", known="Minas, the hills and Salus mineral water",
               company="Salus (mineral water)", person="Juan Antonio Lavalleja (independence leader, born in Minas)", zone="Interior (the hills)"),
    "MA": dict(landmark="Casapueblo and the Hand ('La Mano') sculpture at Punta del Este", known="Punta del Este, South America's glamorous beach resort",
               wonder="Isla de Lobos, with sea lions", zone="Coast (the Atlantic)", beach="Punta del Este and José Ignacio"),
    "MO": dict(dish="Chivito (a steak sandwich) and asado", drink="Mate and medio y medio", festival="Carnival, the world's longest (40 days), with candombe drumming",
               club="Peñarol and Nacional", river="Río de la Plata", landmark="Palacio Salvo and the Ciudadela gate", unesco="Candombe (intangible heritage)",
               person="Eduardo Galeano (writer, born in Montevideo)", known="The capital, home to nearly 40% of Uruguayans, and its 22 km Rambla",
               company="ANTEL and ANCAP (state companies)", zone="Coast (the Río de la Plata)", beach="The Rambla and its city beaches",
               gaucho="Asado at the Mercado del Puerto"),
    "PA": dict(river="Uruguay", festival="Paysandú Beer Week (Semana de la Cerveza)", known="Paysandú, the Queguay river and the Heroic Defence of 1865",
               zone="Interior (the Litoral)", beach="Paysandú's river port", wonder="Esteros de Farrapos (shared with Río Negro)"),
    "RN": dict(river="Río Negro and Uruguay", landmark="The Anglo meat-packing plant at Fray Bentos", unesco="The Fray Bentos Industrial Landscape",
               known="Fray Bentos's corned beef and meat extract, exported worldwide", zone="Interior (the Litoral)", company="Liebig's Extract of Meat Company (historic)"),
    "RV": dict(known="Rivera and Santana do Livramento, twin towns on the Brazilian border", landmark="The Plaza Internacional on the border",
               zone="Interior", dialect="Portuñol, a Portuguese–Spanish mix of the border", gaucho="Border gaucho culture"),
    "RO": dict(wonder="Cabo Polonio, with sea lions and no roads, and Santa Teresa National Park", landmark="Fortaleza de Santa Teresa",
               known="Wild Atlantic beaches: Cabo Polonio, Punta del Diablo and La Paloma", zone="Coast (the Atlantic)", beach="Cabo Polonio and Punta del Diablo"),
    "SA": dict(river="Uruguay", wonder="Salto Grande dam and the Daymán hot springs", landmark="The Salto Grande dam (shared with Argentina)",
               person="Luis Suárez and Edinson Cavani (footballers, both born in Salto)", known="Hot springs, citrus fruit and Salto Grande", zone="Interior (the Litoral)",
               beach="The thermal spas of Daymán and Arapey"),
    "SJ": dict(river="Santa Lucía and San José", known="Dairy farms and the Kiyú beaches", zone="Coast (the Río de la Plata)", beach="Kiyú"),
    "SO": dict(river="Río Negro and Uruguay", historic="The Grito de Asencio (1811), the start of the fight for independence", known="Mercedes and grain farms",
               zone="Interior (the Litoral)"),
    "TA": dict(festival="Fiesta de la Patria Gaucha, a gaucho festival", known="Uruguay's largest department and the gaucho festival",
               person="Carlos Gardel (tango singer: Tacuarembó claims him as its son)", zone="Interior (the north)", gaucho="Fiesta de la Patria Gaucha, every March"),
    "TT": dict(river="Olimar and Cebollatí", wonder="Quebrada de los Cuervos, a gorge and protected area", known="Rice farms and the Quebrada de los Cuervos",
               zone="Interior (the east)"),
}
