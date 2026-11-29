"""Indonesia's 38 provinces (Indonesia_plan.md): the config for tools/build_country.py and the Learning card facts. Card
fact fields: see tools/at_facts.py; Indonesia's own three: island (main island or island group), ethnic (main ethnic
group), dance (a traditional dance or batik). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/id/wiki/); facts not found are left out.
Shapes: Natural Earth (33) and geoBoundaries' ADM1 (34) predate the Papua splits, so the 38 are dissolved from
geoBoundaries' ADM2 regencies and cities (519; BPS, WFP and OCHA, CC BY 3.0 IGO, credited on the map): each regency put in
its province by geoBoundaries' ADM1 (tools/id_groups.json), and the new provinces' regencies from their laws (2022): Central
Papua, Highland Papua and South Papua out of Papua, Southwest Papua out of West Papua.
Populations: Statistics Indonesia (BPS), mid-2025 projections (as listed in "Provinces of Indonesia"); they add up to
284,438,600. Areas: the same list (land area). No games 5 and 6: the provincial emblems' licences weren't checked.
"""
import json
import pathlib

A3, A2 = "IDN", "ID"
CONT = "Asia"
WINDOW = (93.0, -12.5, 143.0, 8.0)    # the archipelago, from Aceh to Papua
DETAIL = (94.9, -11.1, 141.1, 6.1)    # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistics Indonesia (BPS), mid-2025 projection", "2025", 284438600
FLAGS = "no-flags"
DETAIL_TOL = 0.004                    # 17,000 islands: the detail level at the usual tolerance is too big
SHAPES = dict(file="geoboundaries/IDN_ADM2.geojson", name="shapeName",
              groups=json.loads((pathlib.Path(__file__).parent / "id_groups.json").read_text(encoding="utf8")))
CAP_LL = {"Wamena": [138.951, -4.096], "Sofifi": [127.556, 0.737], "Tanjung Selor": [117.367, 2.837], "Banjarbaru": [116.833, -3.442],
          "Nabire": [135.495, -3.367], "Mamuju": [118.889, -2.675], "Tanjung Pinang": [104.448, 0.918], "Pangkal Pinang": [106.113, -2.130]}

K = "Province"


