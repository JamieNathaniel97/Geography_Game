"""Vatican City's landmark map (Vatican_City_plan.md): the config for tools/build_country.py and the Learning card facts.
No divisions at all, so the parts are its main places (decided by the user 2026-12-04: a landmark map): 9 buildings and spaces
and "the Vatican Gardens and grounds" (the rest of the state, so all of it is tappable). No capitals (games 3 and 4 off,
`noCaps`), no flags; the cards show what each place is and when it was built, not population or area (`landmarks`). The
extraterritorial properties in Rome (the papal basilicas, Castel Gandolfo...) are a line on the country card, not drawn.
Card fact fields: what (what it is), built (who built or designed it, and when), plus the map's own three: inside (what's
inside), maker (who built or designed it: architects and artists), happens (what happens there). Written from general
knowledge and the downloaded Wikipedia articles; facts not found are left out.
Shapes: OpenStreetMap (ODbL, credited): the landmarks' outlines and the state boundary (relation 36989), made into one file by
tools/va_landmarks.py. Natural Earth's Vatican is a 1.2 ha placeholder (the state is 49 ha): not used.
Names: English, with the Italian (and Latin where used).
Populations: not shown (pop 0: only the state as a whole has residents, about 880). Areas: measured (km²), not shown.
"""

A3, A2 = "VAT", "VA"
WINDOW = (12.4440, 41.9000, 12.4600, 41.9080)   # the state and the streets of Rome round it, with room for a tall phone screen
DETAIL = (12.4440, 41.9000, 12.4600, 41.9080)
POP_SOURCE, POP_YEAR, TOTAL = "(not shown on a landmark map)", "", 0
FLAGS = "no-flags"
LANDLOCKED = True
CARVE = True
SHAPES = dict(file="osm/parts.geojson", name="code", groups={k: [k] for k in ["SPB", "SPS", "APA", "SIS", "MUS", "GOV", "CPI", "STA", "ETH", "GAR"]})
SIMPLIFY, DECIMALS = 0.000005, 5   # (a 49 ha map: the finest lines)
DETAIL_LAND, DETAIL_TOL = "parts", 0.000005
CAP_LL = {}

K = "Landmark"


def P(name, area, *names, kind=K, **kw):
    return dict(name=name, names=list(names), capital="", capAlt=[], pop=0, area=area, kind=kind, **kw)


PARTS = {
    "SPB": P("St Peter's Basilica", 0.0223, "Saint Peter's Basilica", "St Peter's", "Basilica di San Pietro", kind="Basilica"),
    "SPS": P("St Peter's Square", 0.035, "Saint Peter's Square", "Piazza San Pietro", kind="Square"),
    "APA": P("Apostolic Palace", 0.0172, "Papal Palace", "Palazzo Apostolico", "Palatium Apostolicum", kind="Palace"),
    "SIS": P("Sistine Chapel", 0.001, "Cappella Sistina", kind="Chapel"),
    "MUS": P("Vatican Museums", 0.0394, "Musei Vaticani", "Vatican Museum", kind="Museums"),
    "GOV": P("Governorate Palace", 0.0029, "Palace of the Governorate", "Palazzo del Governatorato", kind="Palace"),
    "CPI": P("Casina Pio IV", 0.0008, "Casina of Pius IV", "Casina di Pio IV", "Villa Pia", kind="Villa"),
    "STA": P("Vatican railway station", 0.0015, "Vatican City railway station", "Stazione di Città del Vaticano", "Railway station", kind="Railway station"),
    "ETH": P("Pontifical Ethiopian College", 0.0012, "Ethiopian College", "Collegio Etiopico", kind="College"),
    "GAR": P("Vatican Gardens and grounds", 0.3704, "Vatican Gardens", "Giardini Vaticani", kind="Gardens"),
}

FACTS = {
    "SPB": dict(what="The largest church in the world, over the tomb of St Peter", built="1506–1626, to replace Constantine's 4th-century basilica",
                inside="Michelangelo's Pietà and Bernini's bronze canopy (baldacchino) over the altar", maker="Bramante, Michelangelo (the dome), Maderno (the front) and Bernini",
                happens="The Pope's great Masses at Christmas and Easter", demonym="(about 880 people live in the state)", unesco="Vatican City (the whole state, 1984)"),
    "SPS": dict(what="The great oval square in front of the basilica", built="1656–1667", maker="Gian Lorenzo Bernini, with his colonnades of 284 columns",
                inside="The Egyptian obelisk, brought to Rome by Caligula in AD 37", happens="Papal audiences, the Angelus and the crowds awaiting a new pope's white smoke"),
    "APA": dict(what="The Pope's official residence, with his offices and state rooms", built="Mostly 15th–17th centuries", inside="The Raphael Rooms and the Borgia Apartments (in the museums' route)",
                maker="Built by many popes and architects, among them Domenico Fontana", happens="The Pope blesses the crowds from its window on Sundays (the Angelus)"),
    "SIS": dict(what="The chapel of the Apostolic Palace", built="1473–1481, for Pope Sixtus IV", inside="Michelangelo's ceiling (1508–1512) and his Last Judgement (1536–1541)",
                maker="Michelangelo, Botticelli, Perugino and Ghirlandaio painted it", happens="The conclave that elects a new pope"),
    "MUS": dict(what="The popes' art collections, among the largest museums in the world", built="Founded by Pope Julius II in the early 1500s",
                inside="The Laocoön, the Belvedere Apollo, the Raphael Rooms and the Pinacoteca's paintings", maker="Bramante's Belvedere Courtyard and Momo's double spiral staircase (1932)",
                happens="About 7 million visitors a year"),
    "GOV": dict(what="The seat of the state's government, run for the Pope by a governor", built="1927–1931, after the Lateran Treaty of 1929", maker="Giuseppe Momo",
                happens="The administration of the state: its police, post, museums and services", historic="The Lateran Treaty (1929) made Vatican City an independent state"),
    "CPI": dict(what="A Renaissance summer villa in the gardens, home of the Pontifical Academy of Sciences", built="1558–1562", maker="Pirro Ligorio, for Popes Paul IV and Pius IV",
                happens="Meetings of the Pontifical Academy of Sciences"),
    "STA": dict(what="The world's shortest national railway: a station and about 300 m of track", built="1929–1933", maker="Giuseppe Momo",
                happens="Mostly goods; a weekly tourist train runs to Castel Gandolfo"),
    "ETH": dict(what="A seminary for priests from Ethiopia and Eritrea, the only college inside the walls", built="1928–1930 (the college dates from the 15th century)",
                happens="Teaching for priests of the Ethiopian and Eritrean Catholic Churches"),
    "GAR": dict(what="Gardens, courtyards and smaller buildings: about half of the state is gardens", built="Laid out from the 13th century; most of today's gardens are 16th–20th century",
                inside="The Grotto of Lourdes, the Mater Ecclesiae monastery, Vatican Radio's tower and the heliport", happens="Guided tours; the Pope's walks",
                historic="The Leonine Wall of the 9th century runs along its edge"),
}
for _c, _f in FACTS.items():
    _f["local"] = PARTS[_c]["names"][-1] if PARTS[_c]["names"] else PARTS[_c]["name"]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
