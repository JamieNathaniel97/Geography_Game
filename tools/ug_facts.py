"""Uganda's 4 regions (Uganda_plan.md): the config for tools/build_country.py and the Learning card facts. Decided by the
user on 2026-12-02: Central, Eastern, Northern and Western, dissolved from the districts (the districts themselves may be
a second set later, not now). Each card names the region's traditional kingdoms.
Card fact fields: see tools/at_facts.py; Uganda's own three: kingdom (traditional kingdom), wildlife (gorillas, the Nile,
lakes), ethnic (main ethnic group). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/ug/wiki/); facts not found are left out.
Shapes: geoBoundaries UGA ADM2 (public domain: its 151 counties of 2006; the regions haven't changed), each placed in the
region whose outline in geoBoundaries' UGA ADM1 (OpenStreetMap-derived, used only for that lookup) holds its centre;
written to tools/downloads/ug/adm2_regions.geojson on first use, then dissolved (SHAPES).
Populations and areas: UBOS, the 2014 census (the regions' table in "Regions of Uganda"); they add up to the national total,
34,634,650. (The 2024 census's regional figures weren't in the downloads.) No games 5 and 6 (the regions have no symbols).
"""
import pathlib as _pl

A3, A2 = "UGA", "UG"
WINDOW = (26.5, -5.5, 38.0, 7.5)      # Uganda and its neighbours, with room for a tall phone screen
DETAIL = (29.5, -1.5, 35.0, 4.3)      # where the high-resolution shoreline (Lakes Victoria, Albert, Kyoga...) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "UBOS, 2014 census", "2014", 34634650
LANDLOCKED = True
FLAGS = "no-flags"
CAP_LL = {"Kampala": [32.582, 0.347], "Mbale": [34.175, 1.081], "Gulu": [32.299, 2.777], "Mbarara": [30.658, -0.607]}

_f = _pl.Path(__file__).resolve().parent / "downloads" / "ug" / "adm2_regions.geojson"
if not _f.exists():
    import geopandas as _gpd
    _a2 = _gpd.read_file(_f.parent / "geoboundaries" / "UGA_ADM2.geojson")
    _a1 = _gpd.read_file(_f.parent / "geoboundaries" / "UGA_ADM1.geojson")
    _a2["region"] = [next((r.shapeName for r in _a1.itertuples() if r.geometry.contains(g.representative_point())),
                          min(_a1.itertuples(), key=lambda r: r.geometry.distance(g)).shapeName) for g in _a2.geometry]
    _a2[["shapeName", "region", "geometry"]].to_file(_f, driver="GeoJSON")

SHAPES = dict(file="adm2_regions.geojson", name="region", groups={
    "C": ["Central Region"], "E": ["Eastern Region"], "N": ["Northern Region"], "W": ["Western Region"]})

K = "Region"


def P(name, seat, pop, area, *names, **kw):
    short = name.replace(" Region", "")
    return dict(name=name, names=[short, f"{short} Uganda"] + list(names), capital=seat, pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "C": P("Central Region", "Kampala", 9529227, 61403, "Buganda"),
    "E": P("Eastern Region", "Mbale", 9042422, 39479),
    "N": P("Northern Region", "Gulu", 7188139, 85392),
    "W": P("Western Region", "Mbarara", 8874862, 55277),
}

FACTS = {
    "C": dict(local="Central Region (Buganda)", demonym="Muganda (plural Baganda)", dialect="Luganda, Uganda's most spoken language",
              dish="Matooke (steamed green bananas) with groundnut sauce, and the Rolex (a chapati egg roll)", drink="Waragi (banana or millet gin) and Nile Special beer",
              festival="The Kabaka's coronation anniversary and the Kampala City Festival", club="KCCA FC and Express FC", river="Lake Victoria and the Victoria Nile",
              landmark="The Kasubi Tombs, the Kabaka's palace (Lubiri) and the Gaddafi Mosque", unesco="Tombs of Buganda Kings at Kasubi",
              historic="The Kingdom of Buganda, whose name Uganda takes", known="Kampala, the capital on its seven hills, Entebbe's airport and Lake Victoria's islands",
              company="MTN Uganda and Stanbic Bank", kingdom="Buganda, under its Kabaka",
              wildlife="Lake Victoria and the Ssese Islands, and the Mabamba shoebill swamp", ethnic="Baganda"),
    "E": dict(local="Eastern Region", dialect="Lusoga, Lugisu, Ateso and others", high="Mount Elgon's Wagagai peak (4,321 m) on the Kenyan border",
              wonder="Mount Elgon and Sipi Falls", landmark="The Source of the Nile at Jinja and Sipi Falls", historic="Jinja, where the Nile leaves Lake Victoria",
              known="The Source of the Nile, white-water rafting at Jinja and Mount Elgon's coffee", drink="Bugisu Arabica coffee from Mount Elgon",
              kingdom="Busoga, under its Kyabazinga", wildlife="The Nile's source and Mount Elgon National Park", ethnic="Basoga, Bagisu and Iteso", city="Jinja"),
    "N": dict(local="Northern Region", dialect="Acholi, Lango, Lugbara, Karimojong and others", wonder="Murchison Falls and Kidepo Valley National Parks",
              landmark="Murchison Falls, where the Nile forces through a 7 m gap", historic="The Lord's Resistance Army war (1987-2006)",
              known="Murchison Falls, Kidepo's wildlife, the Karamoja herders and Gulu", kingdom="The Acholi chiefdoms (Ker Kwaro Acholi) and the Alur kingdom",
              wildlife="Murchison Falls' Nile crocodiles and Kidepo Valley's lions", ethnic="Acholi, Langi, Lugbara and Karimojong"),
    "W": dict(local="Western Region", dialect="Runyankole, Rukiga, Runyoro and Rutooro", high="Mount Stanley's Margherita Peak (5,109 m), Africa's third highest, in the Rwenzori",
              wonder="Bwindi Impenetrable Forest and the Rwenzori, the 'Mountains of the Moon'", unesco="Bwindi Impenetrable National Park and Rwenzori Mountains National Park",
              landmark="Queen Elizabeth National Park's tree-climbing lions and Lake Bunyonyi", historic="The kingdoms of Bunyoro-Kitara, Tooro and Ankole",
              known="Mountain gorillas, the Rwenzori, Queen Elizabeth National Park and the cattle of Ankole", dish="Ankole's long-horned cattle and their ghee",
              kingdom="Bunyoro-Kitara and Tooro (and Ankole, not restored)", wildlife="Mountain gorillas in Bwindi and chimpanzees in Kibale", ethnic="Banyankole, Bakiga, Banyoro and Batooro",
              city="Mbarara"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