def P(name, local, seat, pop, area, *names, capAlt=(), **kw):
    nm = [x for x in dict.fromkeys([local] + list(names)) if x != name]
    return dict(name=name, names=nm, capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "AC": P("Aceh", "Aceh", "Banda Aceh", 5626000, 56835, "Nanggroe Aceh Darussalam", kind="Special region"),
    "SU": P("North Sumatra", "Sumatera Utara", "Medan", 15785800, 72438, "Sumut", notTypo=["South Sumatra"]),
    "SB": P("West Sumatra", "Sumatera Barat", "Padang", 5914300, 42108),
    "RI": P("Riau", "Riau", "Pekanbaru", 6811200, 89901, notTypo=["Riau Islands"]),
    "JA": P("Jambi", "Jambi", "Jambi", 3768500, 49023),
    "SS": P("South Sumatra", "Sumatera Selatan", "Palembang", 8928500, 86772, notTypo=["North Sumatra"]),
    "BE": P("Bengkulu", "Bengkulu", "Bengkulu", 2138000, 20122),
    "LA": P("Lampung", "Lampung", "Bandar Lampung", 9522900, 33571),
    "BB": P("Bangka Belitung Islands", "Kepulauan Bangka Belitung", "Pangkal Pinang", 1550800, 16690, "Bangka Belitung", "Babel", capAlt=["Pangkalpinang"]),
    "KR": P("Riau Islands", "Kepulauan Riau", "Tanjung Pinang", 2213500, 8170, "Kepri", capAlt=["Tanjungpinang"], notTypo=["Riau"]),
    "JK": P("Jakarta", "DKI Jakarta", "Jakarta", 10678000, 662, "Special Capital Region of Jakarta", "Daerah Khusus Jakarta", kind="Special capital region"),
    "JB": P("West Java", "Jawa Barat", "Bandung", 50759000, 37053, "Jabar", notTypo=["East Java"]),
    "JT": P("Central Java", "Jawa Tengah", "Semarang", 38233900, 34347, "Jateng"),
    "YO": P("Yogyakarta", "Daerah Istimewa Yogyakarta", "Yogyakarta", 3781500, 3170, "Special Region of Yogyakarta", "DIY", "Jogja", capAlt=["Jogja", "Jogjakarta"],
            kind="Special region (a sultanate)"),
    "JI": P("East Java", "Jawa Timur", "Surabaya", 42089300, 48056, "Jatim", notTypo=["West Java"]),
    "BT": P("Banten", "Banten", "Serang", 12537400, 9356),
    "BA": P("Bali", "Bali", "Denpasar", 4461300, 5583),
    "NB": P("West Nusa Tenggara", "Nusa Tenggara Barat", "Mataram", 5731100, 19632, "NTB", notTypo=["East Nusa Tenggara"]),
    "NT": P("East Nusa Tenggara", "Nusa Tenggara Timur", "Kupang", 5742600, 46378, "NTT", notTypo=["West Nusa Tenggara"]),
    "KB": P("West Kalimantan", "Kalimantan Barat", "Pontianak", 5766000, 147018, "Kalbar", notTypo=["East Kalimantan"]),
    "KT": P("Central Kalimantan", "Kalimantan Tengah", "Palangka Raya", 2845000, 153430, "Kalteng", capAlt=["Palangkaraya"]),
    "KS": P("South Kalimantan", "Kalimantan Selatan", "Banjarbaru", 4323300, 37125, "Kalsel", notTypo=["North Kalimantan"]),
    "KI": P("East Kalimantan", "Kalimantan Timur", "Samarinda", 4267600, 126952, "Kaltim", notTypo=["West Kalimantan"]),
    "KU": P("North Kalimantan", "Kalimantan Utara", "Tanjung Selor", 749400, 69901, "Kaltara", notTypo=["South Kalimantan"]),
    "SA": P("North Sulawesi", "Sulawesi Utara", "Manado", 2721400, 14488, "Sulut", notTypo=["South Sulawesi"]),
    "ST": P("Central Sulawesi", "Sulawesi Tengah", "Palu", 3156100, 61497, "Sulteng"),
    "SN": P("South Sulawesi", "Sulawesi Selatan", "Makassar", 9563100, 45324, notTypo=["North Sulawesi"]),
    "SG": P("Southeast Sulawesi", "Sulawesi Tenggara", "Kendari", 2836700, 36139, "Sultra"),
    "GO": P("Gorontalo", "Gorontalo", "Gorontalo", 1242200, 12025),
    "SR": P("West Sulawesi", "Sulawesi Barat", "Mamuju", 1525300, 16591),
    "MA": P("Maluku", "Maluku", "Ambon", 1970600, 46134, "Moluccas", notTypo=["North Maluku"]),
    "MU": P("North Maluku", "Maluku Utara", "Sofifi", 1373800, 31466, "North Moluccas", notTypo=["Maluku"]),
    "PA": P("Papua", "Papua", "Jayapura", 1073600, 81383, kind="Special autonomy province"),
    "PB": P("West Papua", "Papua Barat", "Manokwari", 587600, 60309, kind="Special autonomy province", notTypo=["Papua"]),
    "PS": P("South Papua", "Papua Selatan", "Merauke", 549700, 117859, kind="Special autonomy province"),
    "PT": P("Central Papua", "Papua Tengah", "Nabire", 1492300, 61080, kind="Special autonomy province"),
    "PE": P("Highland Papua", "Papua Pegunungan", "Wamena", 1484900, 52509, "Mountain Papua", kind="Special autonomy province"),
    "PD": P("Southwest Papua", "Papua Barat Daya", "Sorong", 636400, 39103, kind="Special autonomy province"),
}

