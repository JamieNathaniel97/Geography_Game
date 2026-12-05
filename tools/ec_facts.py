"""Ecuador's 24 provinces (Ecuador_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Ecuador's own three: region (Coast, Sierra, Amazon or Galápagos), volcano,
people (Indigenous people). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ec/wiki/); facts not found are left out.
The Galápagos (a province, about 1,000 km out in the Pacific) are a framed inset at three-quarter size west of the
mainland, with a square tap area and their own scale bar (as Portugal's Azores and Spain's Canaries).
Populations: the 2022 census (INEC; via Wikidata); they add up to the national total, 16,938,986. Areas: the provinces'
articles. Games 5 and 6 use the provincial flags (official; Pichincha's fetched from Commons, public domain).
"""

A3, A2 = "ECU", "EC"
CONT = "South America"
WINDOW = (-88.0, -10.5, -68.5, 6.5)    # Ecuador, the inset's sea and the neighbours, with room for a tall phone screen
DETAIL = (-81.1, -5.1, -75.1, 1.5)     # where the mainland's high-resolution shoreline was downloaded (the Galápagos: the inset's box)
POP_SOURCE, POP_YEAR, TOTAL = "INEC, 2022 census", "2022", 16938986
INSETS = [dict(codes=["W"], box=(-92.1, -1.5, -89.2, 1.7), scale=0.75, to=(-82.6, -0.4))]
CAP_LL = {"Guaranda": [-79.002, -1.592], "Tulcán": [-77.717, 0.812], "Coca": [-76.987, -0.462], "Azogues": [-78.847, -2.739], "Riobamba": [-78.648, -1.664],
          "Tena": [-77.814, -0.993], "Babahoyo": [-79.534, -1.802], "Macas": [-78.117, -2.308], "Santa Elena": [-80.858, -2.227], "Nueva Loja": [-76.883, 0.083],
          "Puerto Baquerizo Moreno": [-89.610, -0.902], "Latacunga": [-78.616, -0.935], "Puyo": [-78.002, -1.486], "Zamora": [-78.950, -4.067],
          "Santo Domingo": [-79.172, -0.254], "Machala": [-79.955, -3.259], "Portoviejo": [-80.455, -1.055], "Ibarra": [-78.123, 0.351],
          "Ambato": [-78.619, -1.249], "Loja": [-79.204, -3.993], "Esmeraldas": [-79.652, 0.968], "Cuenca": [-79.005, -2.900], "Quito": [-78.512, -0.220],
          "Guayaquil": [-79.887, -2.170]}

K = "Province"


def P(short, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=short, names=[f"{short} Province", f"Provincia de {short}", f"Provincia del {short}"] + list(names), capital=cap, capAlt=list(capAlt),
                pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "A": P("Azuay", "Cuenca", 801609, 8171),
    "B": P("Bolívar", "Guaranda", 199078, 3956),
    "C": P("Carchi", "Tulcán", 172828, 3776),
    "D": P("Orellana", "Coca", 182166, 21601, capAlt=["Puerto Francisco de Orellana", "Francisco de Orellana"]),
    "E": P("Esmeraldas", "Esmeraldas", 553900, 15841),
    "F": P("Cañar", "Azogues", 227578, 3647),
    "G": P("Guayas", "Guayaquil", 4391923, 16244),
    "H": P("Chimborazo", "Riobamba", 471933, 6110),
    "I": P("Imbabura", "Ibarra", 469879, 4785),
    "L": P("Loja", "Loja", 485421, 11066),
    "M": P("Manabí", "Portoviejo", 1592840, 19532),
    "N": P("Napo", "Tena", 131675, 12513),
    "O": P("El Oro", "Machala", 714592, 5873),
    "P": P("Pichincha", "Quito", 3089473, 9444),
    "R": P("Los Ríos", "Babahoyo", 898652, 7238),
    "S": P("Morona Santiago", "Macas", 192508, 25690, "Morona-Santiago"),
    "SD": P("Santo Domingo de los Tsáchilas", "Santo Domingo", 492969, 3779, "Santo Domingo", capAlt=["Santo Domingo de los Colorados"]),
    "SE": P("Santa Elena", "Santa Elena", 385735, 3691),
    "T": P("Tungurahua", "Ambato", 563532, 3382),
    "U": P("Sucumbíos", "Nueva Loja", 199014, 18000, capAlt=["Lago Agrio"]),
    "W": P("Galápagos", "Puerto Baquerizo Moreno", 28583, 8010, "Galapagos Islands", "Galápagos Islands", "Archipiélago de Colón"),
    "X": P("Cotopaxi", "Latacunga", 470210, 6185),
    "Y": P("Pastaza", "Puyo", 111915, 29514),
    "Z": P("Zamora Chinchipe", "Zamora", 110973, 10559, "Zamora-Chinchipe"),
}

