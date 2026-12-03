"""Tunisia's 24 governorates (wilayat) (Tunisia_plan.md): the config for tools/build_country.py and the Learning card
facts. Card fact fields: see tools/at_facts.py; Tunisia's own three: zone (coast, interior or Sahara), site (Carthage,
Roman or Islamic site), olive (olive oil or dates). The local name is the Arabic name (Wikidata), on the card; Arabic-
derived and French spellings both count. Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/tn/wiki/); facts not found are left out.
Shapes: OpenStreetMap's 24 governorates (tools/downloads/tn/osm/admin4.geojson; ODbL: "© OpenStreetMap contributors" on
the map): Natural Earth has 23 (Ariana inside Tunis). Cut to Natural Earth's outline (CLIP_A3) and carved (CARVE) as
Kazakhstan's.
Populations: the 2024 census (INS; via City Population, tools/downloads/tn/stat/); they add up to the national total,
11,972,169. Areas: the governorates' articles. No games 5 and 6 (no governorate flags).
"""

A3, A2 = "TUN", "TN"
CONT = "Africa"
WINDOW = (3.0, 27.0, 16.5, 41.0)      # Tunisia, the Mediterranean and its neighbours, with room for a tall phone screen
DETAIL = (7.5, 30.2, 11.6, 37.6)      # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INS, 2024 census", "2024", 11972169
FLAGS = "no-flags"
CLIP_A3 = True
CARVE = True
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"TN-{c}"] for c in (
    "11", "12", "13", "14", "21", "22", "23", "31", "32", "33", "34", "41", "42", "43", "51", "52", "53", "61", "71", "72", "73", "81", "82", "83")})
CAP_LL = {"Tunis": [10.181, 36.806], "Ariana": [10.193, 36.862], "Ben Arous": [10.228, 36.754], "Manouba": [10.097, 36.808], "Nabeul": [10.735, 36.451],
          "Zaghouan": [10.143, 36.403], "Bizerte": [9.873, 37.274], "Béja": [9.182, 36.725], "Jendouba": [8.780, 36.501], "El Kef": [8.705, 36.182],
          "Siliana": [9.370, 36.085], "Kairouan": [10.096, 35.678], "Kasserine": [8.836, 35.168], "Sidi Bouzid": [9.485, 35.038], "Sousse": [10.637, 35.825],
          "Monastir": [10.826, 35.778], "Mahdia": [11.063, 35.505], "Sfax": [10.760, 34.740], "Gafsa": [8.784, 34.425], "Tozeur": [8.134, 33.920],
          "Kebili": [8.969, 33.705], "Gabès": [10.098, 33.882], "Medenine": [10.505, 33.355], "Tataouine": [10.452, 32.930]}

K = "Governorate"


def P(short, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=short, names=[f"{short} Governorate", f"Gouvernorat de {short}", f"Wilayat {short}"] + list(names), capital=cap, capAlt=list(capAlt),
                pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "11": P("Tunis", "Tunis", 1075306, 346),
    "12": P("Ariana", "Ariana", 668552, 482, "Aryanah", capAlt=["Aryanah"]),
    "13": P("Ben Arous", "Ben Arous", 722828, 761),
    "14": P("Manouba", "Manouba", 418354, 1137, "La Manouba", "Manubah"),
    "21": P("Nabeul", "Nabeul", 863172, 2788),
    "22": P("Zaghouan", "Zaghouan", 201065, 2768),
    "23": P("Bizerte", "Bizerte", 607388, 3750, "Banzart", capAlt=["Banzart"]),
    "31": P("Béja", "Béja", 311417, 3740),
    "32": P("Jendouba", "Jendouba", 404352, 3102),
    "33": P("Kef", "El Kef", 237686, 4965, "Le Kef", "El Kef", capAlt=["Le Kef", "Kef"]),
    "34": P("Siliana", "Siliana", 216242, 4642),
    "41": P("Kairouan", "Kairouan", 600803, 6712, "Al Qayrawan", capAlt=["Al Qayrawan"]),
    "42": P("Kasserine", "Kasserine", 492741, 8260),
    "43": P("Sidi Bouzid", "Sidi Bouzid", 489991, 7405),
    "51": P("Sousse", "Sousse", 762281, 2669),
    "52": P("Monastir", "Monastir", 599769, 1019),
    "53": P("Mahdia", "Mahdia", 449985, 2966),
    "61": P("Sfax", "Sfax", 1047468, 7545),
    "71": P("Gafsa", "Gafsa", 388776, 7807),
    "72": P("Tozeur", "Tozeur", 120036, 4719),
    "73": P("Kebili", "Kebili", 183201, 22454, "Kébili", capAlt=["Kébili"]),
    "81": P("Gabès", "Gabès", 410847, 7166),
    "82": P("Medenine", "Medenine", 537255, 9167, "Médenine", capAlt=["Médenine"]),
    "83": P("Tataouine", "Tataouine", 162654, 38889),
}

