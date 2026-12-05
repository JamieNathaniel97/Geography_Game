"""Venezuela's 23 states and the Capital District (Venezuela_plan.md): the config for tools/build_country.py and the
Learning card facts. Card fact fields: see tools/at_facts.py; Venezuela's own three: region (the Andes, the Llanos, the
coast, Guayana...), oil (oil or mining), falls (waterfall or tepui). Written from general knowledge and the downloaded
Wikipedia articles (tools/downloads/ve/wiki/); facts not found are left out.
Guayana Esequiba (decided 2026-11-28) is a dotted dispute only, not a part: Guyana governs it; it comes from the disputes
layer (data/disputes.json) and opens its dispute card in Learning mode. Natural Earth doesn't list it as a Venezuelan
state. The Federal Dependencies (judgement call): left off the map: some 300 islands spread over 800 km of the Caribbean,
too scattered for one tappable oval, with 2,155 people (2011). Natural Earth's 26th row (VE-X01~, unnamed) is a sliver:
left off too.
Populations: the 2011 census (INE), the last count by state (Wikipedia's "States of Venezuela", whose Barinas figure is
corrected from 916,264 to INE's 816,264; the Capital District from INE); they add up to the census total less the Federal
Dependencies, 27,225,775. Areas: the same table. Games 5 and 6 use the state flags (official; the Capital District's is
Caracas's 2022 flag, from Commons, public domain).
"""

A3, A2 = "VEN", "VE"
CONT = "South America"
WINDOW = (-77.5, -2.0, -54.0, 17.5)    # Venezuela, Guayana Esequiba, the Caribbean coast and the neighbours, for a tall phone screen
DETAIL = (-73.4, 0.6, -59.7, 15.7)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INE, 2011 census (without the Federal Dependencies)", "2011", 27225775
DROP = ("W", "X01~")
CAP_LL = {"La Asunción": [-63.862, 11.033], "San Juan de Los Morros": [-67.354, 9.911], "Guanare": [-69.742, 9.042], "San Carlos": [-68.584, 9.660],
          "Trujillo": [-70.436, 9.367], "San Felipe": [-68.744, 10.340], "Tucupita": [-62.051, 9.059], "Puerto Ayacucho": [-67.623, 5.663],
          "La Guaira": [-66.934, 10.601], "Los Teques": [-67.036, 10.344], "Barcelona": [-64.701, 10.135], "Coro": [-69.673, 11.405],
          "Maturín": [-63.183, 9.746], "Cumaná": [-64.167, 10.453], "San Fernando de Apure": [-67.473, 7.894], "Barinas": [-70.207, 8.622],
          "Ciudad Bolívar": [-63.547, 8.122], "Mérida": [-71.144, 8.598], "San Cristóbal": [-72.225, 7.767], "Barquisimeto": [-69.322, 10.067],
          "Maracay": [-67.596, 10.247], "Valencia": [-68.008, 10.162], "Maracaibo": [-71.640, 10.654], "Caracas": [-66.904, 10.481]}

K = "State"


def P(short, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=short, names=[f"{short} State", f"Estado {short}"] + list(names), capital=cap, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "A": dict(name="Capital District", names=["Distrito Capital", "Caracas", "Federal District"], capital="Caracas", pop=1943901, area=433,
              kind="Capital district"),
    "B": P("Anzoátegui", "Barcelona", 1469747, 43300),
    "C": P("Apure", "San Fernando de Apure", 459025, 76500),
    "D": P("Aragua", "Maracay", 1630308, 7014),
    "E": P("Barinas", "Barinas", 816264, 35200),
    "F": P("Bolívar", "Ciudad Bolívar", 1410964, 238000),
    "G": P("Carabobo", "Valencia", 2245744, 4650),
    "H": P("Cojedes", "San Carlos", 323165, 14800),
    "I": P("Falcón", "Coro", 902847, 24800, capAlt=["Santa Ana de Coro"]),
    "J": P("Guárico", "San Juan de Los Morros", 747739, 64986),
    "K": P("Lara", "Barquisimeto", 1774867, 19800),
    "L": P("Mérida", "Mérida", 828592, 11300),
    "M": P("Miranda", "Los Teques", 2675165, 7950),
    "N": P("Monagas", "Maturín", 905443, 28930),
    "O": P("Nueva Esparta", "La Asunción", 491610, 1150, "Margarita"),
    "P": P("Portuguesa", "Guanare", 876496, 15200),
    "R": P("Sucre", "Cumaná", 896291, 11800),
    "S": P("Táchira", "San Cristóbal", 1168908, 11100),
    "T": P("Trujillo", "Trujillo", 686367, 7400),
    "U": P("Yaracuy", "San Felipe", 600852, 7100),
    "V": P("Zulia", "Maracaibo", 3704404, 63100),
    "X": P("La Guaira", "La Guaira", 352920, 1496, "Vargas", "Vargas State"),
    "Y": P("Delta Amacuro", "Tucupita", 167676, 40200),
    "Z": P("Amazonas", "Puerto Ayacucho", 146480, 180145),
}

