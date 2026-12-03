"""Cuba's 15 provinces and the special municipality of Isla de la Juventud (Cuba_plan.md): the config for
tools/build_country.py and the Learning card facts. Card fact fields: see tools/at_facts.py; Cuba's own three: music
(music or dance style), cigar (cigars, sugar or rum), revolution (a revolution site). Written from general knowledge and
the downloaded Wikipedia articles (tools/downloads/cu/wiki/); facts not found are left out.
Shapes: Natural Earth's 16 (the 2011 map, with Artemisa and Mayabeque). Guantánamo Bay naval base is the disputes
layer's (data/disputes.json): grey (Natural Earth keeps it apart) and it opens its dispute card in Learning mode.
Populations: ONEI's estimates for 31 December 2022, the latest by province (via City Population,
tools/downloads/cu/onei/); they add up to the national total, 11,089,511. Areas: the provinces' articles. No games 5
and 6: Cuba's provincial flags aren't official; the 10 provincial coats of arms on Commons show on their cards.
"""

A3, A2 = "CUB", "CU"
CONT = "North America"
WINDOW = (-87.5, 16.5, -71.5, 26.0)   # Cuba, the Florida Straits and the neighbours, with room for a tall phone screen
DETAIL = (-85.5, 19.3, -73.6, 24.4)   # where the high-resolution shoreline was cut (wide enough that the detail level loads round Havana)
POP_SOURCE, POP_YEAR, TOTAL = "ONEI, estimates for 31 December 2022", "2022", 11089511
FLAGS = "coats"
CAP_LL = {"Pinar del Río": [-83.698, 22.417], "Havana": [-82.383, 23.133], "Matanzas": [-81.578, 23.041], "Santa Clara": [-79.964, 22.407],
          "Cienfuegos": [-80.435, 22.146], "Sancti Spíritus": [-79.443, 21.930], "Ciego de Ávila": [-78.763, 21.840], "Camagüey": [-77.917, 21.381],
          "Las Tunas": [-76.951, 20.962], "Holguín": [-76.263, 20.887], "Bayamo": [-76.643, 20.379], "Santiago de Cuba": [-75.822, 20.025],
          "Guantánamo": [-75.209, 20.144], "Artemisa": [-82.762, 22.814], "San José de las Lajas": [-82.152, 22.961], "Nueva Gerona": [-82.802, 21.886]}

K = "Province"


def P(short, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=f"{short} Province", names=[short, f"Provincia de {short}"] + list(names), capital=cap, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "01": P("Pinar del Río", "Pinar del Río", 575545, 8885),
    "03": P("Havana", "Havana", 2137847, 728, "La Habana", "Ciudad de La Habana", "Havana City", "Habana", capAlt=["La Habana", "Habana"]),
    "04": P("Matanzas", "Matanzas", 710127, 11798),
    "05": P("Villa Clara", "Santa Clara", 763494, 8413),
    "06": P("Cienfuegos", "Cienfuegos", 401738, 4187),
    "07": P("Sancti Spíritus", "Sancti Spíritus", 459173, 6780),
    "08": P("Ciego de Ávila", "Ciego de Ávila", 430507, 6947),
    "09": P("Camagüey", "Camagüey", 756064, 15414),
    "10": P("Las Tunas", "Las Tunas", 528853, 6595),
    "11": P("Holguín", "Holguín", 1006834, 9210),
    "12": P("Granma", "Bayamo", 804331, 8377),
    "13": P("Santiago de Cuba", "Santiago de Cuba", 1037339, 6277, capAlt=["Santiago"]),
    "14": P("Guantánamo", "Guantánamo", 500153, 6164),
    "15": P("Artemisa", "Artemisa", 512819, 4004),
    "16": P("Mayabeque", "San José de las Lajas", 381104, 3733),
    "99": dict(name="Isla de la Juventud", names=["Isle of Youth", "Isle of Pines", "Isla de Pinos", "Municipio Especial Isla de la Juventud"],
               capital="Nueva Gerona", pop=83583, area=2419, kind="Special municipality"),
}

