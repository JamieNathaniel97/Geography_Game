"""Namibia's 14 regions (Namibia_plan.md): the config for tools/build_country.py and the Learning card facts. Kavango was split
into Kavango East and West in 2013, when Caprivi was renamed Zambezi; Walvis Bay is part of Erongo.
Card fact fields: see tools/at_facts.py; Namibia's own three: desert (desert or canyon), ethnic (main ethnic group), mining
(diamonds, uranium or other mining). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/na/wiki/); facts not found are left out.
Shapes: OpenStreetMap's 14 (osm/admin4.geojson, fetched at build time; ODbL: credited): geoBoundaries' NAM ADM1 turned out to
have the old single Kavango (and Angola's Cunene), and Natural Earth's has 13; fitted to Natural Earth's outline (FILL_A3).
Names: English, with Afrikaans and local names on the cards where found.
Populations and areas: the Namibia Statistics Agency, the 2023 census (the regions' table in "Regions of Namibia"); they add
up to the national total, 3,022,401. No games 5 and 6 (the regions have no flags).
"""

A3, A2 = "NAM", "NA"
WINDOW = (9.5, -31.5, 27.5, -15.0)    # Namibia and its neighbours, with room for a tall phone screen
DETAIL = (11.7, -29.0, 25.3, -16.9)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Namibia Statistics Agency, 2023 census", "2023", 3022401
FLAGS = "no-flags"
FILL_A3 = True
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"NA-{c}"] for c in
              ["CA", "ER", "HA", "KA", "KE", "KH", "KU", "KW", "OD", "OH", "ON", "OS", "OT", "OW"]})
CAP_LL = {"Swakopmund": [14.527, -22.678], "Mariental": [17.956, -24.633], "Rundu": [19.767, -17.917], "Nkurenkuru": [18.600, -17.617],
          "Windhoek": [17.084, -22.560], "Opuwo": [13.840, -18.061], "Eenhana": [16.333, -17.467], "Gobabis": [18.967, -22.450], "Outapi": [14.983, -17.500],
          "Oshakati": [15.700, -17.783], "Omuthiya": [16.583, -18.367], "Otjiwarongo": [16.650, -20.467], "Katima Mulilo": [24.267, -17.500], "Keetmanshoop": [18.133, -26.583]}

K = "Region"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Region"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "KH": P("Khomas", "Windhoek", 494605, 36964),
    "ER": P("Erongo", "Swakopmund", 240206, 63539),
    "HA": P("Hardap", "Mariental", 106680, 109781),
    "KE": P("Kavango East", "Rundu", 218421, 23988, "Kavango-East", "Kawango-Oos", notTypo=["Kavango West"]),
    "KW": P("Kavango West", "Nkurenkuru", 123266, 24591, "Kavango-West", "Kawango-Wes", notTypo=["Kavango East"]),
    "KU": P("Kunene", "Opuwo", 120762, 115260),
    "OW": P("Ohangwena", "Eenhana", 337729, 10706),
    "OH": P("Omaheke", "Gobabis", 102881, 84981),
    "OS": P("Omusati", "Outapi", 316671, 26551, capAlt=["Uutapi"]),
    "ON": P("Oshana", "Oshakati", 230801, 8647),
    "OT": P("Oshikoto", "Omuthiya", 257302, 38685),
    "OD": P("Otjozondjupa", "Otjiwarongo", 220811, 105460),
    "CA": P("Zambezi", "Katima Mulilo", 142373, 14785, "Caprivi", "Caprivi Strip", "Sambesi"),
    "KA": P("ǁKaras", "Keetmanshoop", 109893, 161514, "Karas", "Kharas", "ǁKharas", "IIKaras"),
}

