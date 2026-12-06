"""Equatorial Guinea's 8 provinces (Equatorial_Guinea_plan.md): the config for tools/build_country.py and the Learning card
facts. Djibloho (since 2017) holds Ciudad de la Paz, the capital being moved there from Malabo (on Bioko), as the world map
already says. Annobón, 600 km to the south-west, is moved closer in a framed inset (as Costa Rica's Cocos Island).
Card fact fields: see tools/at_facts.py; Equatorial Guinea's own three: island (island or volcano), ethnic (main ethnic
group), trade (oil or other trade). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/gq/wiki/); facts not found are left out.
Shapes: OpenStreetMap's 8 (osm/admin4.geojson, ODbL: credited; geoBoundaries and Natural Earth have 7, before Djibloho);
fitted to Natural Earth's outline (FILL_A3). Natural Earth lacks Corisco and the Elobeys (Litoral's islands; the detail
level's shoreline has them): a tappable oval round them (ISLES).
Names: Spanish, with and without accents, and English.
Populations: INEGE, the 2015 census (the provinces table in "Provinces of Equatorial Guinea"; 1,225,377 in all). Djibloho
was cut from Wele-Nzas after it and has no official figure: about 2,000 (Le Monde, 2022), its own year; Wele-Nzas keeps its
2015 figure (TOTAL_TOL). Areas: the same table. No games 5 and 6 (only the Insular Region's coat of arms is on Commons).
"""

A3, A2 = "GNQ", "GQ"
WINDOW = (6.8, -0.4, 12.3, 4.3)       # the mainland, Bioko and the Annobón inset, with room for a tall phone screen
DETAIL = (8.3, 0.8, 11.5, 3.9)        # where the high-resolution shoreline was downloaded (Annobón's own window too)
POP_SOURCE, POP_YEAR, TOTAL = "INEGE, 2015 census (Djibloho: Le Monde, 2022)", "2015", 1225377
TOTAL_TOL = 2000
FLAGS = "no-flags"
FILL_A3 = True
ISLES = [("LI", (9.40, 0.95), 0.16, 0.11)]   # Corisco and the Elobeys
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"GQ-{c}"] for c in ["AN", "BN", "BS", "CS", "DJ", "KN", "LI", "WN"]})
INSETS = [dict(codes=["AN"], box=(5.55, -1.52, 5.70, -1.35), scale=3, to=(7.7, 0.4), part_box=True, pad=0.15)]
CAP_LL = {"San Antonio de Palé": [5.632, -1.407], "Malabo": [8.783, 3.750], "Luba": [8.555, 3.457], "Evinayong": [10.567, 1.433], "Ebibeyin": [11.335, 2.152],
          "Bata": [9.767, 1.863], "Mongomo": [11.317, 1.627], "Ciudad de la Paz": [10.817, 1.600]}

K = "Province"
_ASCII = str.maketrans("óé", "oe")


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Province", f"Provincia de {name}"] + list(names)) if n != name], capital=seat,
                capAlt=[c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "BN": P("Bioko Norte", "Malabo", 300374, 776, "North Bioko", "Bioko North", capAlt=["Rebola"], notTypo=["Bioko Sur"]),
    "BS": P("Bioko Sur", "Luba", 34674, 1241, "South Bioko", "Bioko South", notTypo=["Bioko Norte"]),
    "AN": P("Annobón", "San Antonio de Palé", 5314, 17, "Pagalu", capAlt=["Palé", "San Antonio de Pale"]),
    "LI": P("Litoral", "Bata", 367348, 6666, "Coastal"),
    "CS": P("Centro Sur", "Evinayong", 141986, 9931, "Centre South", "Center South"),
    "KN": P("Kié-Ntem", "Ebibeyin", 183664, 3943, "Kie Ntem", capAlt=["Ebebiyín", "Ebebiyin"]),
    "WN": P("Wele-Nzas", "Mongomo", 192017, 5026, "Wele Nzas"),
    "DJ": P("Djibloho", "Ciudad de la Paz", 2000, 453, capAlt=["Oyala"], popYear="2022"),
}

FACTS = {
    "BN": dict(demonym="Equatoguinean", dialect="Spanish, French and Portuguese (official); Fang, Bubi and Pichinglis (the island's creole)",
               dish="Pepesup (pepper soup) and fish with cassava", drink="Malamba (sugar-cane drink) and palm wine", landmark="Santa Isabel Cathedral and the colonial old town of Malabo",
               historic="Port Clarence, founded by the British in 1827, later Santa Isabel, now Malabo", known="Malabo, the capital until the move to Ciudad de la Paz",
               high="Pico Basilé (3,011 m), the country's highest", island="Bioko, a volcanic island in the Gulf of Guinea", ethnic="Bubi and Fang",
               trade="Liquefied natural gas from Punta Europa"),
    "BS": dict(wonder="The Gran Caldera de Luba and its rare monkeys", island="Bioko's wild south, where turtles nest on the beaches of Ureca", known="Luba and the Moka highlands",
               ethnic="Bubi"),
    "AN": dict(island="Annobón, a volcanic island 600 km to the south-west", known="San Antonio de Palé and the island's crater lake",
               ethnic="Annobonese, who speak Fa d'Ambô, a Portuguese creole", historic="Portuguese until 1778, then Spanish"),
    "LI": dict(known="Bata, the biggest city", island="Corisco and the Elobey islands", ethnic="Fang and Ndowe", trade="Bata's port, shipping timber"),
    "CS": dict(wonder="Monte Alén National Park", known="Evinayong and the forests of Monte Alén", ethnic="Fang"),
    "KN": dict(known="Ebibeyin, where the borders with Cameroon and Gabon meet", ethnic="Fang", trade="Cross-border trade at Ebibeyin, and cocoa"),
    "WN": dict(known="Mongomo and Añisok", landmark="Mongomo's Basilica of the Immaculate Conception", person="Teodoro Obiang Nguema, president since 1979, born near Mongomo",
               ethnic="Fang (the Esangui clan)"),
    "DJ": dict(known="Ciudad de la Paz, the new capital being built in the forest", ethnic="Fang"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
