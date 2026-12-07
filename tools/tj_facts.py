"""Tajikistan's 5 first-level units (Tajikistan_plan.md): the config for tools/build_country.py and the Learning card facts.
Sughd and Khatlon regions, the Gorno-Badakhshan Autonomous Region, Dushanbe (a circle) and the Districts of Republican
Subordination (a real unit, governed from Dushanbe, though not a region in name). The Vorukh enclave inside Kyrgyzstan is
part of Sughd, drawn.
Card fact fields: see tools/at_facts.py; Tajikistan's own three: peak (mountain, lake or road), ethnic (main group), dam
(river or dam). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/tj/wiki/); facts not
found are left out.
Shapes: Natural Earth's 5 (public domain; geoBoundaries' TJK ADM1 agrees). Natural Earth's Dushanbe is the city before its
2020 enlargement (a judgement call: kept; the population is the enlarged city's).
Names: English, with the other spellings; Tajik (Cyrillic) on the cards.
Populations: the State Statistical Committee's estimates for 1 January 2024 (via citypopulation.de; the 2020 census is
older); they add up to 10,288,300. Areas: measured from the shapes. No games 5 and 6 (no flags; one coat of arms on
Commons).
"""

A3, A2 = "TJK", "TJ"
WINDOW = (66.8, 36.3, 75.4, 41.3)     # Tajikistan and its neighbours, with room for a tall phone screen
DETAIL = (67.3, 36.6, 75.2, 41.1)     # where the high-resolution data was downloaded (lakes only: landlocked)
POP_SOURCE, POP_YEAR, TOTAL = "State Statistical Committee, estimates for 1 January 2024", "2024", 10288300
FLAGS = "no-flags"
CONT = "Asia"
LANDLOCKED = True
NE_FIX = {("TJ-X01~", "Tadzhikistan Territories"): "RA"}
ISLES = [("DU", (68.78, 38.56), 0.12)]   # a circle for Dushanbe
CAP_LL = {"Khujand": [69.622, 40.283], "Bokhtar": [68.780, 37.836], "Khorugh": [71.553, 37.490], "Dushanbe": [68.780, 38.560]}

K = "Region"


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    return dict(name=name, names=list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), local


_P = {
    "KT": P("Khatlon", "Bokhtar", 3697800, 24148, "Вилояти Хатлон", "Khatlon Region", "Khatlon Province", capAlt=["Qurghonteppa", "Kurgan-Tyube"]),
    "SU": P("Sughd", "Khujand", 2917300, 25846, "Вилояти Суғд", "Sughd Region", "Sughd Province", "Soghd", "Leninabad", capAlt=["Khujand", "Khodjent", "Leninabad"]),
    "RA": P("Districts of Republican Subordination", "Dushanbe", 2197000, 28561, "Ноҳияҳои тобеи ҷумҳурӣ", "Districts under Central Government Jurisdiction",
            "Republican Subordination", "DRS", "Karotegin", kind="Districts governed from the capital", notTypo=["Dushanbe"]),
    "DU": P("Dushanbe", "Dushanbe", 1242600, 136, "Душанбе", "Dushanbe city", kind="Capital city"),
    "GB": P("Gorno-Badakhshan", "Khorugh", 233600, 63549, "Вилояти Мухтори Кӯҳистони Бадахшон", "Gorno-Badakhshan Autonomous Region", "GBAO", "Badakhshan",
            "Kuhistoni Badakhshon", capAlt=["Khorog"], kind="Autonomous region"),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "DU": dict(demonym="Tajik", dialect="Tajik (a form of Persian); Russian widely used", dish="Qurutob (bread with yoghurt sauce), the national dish, and osh (plov)",
               drink="Green tea, served at a choyxona", club="Istiklol", landmark="The Ismoili Somoni monument and one of the world's tallest flagpoles",
               historic="The civil war of 1992–1997, after independence from the Soviet Union (1991)", known="Dushanbe, the capital, which grew from a Monday market village",
               ethnic="Tajiks"),
    "GB": dict(known="Khorugh and the Pamir mountains, nearly half the country's land", peak="The Pamir Highway and Ismoil Somoni Peak (7,495 m), the highest point",
               high="Ismoil Somoni Peak, 7,495 m", ethnic="Pamiris, Ismaili Muslims speaking Eastern Iranian languages", wonder="Lake Sarez, formed by a landslide in 1911",
               dam="The Panj, on the Afghan border", unesco="Tajik National Park (Mountains of the Pamirs)"),
    "SU": dict(known="Khujand, the second city, and the Fergana valley", peak="Iskanderkul, a mountain lake named after Alexander the Great",
               historic="Panjakent's Sogdian town and Sarazm (UNESCO, about 3500 BC)", unesco="Proto-urban site of Sarazm", ethnic="Tajiks, with many Uzbeks",
               dam="The Syr Darya and the Kayrakkum reservoir"),
    "KT": dict(known="Bokhtar and the cotton-growing south-west", dam="The Vakhsh and the Nurek Dam, one of the tallest in the world", ethnic="Tajiks, with Uzbeks",
               historic="Ajina Tepa, a Buddhist monastery with a 12-m reclining Buddha"),
    "RA": dict(known="The valleys around Dushanbe, from Hisor to Rasht", dam="The Rogun Dam on the Vakhsh, being built to be the world's tallest",
               historic="Hisor Fortress", peak="The Fann Mountains and the Varzob gorge", ethnic="Tajiks"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Tajik"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
