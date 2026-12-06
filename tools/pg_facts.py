"""Papua New Guinea's 20 provinces, Bougainville and the National Capital District (Papua_New_Guinea_plan.md): the config for
tools/build_country.py and the Learning card facts. 22 parts (Hela and Jiwaka since 2012). Bougainville (its 2019
referendum voted 97.7% for independence; talks go on) is a part, with a plain line on its card. The window takes in the
island provinces (Manus, New Ireland, East and West New Britain, Milne Bay).
Card fact fields: see tools/at_facts.py; Papua New Guinea's own three: lang (languages: the main ones there), ww2 (World
War II site), wildlife (wildlife or reef). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/pg/wiki/); facts not found are left out.
Shapes: geoBoundaries PNG ADM1 (CC BY 3.0 IGO, the NSO and OCHA: credited), the 22; fitted to Natural Earth's outline (FILL_A3).
Names: English and Tok Pisin (Wikidata's).
Populations and areas: the 2011 census, the last with every province published (the provinces' table in "Provinces of
Papua New Guinea"); they add up to 7,265,067 (the published national total is 7,275,324). Games 5 and 6 use the flags (all
22 on Commons).
"""
import json as _json, pathlib as _pl

A3, A2 = "PNG", "PG"
WINDOW = (137.5, -14.0, 161.0, 0.5)   # Papua New Guinea, its islands and the neighbours, with room for a tall phone screen
DETAIL = (140.8, -11.7, 159.6, -0.8)  # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "NSO, 2011 census", "2011", 7265067
FLAGS = "flags"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/PNG_ADM1.geojson", name="shapeISO", groups={
    "NSB": ["PG-NSB"], "CPM": ["PG-CPM"], "CPK": ["PG-CPK"], "EBR": ["PG-EBR"], "ESW": ["PG-ESW"], "EHG": ["PG-EHG"], "EPW": ["PG-EPW"], "GPK": ["PG-GPK"],
    "HLA": ["PG-HLA*"], "JWK": ["PG-JWK*"], "MPM": ["PG-MPM"], "MRL": ["PG-MRL"], "MBA": ["PG-MBA"], "MPL": ["PG-MPL"], "NCD": ["PG-NCD"], "NIK": ["PG-NIK"],
    "NPP": ["PG-NPP"], "SHM": ["PG-SHM"], "WBK": ["PG-WBK"], "SAN": ["PG-SAN"], "WPD": ["PG-WPD"], "WHM": ["PG-WHM"]})
CAP_LL = {"Port Moresby": [147.180, -9.443], "Kundiawa": [144.965, -6.023], "Goroka": [145.388, -6.083], "Kokopo": [152.267, -4.350], "Wewak": [143.633, -3.550],
          "Wabag": [143.717, -5.483], "Kerema": [145.767, -7.967], "Tari": [142.950, -5.850], "Banz": [144.617, -5.783], "Madang": [145.783, -5.217],
          "Lorengau": [147.267, -2.033], "Alotau": [150.450, -10.317], "Lae": [146.983, -6.733], "Kavieng": [150.800, -2.567], "Popondetta": [148.233, -8.767],
          "Mendi": [143.650, -6.150], "Kimbe": [150.150, -5.550], "Vanimo": [141.300, -2.683], "Mount Hagen": [144.233, -5.867], "Daru": [143.200, -9.067],
          "Buka": [154.667, -5.433]}

