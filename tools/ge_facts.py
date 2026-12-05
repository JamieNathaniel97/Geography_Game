"""Georgia's 9 regions (mkhare), Adjara and Tbilisi (Georgia_plan.md): the config for tools/build_country.py and the
Learning card facts. Card fact fields: see tools/at_facts.py; Georgia's own three: wine (wine region or grape), church
(monastery or church), mountains (the Caucasus, Svaneti, Kazbegi). Written from general knowledge and the downloaded
Wikipedia articles (tools/downloads/ge/wiki/); facts not found are left out.
Abkhazia and South Ossetia (decided 2026-12-02) are disputed grey, untappable as parts, their edges dotted and labelled:
both from the disputes layer's own shapes (DISPUTED `dispute`, new: Natural Earth has Abkhazia only as an admin-1 row and
South Ossetia not at all), cut out of the regions round them; a tap on either in Learning mode opens its dispute card.
Names: English and the transliterations (Ajaria, Samtskhe-Javakheti...); Georgian script on the cards (a new font subset,
fonts/gq-georgian.woff).
Populations: Geostat, the 2024 census (via Wikidata), without Abkhazia and South Ossetia: 3,929,581. Kvemo Kartli's census
figure wasn't in the downloads: it is the national total less the other ten (441,630). Areas: the regions' articles.
No games 5 and 6 (the regions have no flags; only Adjara and Tbilisi have symbols, shown on their cards).
"""

A3, A2 = "GEO", "GE"
WINDOW = (37.5, 38.0, 48.5, 46.5)     # Georgia and its neighbours, with room for a tall phone screen
DETAIL = (39.9, 41.0, 46.8, 43.6)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Geostat, 2024 census (via Wikidata; without Abkhazia and South Ossetia)", "2024", 3929581
FLAGS = "flags"
DROP = ["AB"]
DISPUTED = [dict(dispute="D-00", grey="T-ABK", name="Abkhazia", cut=True), dict(dispute="D-76", grey="T-SOS", name="South Ossetia", cut=True)]
CAP_LL = {"Batumi": [41.636, 41.642], "Ozurgeti": [42.007, 41.924], "Kutaisi": [42.699, 42.267], "Telavi": [45.473, 41.919],
          "Rustavi": [45.000, 41.549], "Mtskheta": [44.719, 41.846], "Ambrolauri": [43.151, 42.521], "Akhaltsikhe": [42.982, 41.639],
          "Gori": [44.112, 41.984], "Zugdidi": [41.871, 42.509], "Tbilisi": [44.793, 41.715]}

K = "Region"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "TB": dict(name="Tbilisi", names=["Tiflis", "Tbilisi City"], capital="Tbilisi", capAlt=["Tiflis"], pop=1331485, area=504, kind="Capital city"),
    "AJ": P("Adjara", "Batumi", 402929, 2880, "Ajaria", "Adjaria", "Achara", "Autonomous Republic of Adjara", kind="Autonomous republic"),
    "GU": P("Guria", "Ozurgeti", 102408, 2033),
    "IM": P("Imereti", "Kutaisi", 510741, 6680, "Imeretia"),
    "KA": P("Kakheti", "Telavi", 303833, 11310, "Kakhetia"),
    "KK": P("Kvemo Kartli", "Rustavi", 441630, 6528, "Lower Kartli"),
    "MM": P("Mtskheta-Mtianeti", "Mtskheta", 94039, 5606, "Mtskheta Mtianeti"),
    "RL": P("Racha-Lechkhumi and Kvemo Svaneti", "Ambrolauri", 29901, 4954, "Racha-Lechkhumi-Kvemo Svaneti", "Racha-Lechkhumi", "Racha"),
    "SJ": P("Samtskhe-Javakheti", "Akhaltsikhe", 155282, 6413, "Samtskhe–Javakheti", "Samtskhe Javakheti", "Javakheti"),
    "SK": P("Shida Kartli", "Gori", 251736, 5729, "Inner Kartli", "Upper Kartli"),
    "SZ": P("Samegrelo-Zemo Svaneti", "Zugdidi", 305597, 7468, "Samegrelo-Upper Svaneti", "Samegrelo", "Mingrelia"),
}

