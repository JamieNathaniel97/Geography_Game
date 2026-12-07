"""North Korea's 9 provinces and 4 special cities (North_Korea_plan.md): the config for tools/build_country.py and the
Learning card facts. Pyongyang (directly governed), Rason, Nampo and Kaesong (special cities), as OpenStreetMap draws them
(13; Kaesong's status has changed more than once since 2003: built as drawn, recorded). Facts only, from reliable sources;
one of the most closed countries in the world.
Card fact fields: see tools/at_facts.py; North Korea's own three: scenery (mountain or scenery), site (historic site),
industry (industry or port). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/kp/wiki/);
facts not found are left out.
Shapes: OpenStreetMap's admin level 4 (osm/admin4.geojson, ODbL: credited), the 13; fitted to Natural Earth's outline (FILL_A3).
Names: English (McCune-Reischauer and the plain spellings); Korean (Hangul) on the cards.
Populations: the 2008 census, taken with the UN Population Fund (the latest; as listed in "Provinces of North Korea" and on
Wikidata). It counted Rason, Nampo and Kaesong inside North Hamgyong, South Pyongan and North Hwanghae: taken out of them
here. They add up to 23,349,859 (the census total, 24,052,231, also counts 702,372 people in military camps). Boundaries
have changed since 2008 (Pyongyang lost its southern counties in 2010; Nampo gained counties), so the figures follow the
2008 units. Areas: measured from the shapes. No games 5 and 6 (no flags).
"""

A3, A2 = "PRK", "KP"
WINDOW = (123.6, 37.4, 131.0, 43.2)   # North Korea and its neighbours, with room for a tall phone screen
DETAIL = (124.1, 37.6, 130.8, 43.05)  # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "2008 census (with the UN Population Fund)", "2008", 23349859
FLAGS = "no-flags"
CONT = "Asia"
FILL_A3 = True
CARVE = True
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"KP-{c}"] for c in ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "13", "14", "15"]})
CAP_LL = {"Pyongyang": [125.754, 39.034], "Pyongsong": [125.864, 39.247], "Sinuiju": [124.398, 40.100], "Kanggye": [126.600, 40.967], "Haeju": [125.715, 38.040],
          "Sariwon": [125.756, 38.508], "Wonsan": [127.443, 39.153], "Hamhung": [127.536, 39.918], "Chongjin": [129.776, 41.796], "Hyesan": [128.178, 41.401],
          "Rason": [130.300, 42.250], "Nampo": [125.408, 38.738], "Kaesong": [126.554, 37.971]}

K = "Province"


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    return dict(name=name, names=list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), local