FACTS = {
    "01": dict(wonder="The Viñales Valley, with its limestone mogotes", unesco="Viñales Valley", known="The best tobacco in the world (Vuelta Abajo) and Viñales",
               landmark="Viñales's mogotes and the Indian Cave", music="Punto guajiro (country music)", cigar="Vuelta Abajo tobacco, for Havana's cigars"),
    "03": dict(dish="Ropa vieja and Cuban sandwiches", drink="The mojito and the daiquiri (El Floridita)", festival="Havana Jazz Festival and the Havana Biennial",
               club="Industriales (baseball)", landmark="The Malecón, El Capitolio and the Morro Castle", unesco="Old Havana and its fortifications",
               person="José Martí (poet and independence hero, born in Havana)", known="The capital: old cars, the Malecón and colonial Old Havana",
               company="Havana Club (rum) and the cigar factories", music="Son, mambo and the Buena Vista Social Club", cigar="Havana cigars (Partagás, Cohiba)",
               revolution="The Museum of the Revolution and the Plaza de la Revolución"),
    "04": dict(wonder="Varadero beach and the Zapata Swamp (Bay of Pigs)", landmark="Varadero and Matanzas's bridges", historic="Matanzas, 'the Athens of Cuba'",
               known="Varadero's 20 km beach and the Bay of Pigs", music="Rumba, born in Matanzas", cigar="Sugar mills", revolution="The Bay of Pigs (Playa Girón), 1961"),
    "05": dict(landmark="The Che Guevara Mausoleum, Santa Clara", known="Santa Clara, Che Guevara's memorial and the Cayo Santa María beaches",
               revolution="The Battle of Santa Clara (1958) and the armoured train", music="Parrandas of Remedios (a Christmas carnival)", cigar="Tobacco and sugar"),
    "06": dict(landmark="Cienfuegos's French-founded centre and the Tomás Terry Theatre", unesco="The Urban Historic Centre of Cienfuegos",
               known="'The Pearl of the South', founded by French settlers in 1819", music="Benny Moré, the 'Bárbaro del Ritmo', born near Cienfuegos",
               wonder="El Nicho waterfalls"),
    "07": dict(landmark="Trinidad's colonial town", unesco="Trinidad and the Valley de los Ingenios (sugar mills)", known="Trinidad, the Valley of the Sugar Mills and the Escambray",
               wonder="Topes de Collantes, in the Escambray mountains", cigar="Sugar: the Valley de los Ingenios", music="Trinidad's son and the Escambray's music"),
    "08": dict(wonder="Cayo Coco and Cayo Guillermo", known="Beaches on the cays and pineapples", landmark="Morón's crowing rooster and the Trocha fortifications",
               cigar="Pineapples and sugar"),
    "09": dict(landmark="Camagüey's maze of streets and its tinajones (clay jars)", unesco="The Historic Centre of Camagüey", known="Cattle, a maze-like colonial city and Santa Lucía beach",
               wonder="Santa Lucía's coral reef", cigar="Sugar and cattle"),
    "10": dict(known="The 'Balcony of the East' and its sculptures", festival="Jornada Cucalambeana, a festival of country poetry (décimas)", music="Décima and punto guajiro",
               cigar="Sugar"),
    "11": dict(landmark="Guardalavaca's beaches and Christopher Columbus's landing place (Bariay, 1492)", historic="Columbus's first landing in Cuba (1492)",
               known="Beaches, nickel mining at Moa and Fidel Castro's birthplace (Birán)", person="Fidel Castro (born in Birán)",
               company="Nickel mines (Moa)", revolution="Birán, where Fidel and Raúl Castro were born"),
    "12": dict(wonder="Desembarco del Granma National Park", unesco="Desembarco del Granma National Park", historic="Bayamo, where the war of independence began (1868)",
               known="Where the Granma yacht landed and the national anthem was first sung (Bayamo)",
               revolution="The Granma landing (1956) and the Sierra Maestra command post (La Plata)", music="Changüí and son from the Sierra Maestra"),
    "13": dict(festival="The Santiago carnival", landmark="El Morro (San Pedro de la Roca) and the Cobre basilica", unesco="San Pedro de la Roca Castle and the first coffee plantations",
               high="Pico Turquino (1,974 m), Cuba's highest point", known="Cuba's second city, the birthplace of son and the carnival",
               music="Son and the trova: the cradle of Cuban son", revolution="The Moncada Barracks attack (26 July 1953)", cigar="Coffee and rum (the first Bacardí distillery)"),
    "14": dict(wonder="Alejandro de Humboldt National Park", unesco="Alejandro de Humboldt National Park", landmark="Baracoa, Cuba's first Spanish town (1511)",
               known="Baracoa's cocoa, the Guantánamo Bay naval base and 'Guantanamera'", music="Changüí, and the song 'Guantanamera'", cigar="Baracoa's cocoa and coconuts"),
    "15": dict(known="Cuba's newest province (2011) and the port of Mariel", landmark="The Mariel Special Development Zone and the Las Terrazas eco-village",
               wonder="Sierra del Rosario Biosphere Reserve", cigar="Tobacco and sugar"),
    "16": dict(known="Cuba's newest province (2011), with farms and the Hershey electric railway", landmark="The Hershey Train from Havana to Matanzas", cigar="Sugar"),
    "99": dict(known="The 'Isle of Pines', said to have inspired 'Treasure Island', and its old Presidio prison", landmark="The Presidio Modelo, where Fidel Castro was jailed",
               wonder="Punta Francés marine park, for diving", revolution="The Presidio Modelo, where Fidel Castro was jailed after Moncada (1953–55)"),
}
