"""Belarus's 6 regions (voblasts) and Minsk City (Belarus_plan.md): the config for tools/build_country.py and the Learning
card facts. Card fact fields: see tools/at_facts.py; Belarus's own three: forest (forest or nature reserve), castle,
ww2 (World War II memorial). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/by/wiki/); facts not found are left out. Politics left out except the plain facts (the batch file).
Names: English, Belarusian and Russian (Cyrillic and Latin transliterations: Hrodna / Grodno, Homiel / Gomel...).
Populations: Belstat, 1 January 2026 (via Wikidata); the parts add up to the national total, 9,056,080.
Areas: the regions' articles. Games 5 and 6 use the coats of arms (official, all 7; the flags are on Commons too).
"""

A3, A2 = "BLR", "BY"
WINDOW = (19.0, 48.0, 37.0, 59.5)     # Belarus and its neighbours, with room for a tall phone screen
DETAIL = (23.1, 51.2, 32.8, 56.2)     # where the high-resolution shoreline (lakes and rivers) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Belstat, 1 January 2026 (via Wikidata)", "2026", 9056080
FLAGS, EMBLEMS = "coats", True
LANDLOCKED = True
CAP_LL = {"Brest": [23.686, 52.098], "Grodno": [23.830, 53.678], "Gomel": [30.984, 52.441], "Mogilev": [30.330, 53.900],
          "Vitebsk": [30.204, 55.190], "Minsk": [27.567, 53.902]}

K = "Region"


def P(name, be, ru, seat, pop, area, *names, capAlt=(), **kw):
    short = name.replace(" Region", "")
    return dict(name=name, names=[short, be, ru, be.replace(" вобласць", ""), ru.replace(" область", "")] + list(names), capital=seat,
                capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "HM": dict(name="Minsk City", names=["City of Minsk", "Minsk", "Мінск", "Минск", "Horad Minsk", "Gorod Minsk"], capital="Minsk",
               capAlt=["Мінск", "Минск"], pop=1995091, area=409, kind="Capital city", notTypo=["Minsk Region"]),
    "MI": dict(name="Minsk Region", names=["Мінская вобласць", "Минская область", "Minskaya voblasts", "Minsk Oblast", "Мінская", "Минская"],
               capital="Minsk", capNote="Minsk (its offices are in Minsk, which isn't part of the region)", pop=1454737, area=39854, kind=K,
               notTypo=["Minsk City"]),
    "BR": P("Brest Region", "Брэсцкая вобласць", "Брестская область", "Brest", 1290628, 32786, "Bresckaja voblasc", "Brest Oblast",
            capAlt=["Brest-Litovsk", "Брэст", "Брест"]),
    "HO": P("Gomel Region", "Гомельская вобласць", "Гомельская область", "Gomel", 1316666, 40372, "Homiel Region", "Homiel", "Homyel",
            "Gomel Oblast", capAlt=["Homiel", "Homyel", "Гомель"]),
    "HR": P("Grodno Region", "Гродзенская вобласць", "Гродненская область", "Grodno", 976218, 25127, "Hrodna Region", "Hrodna",
            "Grodno Oblast", capAlt=["Hrodna", "Гродна", "Гродно"]),
    "MA": P("Mogilev Region", "Магілёўская вобласць", "Могилёвская область", "Mogilev", 962053, 29068, "Mahilyow Region", "Mahilyow",
            "Mahilioŭ", "Mogilev Oblast", "Могилевская область", capAlt=["Mahilyow", "Mahilioŭ", "Магілёў", "Могилёв", "Могилев"]),
    "VI": P("Vitebsk Region", "Віцебская вобласць", "Витебская область", "Vitebsk", 1060687, 40051, "Viciebsk Region", "Viciebsk",
            "Vitsebsk", "Vitebsk Oblast", capAlt=["Viciebsk", "Vitsebsk", "Віцебск", "Витебск"]),
}

