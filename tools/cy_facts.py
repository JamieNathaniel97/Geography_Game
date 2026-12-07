"""Cyprus's districts (Cyprus_plan.md): the config for tools/build_country.py and the Learning card facts.
The 6 districts as the Republic defines them (decided by the user 2026-12-04), with the north grey and untappable: since 1974
it's run by the Turkish Cypriot administration (recognised only by Türkiye). Natural Earth's outline of the Republic's
side cuts the districts, so Kyrenia is all grey (not a part: 5 tappable districts) and Nicosia and Famagusta are cut. The
north and the UN buffer zone open their dispute cards (the disputes layer); the two UK Sovereign Base Areas (Akrotiri,
Dhekelia: not a live dispute) are grey, labelled, and open a small card of whose they are (`greyCards`).
Card fact fields: see tools/at_facts.py; Cyprus's own three: ancient (ancient site or castle), nature (mountain or beach),
food (village, wine or food). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/cy/wiki/);
facts not found are left out.
Shapes: geoBoundaries CYP ADM1 (from OpenStreetMap: ODbL, credited), cut to Natural Earth's outline of the Republic's side
(FILL_A3); the north, the buffer zone and the bases are Natural Earth's (N. Cyprus, the U.N. Buffer Zone, Akrotiri, Dhekelia).
Names: English, with the Greek and Turkish; Greek and Turkish on the cards.
Populations: the Statistical Service, the 2021 census (government-controlled area only; via citypopulation.de); they add up
to 923,381. Areas: the same source (the government-controlled part of each district). No games 5 and 6 (no flags).
"""

A3, A2 = "CYP", "CY"
WINDOW = (32.1, 34.45, 34.7, 35.75)   # the island, with room for a tall phone screen
DETAIL = (32.2, 34.5, 34.65, 35.72)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Statistical Service, 2021 census (government-controlled area)", "2021", 923381
FLAGS = "no-flags"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/CYP_ADM1.geojson", name="shapeName", groups={"01": ["Nicosia", "Kyrenia"], "02": ["Limassol"], "03": ["Larnaca"], "04": ["Famagusta"],
              "05": ["Paphos"]})
# (Kyrenia is wholly in the north: filed with Nicosia, the cut to the outline leaves nothing of it)
LABELS = [{"ll": [32.94, 34.60], "text": "Akrotiri (UK)"}, {"ll": [33.73, 35.00], "text": "Dhekelia (UK)"}]
CAP_LL = {"Nicosia": [33.365, 35.175], "Limassol": [33.044, 34.684], "Larnaca": [33.633, 34.917], "Paphos": [32.422, 34.776], "Paralimni": [33.982, 35.038]}

K = "District"


def P(name, seat, pop, area, el, tr, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} District", tr] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), f"{el} · {tr}"


_P = {
    "01": P("Nicosia", "Nicosia", 350035, 1924, "Λευκωσία", "Lefkoşa", "Lefkosia", capAlt=["Lefkosia", "Lefkoşa"]),
    "02": P("Limassol", "Limassol", 262157, 1393, "Λεμεσός", "Leymosun", "Lemesos", capAlt=["Lemesos"]),
    "03": P("Larnaca", "Larnaca", 155765, 1041, "Λάρνακα", "Larnaka", "Larnaka", capAlt=["Larnaka"]),
    "05": P("Paphos", "Paphos", 101106, 1390, "Πάφος", "Baf", "Pafos", capAlt=["Pafos"]),
    "04": P("Famagusta", "Paralimni", 54318, 244, "Αμμόχωστος", "Gazimağusa", "Ammochostos", capAlt=["Paralimni"],
            capNote="Paralimni (the district's offices; Famagusta itself is in the north)"),
}
PARTS = {c: v[0] for c, v in _P.items()}

NORTH = "Its northern part has been run by the Turkish Cypriot administration since 1974 (recognised only by Türkiye)"
FACTS = {
    "01": dict(demonym="Cypriot", dialect="Cypriot Greek; Turkish in the north; English widely spoken", dish="Halloumi, souvla and the meze", drink="Commandaria (sweet wine) and zivania",
               club="APOEL and Omonia", landmark="The Venetian walls of Nicosia and the Ledra Street crossing", historic=NORTH + "; Nicosia is the last divided capital in Europe",
               known="Nicosia, the capital, divided by the Green Line since 1974", nature="The Troodos foothills and the Mesaoria plain", food="Halloumi cheese (a protected EU name)"),
    "02": dict(known="Limassol, the second city, port and shipping centre", ancient="Kourion's Greco-Roman theatre above the sea, and Kolossi Castle", nature="Mount Olympus (1,952 m) in the Troodos",
               high="Mount Olympus (Chionistra), 1,952 m", food="Commandaria from the wine villages", festival="The Limassol Carnival and Wine Festival", club="AEL and Apollon"),
    "05": dict(known="Paphos, the old capital of the island in Roman times", ancient="The mosaics of Kato Paphos and the Tombs of the Kings (UNESCO)", unesco="Paphos",
               nature="Petra tou Romiou (Aphrodite's Rock), where the goddess was born from the sea", wonder="The Akamas peninsula and Avakas gorge"),
    "03": dict(known="Larnaca, the main airport and old port", ancient="Hala Sultan Tekke on the salt lake, and the Church of St Lazarus", nature="The Larnaca salt lake and its flamingos",
               food="Lefkara lace and silverwork (UNESCO intangible heritage)"),
    "04": dict(known="Ayia Napa and Paralimni, the free part of the district", nature="Cape Greco and the beaches of Ayia Napa", historic=NORTH + ": Famagusta town and Varosha are in the north",
               food="Potatoes of the red-soil villages (Kokkinochoria)"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Greek and Turkish"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