_P = {
    "02": P("South Pyongan", "Pyongsong", 3684881, 12583, "평안남도", "South P'yŏngan", "South Pyongan Province", "Pyongannam-do", capAlt=["P'yŏngsŏng"], notTypo=["North Pyongan"]),
    "01": P("Pyongyang", "Pyongyang", 3255288, 1845, "평양시", "P'yŏngyang", "Pyongyang Directly Governed City", capAlt=["P'yŏngyang"], kind="Directly governed city"),
    "05": P("South Hwanghae", "Haeju", 2310485, 13383, "황해남도", "South Hwanghae Province", "Hwanghaenam-do", notTypo=["North Hwanghae"]),
    "03": P("North Pyongan", "Sinuiju", 2728662, 16784, "평안북도", "North P'yŏngan", "North Pyongan Province", "Pyonganbuk-do", capAlt=["Sinŭiju"], notTypo=["South Pyongan"]),
    "08": P("South Hamgyong", "Hamhung", 3066013, 24196, "함경남도", "South Hamgyŏng", "South Hamgyong Province", "Hamgyongnam-do", capAlt=["Hamhŭng"], notTypo=["North Hamgyong"]),
    "09": P("North Hamgyong", "Chongjin", 2130408, 21575, "함경북도", "North Hamgyŏng", "North Hamgyong Province", "Hamgyongbuk-do", capAlt=["Ch'ŏngjin"], notTypo=["South Hamgyong"]),
    "06": P("North Hwanghae", "Sariwon", 1805232, 9012, "황해북도", "North Hwanghae Province", "Hwanghaebuk-do", capAlt=["Sariwŏn"], notTypo=["South Hwanghae"]),
    "07": P("Kangwon", "Wonsan", 1477582, 14243, "강원도", "Kangwŏn", "Kangwon Province", capAlt=["Wŏnsan"]),
    "04": P("Chagang", "Kanggye", 1299830, 17157, "자강도", "Jagang", "Chagang Province"),
    "10": P("Ryanggang", "Hyesan", 719269, 13918, "량강도", "Ryanggang Province", "Yanggang"),
    "14": P("Nampo", "Nampo", 366815, 3195, "남포시", "Namp'o", "Nampo Special City", capAlt=["Namp'o"], kind="Special city"),
    "15": P("Kaesong", "Kaesong", 308440, 1329, "개성시", "Kaesŏng", "Kaesong Special City", capAlt=["Kaesŏng"], kind="Special city"),
    "13": P("Rason", "Rason", 196954, 2077, "라선시", "Rasŏn", "Rason Special City", "Rajin-Sonbong", capAlt=["Rajin"], kind="Special city"),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "01": dict(demonym="North Korean", dialect="Korean (the Pyongyang standard, Munhwaŏ)", dish="Pyongyang naengmyeon (cold buckwheat noodles)", drink="Taedonggang beer and soju",
               club="April 25 Sports Club", landmark="The Juche Tower and the Ryugyong Hotel's 105-storey pyramid", industry="The capital's showcase factories and the Taedong river port",
               historic="Capital since 1948; Kim Il Sung's and Kim Jong Il's bodies lie in the Kumsusan Palace", known="Pyongyang, the capital, open only to approved residents",
               festival="The Arirang Mass Games at the May Day Stadium (until 2013, revived 2018)", site="The Koguryo tombs near Pyongyang (UNESCO)", unesco="Complex of Koguryo Tombs"),
    "10": dict(known="Hyesan and the high plateau on the Chinese border", scenery="Mount Paektu (2,744 m), the highest point, with its crater lake, Heaven Lake",
               high="Mount Paektu, 2,744 m", historic="Paektu, the Kim family's claimed sacred birthplace"),
    "07": dict(known="Wonsan and the east coast", scenery="Mount Kumgang (the Diamond Mountains)", industry="The Wonsan-Kalma beach resort, opened in 2025"),
    "15": dict(known="Kaesong, capital of the Koryo kingdom (918–1392), by the border with the South",
               site="Kaesong's Koryo monuments (UNESCO)", unesco="Historic Monuments and Sites in Kaesong", industry="The Kaesong Industrial Region, run with the South until 2016"),
    "03": dict(known="Sinuiju, across the Yalu from Dandong in China", industry="The Yalu bridge, the main trade route with China", scenery="Mount Myohyang and its Pohyon Temple"),
    "08": dict(known="Hamhung, the second-largest city, and the chemical industry", industry="The Hungnam chemical works"),
    "09": dict(known="Chongjin, the steel and port city of the north-east", industry="The Kim Chaek steelworks", scenery="Mount Chilbo"),
    "13": dict(known="Rason, the special economic zone on the Russian and Chinese borders", industry="Rajin port, leased in part to China and Russia"),
    "14": dict(known="Nampo, Pyongyang's port on the Yellow Sea", industry="The West Sea Barrage across the Taedong estuary (1986)"),
    "02": dict(known="Pyongsong and the plains north of Pyongyang", industry="The Sunchon chemical and cement works"),
    "04": dict(known="Kanggye and the mountainous north, home of the arms industry", scenery="The Rangrim mountains"),
    "05": dict(known="Haeju and the rice plains of the west", site="Haeju's old town and the Suyang mountain fortress"),
    "06": dict(known="Sariwon and the farming plains south of Pyongyang", site="The Jongbang mountain fortress and Songbul Temple"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Korean"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