K = "Province"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Province"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "NCD": dict(name="National Capital District", names=["NCD", "Port Moresby", "Pot Mosbi"], capital="Port Moresby", capAlt=["Pot Mosbi"], pop=364125, area=240,
                kind="National Capital District", notTypo=["Central"]),
    "CPM": P("Central", "Port Moresby", 269756, 29998, capNote="Port Moresby (in the National Capital District, a separate part)", notTypo=["National Capital District"]),
    "CPK": P("Chimbu", "Kundiawa", 376473, 6112, "Simbu"),
    "EHG": P("Eastern Highlands", "Goroka", 579825, 11157, "Isten Hailans"),
    "EBR": P("East New Britain", "Kokopo", 328369, 15274, notTypo=["West New Britain"]),
    "ESW": P("East Sepik", "Wewak", 450530, 43426, "Is Sepik", notTypo=["West Sepik"]),
    "EPW": P("Enga", "Wabag", 432045, 11704),
    "GPK": P("Gulf", "Kerema", 158194, 34472),
    "HLA": P("Hela", "Tari", 249449, 10498),
    "JWK": P("Jiwaka", "Banz", 343987, 4798, capAlt=["Minj"]),
    "MPM": P("Madang", "Madang", 493906, 28886),
    "MRL": P("Manus", "Lorengau", 50231, 2000),
    "MBA": P("Milne Bay", "Alotau", 276512, 14345),
    "MPL": P("Morobe", "Lae", 674810, 33705),
    "NIK": P("New Ireland", "Kavieng", 194067, 9557, "Niu Ailan"),
    "NPP": P("Oro", "Popondetta", 186309, 22735, "Northern", "Northern Province", "Oro (Northern)"),
    "SHM": P("Southern Highlands", "Mendi", 510245, 15089, "Sauten Hailans", notTypo=["Western Highlands"]),
    "WHM": P("Western", "Daru", 201351, 98189, "Fly", "Western (Fly)", "Fly River"),
    "WPD": P("Western Highlands", "Mount Hagen", 362850, 4299, notTypo=["Southern Highlands"]),
    "WBK": P("West New Britain", "Kimbe", 264264, 20387, notTypo=["East New Britain"]),
    "SAN": P("West Sepik", "Vanimo", 248411, 35820, "Sandaun", "Sandaun Province", notTypo=["East Sepik"]),
    "NSB": dict(name="Bougainville", names=["Autonomous Region of Bougainville", "North Solomons", "Bogenvil", "AROB"], capital="Buka", capAlt=["Arawa"],
                pop=249358, area=9384, kind="Autonomous region"),
}
PARTS["CPM"]["capital"] = ""