FACTS = {
    "A": dict(dish="Arepas and pabellón criollo", drink="Venezuelan rum and chicha", club="Caracas FC", wonder="El Ávila (Waraira Repano) National Park, above the city",
              landmark="The Plaza Bolívar, the Capitolio and the University City", unesco="Ciudad Universitaria de Caracas", person="Simón Bolívar (born in Caracas, 1783)",
              known="Caracas, the capital, in a valley under El Ávila", region="The coast (the Caribbean mountains)"),
    "B": dict(known="Oil, the Orinoco Belt and the beaches of Mochima", wonder="Mochima National Park (shared with Sucre)", region="The east",
              oil="The Orinoco Belt's heavy oil and the Jose refineries"),
    "C": dict(river="Apure, Arauca and Orinoco", wonder="The Llanos' wetlands, with capybaras and caimans", known="Cattle ranches and the Llanos' wildlife",
              region="The Llanos", oil=""),
    "D": dict(landmark="Henri Pittier National Park, the oldest in Venezuela", wonder="Henri Pittier National Park's cloud forest and the beaches of Choroní",
              known="Maracay, 'the garden city', and Choroní's beaches", region="The coast (the central region)"),
    "E": dict(known="Cattle, the Llanos and the Andean foothills", person="Hugo Chávez (born in Sabaneta)", region="The Llanos", oil="Oil fields round Barinas"),
    "F": dict(river="Orinoco and Caroní", wonder="Canaima National Park: Angel Falls and the tepuis", unesco="Canaima National Park",
              landmark="Angel Falls (979 m), the world's highest waterfall", known="Angel Falls, the tepuis, the Guri dam and Ciudad Guayana's steelworks",
              region="Guayana", oil="Iron, bauxite and gold: Ciudad Guayana's steel and aluminium", falls="Angel Falls and Roraima, the tepui of 'The Lost World'"),
    "G": dict(club="Carabobo FC", historic="The Battle of Carabobo (1821), which won Venezuela's independence", landmark="The Campo de Carabobo memorial",
              known="Valencia, Venezuela's industrial heart, and the Carabobo battlefield", region="The coast (the central region)", oil="El Palito refinery"),
    "H": dict(known="The Llanos and the Cojedes river", region="The Llanos"),
    "I": dict(landmark="Coro's adobe colonial town and the Médanos de Coro dunes", unesco="Coro and its Port", wonder="Los Médanos de Coro (sand dunes) and Morrocoy's cays",
              known="Coro, the dunes, the Paraguaná refinery complex and Morrocoy", region="The coast (the north-west)", oil="The Paraguaná Refining Complex, one of the world's largest"),
    "J": dict(known="The heart of the Llanos and joropo music", region="The Llanos", wonder="Guatopo National Park"),
    "K": dict(festival="The Divina Pastora procession, Barquisimeto", known="Barquisimeto, 'the music capital', and cuatro guitars", region="The centre-west",
              dish="Cocuy (agave spirit)"),
    "L": dict(high="Pico Bolívar (4,978 m), Venezuela's highest point", wonder="Sierra Nevada National Park and the Mérida cable car (Mukumbarí)",
              landmark="The Mukumbarí cable car, the world's highest and longest", known="The Andes, the cable car and Mérida's university",
              region="The Andes", falls="The Andean páramos and lakes"),
    "M": dict(known="Caracas's eastern half, Barlovento's cacao and drumming", wonder="Guatopo National Park", region="The coast (the central region)",
              festival="The Dancing Devils of Yare", unesco="The Dancing Devils of Corpus Christi (intangible heritage)"),
    "N": dict(river="Guarapiche", known="Maturín, oil and the Guácharo Cave nearby", region="The east", oil="The El Furrial oil fields"),
    "O": dict(landmark="Castillo de Santa Rosa and Pampatar's fort", wonder="Margarita Island's beaches and La Restinga lagoon", known="Margarita Island, beaches and duty-free shopping",
              region="The coast (the islands)", oil=""),
    "P": dict(known="Guanare, the Virgin of Coromoto's shrine, and rice farms", landmark="The National Shrine of the Virgin of Coromoto", region="The Llanos"),
    "R": dict(wonder="The Cueva del Guácharo, home of oilbirds, and Mochima", landmark="Cumaná, the oldest Spanish town in South America (1515)",
              known="Cumaná, the Araya peninsula's salt flats and the Paria peninsula", region="The east (the coast)", oil="The Araya salt flats"),
    "S": dict(known="The Andes, coffee and the busy border with Colombia", region="The Andes", wonder="El Tamá National Park"),
    "T": dict(landmark="The Virgin of Peace monument, taller than the Statue of Liberty", known="The Virgin of Peace, coffee and the Andean villages", region="The Andes"),
    "U": dict(wonder="Sorte mountain, centre of the María Lionza cult", known="María Lionza's mountain and sugar cane", region="The centre-west"),
    "V": dict(dish="Patacón (fried plantain sandwich)", club="Zulia FC", wonder="The Catatumbo lightning, the world's most frequent lightning", landmark="The General Rafael Urdaneta Bridge",
              known="Maracaibo, Lake Maracaibo's oil and gaita music", city="", region="The north-west (Lake Maracaibo)", oil="Lake Maracaibo, where Venezuela's oil boom began (1914)",
              falls="Lake Maracaibo, South America's largest lake"),
    "X": dict(known="The coast below El Ávila, Simón Bolívar airport and the port of La Guaira", region="The coast",
              landmark="Simón Bolívar International Airport and the port"),
    "Y": dict(river="Orinoco (its delta)", wonder="The Orinoco Delta", known="The Orinoco Delta and the Warao people", region="Guayana (the delta)"),
    "Z": dict(river="Orinoco, Casiquiare and Río Negro", wonder="Autana tepui and Cerro Duida", known="Rainforest, tepuis and the Casiquiare, linking the Orinoco and the Amazon",
              region="Guayana (the Amazon)", falls="Autana, the tepui with a cave through it"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