FACTS = {
    "TB": dict(local="თბილისი (Tbilisi)", demonym="Tbilisian", dish="Khinkali (dumplings) and khachapuri", drink="Georgian wine and Lagidze waters",
               festival="Tbilisoba (the city's autumn festival)", club="Dinamo Tbilisi", river="Mtkvari (Kura)",
               landmark="Narikala Fortress, the Bridge of Peace and the sulphur baths of Abanotubani", historic="Founded by King Vakhtang Gorgasali in the 5th century",
               person="Aram Khachaturian (composer, born in Tbilisi)", known="The capital, its balconied old town and sulphur baths",
               company="TBC Bank, Bank of Georgia and Georgian Railway", church="Sameba (Holy Trinity) Cathedral and Sioni Cathedral",
               wine="Tbilisi's wine bars and the New Wine Festival", mountains="Mtatsminda, the 'holy mountain' above the city"),
    "AJ": dict(local="აჭარა (Achara)", dialect="Adjarian Georgian; many Georgian Muslims", dish="Adjarian khachapuri (boat-shaped, with an egg)",
               river="Chorokhi and Adjaristsqali", wonder="Batumi Botanical Garden and Mtirala National Park", landmark="Batumi's Alphabet Tower and Gonio Fortress",
               historic="Gonio (Apsaros), a Roman fort", known="Batumi's Black Sea resort, its casinos and boulevard", club="Dinamo Batumi",
               church="Batumi's Holy Mother Cathedral and Orta Jame mosque", wine="Adjarian Chkhaveri", mountains="The Adjara-Imereti range and Goderdzi ski resort"),
    "GU": dict(local="გურია (Guria)", wonder="Bakhmaro, a mountain resort", known="Its tea plantations, polyphonic songs and Shekvetili's magnetic sand",
               festival="Gurian polyphonic singing (krimanchuli yodel)", church="Shemokmedi Monastery", wine="Chkhaveri and Ojaleshi grapes",
               mountains="Bakhmaro on the Meskheti range"),
    "IM": dict(local="იმერეთი (Imereti)", river="Rioni", wonder="Prometheus Cave, Sataplia (dinosaur footprints) and the Okatse Canyon",
               landmark="Gelati Monastery and Bagrati Cathedral", unesco="Gelati Monastery", historic="Colchis; Kutaisi, capital of the united Georgian kingdom (11th-12th centuries)",
               known="Kutaisi, Georgia's third city, Gelati and the caves", city="Kutaisi", company="Chiatura's manganese mines (Georgian Manganese)",
               church="Gelati Monastery, founded by David the Builder (1106)", wine="Imeretian wine, Tsitska and Tsolikouri",
               dish="Imeruli khachapuri", mountains="The Chiatura cable cars and Katskhi Pillar"),
    "KA": dict(local="კახეთი (Kakheti)", river="Alazani and Iori", wonder="Lagodekhi and Tusheti national parks", landmark="Sighnaghi's walls and Alaverdi Cathedral",
               historic="The Kingdom of Kakheti", known="Georgia's main wine region, Sighnaghi, 'the city of love', and remote Tusheti",
               drink="Saperavi and Rkatsiteli wines, made in qvevri", festival="Rtveli, the grape harvest (September-October)",
               church="Alaverdi Cathedral and the Bodbe Monastery (Saint Nino's grave)", wine="Saperavi and Rkatsiteli in qvevri (UNESCO intangible heritage)",
               mountains="Tusheti and the Greater Caucasus", company="Telavi Wine Cellar and Kindzmarauli Marani"),
    "KK": dict(local="ქვემო ქართლი (Kvemo Kartli)", dialect="Azerbaijani, spoken by many (Marneuli, Bolnisi)", river="Mtkvari and Khrami",
               landmark="Bolnisi Sioni (5th century) and Dmanisi", historic="Dmanisi, where 1.8-million-year-old human fossils were found",
               known="Rustavi's industry, Dmanisi's early humans and Algeti National Park", company="Rustavi Steel and Rustavi Azot",
               church="Bolnisi Sioni, with the oldest dated Georgian inscriptions", mountains="Algeti National Park and Tetritsqaro's hills"),
    "MM": dict(local="მცხეთა-მთიანეთი (Mtskheta-Mtianeti)", river="Aragvi and Tergi (Terek)", high="Mount Kazbek (5,054 m)",
               wonder="Kazbegi National Park and the Dariali Gorge", landmark="Gergeti Trinity Church below Mount Kazbek, and Ananuri fortress",
               unesco="Historical Monuments of Mtskheta (Svetitskhoveli and Jvari)", historic="Mtskheta, the ancient capital of Iberia, where Georgia became Christian (4th century)",
               known="Mtskheta, Gudauri's ski slopes, Kazbegi and the Georgian Military Road", church="Svetitskhoveli Cathedral and Jvari Monastery",
               mountains="Mount Kazbek and Gergeti, Gudauri and Khevsureti"),
    "RL": dict(local="რაჭა-ლეჩხუმი და ქვემო სვანეთი", river="Rioni", wonder="Shaori Lake and the Racha mountains", landmark="Nikortsminda Cathedral (1010)",
               known="Racha's wines and ham, and the least populated region", dish="Rachuli lori (smoked ham)", drink="Khvanchkara, a semi-sweet red",
               church="Nikortsminda Cathedral", wine="Khvanchkara (Aleksandrouli and Mujuretuli grapes)", mountains="The Racha and Lechkhumi ranges"),
    "SJ": dict(local="სამცხე-ჯავახეთი (Samtskhe-Javakheti)", dialect="Armenian, spoken by most in Javakheti", river="Mtkvari",
               wonder="Borjomi-Kharagauli National Park and Paravani Lake", landmark="Vardzia cave monastery and Rabati Castle",
               historic="Vardzia, the cave city of Queen Tamar (12th century)", known="Borjomi's mineral water, Vardzia and Bakuriani's ski resort",
               drink="Borjomi mineral water", company="IDS Borjomi", church="Vardzia and Sapara monasteries", mountains="Bakuriani and the Javakheti volcanic plateau"),
    "SK": dict(local="შიდა ქართლი (Shida Kartli)", river="Mtkvari and Liakhvi", landmark="Uplistsikhe cave town and the Stalin Museum, Gori",
               historic="Uplistsikhe, a rock-cut town from the Early Iron Age", person="Joseph Stalin (born in Gori)",
               known="Gori, Stalin's birthplace, Uplistsikhe and its apples; half of it is in South Ossetia's occupied zone",
               church="Ateni Sioni (7th century)", wine="Ateni's Chinuri wine", mountains="The Greater Caucasus to the north (occupied)"),
    "SZ": dict(local="სამეგრელო-ზემო სვანეთი", dialect="Mingrelian and Svan, Georgia's Kartvelian sister languages", river="Enguri and Rioni",
               high="Shkhara (5,193 m), Georgia's highest", wonder="Martvili Canyon and Upper Svaneti", landmark="Svan towers of Mestia and Ushguli",
               unesco="Upper Svaneti", historic="Svaneti, never conquered; Zugdidi's Dadiani Palace of the Mingrelian princes", known="Mestia, Ushguli's towers and Mingrelian food",
               dish="Elarji and Mingrelian khachapuri", church="Martvili and Khobi monasteries", mountains="Upper Svaneti, Ushguli and Shkhara"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