FACTS = {
    "11": dict(local="ولاية تونس", dish="Couscous and brik", drink="Mint tea with pine nuts", club="Espérance de Tunis and Club Africain",
               landmark="The Medina of Tunis and the Zitouna Mosque", unesco="The Medina of Tunis and the Archaeological Site of Carthage",
               known="The capital, its medina and the ruins of Carthage", zone="Coast", site="Carthage, Rome's great rival, destroyed in 146 BC and rebuilt"),
    "12": dict(local="ولاية أريانة", known="Tunis's northern suburbs and La Soukra", zone="Coast", olive="Market gardens and roses"),
    "13": dict(local="ولاية بن عروس", known="Tunis's southern suburbs and industry", zone="Coast", wonder="Boukornine National Park"),
    "14": dict(local="ولاية منوبة", known="Farms and the University of Manouba", zone="Coast (inland of Tunis)", site="The Bardo, home of Tunisia's mosaic museum (on the border with Tunis)"),
    "21": dict(local="ولاية نابل", known="Cap Bon, Hammamet's beaches and Nabeul's pottery", wonder="Cap Bon peninsula", site="Kerkouane, a Punic town",
               unesco="The Punic Town of Kerkouane", zone="Coast", olive="Oranges, harissa peppers and orange-blossom water"),
    "22": dict(local="ولاية زغوان", landmark="The Temple of the Waters, start of the Roman aqueduct to Carthage", wonder="Jebel Zaghouan",
               known="The Roman aqueduct and the Zaghouan mountains", zone="Interior", site="The Water Temple and the Zaghouan–Carthage aqueduct"),
    "23": dict(local="ولاية بنزرت", wonder="Ichkeul Lake, a wetland for migrating birds", unesco="Ichkeul National Park", known="Bizerte's port, the northernmost point of Africa and Ichkeul",
               zone="Coast", olive="Olive oil and fishing"),
    "31": dict(local="ولاية باجة", known="Wheat farms: Tunisia's granary", zone="Interior (the north)", olive="Wheat and sugar beet"),
    "32": dict(local="ولاية جندوبة", landmark="Bulla Regia's underground Roman villas", site="Bulla Regia and Chemtou's marble quarries", known="Tabarka's coral coast and cork forests",
               zone="Interior (the north-west)", olive="Cork oak forests"),
    "33": dict(local="ولاية الكاف", landmark="Jugurtha's Table, a flat-topped mountain", known="El Kef's old fortress and Jugurtha's Table", zone="Interior (the north-west)",
               site="El Kef's kasbah (Sicca Veneria)"),
    "34": dict(local="ولاية سليانة", landmark="Dougga, the best-preserved Roman town in North Africa", unesco="Dougga / Thugga", known="Dougga and the Siliana hills",
               zone="Interior", site="Dougga (Thugga)"),
    "41": dict(local="ولاية القيروان", landmark="The Great Mosque of Kairouan", unesco="Kairouan", historic="Kairouan, founded in 670, the first Muslim city in the Maghreb",
               known="Kairouan, Islam's fourth holy city, and its carpets", zone="Interior", site="The Great Mosque of Kairouan (Uqba)"),
    "42": dict(local="ولاية القصرين", high="Jebel Chambi (1,544 m), Tunisia's highest point", wonder="Chambi National Park", site="Sbeitla (Sufetula), with three Roman temples",
               known="Jebel Chambi and Sbeitla's temples", zone="Interior", olive="Esparto grass"),
    "43": dict(local="ولاية سيدي بوزيد", historic="Where Mohamed Bouazizi's protest began the 2010–11 revolution and the Arab Spring", known="The start of the Tunisian Revolution, and farming",
               zone="Interior", olive="Olives and vegetables"),
    "51": dict(local="ولاية سوسة", club="Étoile Sportive du Sahel", landmark="The Ribat of Sousse", unesco="The Medina of Sousse", known="Sousse's medina, beaches and Port El Kantaoui",
               zone="Coast (the Sahel)", site="The Ribat and Great Mosque of Sousse", olive="Sahel olive groves"),
    "52": dict(local="ولاية المنستير", landmark="The Ribat of Monastir and Bourguiba's mausoleum", person="Habib Bourguiba (first president, born in Monastir)",
               known="Monastir's ribat, beaches and Bourguiba", zone="Coast (the Sahel)", site="The Ribat of Monastir"),
    "53": dict(local="ولاية المهدية", landmark="El Djem's Roman amphitheatre", unesco="The Amphitheatre of El Jem", historic="Mahdia, the first Fatimid capital (921)",
               known="El Djem's amphitheatre, Mahdia's beaches and fishing", zone="Coast (the Sahel)", site="El Djem, the third-largest Roman amphitheatre"),
    "61": dict(local="ولاية صفاقس", club="CS Sfaxien", landmark="Sfax's walled medina", known="Sfax, Tunisia's second city, olive oil and the Kerkennah Islands",
               city="", zone="Coast", olive="Olive oil: Sfax is the heart of one of the world's biggest olive-growing regions"),
    "71": dict(local="ولاية قفصة", known="Phosphate mining and the Gafsa oasis", company="Compagnie des Phosphates de Gafsa", zone="Interior (the south-west)", olive="Phosphates and dates"),
    "72": dict(local="ولاية توزر", wonder="Chott el Djerid salt lake and the mountain oases (Chebika, Tamerza)", known="Palm groves, desert film sets (Star Wars) and Chott el Djerid",
               zone="Sahara", olive="Deglet Nour dates, Tunisia's finest"),
    "73": dict(local="ولاية قبلي", wonder="The Grand Erg Oriental dunes, from Douz", known="Douz, 'the gateway to the Sahara', and its desert festival", festival="The International Festival of the Sahara, Douz",
               zone="Sahara", olive="Dates"),
    "81": dict(local="ولاية قابس", landmark="Matmata's underground houses (a Star Wars set)", known="A seaside oasis, Matmata's troglodyte homes and chemical industry", zone="Coast and Sahara",
               olive="Pomegranates and henna from the oasis"),
    "82": dict(local="ولاية مدنين", wonder="Djerba island", landmark="El Ghriba synagogue, Djerba", unesco="Djerba: testimony to a settlement pattern in an island territory",
               known="Djerba, ksour (fortified granaries) and beaches", zone="Coast and Sahara", olive="Olive oil and fishing"),
    "83": dict(local="ولاية تطاوين", landmark="Ksar Ouled Soltane, a fortified granary", known="Ksour, the desert and dinosaur fossils", zone="Sahara", olive="Dates"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
