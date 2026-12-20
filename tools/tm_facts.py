"""Turkmenistan's 5 regions and Ashgabat (Turkmenistan_plan.md): the config for tools/build_country.py and the Learning card
facts. Arkadag (a new city, Ahal's seat from 20 December 2022, a "city of national importance" by a 2023 law) isn't a part
of its own: it is a city of Ahal province (Wikipedia, "Arkadag" and "Regions of Turkmenistan"), and the 2022 census counts
it inside Ahal (567 people); a line on Ahal's card. (OpenStreetMap has had an outline for it since 2026, relation 15654588,
but it stays inside Ahal, checked 2026-12-20: see jobs/v26_v33_decisions.md.)
Card fact fields: see tools/at_facts.py; Turkmenistan's own three: desert (desert or crater), silk (ancient Silk Road city),
horse (horse, carpet or gas). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/tm/wiki/); facts not found are left out.
Shapes: OpenStreetMap's admin level 4 (osm/admin4.geojson, ODbL: credited), the 6; fitted to Natural Earth's outline (FILL_A3).
Names: English, with the Turkmen (Latin) spellings; Turkmen on the cards.
Populations: the State Committee for Statistics, the 2022 census (via citypopulation.de; its figures are doubted by outside
observers, some of whom think the real population is much lower); they add up to 7,057,841. Areas: measured from the shapes.
No games 5 and 6 (no flags; Ashgabat's coat of arms only).
"""

A3, A2 = "TKM", "TM"
WINDOW = (51.8, 34.8, 67.0, 43.2)     # Turkmenistan and its neighbours, with room for a tall phone screen
DETAIL = (52.4, 35.1, 66.7, 42.8)     # where the high-resolution shoreline (the Caspian) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "State Committee for Statistics, 2022 census (its figures are doubted)", "2022", 7057841
FLAGS = "no-flags"
CONT = "Asia"
FILL_A3 = True
CARVE = True    # (OpenStreetMap's Ahal covers Ashgabat)
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"TM-{c}"] for c in ["A", "B", "D", "L", "M", "S"]})
ISLES = [("S", (58.38, 37.95), 0.25, 0.2)]   # a circle for Ashgabat
CAP_LL = {"Ashgabat": [58.383, 37.950], "Arkadag": [58.100, 37.900], "Balkanabat": [54.367, 39.517], "Daşoguz": [59.967, 41.833], "Türkmenabat": [63.583, 39.083],
          "Mary": [61.833, 37.600]}

K = "Region"
_ASCII = str.maketrans("äçňöşüýžÄÇŇÖŞÜÝŽ", "acnosuyzACNOSUYZ")


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    nm = [n for n in dict.fromkeys([name.translate(_ASCII), f"{name} Region", f"{name} Province", f"{name} welaýaty"] + list(names)) if n != name]
    cap = [c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat]
    return dict(name=name, names=nm, capital=seat, capAlt=cap, pop=pop, area=area, **{"kind": K, **kw}), local


_P = {
    "M": P("Mary", "Mary", 1613386, 87049, "Mary welaýaty", capAlt=["Merv"]),
    "D": P("Daşoguz", "Daşoguz", 1550354, 73547, "Daşoguz welaýaty", "Dashoguz", "Dasoguz", "Dashhowuz", capAlt=["Dashoguz", "Dashhowuz"]),
    "L": P("Lebap", "Türkmenabat", 1447298, 93774, "Lebap welaýaty", capAlt=["Turkmenabat", "Chardzhou"]),
    "S": P("Ashgabat", "Ashgabat", 1030063, 979, "Aşgabat", "Aşgabat", "Ashkhabad", capAlt=["Aşgabat", "Ashkhabad"], kind="Capital city"),
    "A": P("Ahal", "Arkadag", 886845, 97496, "Ahal welaýaty", "Akhal", capAlt=["Arkadag şäheri"]),
    "B": P("Balkan", "Balkanabat", 529895, 154681, "Balkan welaýaty", capAlt=["Nebit Dag"]),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "S": dict(demonym="Turkmen", dialect="Turkmen; Russian widely understood", dish="Plov (palaw) and dograma (bread, meat and onion soup)", drink="Green tea and chal (fermented camel's milk)",
              club="FC Ahal and Altyn Asyr", landmark="The white marble city: the Neutrality Monument and the Independence Monument", historic="Rebuilt after the 1948 earthquake, which destroyed the city",
              known="Ashgabat, the capital, with the most white marble buildings in the world (Guinness record)", silk="Nisa, the early Parthian capital, now inside the city (UNESCO)",
              horse="The Akhal-Teke horse, on the national emblem", unesco="Parthian Fortresses of Nisa"),
    "A": dict(known="The Kopet Dag foothills and Arkadag, the new city that became Ahal's seat in 2022",
              desert="The Darvaza gas crater (\"Door to Hell\"), burning since 1971", horse="The Akhal-Teke horse, bred in the Ahal oasis", wonder="The Kow Ata underground lake"),
    "M": dict(known="Mary and the Murghab oasis", silk="Ancient Merv, one of the largest cities in the world in the 12th century (UNESCO)", unesco="State Historical and Cultural Park \"Ancient Merv\"",
              horse="The Galkynysh gas field, one of the largest in the world", desert="The Karakum desert"),
    "D": dict(known="Daşoguz and the north, by the Amu Darya delta", silk="Kunya-Urgench, the old capital of Khwarezm (UNESCO)", unesco="Kunya-Urgench"),
    "L": dict(known="Türkmenabat and the Amu Darya valley", river="The Amu Darya", wonder="The Köýtendag mountains and their dinosaur footprints, near the highest point",
              high="Aýrybaba, 3,139 m"),
    "B": dict(known="Balkanabat, Turkmenbashi port and the Caspian coast", horse="Oil and gas of the Caspian shore", desert="The Yangykala canyon",
              historic="Dehistan, a medieval town on the Silk Road"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Turkmen"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