SUM, JAV, LSI, KAL, SUL, MAL, PAP = "Sumatra", "Java", "Lesser Sunda Islands", "Kalimantan (Borneo)", "Sulawesi", "Maluku Islands", "New Guinea"
FACTS = {
    "AC": dict(local="Aceh", island=SUM, ethnic="Acehnese", dance="Saman, the 'dance of a thousand hands' (UNESCO)", dish="Mie Aceh (spicy noodles)", drink="Gayo coffee",
               landmark="Baiturrahman Grand Mosque in Banda Aceh", known="Sharia law, the 2004 tsunami and Gayo coffee", historic="The Sultanate of Aceh"),
    "SU": dict(local="Sumatera Utara", island=SUM, ethnic="Batak", dance="Tor-tor (Batak dance)", wonder="Lake Toba, the world's largest volcanic lake", dish="Bika ambon and Medan durian",
               known="Lake Toba, Medan and orangutans at Bukit Lawang", unesco="Tropical Rainforest Heritage of Sumatra (Gunung Leuser)"),
    "SB": dict(local="Sumatera Barat", island=SUM, ethnic="Minangkabau", dance="Tari piring (plate dance)", dish="Rendang, often voted the world's best dish",
               landmark="Rumah gadang houses with buffalo-horn roofs", known="Rendang, Padang restaurants and the matrilineal Minangkabau", unesco="Ombilin coal mine, Sawahlunto"),
    "RI": dict(local="Riau", island=SUM, ethnic="Malay", dance="Zapin", known="Oil, palm oil and Malay culture", company="Pertamina's Dumai refinery", historic="The Sultanate of Siak"),
    "JA": dict(local="Jambi", island=SUM, ethnic="Malay", dance="Batik Jambi", wonder="Kerinci Seblat National Park and Mount Kerinci", known="Muaro Jambi's Buddhist temples and Mount Kerinci",
               historic="Muaro Jambi, a centre of the Srivijaya-era kingdom"),
    "SS": dict(local="Sumatera Selatan", island=SUM, ethnic="Malay (Palembang)", dance="Gending Sriwijaya", dish="Pempek (fish cakes)", landmark="The Ampera Bridge over the Musi",
               historic="Srivijaya, the maritime empire based at Palembang (7th–13th centuries)", known="Pempek, the Musi River and the 2018 Asian Games"),
    "BE": dict(local="Bengkulu", island=SUM, ethnic="Rejang", dance="Tabot festival", wonder="Rafflesia arnoldii, the world's largest flower", landmark="Fort Marlborough (British, 1714)",
               known="The rafflesia flower and Sukarno's house of exile"),
    "LA": dict(local="Lampung", island=SUM, ethnic="Javanese and Lampung", dance="Tapis cloth", wonder="Way Kambas National Park's elephants, and Krakatoa offshore", known="Coffee, Way Kambas and Krakatoa"),
    "BB": dict(local="Kepulauan Bangka Belitung", island="Bangka and Belitung", ethnic="Malay and Chinese", known="Tin mining and granite beaches", dish="Mie Bangka"),
    "KR": dict(local="Kepulauan Riau", island="Riau Archipelago", ethnic="Malay", dance="Zapin", known="Batam's factories and ferries to Singapore", city="Batam (the capital is Tanjung Pinang)"),
    "JK": dict(local="DKI Jakarta", island=JAV, ethnic="Betawi and Javanese", dance="Ondel-ondel (giant puppets)", dish="Kerak telor and soto Betawi",
               landmark="Monas (the National Monument) and Istiqlal Mosque", known="The capital: Southeast Asia's biggest city region, with Nusantara planned to replace it",
               club="Persija Jakarta", company="Pertamina, Telkom and Bank Mandiri"),
    "JB": dict(local="Jawa Barat", island=JAV, ethnic="Sundanese", dance="Jaipongan and angklung (UNESCO)", wonder="Tangkuban Perahu volcano", club="Persib Bandung",
               known="Indonesia's most populous province: Bandung, tea and Bogor's gardens", city="Bekasi (the capital is Bandung)"),
    "JT": dict(local="Jawa Tengah", island=JAV, ethnic="Javanese", dance="Batik (UNESCO), from Solo and Pekalongan", unesco="Borobudur and Prambanan (with Yogyakarta), and Sangiran",
               landmark="Borobudur, the world's largest Buddhist temple", known="Borobudur, Solo's royal courts and batik", historic="Mataram and the Mataram Sultanate"),
    "YO": dict(local="Daerah Istimewa Yogyakarta", island=JAV, ethnic="Javanese", dance="The Ramayana ballet at Prambanan", dish="Gudeg (young jackfruit stew)",
               landmark="The Kraton, the Sultan's palace", unesco="Prambanan and the Cosmological Axis of Yogyakarta", known="A living sultanate, students and batik",
               historic="The Sultanate of Yogyakarta, the only sultan who is also a governor"),
    "JI": dict(local="Jawa Timur", island=JAV, ethnic="Javanese and Madurese", dance="Reog Ponorogo", wonder="Mount Bromo and Ijen's blue fire", dish="Rawon and rujak cingur",
               known="Surabaya, Bromo, Ijen and Madura's bull races", historic="Majapahit, the empire based at Trowulan (13th–16th centuries)", club="Persebaya Surabaya"),
    "BT": dict(local="Banten", island=JAV, ethnic="Sundanese and Bantenese", dance="Debus", wonder="Ujung Kulon National Park, the last home of the Javan rhino", unesco="Ujung Kulon National Park",
               known="Soekarno–Hatta Airport, Tangerang and the Javan rhino", city="Tangerang (the capital is Serang)"),
    "BA": dict(local="Bali", island=LSI, ethnic="Balinese", dance="Kecak and legong", dish="Babi guling (roast pig)", landmark="Tanah Lot and Uluwatu temples",
               unesco="The Subak rice terraces (Jatiluwih)", known="The island of the gods: Hindu temples, beaches and rice terraces", festival="Nyepi, the day of silence"),
    "NB": dict(local="Nusa Tenggara Barat", island="Lombok and Sumbawa", ethnic="Sasak", dance="Peresean (stick fighting)", high="Mount Rinjani (3,726 m)",
               known="Lombok, the Gili Islands and Mount Rinjani", historic="Tambora's 1815 eruption, the largest in recorded history"),
    "NT": dict(local="Nusa Tenggara Timur", island="Flores, Sumba and Timor", ethnic="Atoni and Manggarai", dance="Ikat weaving", wonder="Komodo dragons and Kelimutu's three coloured lakes",
               unesco="Komodo National Park", known="Komodo dragons, Labuan Bajo and Sumba's horses"),
    "KB": dict(local="Kalimantan Barat", island=KAL, ethnic="Dayak, Malay and Chinese", dance="Dayak dances", river="Kapuas, Indonesia's longest river", landmark="The Equator Monument in Pontianak",
               known="The Equator and the Kapuas river"),
    "KT": dict(local="Kalimantan Tengah", island=KAL, ethnic="Dayak", dance="Dayak dances", wonder="Tanjung Puting National Park's orangutans", known="Orangutans, peat forests and Palangka Raya"),
    "KS": dict(local="Kalimantan Selatan", island=KAL, ethnic="Banjar", dance="Sasirangan cloth", landmark="Lok Baintan floating market", known="Floating markets and Martapura's diamonds",
               city="Banjarmasin (the capital is Banjarbaru)"),
    "KI": dict(local="Kalimantan Timur", island=KAL, ethnic="Dayak, Kutai and Banjar", dance="Hudoq (Dayak mask dance)", known="Coal, oil and Nusantara, the new capital being built",
               historic="Kutai Martadipura, the oldest Hindu kingdom in Indonesia (4th century)"),
    "KU": dict(local="Kalimantan Utara", island=KAL, ethnic="Dayak and Tidung", dance="Dayak dances", known="Indonesia's newest province before Papua's (2012), on the Malaysian border",
               city="Tarakan (the capital is Tanjung Selor)"),
    "SA": dict(local="Sulawesi Utara", island=SUL, ethnic="Minahasa", dance="Kabasaran (war dance)", wonder="Bunaken's coral reefs and Tangkoko's tarsiers", known="Bunaken, Christianity and spicy Manadonese food",
               dish="Tinutuan (Manado porridge)"),
    "ST": dict(local="Sulawesi Tengah", island=SUL, ethnic="Kaili", dance="Dero", wonder="Lore Lindu's megaliths and the Togean Islands", known="Lore Lindu's stone statues and the 2018 Palu earthquake"),
    "SN": dict(local="Sulawesi Selatan", island=SUL, ethnic="Bugis, Makassarese and Toraja", dance="Pakarena", landmark="Fort Rotterdam in Makassar and Tana Toraja's tongkonan houses",
               known="Toraja funerals, Bugis sailors and pinisi boats (UNESCO)", dish="Coto Makassar", historic="The Sultanate of Gowa"),
    "SG": dict(local="Sulawesi Tenggara", island=SUL, ethnic="Tolaki and Butonese", dance="Lulo", wonder="Wakatobi's reefs", known="Wakatobi diving and Buton's fortress (the world's largest)"),
    "GO": dict(local="Gorontalo", island=SUL, ethnic="Gorontalo", dance="Karawo embroidery", known="Whale sharks at Botubarani and Lake Limboto"),
    "SR": dict(local="Sulawesi Barat", island=SUL, ethnic="Mandar", dance="Sandeq sailing boats", known="Mandar sailors and cocoa"),
    "MA": dict(local="Maluku", island=MAL, ethnic="Ambonese", dance="Cakalele (war dance)", known="The original Spice Islands: Banda's nutmeg and cloves", historic="The Banda Islands, fought over for nutmeg",
               wonder="The Banda Islands"),
    "MU": dict(local="Maluku Utara", island=MAL, ethnic="Ternatean and Tidorese", dance="Soya-soya", known="Ternate and Tidore's clove sultanates and volcanoes", historic="The Sultanates of Ternate and Tidore",
               city="Ternate (the capital is Sofifi)"),
    "PA": dict(local="Papua", island=PAP, ethnic="Papuan peoples", dance="Yospan", known="Jayapura, Lake Sentani and the northern coast", historic="Special autonomy since 2001"),
    "PB": dict(local="Papua Barat", island=PAP, ethnic="Arfak and other Papuan peoples", dance="Tumbu tanah", known="Manokwari, Cenderawasih Bay's whale sharks and the Arfak Mountains"),
    "PS": dict(local="Papua Selatan", island=PAP, ethnic="Marind and Asmat", dance="Asmat woodcarving", wonder="Wasur and Lorentz National Parks' wetlands", known="Asmat carvings and Merauke's swamps",
               unesco="Lorentz National Park (shared)"),
    "PT": dict(local="Papua Tengah", island=PAP, ethnic="Mee and Amungme", dance="Papuan dances", high="Puncak Jaya (4,884 m), Indonesia's and Oceania's highest point",
               known="Puncak Jaya's glaciers and the Grasberg mine (Timika)", company="Freeport's Grasberg, one of the world's largest gold and copper mines", city="Timika (the capital is Nabire)",
               unesco="Lorentz National Park"),
    "PE": dict(local="Papua Pegunungan", island=PAP, ethnic="Dani and Lani", dance="The Baliem Valley Festival's mock battles", wonder="The Baliem Valley", known="The Baliem Valley and its Dani people",
               festival="The Baliem Valley Festival"),
    "PD": dict(local="Papua Barat Daya", island=PAP, ethnic="Moi and other Papuan peoples", dance="Papuan dances", wonder="Raja Ampat, the richest coral reefs on Earth", known="Raja Ampat and the oil town of Sorong"),
}