FACTS = {
    "HM": dict(local="Мінск (Minsk)", demonym="Minsker", dish="Draniki (potato pancakes)", drink="Kvass and Belarusian krambambula",
               festival="Minsk City Day and the Slavianski Bazaar's concerts", club="FC Dinamo Minsk", river="Svislach",
               landmark="Independence Avenue, the National Library and the Island of Tears", historic="Mensk, first mentioned in 1067",
               person="Victoria Azarenka (tennis player, born in Minsk)",
               known="The capital, rebuilt after 1944 in grand Stalinist style", company="MAZ (lorries) and MTZ (Belarus tractors)",
               ww2="The Belarusian Great Patriotic War Museum and Victory Square"),
    "MI": dict(local="Мінская вобласць (Minskaya voblasts)", river="Neman (rises here), Berezina and Viliya", high="Dzyarzhynskaya Hara (345 m), Belarus's highest point",
               wonder="Lake Narach, Belarus's largest lake", landmark="Nesvizh Castle and Mir Castle (just over the border)",
               unesco="Nesvizh Castle (the Radziwiłł residence) and the Struve Geodetic Arc (shared)", historic="The Radziwiłł lands of the Grand Duchy of Lithuania",
               known="Lake Narach, Nesvizh, the BelAZ giant dump trucks of Zhodino and the Soligorsk potash mines", company="BelAZ (mining trucks, Zhodino) and Belaruskali (potash, Soligorsk)",
               forest="Narachanski National Park and the Berezinsky Biosphere Reserve (part)", castle="Nesvizh Castle",
               ww2="Khatyn, the memorial to the villages burnt in the war"),
    "BR": dict(local="Брэсцкая вобласць (Brestskaya voblasts)", dialect="West Polesian, spoken in Polesia's villages", river="Bug (border) and Pripyat",
               wonder="Białowieża Forest", landmark="Brest Fortress", unesco="Białowieża Forest (shared with Poland) and the Struve Geodetic Arc (shared)",
               historic="Polesia, the land of marshes", person="Tadeusz Kościuszko (born near Kosava)",
               known="Brest Fortress, the Białowieża bison and the Polesian marshes", forest="Białowieża Forest, home of the European bison",
               castle="Kosava Palace and Ruzhany Palace", ww2="The Brest Fortress memorial (its defence in June 1941)",
               festival="Brest's 'Belaya Vezha' theatre festival"),
    "HO": dict(local="Гомельская вобласць (Homielskaya voblasts)", dialect="East Polesian", river="Dnieper, Sozh and Pripyat",
               wonder="Pripyatsky National Park", landmark="The Rumyantsev-Paskevich Palace, Gomel", historic="Polesia",
               known="Gomel, the Pripyat marshes and the Polesie State Radioecological Reserve, Chernobyl's Belarusian zone",
               company="Gomselmash (combine harvesters) and the Mozyr oil refinery", forest="Pripyatsky National Park ('the lungs of Europe')",
               castle="The Rumyantsev-Paskevich Palace and park, Gomel"),
    "HR": dict(local="Гродзенская вобласць (Hrodzienskaya voblasts)", dialect="Polish, spoken by the Polish minority (about a fifth of the region)",
               river="Neman", wonder="Augustów Canal (shared with Poland)", landmark="Mir Castle and Grodno's Old and New Castles",
               unesco="Mir Castle Complex", historic="Black Ruthenia, a heartland of the Grand Duchy of Lithuania",
               person="Eliza Orzeszkowa (writer, lived in Grodno)", known="Mir Castle, Grodno's old town and the Polish and Catholic heritage",
               forest="Augustów Forest and the Neman's woods", castle="Mir Castle and Lida Castle",
               festival="Grodno's Festival of National Cultures"),
    "MA": dict(local="Магілёўская вобласць (Mahilyowskaya voblasts)", river="Dnieper", landmark="Mogilev's town hall and Saint Nicholas Monastery",
               historic="The Dnieper towns of the Grand Duchy of Lithuania", known="Bobruisk's fortress, Mogilev on the Dnieper and the Buynichi Field",
               company="Belshina (tyres, Bobruisk) and MogilevLiftMash (lifts)", forest="The Berezina's woods", castle="Bobruisk Fortress",
               ww2="The Buynichi Field memorial, where Mogilev's defenders held out in July 1941"),
    "VI": dict(local="Віцебская вобласць (Viciebskaya voblasts)", river="Western Dvina (Daugava)", wonder="The Braslaw Lakes",
               landmark="Polotsk's Saint Sophia Cathedral and the Saviour-Euphrosyne Convent", historic="The Principality of Polotsk, one of the first East Slavic states",
               person="Marc Chagall (painter, born in Vitebsk)", known="Polotsk, the country's oldest town, Chagall's Vitebsk and the Slavianski Bazaar festival",
               festival="Slavianski Bazaar in Vitebsk", unesco="The Struve Geodetic Arc (shared)",
               forest="Braslaw Lakes National Park and the Berezinsky Biosphere Reserve (part)", castle="Polotsk's Upper Castle, with Saint Sophia Cathedral",
               ww2="The Three Bayonets memorial on Vitebsk's Victory Square"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
