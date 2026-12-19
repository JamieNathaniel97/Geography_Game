"""How Argentina's provinces formed (Timelines.md priority 2, kind A; shelved "to discuss" in 2026-11, built anyway and
flagged in the review), 1810–1996, on Argentina's own map in Learning mode.

The May Revolution (1810) under the viceroyalty's three intendancies and the Guaraní Missions; Cuyo split from Córdoba
(1813); the Littoral siding with Artigas (1814–1820); independence (1816); the Anarchy of the Year XX (1820), when the
provinces began to govern themselves, with Entre Ríos a republic (1820–1821); Jujuy (1834); the State of Buenos Aires
breaking away (1852–1861), and all of Entre Ríos run as the Confederation's capital district (1854–1860); Misiones,
disputed with Paraguay until the War of the Triple Alliance; the national territories (the Chaco 1872, Patagonia 1878,
eight of them from 1884) and the Conquest of the Desert (1878–1885); the federal capital (1880); the military zone of
Comodoro Rivadavia (1944–1955); the territories becoming provinces (1951–1956, Tierra del Fuego 1990); and Buenos Aires
City's autonomy (1996).

Drawn with today's 23 provinces and the city: each part is shown in the unit that held most of it then. The old
frontier with the indigenous peoples' land inside today's Buenos Aires, Córdoba, San Luis, Mendoza and Santa Fe (until
the 1870s) isn't drawn, nor the Puna de Atacama's Los Andes territory (1900–1943, in a caption). The military zone's
borders are drawn as lines: the 44°45′ S parallel in Chubut, and in Santa Cruz the Deseado (Natural Earth's line) with
the Ecker and Pinturas west of it, by hand (approximate).

Dispute rules (Timelines.md): the Falkland Islands (Malvinas) aren't on Argentina's map; the 1982 war is a caption that
takes no side. The Southern Patagonian Ice Field (T-SPI) is left as the map draws it.

Death toll: the Conquest of the Desert, more than 1,000 Mapuche killed and more than 15,000 displaced (English Wikipedia,
"Conquest of the Desert", 2026-12-19, a lower bound only).

Facts from "Provinces of Argentina", "Misiones Province", "Santa Fe Province", "Entre Ríos Province", "Corrientes
Province", "Jujuy Province", "Catamarca Province", "Chaco Province", "Formosa Province", "La Pampa Province", "Santa Cruz
Province, Argentina", "Federal League", "Congress of Tucumán", "Republic of Tucumán", "State of Buenos Aires",
"Federalization of Buenos Aires", "Viceroyalty of the Río de la Plata" and "Conquest of the Desert" (English Wikipedia),
and "Territorios nacionales de Argentina", "Territorio Federal de Entre Ríos", "Intendencia de Córdoba del Tucumán",
"Intendencia de Salta del Tucumán", "Gobierno de las Misiones Guaraníes", "Territorio Nacional de Los Andes" and "Zona
Militar de Comodoro Rivadavia" (Spanish Wikipedia), all read 2026-12-19.
"""
import shapely
from shapely.geometry import LineString

import tlkit

TITLE = "How Argentina's provinces formed"
KIND = "parts"
MAP = "ar"
GROUP = "country"
SUBJECTS = ["ARG"]
MIN, MAX = 1810, 1996
WHO = "Argentina"
TWO_LINE = True
SPEED = 1100
UNFORMED = "Indigenous peoples' land"

