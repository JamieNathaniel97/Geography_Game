"""Panama's 10 provinces and 4 province-level comarcas indígenas (Panama_plan.md): the config for tools/build_country.py and
the Learning card facts. 14 parts: Panamá Oeste (2014) and Naso Tjër Di (2020, from Bocas del Toro) included.
Card fact fields: see tools/at_facts.py; Panama's own three: canal (the canal or a port), people (Indigenous people),
islands (islands or rainforest). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/pa/wiki/); facts not found are left out.
Shapes: OpenStreetMap's 14 (osm/admin4.geojson, ODbL, credited): the only source with both Panamá Oeste and Naso Tjër Di
(Natural Earth has 12, geoBoundaries 13); fitted to Natural Earth's outline (FILL_A3).
Names: Spanish, with and without accents, and the comarcas' names in their own languages where found.
Populations and areas: INEC, the 2023 census (the tables in "Provinces of Panama"); they add up to the national total,
4,064,780. The census has no row for Naso Tjër Di: its people are counted with Bocas del Toro, so its card shows no
population and says so. No games 5 and 6 (13 flags of 14 on Commons: Panamá Province's is missing; shown on the cards).
"""

A3, A2 = "PAN", "PA"
WINDOW = (-84.0, 4.5, -76.0, 12.5)    # Panama and its neighbours, with room for a tall phone screen
DETAIL = (-83.1, 7.1, -77.1, 9.7)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INEC, 2023 census", "2023", 4064780
FLAGS = "flags"
FILL_A3 = True
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"PA-{c}"] for c in
              ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "EM", "KY", "NB", "NT"]})
CAP_LL = {"Bocas del Toro": [-82.249, 9.340], "Penonomé": [-80.357, 8.519], "Colón": [-79.900, 9.359], "David": [-82.431, 8.427],
          "La Palma": [-78.142, 8.405], "Chitré": [-80.430, 7.962], "Las Tablas": [-80.276, 7.765], "Panama City": [-79.519, 8.983],
          "Santiago de Veraguas": [-80.973, 8.100], "La Chorrera": [-79.785, 8.880], "Unión Chocó": [-77.565, 8.077],
          "Gaigirgordub": [-78.950, 9.556], "Llano Tugrí": [-81.770, 8.590], "Sieyic": [-82.509, 9.341]}

K = "Province"
_ASCII = str.maketrans("áéíóúäëÁÉÍÓÚ", "aeiouaeAEIOU")


def P(name, seat, pop, area, *names, capAlt=(), kind=K, **kw):
    plain = name.translate(_ASCII)
    pre = "Provincia de" if kind == K else "Comarca"
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Province" if kind == K else f"{name} Comarca", f"{pre} {name}"] + list(names)) if n != name],
                capital=seat, capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, kind=kind, **kw)


C = "Comarca indígena (province-level)"
PARTS = {
    "8": P("Panamá", "Panama City", 1439575, 8479, "Panama", "Panamá Province", capAlt=["Panamá", "Ciudad de Panamá"], notTypo=["Panamá Oeste"]),
    "10": P("Panamá Oeste", "La Chorrera", 653665, 2892, "Panama Oeste", "West Panama", notTypo=["Panamá"]),
    "1": P("Bocas del Toro", "Bocas del Toro", 159228, 4654, capAlt=["Bocas Town"]),
    "2": P("Coclé", "Penonomé", 268264, 4943),
    "3": P("Colón", "Colón", 281956, 4605, capAlt=["Colón City"]),
    "4": P("Chiriquí", "David", 471071, 6584),
    "5": P("Darién", "La Palma", 54235, 12403),
    "6": P("Herrera", "Chitré", 122071, 2363),
    "7": P("Los Santos", "Las Tablas", 98466, 3812),
    "9": P("Veraguas", "Santiago de Veraguas", 259791, 10598, capAlt=["Santiago"]),
    "EM": P("Emberá-Wounaan", "Unión Chocó", 12358, 4366, "Embera-Wounaan", "Emberá", "Embera Wounaan", kind=C),
    "KY": P("Guna Yala", "Gaigirgordub", 32016, 2308, "Kuna Yala", "San Blas", "Gunayala", capAlt=["El Porvenir"], kind=C),
    "NB": P("Ngäbe-Buglé", "Llano Tugrí", 212084, 6830, "Ngobe-Bugle", "Ngöbe-Buglé", "Ngabe-Bugle", capAlt=["Buäbti", "Buabti"], kind=C),
    "NT": P("Naso Tjër Di", "Sieyic", 0, 1606, "Naso Tjer Di", "Naso", kind=C),
}