FACTS = {
    "KH": dict(local="Khomas", demonym="Namibian", dish="Kapana (street-grilled beef) and potjiekos", drink="Windhoek Lager and Tafel",
               festival="Windhoek Karneval and the Oktoberfest", club="African Stars and Black Africa", landmark="The Christuskirche and the Independence Memorial Museum",
               historic="Windhoek, the German colonial capital from 1890", known="Windhoek, the capital in the central highlands", company="Namibia Breweries and NamPower",
               desert="The Khomas Hochland", ethnic="Every group: Ovambo, Damara, Herero and others"),
    "ER": dict(local="Erongo", wonder="The Namib's dunes at Swakopmund and Walvis Bay's flamingos", landmark="Swakopmund's German buildings, Spitzkoppe and the Brandberg", known="Swakopmund, Walvis Bay's port and the Namib",
               company="Port of Walvis Bay and the Rössing and Husab uranium mines", desert="The Namib and Spitzkoppe", ethnic="Damara and Herero", mining="Uranium (Rössing, Husab)",
               high="Königstein on the Brandberg (2,573 m), Namibia's highest"),
    "HA": dict(local="Hardap", wonder="Sossusvlei's red dunes and Deadvlei", unesco="Namib Sand Sea", known="Sossusvlei (its western part), Mariental and the Hardap dam",
               desert="The Namib Sand Sea at Sossusvlei and the Kalahari's edge", ethnic="Nama"),
    "KA": dict(local="ǁKaras", wonder="Fish River Canyon, Africa's largest canyon", landmark="Kolmanskop, a diamond ghost town buried in sand", known="Fish River Canyon, Lüderitz and the diamond coast",
               desert="Fish River Canyon and the Sperrgebiet", ethnic="Nama", mining="Diamonds (Sperrgebiet, Oranjemund) and zinc (Skorpion)"),
    "KU": dict(local="Kunene", unesco="Twyfelfontein, a site of rock engravings", wonder="The Skeleton Coast and Epupa Falls", known="The Himba, the Skeleton Coast and desert elephants",
               desert="The Skeleton Coast and Damaraland", ethnic="Himba, Herero and Damara"),
    "OD": dict(local="Otjozondjupa", wonder="The Waterberg Plateau", historic="The Battle of Waterberg (1904) and the Herero genocide", known="Otjiwarongo, the Waterberg and cattle ranches",
               desert="The Kalahari's western edge", ethnic="Herero and San"),
    "OH": dict(local="Omaheke", known="Gobabis, cattle and the Kalahari to Botswana", desert="The Kalahari", ethnic="Herero, Tswana and San"),
    "OT": dict(local="Oshikoto", wonder="Etosha's eastern part and Lake Otjikoto", unesco="", known="Tsumeb's copper, Etosha's Namutoni gate and Lake Otjikoto",
               desert="The Etosha Pan's eastern shore", ethnic="Ovambo (Ndonga)", mining="Copper and germanium (Tsumeb) and gold (Otjikoto)"),
    "ON": dict(local="Oshana", known="Oshakati and Ondangwa, the busy north, and the Etosha Pan's edge", desert="The Cuvelai floodplains (oshanas)", ethnic="Ovambo"),
    "OW": dict(local="Ohangwena", known="Eenhana and the Angolan border; the most densely settled rural region", desert="The Cuvelai floodplains", ethnic="Ovambo (Kwanyama)"),
    "OS": dict(local="Omusati", known="Outapi, the Ruacana falls and the Ombalantu baobab", landmark="The Ombalantu baobab, a 'church' in a tree", desert="The Cuvelai floodplains", ethnic="Ovambo"),
    "KE": dict(local="Kavango-Oos", river="Okavango", known="Rundu, on the Okavango river opposite Angola; split from Kavango in 2013", desert="The Kalahari woodlands", ethnic="Kavango peoples"),
    "KW": dict(local="Kavango-Wes", river="Okavango", known="Nkurenkuru, one of the oldest towns, on the Okavango; split from Kavango in 2013", desert="The Kalahari woodlands", ethnic="Kavango peoples"),
    "CA": dict(local="Sambesi", river="Zambezi and Chobe", wonder="Bwabwata and Nkasa Rupara national parks", known="The Caprivi Strip (renamed Zambezi in 2013), between four countries",
               ethnic="Lozi (Masubia, Mafwe)", historic="Its secessionist uprising of 1999"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