FACTS = {
    "NCD": dict(local="Pot Mosbi", demonym="Papua New Guinean", dish="Mumu (food cooked on hot stones in an earth oven) and sago", drink="Coffee and SP lager",
                festival="The Hiri Moale festival, remembering the trading canoe voyages", club="Hekari United", landmark="Parliament House (built like a haus tambaran) and the National Museum",
                historic="Port Moresby, named in 1873; capital at independence (1975)", known="The capital, on Fairfax Harbour, and its stilt villages (Hanuabada)",
                company="Oil Search (Santos), Bank South Pacific and Air Niugini", lang="Tok Pisin, Hiri Motu and English", ww2="Bomana War Cemetery, for the Kokoda campaign",
                wildlife="The Port Moresby Nature Park's birds-of-paradise"),
    "CPM": dict(known="The coast round the capital, the Kokoda Track's start and Varirata National Park", lang="Motu, Mekeo and Koiari", ww2="The Kokoda Track (1942), from Owers' Corner to Kokoda",
                wildlife="Varirata National Park's birds-of-paradise", wonder="The Owen Stanley Range"),
    "MPL": dict(known="Lae, the second city and industrial port, and the Huon Peninsula", city="Lae", company="Port of Lae", lang="Yabem, Kâte and over 100 others",
                ww2="Lae and Salamaua, Japanese bases recaptured in 1943", wildlife="Tree kangaroos of the Huon Peninsula (YUS conservation area)", wonder="The Wau and Bulolo goldfields"),
    "EHG": dict(known="Goroka, its coffee and the Goroka Show", festival="The Goroka Show, a gathering of highland 'sing-sing' groups (September)", lang="Kamano-Kafe, Gimi and others",
                ww2="The Kainantu airstrip", wildlife="Mount Gahavisuka's birds-of-paradise", drink="Eastern Highlands Arabica coffee"),
    "WPD": dict(known="Mount Hagen, the highlands' market town, and its show", festival="The Mount Hagen Show (August)", lang="Melpa (Medlpa)", wildlife="Birds-of-paradise in the Kubor and Hagen ranges",
                drink="Western Highlands coffee and tea"),
    "SHM": dict(known="Mendi and the Southern Highlands' gas fields", company="The PNG LNG project's gas fields (shared with Hela)", lang="Huli, Kewa and Imbonggu", wildlife="Lake Kutubu's endemic fish"),
    "HLA": dict(known="Tari and the Huli wigmen, and the PNG LNG gas fields", company="ExxonMobil's PNG LNG Hides gas field", lang="Huli", wildlife="Ambua's birds-of-paradise",
                festival="The Huli wigmen's sing-sings"),
    "EPW": dict(known="Wabag, the Porgera gold mine and the Enga Show", company="Porgera gold mine", lang="Enga", festival="The Enga Cultural Show", wildlife="The highland forests' parrots"),
    "CPK": dict(high="Mount Wilhelm (4,509 m), PNG's highest", known="Mount Wilhelm, Kundiawa and the Chimbu (Simbu) people", lang="Kuman", wildlife="Mount Wilhelm's alpine grasslands"),
    "JWK": dict(known="One of the newest provinces (2012, from Western Highlands), tea and coffee", lang="Melpa and Wahgi", drink="Wahgi valley tea"),
    "MPM": dict(known="Madang's lagoons, diving and the Ramu valley's sugar", lang="Over 170 languages, the most of any province", ww2="Madang's wartime wrecks, now dive sites",
                wildlife="Madang's reefs and lagoons", company="Ramu Nickel mine and Ramu Sugar"),
    "ESW": dict(river="Sepik", known="The Sepik river's villages, carvings and haus tambaran spirit houses", lang="Sepik languages (Iatmul, Boiken...)", ww2="Wewak, where the Japanese 18th Army surrendered (1945)",
                wildlife="The Sepik's crocodiles", festival="The Crocodile Festival at Ambunti"),
    "SAN": dict(known="Vanimo, surf and the Indonesian border", lang="Over 50 languages", ww2="Aitape's wartime airfields", wildlife="Tree kangaroos of the Torricelli range"),
    "WHM": dict(river="Fly", known="The Fly river, the Ok Tedi mine and the Torres Strait at Daru", company="Ok Tedi copper and gold mine", lang="Kiwai, Gogodala and others",
                wildlife="Tonda wildlife area's wallabies"),
    "GPK": dict(known="Kerema, the Purari delta and sago", lang="Toaripi and others", wildlife="The Purari delta's mangroves"),
    "NPP": dict(known="Popondetta, the Kokoda Track's northern end and Mount Lamington", lang="Orokaiva", ww2="Kokoda, Buna and Gona (1942-1943)", wildlife="Queen Alexandra's birdwing, the world's largest butterfly"),
    "MBA": dict(known="Alotau, the Trobriand Islands and the Kula ring of shell trading", lang="Kilivila (Trobriands), Dobu and others", ww2="The Battle of Milne Bay (1942), the first land defeat of Japan",
                wildlife="Milne Bay's reefs and dugongs", festival="The Kenu and Kundu canoe festival"),
    "EBR": dict(known="Rabaul, buried by the 1994 volcano, and Kokopo", lang="Kuanua (Tolai)", ww2="Rabaul, Japan's main South Pacific base, with tunnels and wrecks",
                wildlife="Rabaul's volcanoes and the Duke of York Islands' reefs", festival="The Warwagira festival and Tolai dukduk masks"),
    "WBK": dict(known="Kimbe Bay's reefs and palm oil", lang="Nakanai and others", ww2="Cape Gloucester (1943)", wildlife="Kimbe Bay, one of the world's richest coral reefs", company="New Britain Palm Oil"),
    "NIK": dict(known="Kavieng, surf, and malagan carvings", lang="Tigak, Notsi and others", ww2="Kavieng's Japanese base", wildlife="Shark-calling at Kontu and the reefs", festival="Malagan memorial carvings"),
    "MRL": dict(known="Lorengau, the Admiralty Islands and Australia's former detention centre", lang="Titan and others", ww2="Lombrum, a big US naval base (1944)", wildlife="The Manus green tree snail"),
    "NSB": dict(local="Bogenvil", known="Buka and Arawa, the Panguna copper mine and the 2019 vote for independence (97.7%)", lang="Nasioi, Halia and Tok Pisin",
                ww2="Admiral Yamamoto's crash site near Buin (1943)", wildlife="Bougainville's forests and reefs", historic="The civil war (1988-1998) over the Panguna mine"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
