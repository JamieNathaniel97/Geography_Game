"""Montenegro's 25 municipalities (Montenegro_plan.md): the config for tools/build_country.py and the Learning card facts.
Podgorica (the capital city), Cetinje (the Old Royal Capital) and 23 municipalities, the newest Petnjica (2013), Gusinje
(2014), Tuzi (2018) and Zeta (2022): as OpenStreetMap draws them (25).
Card fact fields: see tools/at_facts.py; Montenegro's own three: nature (bay, mountain or lake), monastery (monastery or old
town), beach (beach or coast). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/me/wiki/);
facts not found are left out.
Shapes: OpenStreetMap's admin level 6 (osm/admin6.geojson, ODbL: credited), the 25; fitted to Natural Earth's outline (FILL_A3).
Names: Montenegrin in Latin script, with the Cyrillic (both accepted); Cyrillic on the cards.
Populations: the Statistical Office (Monstat), the 2023 census (31 October; via citypopulation.de); they add up to 623,633,
the census total. Areas: measured from the shapes. Games 5 and 6 use the 25 municipal coats of arms (all on Commons).
"""

A3, A2 = "MNE", "ME"
WINDOW = (18.3, 41.75, 20.45, 43.65)  # Montenegro and its neighbours, with room for a tall phone screen
DETAIL = (18.4, 41.82, 20.4, 43.6)    # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Monstat, 2023 census", "2023", 623633
FLAGS, EMBLEMS = "coats", True
FILL_A3 = True
SHAPES = dict(file="osm/admin6.geojson", name="ISO3166-2", groups={f"{i:02d}": [f"ME-{i:02d}"] for i in range(1, 26)})
CAP_LL = {"Andrijevica": [19.792, 42.734], "Bar": [19.100, 42.093], "Berane": [19.871, 42.843], "Bijelo Polje": [19.748, 43.038], "Budva": [18.840, 42.287],
          "Cetinje": [18.914, 42.390], "Danilovgrad": [19.103, 42.554], "Herceg Novi": [18.538, 42.453], "Kolašin": [19.517, 42.823], "Kotor": [18.771, 42.424],
          "Mojkovac": [19.583, 42.960], "Nikšić": [18.944, 42.773], "Plav": [19.945, 42.597], "Pljevlja": [19.358, 43.357], "Plužine": [18.840, 43.153],
          "Podgorica": [19.263, 42.441], "Rožaje": [20.166, 42.840], "Šavnik": [19.097, 42.956], "Tivat": [18.696, 42.436], "Ulcinj": [19.224, 41.929],
          "Žabljak": [19.123, 43.155], "Gusinje": [19.834, 42.562], "Petnjica": [19.965, 42.909], "Tuzi": [19.332, 42.366], "Golubovci": [19.229, 42.335]}

K = "Municipality"
_ASCII = str.maketrans("čćđšžČĆĐŠŽ", "ccdszCCDSZ")


def P(name, seat, pop, area, cyr, *names, capAlt=(), **kw):
    nm = [n for n in dict.fromkeys([name.translate(_ASCII), cyr, f"{name} Municipality", f"Opština {name}"] + list(names)) if n != name]
    cap = [c for c in dict.fromkeys([seat.translate(_ASCII)] + list(capAlt)) if c != seat]
    return dict(name=name, names=nm, capital=seat, capAlt=cap, pop=pop, area=area, **{"kind": K, **kw}), cyr


