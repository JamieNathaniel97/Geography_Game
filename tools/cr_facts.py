"""Costa Rica's 7 provinces (Costa_Rica_plan.md): the config for tools/build_country.py and the Learning card facts.
Cocos Island (part of Puntarenas, 550 km out in the Pacific; the default decided 2026-12-02) is in a framed inset off the
Pacific coast, enlarged three times, its frame a tap area for Puntarenas (only the island moves: part_box).
Card fact fields: see tools/at_facts.py; Costa Rica's own three: park (national park or volcano), wildlife, coffee
(coffee or ecotourism). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/cr/wiki/);
facts not found are left out.
Populations: INEC, the 2022 census (via Wikidata); they add up to the national total, 5,044,197. Areas: the provinces'
articles. Games 5 and 6 use the provinces' flags (all 7; the coats of arms are complete too, on the cards).
"""

A3, A2 = "CRI", "CR"
WINDOW = (-88.2, 5.8, -80.6, 13.2)    # Costa Rica, its neighbours and the Cocos inset, with room for a tall phone screen
DETAIL = (-86.0, 8.0, -82.5, 11.25)   # where the high-resolution shoreline was downloaded (Cocos Island's own window too)
POP_SOURCE, POP_YEAR, TOTAL = "INEC, 2022 census (via Wikidata)", "2022", 5044197
INSETS = [dict(codes=["P"], box=(-87.2, 5.4, -86.9, 5.65), scale=3, to=(-86.7, 8.4), part_box=True, pad=0.15)]
CAP_LL = {"San José": [-84.083, 9.933], "Alajuela": [-84.217, 10.017], "Cartago": [-83.917, 9.867], "Heredia": [-84.117, 10.0],
          "Liberia": [-85.437, 10.635], "Puntarenas": [-84.833, 9.977], "Limón": [-83.033, 9.991]}

K = "Province"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Province", f"Provincia de {name}"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "SJ": P("San José", "San José", 1601167, 4966, "San Jose", capAlt=["San Jose"], notTypo=[]),
    "A": P("Alajuela", "Alajuela", 1035464, 9757),
    "C": P("Cartago", "Cartago", 545092, 3125),
    "H": P("Heredia", "Heredia", 479117, 2657),
    "G": P("Guanacaste", "Liberia", 412808, 10141),
    "P": P("Puntarenas", "Puntarenas", 500166, 11266),
    "L": P("Limón", "Limón", 470383, 9189, "Limon", capAlt=["Limon", "Puerto Limón"]),
}

FACTS = {
    "SJ": dict(local="Provincia de San José", demonym="Josefino", dish="Gallo pinto (rice and beans) and casado", drink="Coffee and guaro (sugar-cane spirit)",
               festival="The Festival de la Luz (December parade)", club="Deportivo Saprissa", river="Virilla and Tárcoles", high="Cerro Chirripó (3,821 m), Costa Rica's highest",
               landmark="The National Theatre and the gold and jade museums", known="The capital, the Central Valley's heart and Chirripó's summit",
               company="Instituto Costarricense de Electricidad and Banco Nacional",
               park="Chirripó National Park", wildlife="Quetzals in the cloud forests of Los Santos", coffee="Tarrazú coffee, among the world's finest"),
    "A": dict(local="Provincia de Alajuela", club="Liga Deportiva Alajuelense", river="San Carlos and Río Frío", wonder="Arenal Volcano and Lake Arenal",
              landmark="Poás Volcano's crater lake and La Fortuna's waterfall", historic="Juan Santamaría, the drummer-boy hero of 1856", person="Juan Santamaría (national hero, born in Alajuela)",
              known="The international airport, Arenal and La Fortuna, and Poás", company="Intel's Belén campus and medical-device plants", city="",
              park="Arenal Volcano National Park and Poás Volcano", wildlife="The Caño Negro wetlands' birds and the Río Celeste", coffee="Naranjo and Poás coffee"),
    "C": dict(local="Provincia de Cartago", landmark="The Basilica of Our Lady of the Angels (La Negrita) and the Irazú crater", historic="Cartago, the colonial capital until 1823",
              festival="The Romería, the pilgrimage to La Negrita on 2 August", known="La Negrita's basilica, Irazú and the Orosi valley", club="CS Cartaginés",
              park="Irazú Volcano and Tapantí National Parks", wildlife="Quetzals in Tapantí", coffee="The Orosi valley's coffee and Ujarrás's colonial ruins"),
    "H": dict(local="Provincia de Heredia", known="'The City of Flowers', universities and Braulio Carrillo's forests", club="CS Herediano",
              person="Óscar Arias (Nobel Peace Prize 1987, born in Heredia)", park="Braulio Carrillo National Park", wildlife="La Selva's research forest (Sarapiquí)",
              coffee="The Café Britt farm and Heredia's coffee estates"),
    "G": dict(local="Provincia de Guanacaste", demonym="Guanacasteco", dish="Rosquillas and Guanacaste's corn dishes", festival="Annexation Day (25 July), with bullfights and marimbas",
              wonder="Rincón de la Vieja's volcano and the Pacific beaches", landmark="Tamarindo and Papagayo beaches", unesco="Área de Conservación Guanacaste",
              historic="Joined Costa Rica from Nicaragua in 1824", known="Beaches, cowboys (sabaneros) and the dry forest", park="Santa Rosa and Rincón de la Vieja National Parks",
              wildlife="Leatherback turtles at Playa Grande", coffee="Ecotourism on the Nicoya coast (a 'Blue Zone' of long lives)"),
    "P": dict(local="Provincia de Puntarenas", wonder="Corcovado National Park and Cocos Island", landmark="Manuel Antonio's beaches and Monteverde's cloud forest",
              unesco="Cocos Island National Park", known="Manuel Antonio, Monteverde, the Osa Peninsula and Cocos Island's hammerhead sharks",
              park="Corcovado, Manuel Antonio and Cocos Island", wildlife="Scarlet macaws on the Osa Peninsula and Cocos Island's hammerhead sharks",
              coffee="Monteverde's ecotourism and coffee", historic="The Diquís stone spheres (Palmar Sur), a World Heritage site"),
    "L": dict(local="Provincia de Limón", dialect="Limonese Creole (English-based), spoken by Afro-Costa Ricans", dish="Rice and beans in coconut milk, rondón stew",
              festival="The Limón Carnival (October)", wonder="Tortuguero's canals", landmark="Tortuguero and the Cahuita reef",
              historic="Jamaican workers came to build the railway (1870s) and stayed on the banana plantations", known="Bananas, Caribbean culture, Tortuguero and Puerto Viejo",
              company="Moín's container terminal and banana companies", park="Tortuguero and Cahuita National Parks", wildlife="Green turtles nesting at Tortuguero, and sloths",
              coffee="Ecotourism at Tortuguero and Puerto Viejo"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
