"""El Salvador's 14 departments (El_Salvador_plan.md): the config for tools/build_country.py and the Learning card facts.
The 2024 reform merged the municipalities into 44; the departments are unchanged. The Gulf of Fonseca islands: a line on
La Unión's card.
Card fact fields: see tools/at_facts.py; El Salvador's own three: volcano (volcano or lake), site (Maya or colonial site),
surf (surf beach or coffee). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/sv/wiki/); facts not found are left out.
Populations and areas: the 2024 census (the departments' table in "Departments of El Salvador"); they add up to 5,922,921,
107,055 below the census's national total of 6,029,976 (the departments' table leaves some people out: their sum is used).
No games 5 and 6 (11 of 14 flags on Commons; shown on their cards).
"""

A3, A2 = "SLV", "SV"
WINDOW = (-91.5, 11.0, -85.5, 16.5)   # El Salvador and its neighbours, with room for a tall phone screen
DETAIL = (-90.2, 13.1, -87.6, 14.5)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "2024 census (the departments' figures)", "2024", 5922921
FLAGS = "flags"
CAP_LL = {"Ahuachapán": [-89.845, 13.921], "Sensuntepeque": [-88.630, 13.880], "Chalatenango": [-88.935, 14.036], "Cojutepeque": [-88.933, 13.717],
          "Santa Tecla": [-89.279, 13.674], "San Francisco Gotera": [-88.104, 13.697], "Zacatecoluca": [-88.868, 13.508], "Santa Ana": [-89.559, 13.994],
          "San Miguel": [-88.178, 13.483], "Sonsonate": [-89.724, 13.719], "San Salvador": [-89.188, 13.699], "San Vicente": [-88.785, 13.641],
          "La Unión": [-87.844, 13.337], "Usulután": [-88.443, 13.345]}

K = "Department"
_ASCII = str.maketrans("áéíóúñÁÉÍÓÚ", "aeiounAEIOU")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Department", f"Departamento de {name}"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "SS": P("San Salvador", "San Salvador", 1563371, 886, notTypo=[]),
    "LI": P("La Libertad", "Santa Tecla", 765879, 1653),
    "SA": P("Santa Ana", "Santa Ana", 552938, 2023),
    "SO": P("Sonsonate", "Sonsonate", 470455, 1225),
    "SM": P("San Miguel", "San Miguel", 447634, 2077),
    "AH": P("Ahuachapán", "Ahuachapán", 348880, 1240),
    "US": P("Usulután", "Usulután", 325494, 2130),
    "PA": P("La Paz", "Zacatecoluca", 318374, 1224),
    "CU": P("Cuscatlán", "Cojutepeque", 244901, 756),
    "UN": P("La Unión", "La Unión", 224375, 2074),
    "CH": P("Chalatenango", "Chalatenango", 185930, 2017),
    "MO": P("Morazán", "San Francisco Gotera", 169784, 1447, capAlt=["Gotera"]),
    "SV": P("San Vicente", "San Vicente", 161857, 1184),
    "CA": P("Cabañas", "Sensuntepeque", 143049, 1104),
}

FACTS = {
    "SS": dict(demonym="Salvadoran (Guanaco)", dish="Pupusas (stuffed corn tortillas), the national dish", drink="Coffee and horchata de morro",
               festival="The Fiestas Agostinas for the Divino Salvador del Mundo (August)", club="Alianza FC", landmark="The Metropolitan Cathedral and the National Palace",
               historic="San Salvador, founded in 1525", known="The capital, in the 'Valley of the Hammocks' under the San Salvador volcano",
               person="Saint Óscar Romero (archbishop of San Salvador, killed in 1980)", company="Banco Agrícola and Grupo Poma", volcano="San Salvador volcano (El Boquerón) and Lake Ilopango",
               site="The Metropolitan Cathedral, Romero's tomb"),
    "LI": dict(known="Santa Tecla, the surf coast and the Surf City project", volcano="The San Salvador volcano's west side", site="Joya de Cerén, the 'Pompeii of the Americas'",
               unesco="Joya de Cerén Archaeological Site, a Maya village buried by ash about 600 AD", surf="El Tunco and El Zonte (Bitcoin Beach) surf breaks", city="Santa Tecla"),
    "SA": dict(volcano="Santa Ana volcano (Ilamatepec), the highest, and Lake Coatepeque", site="Tazumal and Casa Blanca (Maya), and Santa Ana's Gothic cathedral",
               known="The second city, coffee and Lake Coatepeque", surf="Coffee of the Apaneca-Ilamatepec range"),
    "SO": dict(known="Sonsonate, Juayúa's food fair and the Ruta de las Flores", festival="Juayúa's weekend food festival", volcano="Izalco, 'the Lighthouse of the Pacific'",
               site="Izalco's colonial churches", surf="Los Cóbanos reef and coffee on the Ruta de las Flores"),
    "SM": dict(known="San Miguel, the east's hub, and its carnival", festival="The Carnaval de San Miguel (November)", volcano="San Miguel volcano (Chaparrastique)",
               site="Quelepa's ruins", surf="El Cuco beach", city="San Miguel"),
    "AH": dict(known="Apaneca and Ataco on the Ruta de las Flores, and geothermal power", volcano="The Apaneca range and the Laguna Verde", site="Concepción de Ataco's colonial town",
               surf="Apaneca's coffee", company="LaGeo geothermal plant"),
    "US": dict(known="The Bay of Jiquilisco's mangroves and coffee", volcano="Usulután volcano and Laguna de Alegría", surf="Jiquilisco Bay and Las Flores beach", site="Usulután's colonial church"),
    "PA": dict(known="Zacatecoluca, the international airport and the Costa del Sol", surf="The Costa del Sol beaches", volcano="San Vicente volcano's south side"),
    "CU": dict(known="Suchitoto's colonial streets and Lake Suchitlán", site="Suchitoto, the best-kept colonial town", volcano="Lake Suchitlán (Cerrón Grande reservoir)"),
    "UN": dict(known="The Gulf of Fonseca, La Unión's port and the Conchagua volcano; its islands are shared and disputed with Honduras and Nicaragua",
               volcano="Conchagua volcano over the gulf", surf="Las Tunas beach and the gulf's islands (Meanguera)"),
    "CH": dict(high="Cerro El Pital (2,730 m), El Salvador's highest", known="Mountains, La Palma's painted folk art and the Cerrón Grande reservoir", site="La Palma's Fernando Llort folk art",
               volcano="El Pital"),
    "MO": dict(known="The El Mozote memorial, the war's worst massacre (1981), and Perquín's revolution museum", site="El Mozote and the Museum of the Revolution in Perquín",
               volcano="The Morazán highlands"),
    "SV": dict(known="San Vicente and its twin-peaked volcano", volcano="San Vicente volcano (Chichontepec)", site="San Vicente's clock tower and El Pilar church"),
    "CA": dict(known="Sensuntepeque and Ilobasco's ceramics", site="Ilobasco's miniature pottery (sorpresas)", volcano="The Lempa river's reservoirs"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