FACTS = {
    "8": dict(local="Provincia de Panamá", demonym="Panameño", dish="Sancocho (chicken soup) and ceviche", drink="Seco Herrerano and coffee",
              festival="Carnival (four days before Lent)", club="Tauro FC and Plaza Amador", river="Chagres (part)", landmark="Casco Viejo, the Biomuseo and the Bridge of the Americas",
              unesco="Panamá Viejo and the Casco Viejo (historic district)", historic="Panamá Viejo, founded in 1519, the first Spanish city on the Pacific",
              known="Panama City's skyline, the canal's Miraflores locks and the Pearl Islands", company="Copa Airlines and Banco General",
              canal="The Miraflores locks and the Port of Balboa", people="Guna of Madungandí and Wargandí", islands="The Pearl Islands and Taboga"),
    "10": dict(local="Provincia de Panamá Oeste", known="La Chorrera, the capital's commuter towns and Pacific beaches (Coronado)", historic="Split from Panamá Province in 2014",
               canal="The Panama Canal's west bank and the Atlantic Bridge", islands="Coronado's beaches", dish="Chicheme and the bollos of La Chorrera"),
    "3": dict(local="Provincia de Colón", landmark="The Agua Clara and Gatún locks and Portobelo's forts", unesco="The Fortifications of Portobelo and San Lorenzo",
              historic="Portobelo, the treasure fleets' port, sacked by Drake and Morgan", known="Colón's Free Trade Zone, the canal's Atlantic end and Portobelo",
              company="Colón Free Trade Zone, the largest in the Americas", canal="The Gatún and Agua Clara locks and Manzanillo port", people="Congo culture of Portobelo (Afro-Panamanian)",
              islands="Isla Grande and Portobelo's coast", festival="The Festival of the Black Christ of Portobelo (21 October)"),
    "4": dict(local="Provincia de Chiriquí", high="Volcán Barú (3,474 m), Panama's highest", wonder="Volcán Barú, from whose top both oceans can be seen",
              known="Boquete's Geisha coffee, David and the highlands", drink="Boquete's Geisha coffee, among the world's most expensive", canal="Puerto Armuelles and Pedregal",
              people="Ngäbe workers on the coffee farms", islands="The Gulf of Chiriquí National Marine Park"),
    "1": dict(local="Provincia de Bocas del Toro", dialect="Guari-guari (Bocas Creole English)", wonder="The Bocas del Toro archipelago and Bastimentos National Marine Park",
              known="Island beaches, surfing and banana plantations", company="Chiquita's banana farms at Changuinola", canal="Almirante port",
              people="Ngäbe, Naso and Bribri", islands="Isla Colón, Bastimentos and Red Frog Beach", unesco="La Amistad International Park (shared with Costa Rica)"),
    "5": dict(local="Provincia de Darién", wonder="Darién National Park and the Darién Gap", unesco="Darién National Park",
              known="The Darién Gap, where the Pan-American Highway stops, crossed by many migrants", people="Emberá and Wounaan villages",
              islands="The Darién rainforest, one of the wettest places on Earth"),
    "9": dict(local="Provincia de Veraguas", wonder="Coiba National Park and Santa Catalina's surf", unesco="Coiba National Park and its Special Zone of Marine Protection",
              known="The only province on both oceans, Coiba Island and Santa Fe's cloud forest", islands="Coiba, once a prison island, now a marine park", people="Ngäbe of the north"),
    "2": dict(local="Provincia de Coclé", landmark="El Valle de Antón, in a volcanic crater", historic="Sitio Conte's pre-Columbian gold", known="El Valle, Penonomé's sombrero pintao hats and sugar",
              festival="The sombrero pintao (Panama's own hat, UNESCO intangible heritage)", islands="Farallón's beaches", people="Ngäbe and the old Coclé chiefdoms"),
    "6": dict(local="Provincia de Herrera", known="Chitré, the Azuero peninsula's main town, and Parita's colonial church",
              drink="Seco Herrerano, the national spirit, distilled at Pesé", festival="Corpus Christi in Parita"),
    "7": dict(local="Provincia de Los Santos", known="Las Tablas' carnival, polleras and Panama's folk heartland", festival="Las Tablas' Carnival and the Corpus Christi devil dances (La Villa)",
              historic="The First Cry of Independence at La Villa de Los Santos (10 November 1821)", islands="Isla Iguana and the turtles of Isla de Cañas"),
    "EM": dict(local="Comarca Emberá-Wounaan (Embera Drua)", dialect="Emberá and Wounaan", known="Riverside villages in the Darién rainforest, created in 1983",
               people="Emberá and Wounaan", islands="The Darién rainforest along the Chucunaque and Sambú rivers"),
    "KY": dict(local="Guna Yala (Comarca Guna Yala)", dialect="Guna (Dulegaya)", wonder="The San Blas Islands, about 365 of them", historic="The Guna Revolution of 1925 won self-rule",
               known="The San Blas Islands and the Guna women's molas (layered cloth)", people="Guna", islands="The San Blas archipelago"),
    "NB": dict(local="Comarca Ngäbe-Buglé (Ngäbe-Buglé Ngöbere)", dialect="Ngäbere and Buglere", known="The largest comarca, in the Cordillera Central, created in 1997",
               people="Ngäbe and Buglé", islands="The Cordillera Central's forests"),
    "NT": dict(local="Naso Tjër Di", dialect="Naso (Teribe)", known="Panama's newest comarca (2020), the land of the Naso, one of the last peoples in the Americas with a king; counted with Bocas del Toro in the 2023 census",
               people="Naso (Teribe)", islands="La Amistad's rainforest on the Teribe river"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