FACTS = {
    "A": dict(landmark="Cuenca's blue-domed New Cathedral", unesco="The Historic Centre of Santa Ana de los Ríos de Cuenca", wonder="Cajas National Park, with hundreds of lakes",
              known="Cuenca, Ecuador's colonial jewel, and Panama hats (made here, not in Panama)", historic="Tomebamba, an Inca city on Cuenca's site",
              region="Sierra", people="Cañari"),
    "B": dict(known="Guaranda's carnival and the slopes of Chimborazo", festival="Carnaval de Guaranda", region="Sierra", volcano="Chimborazo's western slopes",
              people="Kichwa (Waranka)"),
    "C": dict(landmark="Tulcán's topiary cemetery", wonder="El Ángel reserve, with frailejón plants", known="The topiary cemetery and the border with Colombia", region="Sierra",
              people="Awá and Pasto"),
    "D": dict(river="Napo", wonder="Yasuní National Park, one of the most biodiverse places on Earth", known="Yasuní, oil and the Amazon rainforest", company="Oil fields (ITT, in Yasuní)",
              region="Amazon", people="Waorani and Kichwa"),
    "E": dict(dish="Encocado (seafood in coconut)", music="", known="Afro-Ecuadorian culture, marimba music and mangroves", wonder="The Cayapas-Mataje mangroves",
              unesco="Marimba music of the South Pacific (intangible heritage)", region="Coast", people="Chachi, Awá and Épera"),
    "F": dict(landmark="Ingapirca, Ecuador's largest Inca ruins", historic="Ingapirca, a Cañari and Inca temple", known="Ingapirca and Panama hats", region="Sierra",
              people="Cañari"),
    "G": dict(dish="Encebollado (fish soup) and ceviche", club="Barcelona SC and Emelec", river="Guayas", landmark="The Malecón 2000 and Las Peñas",
              known="Guayaquil, Ecuador's biggest city and port", city="", company="Bananas and shrimp exports through the port of Guayaquil", region="Coast",
              people="Montubio coastal farmers (a recognised group)"),
    "H": dict(high="Chimborazo (6,263 m): its summit is the farthest point from Earth's centre", wonder="Chimborazo and Sangay", landmark="The Devil's Nose train",
              known="Chimborazo, the Devil's Nose railway and Riobamba", region="Sierra", volcano="Chimborazo, the farthest point from Earth's centre",
              people="Puruhá Kichwa (the largest Indigenous population)"),
    "I": dict(landmark="The Otavalo market", wonder="Lago San Pablo and Cuicocha crater lake", known="Otavalo's market, one of South America's largest, and its lakes",
              festival="Inti Raymi (June solstice)", region="Sierra", volcano="Imbabura and Cotacachi", people="Otavalo Kichwa"),
    "L": dict(wonder="Podocarpus National Park and Vilcabamba, 'the valley of longevity'", known="Music, coffee and Vilcabamba", region="Sierra",
              people="Saraguro Kichwa"),
    "M": dict(dish="Viche (fish and peanut soup)", wonder="Machalilla National Park and Isla de la Plata", known="Panama hats from Montecristi, beaches and whale watching",
              landmark="Montecristi, where Panama hats are woven", unesco="Traditional weaving of the toquilla straw hat (intangible heritage)", region="Coast",
              people="Manta (pre-Columbian)"),
    "N": dict(river="Napo", wonder="Sumaco and Antisana volcanoes", known="Tena, rafting and the Amazon", region="Amazon", volcano="Sumaco and Antisana",
              people="Kichwa of the Amazon"),
    "O": dict(known="'The banana capital of the world' (Machala) and Zaruma's gold", landmark="Zaruma's wooden town", company="Bananas", region="Coast", people=""),
    "P": dict(dish="Locro de papa (potato soup)", festival="Fiestas de Quito", club="LDU Quito", landmark="Quito's Old Town and the Mitad del Mundo",
              unesco="The City of Quito, the first World Heritage city (1978)", wonder="The Mindo cloud forest", high="Cayambe (5,790 m), on the Equator",
              known="Quito, the capital, at 2,850 m, and the Equator line", region="Sierra", volcano="Pichincha, above Quito, and Cayambe", people="Kichwa (Kayambi)"),
    "R": dict(river="Babahoyo and Vinces", known="Bananas, rice and cocoa on the floodplains", region="Coast"),
    "S": dict(wonder="Sangay National Park", known="The Amazon rainforest and Shuar culture", region="Amazon", volcano="Sangay, one of the world's most active",
              people="Shuar and Achuar"),
    "SD": dict(known="Santo Domingo, a crossroads, and the Tsáchila people's red-painted hair", region="Coast", people="Tsáchila"),
    "SE": dict(wonder="Montañita and the Santa Elena peninsula", known="Montañita's surf beach and Salinas", region="Coast", people=""),
    "T": dict(landmark="Baños de Agua Santa and its swing at the end of the world", wonder="Pailón del Diablo waterfall", known="Baños, waterfalls and Ambato's flower festival",
              festival="Fiesta de las Flores y las Frutas, Ambato", region="Sierra", volcano="Tungurahua, active since 1999", people="Salasaca"),
    "U": dict(wonder="Cuyabeno Wildlife Reserve", known="Oil, Lago Agrio and the Cuyabeno lagoons", company="Oil (Lago Agrio, the first field)", region="Amazon",
              people="Cofán, Siona and Secoya"),
    "W": dict(wonder="Giant tortoises, marine iguanas and blue-footed boobies", unesco="The Galápagos Islands (the first World Heritage site, 1978)",
              person="Charles Darwin, whose 1835 visit helped inspire the theory of evolution", known="Wildlife found nowhere else and Darwin's theory of evolution",
              region="Galápagos", volcano="Wolf and Sierra Negra, on Isabela"),
    "X": dict(dish="Chugchucaras (fried pork)", festival="La Mama Negra, Latacunga", wonder="Quilotoa crater lake", high="Cotopaxi (5,897 m)",
              known="Cotopaxi, Quilotoa and the Mama Negra", region="Sierra", volcano="Cotopaxi, one of the world's highest active volcanoes", people="Kichwa"),
    "Y": dict(river="Pastaza", known="Ecuador's largest province, almost all rainforest", region="Amazon", people="Kichwa, Shuar, Achuar, Waorani, Shiwiar, Sápara and Andoa"),
    "Z": dict(wonder="Podocarpus National Park", known="Gold mines and the 'bird city' of Zamora", region="Amazon", people="Shuar and Saraguro"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