PATAGONIA = [(1878, "PAT")]
PARTS = {
    # the Intendancy of Buenos Aires: the province, the city, Santa Fe, Entre Ríos and Corrientes
    "AR-B": [(1810, "BAI"), (1820, "BUE"), (1852, "~SBA"), (1861, "BUE"), (1880, "@")],
    "AR-C": [(1810, "BAI"), (1820, "BUE"), (1852, "~SBA"), (1861, "BUE"), (1880, "FCAP"), (1996, "@")],
    "AR-S": [(1810, "BAI"), (1816, "LIG"), (1820, "@")],
    "AR-E": [(1810, "BAI"), (1814, "LIG"), (1820, "REN"), (1821, "@"), (1854, "FED"), (1860, "@")],
    "AR-W": [(1810, "BAI"), (1814, "LIG"), (1820, "REN"), (1821, "@"), (1870, "COR"), (1881, "@")],
    # the Guaraní Missions
    "AR-N": [(1810, "MIS"), (1815, "LIG"), (1820, "REN"), (1821, "~DIS"), (1870, "COR"), (1881, "TMI"), (1953, "@")],
    # the Intendancy of Córdoba del Tucumán, and Cuyo split from it in 1813
    "AR-X": [(1810, "COI"), (1820, "@")],
    "AR-F": [(1810, "COI"), (1820, "@")],
    "AR-M": [(1810, "COI"), (1813, "CUY"), (1820, "@")],
    "AR-J": [(1810, "COI"), (1813, "CUY"), (1820, "@")],
    "AR-D": [(1810, "COI"), (1813, "CUY"), (1820, "@")],
    # the Intendancy of Salta del Tucumán, split in 1814 into Salta and Tucumán
    "AR-A": [(1810, "SAI"), (1814, "SAL"), (1834, "@")],
    "AR-Y": [(1810, "SAI"), (1814, "SAL"), (1834, "@")],
    "AR-T": [(1810, "SAI"), (1814, "TUC"), (1821, "@")],
    "AR-K": [(1810, "SAI"), (1814, "TUC"), (1821, "@")],
    "AR-G": [(1810, "SAI"), (1814, "TUC"), (1820, "@")],
    # the Chaco and Patagonia: indigenous peoples' land, then national territories, then provinces
    "AR-H": [(1872, "GCH"), (1884, "TCH"), (1951, "PPE"), (1955, "@")],
    "AR-P": [(1872, "GCH"), (1884, "TFO"), (1955, "@")],
    "AR-L": PATAGONIA + [(1884, "TLP"), (1951, "EVP"), (1955, "@")],
    "AR-Q": PATAGONIA + [(1884, "TNQ"), (1955, "@")],
    "AR-R": PATAGONIA + [(1884, "TRN"), (1955, "@")],
    "AR-U": PATAGONIA + [(1884, "TCB"), (1955, "@")],
    "AR-Z": PATAGONIA + [(1884, "TSC"), (1955, "PTG"), (1956, "@")],
    "AR-V": PATAGONIA + [(1884, "TTF"), (1955, "PTG"), (1956, "TTF"), (1990, "@")],
}
UNITS = {
    "BAI": "the Intendancy of Buenos Aires",
    "COI": "the Intendancy of Córdoba",
    "SAI": "the Intendancy of Salta",
    "MIS": "the Government of the Guaraní Missions",
    "CUY": "Cuyo (Mendoza, San Juan and San Luis)",
    "SAL": "the Province of Salta, with Jujuy",
    "TUC": "the Province of Tucumán, with Santiago del Estero (to 1820) and Catamarca",
    "LIG": "Artigas's League of the Free Peoples, at war with Buenos Aires",
    "REN": "the Republic of Entre Ríos",
    "BUE": "the Province of Buenos Aires, with its capital city",
    "DIS": "Misiones, fought over by Corrientes and Paraguay, which held much of it",
    "SBA": "the State of Buenos Aires, which had broken away",
    "FED": "the Confederation's capital district (its capital Paraná)",
    "COR": "Corrientes, with Misiones",
    "FCAP": "the Federal Capital, run by the national government",
    "GCH": "the national territory of the Gran Chaco, mostly still held by its peoples",
    "PAT": "the Governorate of Patagonia, mostly still held by its peoples",
    "TMI": "the national territory of Misiones",
    "TCH": "the national territory of the Chaco",
    "TFO": "the national territory of Formosa",
    "TLP": "the national territory of La Pampa",
    "TNQ": "the national territory of Neuquén",
    "TRN": "the national territory of Río Negro",
    "TCB": "the national territory of Chubut",
    "TSC": "the national territory of Santa Cruz",
    "TTF": "the national territory of Tierra del Fuego",
    "PPE": "Presidente Perón Province (Chaco's name until 1955)",
    "EVP": "Eva Perón Province (La Pampa's name until 1955)",
    "PTG": "Patagonia, a province made by a 1955 law but never set up",
}

# ----- the military zone of Comodoro Rivadavia, 1944–1955 (borders inside Chubut and Santa Cruz) -----
# its southern border west of the Deseado: the Ecker and the Pinturas, from the Chilean border (by hand, approximate)
ECKER_PINTURAS = [(-72.1, -47.28), (-71.5, -47.3), (-71.0, -47.27), (-70.66, -47.13), (-70.55, -46.93)]


