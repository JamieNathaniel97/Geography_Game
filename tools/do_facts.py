"""The Dominican Republic's 31 provinces and the National District (Dominican_Republic_plan.md): the config for
tools/build_country.py and the Learning card facts. The National District (the capital city, Santo Domingo de Guzmán)
and Santo Domingo Province round it are told apart: their own names, capitals and a tap check.
Card fact fields: see tools/at_facts.py; the Dominican Republic's own three: beach (beach or resort), colonial (colonial
heritage), baseball (baseball player from there). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/do/wiki/); facts not found are left out.
Populations: ONE, the 2022 census (via Wikidata); they add up to the national total, 10,760,028. Barahona's census figure
wasn't in the downloads (only a 2024 one): it is the national total less the other 31 (150,884). Areas: the provinces'
table. No games 5 and 6 (1 flag and 5 coats of arms of 32 on Commons).
"""

A3, A2 = "DOM", "DO"
WINDOW = (-73.5, 15.0, -67.0, 22.5)   # the Dominican Republic, Haiti and Puerto Rico's edge, with room for a tall phone screen
DETAIL = (-72.1, 17.4, -68.2, 20.0)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "ONE, 2022 census (via Wikidata)", "2022", 10760028
FLAGS = "flags"
CAP_LL = {"Santo Domingo": [-69.931, 18.486], "Santo Domingo Este": [-69.857, 18.488], "Azua": [-70.736, 18.453], "Neiba": [-71.420, 18.483],
          "Barahona": [-71.100, 18.208], "Dajabón": [-71.708, 19.549], "San Francisco de Macorís": [-70.253, 19.301], "Comendador": [-71.698, 18.877],
          "El Seibo": [-69.039, 18.765], "Moca": [-70.521, 19.394], "Jimaní": [-71.850, 18.493], "Higüey": [-68.707, 18.615], "La Romana": [-68.973, 18.427],
          "La Vega": [-70.529, 19.222], "Nagua": [-69.848, 19.383], "Monte Cristi": [-71.645, 19.848], "Pedernales": [-71.744, 18.038], "Baní": [-70.331, 18.280],
          "Puerto Plata": [-70.694, 19.793], "Salcedo": [-70.418, 19.377], "Samaná": [-69.336, 19.206], "San Cristóbal": [-70.107, 18.417],
          "San Juan de la Maguana": [-71.230, 18.806], "San Pedro de Macorís": [-69.307, 18.461], "Cotuí": [-70.152, 19.054],
          "Santiago de los Caballeros": [-70.697, 19.451], "Sabaneta": [-71.343, 19.476], "Mao": [-71.078, 19.552], "Bonao": [-70.409, 18.936],
          "Monte Plata": [-69.784, 18.807], "Hato Mayor del Rey": [-69.257, 18.763], "San José de Ocoa": [-70.506, 18.546]}

