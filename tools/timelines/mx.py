"""Mexico's expansion and decline (Mexico_plan.md, decided 2026-11-17; Timelines.md: A + B): like Russia's timeline, on
Mexico's own map, the land Mexico held from independence (1821), with the First Mexican Empire reaching into Central
America (1822–1823), Texas (1836), Yucatán's breakaway republic (1841–1848), the land lost to the United States (1848)
and the Gadsden Purchase (1853); and Mexico's states forming, up to Baja California Sur and Quintana Roo in 1974.

Shapes: Mexico's own land is the map's states, coloured as the states forming (PARTS: a state, not yet a state, or
another country's then: Chiapas before 1824, the Republic of Yucatán 1841–1848); the land it lost, drawn over the map
in the history colour, from Natural Earth's US states (1:10m), cut where
the old borders ran (the Adams–Onís line of 1819 through Colorado, Kansas, Oklahoma and Wyoming; the Gila River for the
Gadsden Purchase), and today's Central American countries. Approximate: drawn with today's borders.

Dates from "Territorial evolution of Mexico" and "List of states of Mexico" (English Wikipedia, in
tools/downloads/mx/wiki/), as the map's own cards give them: a state's year is the year it was admitted as a state.
"""
import shapely

import tlkit

TITLE = "Mexico's expansion and decline"
KIND = "land"
MAP = "mx"
GROUP = "country"
SUBJECTS = ["MEX"]
MIN, MAX = 1821, 2024
INTRO = "Drag back through Mexico's history"
WHO, WHOSE = "Mexico", "Mexico's"
NOTE = "Approximate: drawn with today's borders, not the old ones."
SPEED = 1100
TWO_LINE = True
UNFORMED = "Not yet a state"
CREDIT = "Borders: Natural Earth; approximate. Flags: Wikimedia Commons (public domain)."
HOLDERS = {}

# ----- the states forming (each part's unit from that year: "@" itself, a key of UNITS, None not yet a state) -----
UNITS = {
    "MEXS": "the State of Mexico",
    "JALS": "Jalisco",
    "ZACS": "Zacatecas",
    "YUCS": "Yucatán",
    "YC": "Yucatán and Campeche (divided between them)",
    "RY": "the Republic of Yucatán, which had broken away",
    "CAG": "the Captaincy General of Guatemala",
    "CHI": "Chiapas, on its own",
    "OCC": "Sonora and Sinaloa (the State of the West)",
    "NLC": "Nuevo León and Coahuila",
}
_1823 = [(1823, "@")]
PARTS = {
    "MX-MEX": [(1823, "MEXS"), (1869, "@")],
    "MX-HID": [(1823, "MEXS"), (1869, "@")],
    "MX-MOR": [(1823, "MEXS"), (1869, "@")],
    "MX-GRO": [(1823, "MEXS"), (1849, "@")],  # (from the State of Mexico, Puebla and Michoacán; drawn as the first)
    "MX-CMX": [(1823, "MEXS"), (1824, "@")],  # the Federal District, from November 1824
    "MX-GUA": _1823, "MX-OAX": _1823, "MX-PUE": _1823, "MX-MIC": _1823, "MX-SLP": _1823, "MX-VER": _1823,
    "MX-QUE": _1823,
    "MX-JAL": [(1823, "JALS"), (1884, "@")],
    "MX-NAY": [(1823, "JALS"), (1884, None), (1917, "@")],  # the Tepic Territory 1884–1917
    "MX-ZAC": [(1823, "ZACS"), (1835, "@")],
    "MX-AGU": [(1823, "ZACS"), (1835, None), (1857, "@")],  # a territory 1835–1857
    "MX-YUC": [(1823, "YUCS"), (1841, "~RY"), (1848, "YUCS"), (1902, "@")],
    "MX-CAM": [(1823, "YUCS"), (1841, "~RY"), (1848, "YUCS"), (1858, None), (1863, "@")],  # a territory 1858–1863
    "MX-ROO": [(1823, "YUCS"), (1841, "~RY"), (1848, "YUCS"), (1902, None), (1931, "YC"), (1935, None), (1974, "@")],
    # (a territory 1902–1931 and 1935–1974)
    "MX-SON": [(1824, "OCC"), (1830, "@")],
    "MX-SIN": [(1824, "OCC"), (1830, "@")],
    "MX-TAB": [(1824, "@")], "MX-TAM": [(1824, "@")], "MX-DUR": [(1824, "@")], "MX-CHH": [(1824, "@")],
    "MX-CHP": [(1821, "~CAG"), (1822, None), (1823, "~CHI"), (1824, "@")],  # (with the Mexican Empire 1822–1823)
    "MX-NLE": [(1824, "@"), (1857, "NLC"), (1864, "@")],
    "MX-COA": [(1824, "@"), (1857, "NLC"), (1864, "@")],
    "MX-COL": [(1856, "@")],  # (territories before)
    "MX-TLA": [(1856, "@")],
    "MX-BCN": [(1952, "@")],
    "MX-BCS": [(1974, "@")],
}
PAIRS = True