def _deseado():
    import geopandas as gpd
    shp = next((tlkit.ROOT / "tools" / "downloads" / "features" / "ne_10m_rivers_lake_centerlines").glob("*.shp"))
    r = gpd.read_file(shp)
    line = shapely.line_merge(shapely.unary_union(list(r[r["name"] == "Deseado"].geometry)))
    main = max(getattr(line, "geoms", [line]), key=lambda g: g.length)
    pts = list(main.coords)
    if pts[0][0] > pts[-1][0]:
        pts.reverse()  # (west to east: from near Lago Buenos Aires to its mouth at Puerto Deseado)
    return pts


def LINES():
    P = tlkit.map_parts("ar")
    inside = lambda pts, pid: tlkit.rounded(LineString(pts).intersection(P[pid].buffer(-0.01)), 3)
    north = [(-72.5, -44.75), (-63.0, -44.75)]
    river = _deseado()
    # (joined to the river where the Pinturas meets it: the river's nearest point east of the hand-drawn line's end)
    end = ECKER_PINTURAS[-1]
    k = min((i for i, p in enumerate(river) if p[0] >= end[0]), key=lambda i: (river[i][0] - end[0]) ** 2 + (river[i][1] - end[1]) ** 2)
    south = ECKER_PINTURAS + river[k:] + [(-65.6, -47.78)]  # (on to the sea past Puerto Deseado)
    return [
        (1944, 1955, inside(north, "AR-U")),
        (1944, 1955, inside(south, "AR-Z")),
    ]


PAIRS = True  # (the map's file has no border pairs of its own)
STOPS = [
    (1810, "The May Revolution: a junta in Buenos Aires replaces the Spanish viceroy"),
    (1813, "Mendoza, San Juan and San Luis are split from Córdoba as Cuyo"),
    (1814, "Entre Ríos and Corrientes side with Artigas; Salta's intendancy is split in two"),
    (1815, "Misiones joins Artigas's League of the Free Peoples"),
    (1816, "Independence is declared at Tucumán on 9 July; Santa Fe joins Artigas's league"),
    (1820, "Central rule collapses; the provinces govern themselves; Entre Ríos becomes a republic"),
    (1821, "Catamarca leaves Tucumán; Entre Ríos's republic ends; Paraguay moves into Misiones"),
    (1834, "Jujuy splits from Salta: 14 provinces"),
    (1852, "Rosas, who ruled the Confederation from 1835, falls; Buenos Aires breaks away"),
    (1854, "Under the 1853 constitution, all of Entre Ríos is run as the capital district"),
    (1860, "Entre Ríos is a province again; Buenos Aires accepts the amended constitution"),
    (1861, "Buenos Aires wins at Pavón and rejoins the rest of the country"),
    (1870, "Paraguay is defeated in the War of the Triple Alliance; Misiones goes to Corrientes"),
    (1872, "The Chaco is made a national territory, though its peoples still hold most of it"),
    (1878, "Patagonia is made a governorate, though the Mapuche, Tehuelche and others still hold it"),
    (1879, "The Conquest of the Desert (to 1885): over 1,000 Mapuche killed and 15,000 displaced"),
    (1880, "The city of Buenos Aires is made the federal capital, apart from its province"),
    (1881, "A treaty with Chile sets the Andes border and splits Tierra del Fuego; Misiones becomes a territory"),
    (1884, "Patagonia and the Chaco are split into eight national territories"),
    (1900, "The Puna de Atacama, shared with Chile in 1899, becomes the Los Andes territory (to 1943)"),
    (1944, "The oil country around Comodoro Rivadavia becomes a military zone, until 1955"),
    (1951, "Chaco and La Pampa become provinces, named Presidente Perón and Eva Perón"),
    (1953, "Misiones becomes a province"),
    (1955, "Formosa, Neuquén, Río Negro and Chubut become provinces; Perón is overthrown"),
    (1956, "Santa Cruz becomes a province; Tierra del Fuego stays a national territory"),
    (1982, "Argentina and the United Kingdom fight a war over the Falkland Islands (Malvinas)"),
    (1990, "Tierra del Fuego, the last national territory, becomes a province"),
    (1996, "The City of Buenos Aires, made autonomous in 1994, elects its first head of government"),
]
CREDIT = "Dates: Wikipedia (\"Provinces of Argentina\" and others). Drawn with today's provinces; the military zone's lines are approximate."
NOTE = "Approximate: drawn with today's borders; until the 1870s the south of Buenos Aires, Córdoba, San Luis and Mendoza was still indigenous land."
PREV, NEXT = "Previous change", "Next change"
