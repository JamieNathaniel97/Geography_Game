"""Bolivia's 9 departments (Bolivia_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Bolivia's own three: zone (Altiplano, valleys or lowlands), lang (Indigenous
language: Quechua, Aymara, Guaraní...), salt (salt flat, lake or mine). The local name is the Quechua and Aymara names
(Wikidata). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/bo/wiki/); facts not
found are left out. Sea access (lost to Chile in 1884) is history, on the country's card, not a dispute area.
Populations: the 2024 census (INE; via Wikidata); they add up to the national total, 11,365,333. Areas: the
departments' articles. Games 5 and 6 use the department flags (official, all 9).
"""

A3, A2 = "BOL", "BO"
CONT = "South America"
WINDOW = (-88.0, -38.0, -44.0, 2.0)   # Bolivia and its neighbours, with room for a tall phone screen and its timeline's wider view
DETAIL = (-69.7, -23.0, -57.4, -9.6)   # where the high-resolution shoreline (Lake Titicaca) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INE, 2024 census", "2024", 11365333
LANDLOCKED = True
CAP_LL = {"Trinidad": [-64.900, -14.833], "Cobija": [-68.769, -11.026], "Sucre": [-65.262, -19.047], "Oruro": [-67.111, -17.967],
          "Potosí": [-65.753, -19.589], "Tarija": [-64.734, -21.535], "Cochabamba": [-66.157, -17.394], "La Paz": [-68.150, -16.500],
          "Santa Cruz de la Sierra": [-63.182, -17.784]}

K = "Department"


def P(short, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=short, names=[f"{short} Department", f"Departamento de {short}"] + list(names), capital=cap, capAlt=list(capAlt), pop=pop,
                area=area, **{"kind": K, **kw})


PARTS = {
    "B": P("Beni", "Trinidad", 488260, 213564, "El Beni"),
    "C": P("Cochabamba", "Cochabamba", 2016357, 55631),
    "H": P("Chuquisaca", "Sucre", 606027, 51524),
    "L": P("La Paz", "La Paz", 3030917, 133985),
    "N": P("Pando", "Cobija", 134194, 63827),
    "O": P("Oruro", "Oruro", 571471, 53588),
    "P": P("Potosí", "Potosí", 861292, 118218),
    "S": P("Santa Cruz", "Santa Cruz de la Sierra", 3122605, 370621, capAlt=["Santa Cruz"]),
    "T": P("Tarija", "Tarija", 534210, 37623),
}

FACTS = {
    "B": dict(local="Wini suyu (Quechua) · Mbéni Retãvore (Guaraní)", river="Mamoré and Beni", wonder="The Llanos de Moxos wetlands and pink river dolphins",
              historic="The Jesuit missions of Moxos", known="Cattle ranches, wetlands and Amazon rivers", festival="Fiesta de la Santísima Trinidad",
              zone="Lowlands (the Amazon plains)", lang="Mojeño and dozens of small Amazonian languages"),
    "C": dict(local="Quchapampa suyu (Quechua)", dish="Silpancho and pique macho", drink="Chicha (maize beer)", festival="The Virgin of Urkupiña, Quillacollo",
              club="Club Jorge Wilstermann", river="Rocha", wonder="Tunari National Park",
              landmark="Cristo de la Concordia, taller than Rio's", known="Bolivia's 'garden city', its food and coca-growing Chapare", zone="Valleys",
              lang="Quechua"),
    "H": dict(local="Chuqichaka suyu (Quechua)", landmark="Sucre's white colonial centre and the Casa de la Libertad", unesco="The Historic City of Sucre",
              historic="Sucre, where Bolivia declared independence (1825), still the constitutional capital", wonder="Cal Orck'o, a wall with 5,000 dinosaur footprints",
              known="Sucre, the 'white city', and its dinosaur tracks", dish="Chorizos chuquisaqueños", zone="Valleys", lang="Quechua"),
    "L": dict(local="Chuqiyapu suyu (Quechua and Aymara)", dish="Salteñas and api with pastel", festival="Gran Poder, La Paz's dance festival",
              club="The Strongest and Bolívar", high="Illimani (6,438 m), above La Paz", wonder="Lake Titicaca and the Yungas valleys",
              landmark="Tiwanaku, the Mi Teleférico cable cars and the Witches' Market", unesco="Tiwanaku", historic="Tiwanaku, an Andean empire before the Incas",
              known="La Paz, the world's highest seat of government, and Lake Titicaca", city="El Alto", zone="Altiplano, with the Yungas valleys and Amazon lowlands",
              lang="Aymara", salt="Lake Titicaca, the highest navigable lake"),
    "N": dict(local="Pando suyu (Quechua)", river="Madre de Dios, Tahuamanu and Acre", wonder="Manuripi Amazonian reserve",
              known="Brazil nuts and the Amazon rainforest, on the Brazilian border", historic="The Acre War with Brazil (1899–1903)", zone="Lowlands (the Amazon)"),
    "O": dict(local="Uru Uru suyu (Quechua) · Ururu (Aymara)", festival="The Oruro Carnival, with the Diablada devil dance", unesco="The Carnival of Oruro (intangible heritage)",
              wonder="Sajama National Park and Lake Poopó", high="Sajama (6,542 m), Bolivia's highest peak", known="The Oruro Carnival and tin mining",
              zone="Altiplano", lang="Aymara and Quechua; Uru-Chipaya", salt="The Coipasa salt flat and Lake Poopó"),
    "P": dict(local="P'utuqsi suyu (Quechua)", landmark="Cerro Rico and the Casa de la Moneda (the royal mint)", unesco="The City of Potosí",
              historic="Potosí's silver, which funded Spain's empire: once one of the world's largest cities",
              wonder="The Salar de Uyuni and the Eduardo Avaroa reserve's red and green lagoons", known="Cerro Rico's silver mines and the Salar de Uyuni",
              zone="Altiplano", lang="Quechua", salt="Salar de Uyuni, the world's largest salt flat, and Cerro Rico's mines"),
    "S": dict(local="Willka Chakata suyu (Quechua)", dish="Majadito and cuñapé", festival="The Santa Cruz carnival", club="Club Blooming and Oriente Petrolero",
              river="Piraí, Grande and Paraguay", wonder="Noel Kempff Mercado National Park and Amboró", unesco="The Jesuit Missions of Chiquitos and Noel Kempff Mercado National Park",
              landmark="El Fuerte de Samaipata", known="Santa Cruz, Bolivia's biggest and richest city, soy and gas", company="Bolivia's soy and gas industries",
              zone="Lowlands", lang="Guaraní and Chiquitano"),
    "T": dict(local="Tarija suyu (Quechua)", drink="Singani (grape brandy) and Bolivia's wines", festival="San Roque, with the chuncho dancers",
              wonder="Tariquía reserve", known="Wine, singani and gas fields in the Chaco", zone="Valleys and the Chaco lowlands", lang="Guaraní, Weenhayek and Tapieté"),
}
