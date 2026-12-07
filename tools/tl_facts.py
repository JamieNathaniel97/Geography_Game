"""Timor-Leste's 14 municipalities (Timor-Leste_plan.md): the config for tools/build_country.py and the Learning card facts.
The 12 mainland municipalities, Oecusse (the Special Administrative Region, an exclave in Indonesian West Timor: drawn
where it is, no inset) and Atauro (a municipality since 1 January 2022, out of Dili: an island oval).
Card fact fields: see tools/at_facts.py; Timor-Leste's own three: isle (island, reef or mountain), history (Portuguese or
resistance history), coffee (coffee or oil). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/tl/wiki/); facts not found are left out.
Shapes: OpenStreetMap's admin level 4 (osm/admin4.geojson, ODbL: credited), the 14; fitted to Natural Earth's outline (FILL_A3).
Names: English (the Portuguese spellings), with the Tetum ones; Tetum on the cards.
Populations: the National Institute of Statistics, the 2022 census (final, via citypopulation.de); they add up to 1,341,737.
Areas: the same source. No games 5 and 6 (no flags).
"""

A3, A2 = "TLS", "TL"
WINDOW = (123.9, -9.6, 127.5, -7.9)   # Timor-Leste, Oecusse and Atauro, with room for a tall phone screen
DETAIL = (124.0, -9.55, 127.4, -8.05) # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "National Institute of Statistics, 2022 census", "2022", 1341737
FLAGS = "no-flags"
CONT = "Asia"
FILL_A3 = True
SHAPES = dict(file="osm/admin4.geojson", name="name", groups={
    "AL": ["Aileu"], "AN": ["Ainaru"], "AT": ["Ataúru"], "BA": ["Baukau"], "BO": ["Bobonaru"], "CO": ["Kova Lima"], "DI": ["Dili"], "ER": ["Ermera"],
    "LA": ["Lautém"], "LI": ["Likisá"], "MT": ["Manatutu"], "MF": ["Manufahi"], "OE": ["Oe-Cusse Ambeno"], "VI": ["Vikeke"]})
ISLES = [("AT", (125.60, -8.24), 0.17, 0.12)]   # Atauro
CAP_LL = {"Aileu": [125.567, -8.728], "Ainaro": [125.507, -8.992], "Vila Maumeta": [125.607, -8.217], "Baucau": [126.457, -8.466], "Maliana": [125.219, -8.992],
          "Suai": [125.256, -9.313], "Dili": [125.579, -8.556], "Gleno": [125.437, -8.724], "Lospalos": [127.002, -8.519], "Liquiçá": [125.342, -8.588],
          "Manatuto": [126.010, -8.511], "Same": [125.649, -9.000], "Pante Macassar": [124.367, -9.200], "Viqueque": [126.367, -8.867]}

K = "Municipality"
_ASCII = str.maketrans("áéíóúçÁ", "aeioucA")


def P(name, seat, pop, area, tetum, *names, capAlt=(), **kw):
    plain = name.translate(_ASCII)
    nm = [n for n in dict.fromkeys([plain, tetum, f"{name} Municipality", f"Município de {name}"] + list(names)) if n != name]
    cap = [c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat]
    return dict(name=name, names=nm, capital=seat, capAlt=cap, pop=pop, area=area, **{"kind": K, **kw}), tetum