_P = {
    "16": P("Podgorica", "Podgorica", 179505, 993, "Подгорица", "Glavni grad Podgorica", "Titograd", capAlt=["Подгорица"], kind="Capital city"),
    "12": P("Nikšić", "Nikšić", 65705, 2137, "Никшић", capAlt=["Никшић"]),
    "02": P("Bar", "Bar", 45812, 506, "Бар"),
    "04": P("Bijelo Polje", "Bijelo Polje", 38662, 921, "Бијело Поље"),
    "08": P("Herceg Novi", "Herceg Novi", 30824, 233, "Херцег Нови"),
    "05": P("Budva", "Budva", 27445, 122, "Будва"),
    "03": P("Berane", "Berane", 24645, 499, "Беране"),
    "14": P("Pljevlja", "Pljevlja", 24134, 1340, "Пљевља"),
    "17": P("Rožaje", "Rožaje", 23184, 430, "Рожаје"),
    "10": P("Kotor", "Kotor", 22746, 336, "Котор"),
    "20": P("Ulcinj", "Ulcinj", 20507, 259, "Улцињ", "Ulqin", capAlt=["Ulqin"]),
    "07": P("Danilovgrad", "Danilovgrad", 18617, 426, "Даниловград"),
    "19": P("Tivat", "Tivat", 16338, 46, "Тиват"),
    "25": P("Zeta", "Golubovci", 16071, 151, "Зета"),
    "06": P("Cetinje", "Cetinje", 14494, 898, "Цетиње", "Prijestolnica Cetinje", "Old Royal Capital Cetinje", kind="Old Royal Capital"),
    "24": P("Tuzi", "Tuzi", 12979, 244, "Тузи", "Tuz", capAlt=["Tuz"]),
    "13": P("Plav", "Plav", 9050, 328, "Плав", "Plavë"),
    "11": P("Mojkovac", "Mojkovac", 6728, 359, "Мојковац"),
    "09": P("Kolašin", "Kolašin", 6700, 906, "Колашин"),
    "23": P("Petnjica", "Petnjica", 4957, 176, "Петњица"),
    "22": P("Gusinje", "Gusinje", 3933, 159, "Гусиње", "Gucia"),
    "01": P("Andrijevica", "Andrijevica", 3910, 331, "Андријевица"),
    "21": P("Žabljak", "Žabljak", 2941, 447, "Жабљак"),
    "15": P("Plužine", "Plužine", 2177, 849, "Плужине"),
    "18": P("Šavnik", "Šavnik", 1569, 556, "Шавник"),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "16": dict(demonym="Montenegrin", dialect="Montenegrin (Shtokavian), with Serbian, Bosnian and Albanian", dish="Kačamak (cornmeal with cheese) and Njeguški pršut (smoked ham)",
               drink="Vranac red wine and lozovača (grape brandy)", club="FK Budućnost Podgorica", landmark="The Millennium Bridge and the Cathedral of the Resurrection of Christ",
               historic="Independence by referendum in 2006, from the union with Serbia", known="Podgorica, the capital (Titograd 1946–1992)",
               nature="Lake Skadar, the largest lake in the Balkans, shared with Albania", company="Elektroprivreda Crne Gore"),
    "10": dict(known="Kotor and its fortified old town", nature="The Bay of Kotor, 'Europe's southernmost fjord'", unesco="Natural and Culturo-Historical Region of Kotor",
               monastery="Kotor's old town walls climbing to the fortress of St John", festival="The Kotor Carnival"),
    "05": dict(known="Budva, the resort capital of the coast", beach="Sveti Stefan, the island village, and the Budva Riviera", monastery="Budva's walled old town"),
    "06": dict(known="Cetinje, the old royal capital", monastery="Cetinje Monastery, with relics of St Peter of Cetinje", historic="Lovćen and the Njegoš Mausoleum"),
    "07": dict(known="Danilovgrad and the Bjelopavlići plain", monastery="Ostrog Monastery, built into a cliff, the most visited pilgrimage site"),
    "21": dict(known="Žabljak, the highest town in the Balkans", nature="Durmitor National Park and the Black Lake (UNESCO)", unesco="Durmitor National Park",
               high="Bobotov Kuk, 2,523 m, the highest peak inside Montenegro", wonder="The Tara River Canyon, Europe's deepest"),
    "11": dict(known="Mojkovac and the Tara valley", nature="The Tara and the Biogradska Gora primeval forest"),
    "09": dict(known="Kolašin, the mountain resort", nature="Biogradska Gora National Park"),
    "20": dict(known="Ulcinj, the Albanian-majority town at the south end of the coast", beach="Velika Plaža, 13 km of sand, and Ada Bojana",
               monastery="Ulcinj's old town, once a pirate port"),
    "02": dict(known="Bar, Montenegro's main port", beach="The Bar Riviera", monastery="Stari Bar, the ruined old town", wonder="The 2,000-year-old olive tree at Mirovica"),
    "08": dict(known="Herceg Novi at the mouth of the Bay of Kotor", monastery="Savina Monastery", festival="The Mimosa Festival"),
    "19": dict(known="Tivat and Porto Montenegro marina", company="Tivat Airport and the Porto Montenegro marina"),
    "12": dict(known="Nikšić, the second city", drink="Nikšićko beer", monastery="The Roman bridge and Bedem fortress"),
    "13": dict(known="Plav and its lake below the Prokletije", nature="Lake Plav and the Prokletije mountains"),
    "22": dict(known="Gusinje, in the Prokletije", nature="The Grlja springs and the Ali Pasha springs"),
    "14": dict(known="Pljevlja, the mining town of the north", monastery="The Holy Trinity Monastery and the Hussein Pasha Mosque"),
    "04": dict(known="Bijelo Polje on the Lim", monastery="The Church of St Peter, where the Miroslav Gospel was written (12th century)"),
    "03": dict(known="Berane on the Lim", monastery="Đurđevi Stupovi Monastery (1213)"),
    "17": dict(known="Rožaje, the Bosniak-majority town of the north-east", nature="The Hajla mountain"),
    "15": dict(known="Plužine and Lake Piva", nature="Lake Piva and the Piva canyon", monastery="Piva Monastery, moved stone by stone for the dam"),
    "18": dict(known="Šavnik, the least populated municipality", nature="The Drobnjak highlands"),
    "25": dict(known="Golubovci and the Zeta plain, the newest municipality (2022)"),
    "24": dict(known="Tuzi, the Albanian-majority municipality east of Podgorica (2018)"),
    "23": dict(known="Petnjica, a municipality since 2013"),
    "01": dict(known="Andrijevica and the Komovi mountains"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Montenegrin (Cyrillic)"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
