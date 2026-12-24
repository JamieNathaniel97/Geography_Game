"""Kiribati's 3 island groups (Kiribati_plan.md): the config for tools/build_country.py and the Learning card facts.
The Gilbert Islands (with Banaba), the Phoenix Islands and the Line Islands, across 4,000 km and the 180th meridian (the map
runs from 169°E to about 210°E, centred on 189.5°E); each group gets ovals. (geoBoundaries draws only Kanton of the Phoenix
group and only the northern Line Islands; tools/ki_groups.py adds the uninhabited others from the coastline file, GSHHG,
as the user asked on 2026-12-20: the Phoenix group's oval is wider, and the Line group has two more, round Malden and
Starbuck and round Vostok, Caroline and Flint.)
Card fact fields: see tools/at_facts.py; the batch's three for every small Pacific state: reef (atoll, lagoon or reef), history
(World War II or nuclear history, or an ancient site), life (island life or the threat from the sea). Written from general
knowledge and the downloaded Wikipedia articles (tools/downloads/ki/wiki/); facts not found are left out.
Shapes: geoBoundaries KIR ADM1 (from OpenStreetMap: ODbL, credited), joined across the 180th meridian by tools/ki_groups.py
(Banaba moved to the Gilberts, as the census counts it). Natural Earth has 2.
Names: English, with the Gilbertese.
Populations: the National Statistics Office, the 2020 census (7 November; via citypopulation.de), by island, summed by group
(Gilberts with Banaba 108,145; Phoenix 41, on Kanton; Line 11,252); they add up to 119,438, the census total. Areas: the same
source (hectares, as km²). No games 5 and 6 (no flags).
"""

A3, A2 = "KIR", "KI"
WINDOW = (168.5, -12.5, 211.5, 6.5)
DETAIL = (169.0, -12.0, 211.0, 5.5)
POP_SOURCE, POP_YEAR, TOTAL = "National Statistics Office, 2020 census", "2020", 119438
FLAGS = "no-flags"
CONT = "Oceania"
FILL_A3 = False
NO_GREY = True
DETAIL_LAND = "parts"   # (the shoreline file stops at 180°)
SHAPES = dict(file="groups.geojson", name="name", groups={"G": ["Gilbert Islands"], "P": ["Phoenix Islands"], "L": ["Line Islands"]})
# one tap shape round each island group (build_country.isle_hull); boxes split the Gilberts from Banaba, and the Line Islands
# into north (Teraina, Tabuaeran, Kiritimati), central (Malden, Starbuck) and south (Vostok, Caroline, Flint)
ISLES = [("G", "hull", None, (171.5, -3.5, 177.5, 4.5)), ("G", "hull", None, (169.0, -1.5, 170.0, -0.3)), ("P", "hull"),
         ("L", "hull", None, (199.0, 0.0, 204.0, 5.0)), ("L", "hull", None, (203.0, -6.5, 206.0, -3.0)), ("L", "hull", None, (206.0, -12.0, 211.0, -9.0))]
CAP_LL = {"South Tarawa": [173.015, 1.330], "Kanton": [188.290, -2.810], "London": [202.530, 1.985]}

K = "Island group"


def P(name, seat, pop, area, *names, capAlt=(), kind=K, **kw):
    return dict(name=name, names=list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, kind=kind, **kw)


PARTS = {
    "G": P("Gilbert Islands", "South Tarawa", 108145, 285.5, "Gilberts", "Gilbert Group", "Tungaru", capAlt=["Tarawa", "Bairiki"], kind="Island group (the capital)"),
    "L": P("Line Islands", "London", 11252, 497.4, "Line Group", capAlt=["Kiritimati", "Christmas Island"]),
    "P": P("Phoenix Islands", "Kanton", 41, 27.6, "Phoenix Group", capAlt=["Canton"]),
}

FACTS = {
    "G": dict(demonym="I-Kiribati", dialect="Gilbertese (Kiribati) and English", dish="Te bua toro (fish) and babai (giant swamp taro)", drink="Te karewe (coconut sap toddy)",
              landmark="The Maneaba ni Maungatabu (parliament) at Ambo", historic="The Gilbert Islands, independent from Britain in 1979", known="South Tarawa, the capital, and Betio, among the most crowded places in the Pacific",
              history="The Battle of Tarawa (November 1943)", life="Most land is under 2 m above the sea: Kiribati bought land in Fiji in 2014 as a safeguard", reef="Banaba, a raised coral island stripped by phosphate mining"),
    "L": dict(known="Kiritimati (Christmas Island), the largest coral atoll in the world by land area", history="British and US nuclear tests near Kiritimati and Malden (1957–62)",
              reef="Kiritimati's lagoon and its seabird colonies", life="The first inhabited place to see each new day (UTC+14)"),
    "P": dict(known="Kanton, the only inhabited Phoenix island", reef="The Phoenix Islands Protected Area (UNESCO), among the largest marine reserves", unesco="Phoenix Islands Protected Area",
              history="Nikumaroro, where Amelia Earhart may have died (1937)"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