_P = {
    "DI": P("Dili", "Dili", 324738, 228, "Dili", "Díli", capAlt=["Díli"]),
    "ER": P("Ermera", "Gleno", 137750, 759, "Ermera"),
    "BA": P("Baucau", "Baucau", 134878, 1494, "Baukau", capAlt=["Baukau"]),
    "BO": P("Bobonaro", "Maliana", 106639, 1374, "Bobonaru"),
    "LI": P("Liquiçá", "Liquiçá", 83658, 562, "Likisá", capAlt=["Likisá"]),
    "OE": P("Oecusse", "Pante Macassar", 80685, 817, "Oekusi", "Oecussi", "Oe-Cusse Ambeno", "Oecusse-Ambeno", "RAEOA", "Oekusi-Ambenu",
            capAlt=["Pante Makassar", "Oecusse"], kind="Special administrative region"),
    "VI": P("Viqueque", "Viqueque", 80176, 1888, "Vikeke", capAlt=["Vikeke"]),
    "CO": P("Cova Lima", "Suai", 73933, 1207, "Kova Lima", "Covalima"),
    "AN": P("Ainaro", "Ainaro", 73115, 802, "Ainaru", capAlt=["Ainaru"]),
    "LA": P("Lautém", "Lospalos", 70022, 1817, "Lautein", capAlt=["Los Palos"]),
    "MF": P("Manufahi", "Same", 60665, 1338, "Manufahi"),
    "AL": P("Aileu", "Aileu", 54324, 735, "Aileu"),
    "MT": P("Manatuto", "Manatuto", 50859, 1787, "Manatutu", capAlt=["Manatutu"]),
    "AT": P("Atauro", "Vila Maumeta", 10295, 141, "Ataúru", "Ataúro", "Atauro Island", capAlt=["Maumeta", "Vila"]),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "DI": dict(demonym="Timorese", dialect="Tetum and Portuguese (both official); Indonesian and English widely used", dish="Ikan sabuko (grilled fish) and batar da'an (corn and beans)",
               drink="Timorese coffee and tua mutin (palm wine)", landmark="The Cristo Rei of Dili, a 27-m statue on a cape east of the city",
               history="The Santa Cruz massacre (1991), filmed and seen around the world", known="Dili, the capital and port",
               historic="Independence restored on 20 May 2002, after the UN-run vote of 1999", coffee="The oil and gas fund's offices, which pay most of the state budget"),
    "LA": dict(known="Lospalos and the far east", isle="Jaco Island, sacred and uninhabited, in the Nino Konis Santana National Park",
               wonder="The Nino Konis Santana National Park, with coral reefs and Lake Ira Lalaro"),
    "AT": dict(known="Atauro island, north of Dili", isle="Atauro's reefs, among the most biodiverse in the world (a 2016 survey)",
               history="A Portuguese place of exile, then a prison island under Indonesian rule"),
    "ER": dict(known="Ermera and Gleno in the western highlands", coffee="Ermera's arabica coffee, Timor-Leste's main export crop"),
    "AN": dict(known="Ainaro and Maubisse in the mountains", isle="Mount Ramelau (Tatamailau, 2,986 m), the highest point, with a statue of the Virgin",
               high="Mount Ramelau (Tatamailau), 2,986 m", coffee="Maubisse's coffee estates"),
    "BA": dict(known="Baucau, the second city", history="Baucau's Portuguese colonial market and the old airport", isle="The Baucau springs and beaches"),
    "OE": dict(known="Pante Macassar and the Oecusse exclave, surrounded by Indonesian West Timor",
               history="Lifau, where the Portuguese first landed in 1515", coffee="The ZEESM special economic zone"),
    "VI": dict(known="Viqueque and the south coast", coffee="The south coast's oil and gas plans (the Tasi Mane project)"),
    "MF": dict(known="Same and the south coast", history="Dom Boaventura's revolt against the Portuguese (1912)"),
    "BO": dict(known="Maliana and the border with Indonesia", history="Balibo, where five foreign journalists were killed in 1975"),
    "LI": dict(known="Liquiçá on the north coast", history="The Liquiçá church massacre (April 1999)"),
    "CO": dict(known="Suai and the south-west", coffee="The Suai supply base for the Tasi Mane project"),
    "MT": dict(known="Manatuto and the salt pans of the north coast", history="The birthplace of Xanana Gusmão (Laleia)"),
    "AL": dict(known="Aileu, in the hills south of Dili", history="A FALINTIL base in the resistance"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Tetum"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