K = "Province"
_ASCII = str.maketrans("áéíóúüñÁÉÍÓÚ", "aeiouunAEIOU")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Province", f"Provincia de {name}"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "01": dict(name="National District", names=["Distrito Nacional", "DN", "Santo Domingo de Guzmán", "Santo Domingo de Guzman"], capital="Santo Domingo",
               capAlt=["Santo Domingo de Guzmán"], pop=1029110, area=104, kind="National District (the capital city)", notTypo=["Santo Domingo"]),
    "32": P("Santo Domingo", "Santo Domingo Este", 2769589, 1302, capNote="Santo Domingo Este (the National District, the capital, is a separate part)",
            notTypo=["National District"]),
    "02": P("Azua", "Azua", 236478, 2532, capAlt=["Azua de Compostela"]),
    "03": P("Baoruco", "Neiba", 108717, 1282, "Bahoruco"),
    "04": P("Barahona", "Barahona", 10760028 - 9534460 - 1074684, 1739, capAlt=["Santa Cruz de Barahona"]),
    "05": P("Dajabón", "Dajabón", 74809, 1021),
    "06": P("Duarte", "San Francisco de Macorís", 308353, 1605),
    "07": P("Elías Piña", "Comendador", 64615, 1426, "La Estrelleta"),
    "08": P("El Seibo", "El Seibo", 99168, 1787, "El Seybo", capAlt=["Santa Cruz del Seibo"]),
    "09": P("Espaillat", "Moca", 233636, 839),
    "10": P("Independencia", "Jimaní", 60692, 2006),
    "11": P("La Altagracia", "Higüey", 446060, 3010, capAlt=["Salvaleón de Higüey"]),
    "12": P("La Romana", "La Romana", 287915, 654),
    "13": P("La Vega", "La Vega", 442720, 2287, capAlt=["Concepción de La Vega"]),
    "14": P("María Trinidad Sánchez", "Nagua", 156633, 1272),
    "15": P("Monte Cristi", "Monte Cristi", 123519, 1924, "Montecristi", capAlt=["San Fernando de Monte Cristi"]),
    "16": P("Pedernales", "Pedernales", 34375, 2075),
    "17": P("Peravia", "Baní", 209372, 792),
    "18": P("Puerto Plata", "Puerto Plata", 388354, 1853, capAlt=["San Felipe de Puerto Plata"]),
    "19": P("Hermanas Mirabal", "Salcedo", 96442, 440, "Hermanas", "Salcedo Province"),
    "20": P("Samaná", "Samaná", 111990, 854, capAlt=["Santa Bárbara de Samaná"]),
    "21": P("San Cristóbal", "San Cristóbal", 688828, 1266),
    "22": P("San Juan", "San Juan de la Maguana", 244668, 3569),
    "23": P("San Pedro de Macorís", "San Pedro de Macorís", 337145, 1255),
    "24": P("Sánchez Ramírez", "Cotuí", 162638, 1196),
    "25": P("Santiago", "Santiago de los Caballeros", 1074684, 2837, capAlt=["Santiago"]),
    "26": P("Santiago Rodríguez", "Sabaneta", 64635, 1111, capAlt=["San Ignacio de Sabaneta"]),
    "27": P("Valverde", "Mao", 183738, 823),
    "28": P("Monseñor Nouel", "Bonao", 195547, 992),
    "29": P("Monte Plata", "Monte Plata", 205499, 2632),
    "30": P("Hato Mayor", "Hato Mayor del Rey", 100134, 1329, capAlt=["Hato Mayor"]),
    "31": P("San José de Ocoa", "San José de Ocoa", 69081, 855, "Ocoa"),
}