# ----- the land held -----
# the Gadsden Purchase: "lands south of the Gila River and west of the Rio Grande" (29,640 sq mi, as Wikipedia
# gives it; the land between the Gila and today's border measures more, about 90,000 km², as drawn here)
GILA = [(-115.0, 32.45), (-114.6, 32.72), (-114.15, 32.67), (-113.75, 32.72), (-113.3, 32.92), (-112.72, 32.93),
        (-112.77, 33.23), (-112.3, 33.38), (-111.74, 33.08), (-111.39, 33.03), (-110.77, 32.99), (-110.52, 33.18),
        (-110.12, 33.13), (-109.97, 33.03), (-109.83, 32.9), (-109.71, 32.83), (-109.3, 32.75), (-109.05, 32.75),
        (-108.2, 32.37), (-106.81, 32.37), (-106.78, 32.3), (-106.72, 32.15), (-106.62, 32.0), (-106.55, 31.8),
        (-106.5, 31.0), (-115.0, 31.0)]  # (the Gila; in New Mexico about 32°22′ N, east to the Rio Grande)
# the Adams–Onís line north of Texas: the 100th meridian to the Arkansas River, up the Arkansas to its source, north to
# the 42nd parallel (Spain's, then Mexico's, land west and south of it)
ARKANSAS = [(-100.0, 37.0), (-100.0, 37.75), (-101.3, 37.95), (-102.04, 38.05), (-103.5, 38.1), (-104.6, 38.27),
            (-105.4, 38.45), (-106.05, 38.85), (-106.3, 39.25), (-106.3, 42.0), (-125.0, 42.0), (-125.0, 30.0), (-100.0, 30.0)]


def pieces():
    us = lambda names: tlkit.admin1("USA", names, grow=0)
    gadsden = us(["Arizona", "New Mexico"]).intersection(shapely.Polygon(GILA))
    north = us(["Colorado", "Kansas", "Oklahoma", "Wyoming"]).intersection(shapely.Polygon(ARKANSAS))
    cession = tlkit.union(us(["California", "Nevada", "Utah", "Arizona", "New Mexico"]), north).difference(gadsden.buffer(0.005))
    central = tlkit.union(*(tlkit.country(a) for a in ("GTM", "SLV", "HND", "NIC", "CRI")))
    P = lambda *a, **k: tlkit.piece(*a, tol=0.01, **k)
    return [
        P("central", "Central America", central, [(1822, 1823)],
          **{"from": "Spain's Captaincy General of Guatemala, in 1822; left in 1823 as the Federal Republic of Central America"}),
        P("texas", "Texas", us(["Texas"]), [(1821, 1836)],
          **{"from": "Spain (New Spain) at independence; independent in 1836, annexed by the US in 1845 (Mexico's own province of Texas ended at the Nueces River)"}),
        P("cession", "The Mexican Cession", cession, [(1821, 1848)],
          **{"from": "Spain (New Spain) at independence; ceded to the US in 1848, by the Treaty of Guadalupe Hidalgo"}),
        P("gadsden", "The Gadsden Purchase", gadsden, [(1821, 1853)],
          **{"from": "Spain (New Spain) at independence; sold to the US in 1853 (La Mesilla, to Mexicans)"}),
    ]


def today():
    """Today's border of Mexico (the map's own outline), drawn dashed to compare with."""
    mx = tlkit.map_parts("mx")
    g = tlkit.union(*(v for k, v in mx.items() if k.startswith("MX-"))).simplify(0.02)
    lines = [list(r.coords) for p in getattr(g, "geoms", [g]) for r in [p.exterior] if p.area > 0.02]
    return tlkit.rounded(shapely.MultiLineString(lines))


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1821, "Independence: the Mexican Empire takes over New Spain's lands", F(("mx-1821", "the Mexican Empire"))),
    (1822, "Central America joins the Mexican Empire"),
    (1823, "Mexico becomes a republic; Central America leaves", F(("mx-1823", "the Mexican Republic"))),
    (1824, "A federal constitution: 19 states and 4 territories. Chiapas joins Mexico"),
    (1830, "Sonora and Sinaloa become separate states"),
    (1835, "Aguascalientes is split from Zacatecas, as a territory"),
    (1836, "Texas wins its independence", F(("texas-1836", "the Republic of Texas"))),
    (1841, "Yucatán breaks away as a republic", F(("yucatan", "the Republic of Yucatán"))),
    (1845, "The United States annexes Texas", F(("us-1845", "the United States, 1845"))),
    (1848, "Defeated by the US, Mexico cedes California and the north; Yucatán returns", F(("us-1847", "the United States, 1848"))),
    (1849, "The new state of Guerrero is formed"),
    (1853, "Mexico sells the land south of the Gila River to the US", F(("us-1851", "the United States, 1853"))),
    (1856, "Colima and Tlaxcala become states"),
    (1857, "A new constitution: Aguascalientes becomes a state; Coahuila joins Nuevo León"),
    (1858, "Campeche splits from Yucatán, as a territory"),
    (1863, "Campeche becomes a state"),
    (1864, "France makes Maximilian emperor; Coahuila splits from Nuevo León", F(("mx-1864", "the Second Mexican Empire"))),
    (1867, "Maximilian is executed and the republic restored", F(("mx-1823", "the Mexican Republic"))),
    (1869, "Hidalgo and Morelos are made from the State of Mexico"),
    (1884, "Tepic is split from Jalisco, as a territory"),
    (1902, "Quintana Roo is split from Yucatán, as a territory"),
    (1917, "A new constitution after the Revolution; Tepic becomes Nayarit", F(("mx-1916", "Mexico, 1916–1934"))),
    (1931, "Quintana Roo is divided between Yucatán and Campeche"),
    (1935, "Quintana Roo becomes a territory again"),
    (1952, "Baja California becomes a state"),
    (1974, "Quintana Roo and Baja California Sur become the last states"),
]