FACTS = {
    "01": dict(local="Distrito Nacional", demonym="Capitaleño", dish="La bandera (rice, beans and meat) and sancocho", drink="Mamajuana and Presidente beer",
               festival="Carnival in February and the Merengue Festival", club="Tigres del Licey and Leones del Escogido (baseball)", river="Ozama",
               landmark="The Colonial Zone: the first cathedral and the Alcázar de Colón", unesco="Colonial City of Santo Domingo",
               historic="Founded in 1496, the oldest European city in the Americas", known="The capital and its Colonial Zone",
               company="Banco Popular and Cervecería Nacional Dominicana", colonial="The Cathedral of Santa María la Menor (1540), the oldest in the Americas",
               baseball="Licey and Escogido play at the Estadio Quisqueya", beach="The Malecón seafront"),
    "32": dict(local="Provincia de Santo Domingo", landmark="The Columbus Lighthouse (Faro a Colón) and Los Tres Ojos caves", known="The capital's suburbs round the National District, and Boca Chica's beach",
               beach="Boca Chica", colonial="The Columbus Lighthouse, said to hold his remains"),
    "25": dict(local="Provincia de Santiago", landmark="The Monument to the Heroes of the Restoration", known="Santiago de los Caballeros, the second city and tobacco capital",
               city="Santiago de los Caballeros", company="Cigar factories and the free-trade zones", festival="Santiago's Carnival with its lechones masks",
               baseball="The Águilas Cibaeñas", colonial="Santiago, founded in 1495"),
    "11": dict(local="Provincia de La Altagracia", landmark="Punta Cana's beaches and Higüey's basilica", known="Punta Cana and Bávaro, the Caribbean's biggest resort area",
               beach="Punta Cana and Bávaro", colonial="The Basilica of Our Lady of Altagracia, patroness of the nation", wonder="Isla Saona (East National Park)"),
    "12": dict(local="Provincia de La Romana", landmark="Altos de Chavón, a replica Mediterranean village", known="Casa de Campo, sugar and Altos de Chavón",
               beach="Bayahíbe and Isla Saona", baseball="Toros del Este", company="Central Romana (sugar)"),
    "23": dict(local="Provincia de San Pedro de Macorís", known="'The cradle of shortstops', sugar mills and Cocolo culture", festival="The Guloya dance-drama (UNESCO intangible heritage)",
               baseball="Sammy Sosa and Robinson Canó came from here", beach="Juan Dolio", dialect="Cocolo heritage (English-speaking Caribbean migrants)"),
    "18": dict(local="Provincia de Puerto Plata", landmark="The Mount Isabel de Torres cable car and Fort San Felipe", known="The Amber Coast's resorts, Cabarete's kitesurfing and the 27 waterfalls of Damajagua",
               beach="Sosúa and Cabarete", colonial="Fort San Felipe (1577)"),
    "20": dict(local="Provincia de Samaná", wonder="Humpback whales in Samaná Bay (January to March) and Los Haitises National Park", known="Whales, Las Terrenas' beaches and El Limón waterfall",
               beach="Las Terrenas and Playa Rincón", dialect="Samaná English, from freed African-Americans who came in 1824"),
    "13": dict(local="Provincia de La Vega", high="Pico Duarte (3,098 m), the Caribbean's highest, on the border with San Juan", landmark="Jarabacoa's mountains and La Vega Vieja's ruins",
               festival="La Vega's Carnival, the country's most famous", known="Its Carnival, Jarabacoa and Constanza's 'Dominican Alps'", colonial="La Vega Vieja, Columbus's fort"),
    "22": dict(local="Provincia de San Juan", high="Pico Duarte (shared)", known="The San Juan valley's beans and the Corral de los Indios", colonial="San Juan de la Maguana, Anacaona's chiefdom"),
    "16": dict(local="Provincia de Pedernales", wonder="Bahía de las Águilas and Jaragua National Park", known="The wild southwest, its empty beaches and new tourism", beach="Bahía de las Águilas"),
    "10": dict(local="Provincia de Independencia", wonder="Lake Enriquillo, 40 m below sea level, with crocodiles and iguanas", known="Lake Enriquillo, the lowest point in the Caribbean"),
    "21": dict(local="Provincia de San Cristóbal", known="Its Constitution (signed here in 1844) and Najayo beach", person="Rafael Trujillo (dictator, born in San Cristóbal)", beach="Najayo and Palenque"),
    "17": dict(local="Provincia de Peravia", wonder="The Baní sand dunes", known="Baní's mangoes and dunes", person="Máximo Gómez (Cuban independence general, born in Baní)"),
    "02": dict(local="Provincia de Azua", known="The dry south's melons and the Battle of 19 March (1844)", colonial="Azua de Compostela, founded in 1504"),
    "06": dict(local="Provincia de Duarte", known="San Francisco de Macorís, cocoa and rice", baseball="Gigantes del Cibao"),
    "19": dict(local="Provincia de Hermanas Mirabal", known="The Mirabal sisters, murdered under Trujillo in 1960 (25 November, the International Day against violence against women)",
               landmark="The Mirabal Sisters Museum"),
    "28": dict(local="Provincia de Monseñor Nouel", known="Bonao's nickel mine (Falconbridge) and rivers"),
    "15": dict(local="Provincia de Monte Cristi", landmark="El Morro, a flat-topped mesa by the sea", known="El Morro, salt pans and Montecristi National Park", beach="Cayos Siete Hermanos"),
    "14": dict(local="Provincia de María Trinidad Sánchez", known="Nagua and the northeast coast", beach="Playa Grande and Cabrera's coves"),
    "08": dict(local="Provincia de El Seibo", known="Cattle ranches and sugar; one of the oldest towns (1502)", colonial="Santa Cruz del Seibo, founded in 1502"),
    "30": dict(local="Provincia de Hato Mayor", known="Citrus and cattle, and Los Haitises's edge"),
    "29": dict(local="Provincia de Monte Plata", known="Salto Alto waterfall and cocoa", wonder="Los Haitises National Park (part)"),
    "24": dict(local="Provincia de Sánchez Ramírez", known="Pueblo Viejo, one of the world's largest gold mines, and Hatillo dam"),
    "09": dict(local="Provincia de Espaillat", known="Moca, home of the 1858 Moca Constitution"),
    "26": dict(local="Provincia de Santiago Rodríguez", known="Sabaneta and its 1863 Restoration War history"),
    "27": dict(local="Provincia de Valverde", known="Mao's rice and bananas"),
    "05": dict(local="Provincia de Dajabón", known="The binational market with Haiti at Dajabón and the Massacre River"),
    "07": dict(local="Provincia de Elías Piña", known="The border market of Comendador"),
    "03": dict(local="Provincia de Baoruco", known="Neiba's grapes, near Lake Enriquillo"),
    "04": dict(local="Provincia de Barahona", known="Larimar, a blue stone found only here, and the southwest's coast", beach="San Rafael and Los Patos beaches"),
    "31": dict(local="Provincia de San José de Ocoa", known="Mountain coffee and potatoes"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
