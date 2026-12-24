"""How Saudi Arabia was united (Timelines.md priority 2, kind B): like Russia's timeline, on Saudi Arabia's own map, the
land the Saudi state held from Ibn Saud's capture of Riyadh (1902): Qassim (1906), al-Hasa (1913), Asir (1920), Ha'il
and the north (1921), al-Jawf (1922), the Hejaz (1924–1925), and Najran and Jazan after the war with Yemen (1934); and
the Yemeni coast its army held for a few weeks in 1934.

Shapes: the map's own regions, each drawn from the year most of it came under Saudi rule (its card's "from" says how);
the Yemeni coast from Midi to Hodeida is cut by hand from the map's Yemen. Approximate: the regions are today's, and
the empty south (the Rub' al Khali) had no fixed borders until treaties with Qatar (1965), the UAE (1974), Oman (1990)
and Yemen (2000). Al-Baha is drawn with the Hejaz (1924); no source found gives its own year.

Facts from "Unification of Saudi Arabia", "Emirate of Jabal Shammar", "Idrisid Emirate of Asir", "Asir Province",
"Al-Jawf Province", "Saudi conquest of Hejaz" and "Saudi–Yemeni war (1934)" (English Wikipedia).
"""
import functools

import shapely

import tlkit

TITLE = "How Saudi Arabia was united"
KIND = "land"
MAP = "sa"
GROUP = "country"
SUBJECTS = ["SAU"]
MIN, MAX = 1902, 2024
INTRO = "Drag back through Saudi Arabia's history"
WHO, WHOSE = "the Saudi state", "the Saudi state's"
NOTE = ("The Saudi state: the Emirate of Riyadh (1902), the Sultanate of Nejd (1921), the Kingdom of Hejaz and Nejd "
        "(1926) and Saudi Arabia (from 1932). Approximate: drawn with today's regions.")
SPEED = 1100
TWO_LINE = True
CREDIT = "Borders: the map's own; approximate. Flags: Wikimedia Commons (public domain)."
HOLDERS = {}


@functools.cache
def _parts():
    return tlkit.map_parts("sa")


# the Tihamah coast of Yemen that Saudi forces took in April–May 1934 (Midi, Luhayya, Hodeida), handed back after Taif
TIHAMAH = shapely.Polygon([(42.55, 16.45), (43.2, 16.45), (43.3, 15.6), (43.2, 14.65), (42.8, 14.65), (42.6, 15.3)])

REGIONS = [  # (part, piece id, name, year, from)
    ("SA-01", "riyadh", "Riyadh and southern Najd", 1902,
     "the Emirate of Jabal Shammar (the Rashidis), which took Riyadh in 1891; the rest of southern Najd joined in 1902–1904"),
    ("SA-05", "qassim", "Qassim", 1906, "the Rashidis, after battles from 1904 to April 1906"),
    ("SA-04", "east", "Al-Hasa and Qatif (the Eastern Province)", 1913,
     "the Ottoman Empire, which had held al-Hasa since 1871; the desert south had no fixed borders until 1965–1990"),
    ("SA-14", "asir", "Asir", 1920, "its own emirs, the Al Aid, at Abha (the Ottomans' until 1918); the rest of Asir by 1923"),
    ("SA-06", "hail", "Ha'il (Jabal Shammar)", 1921, "the Emirate of Jabal Shammar (the Rashidis), which surrendered on 2 November 1921"),
    ("SA-08", "north", "The northern borderlands", 1921,
     "Shammar and Anizah tribal land; the border with Iraq was drawn at Uqair in 1922, with a neutral zone until 1981"),
    ("SA-12", "jawf", "Al-Jawf", 1922, "once the Rashidis' (Jabal Shammar's); under a Saudi governor from 1922"),
    ("SA-02", "makkah", "Mecca, Ta'if and Jeddah", 1924,
     "the Kingdom of Hejaz: Ta'if and Mecca fell in 1924, Jeddah in December 1925"),
    ("SA-11", "baha", "Al-Baha", 1924, "the Ghamid and Zahran tribes' highlands, between the Hejaz and Asir (taken with the Hejaz)"),
    ("SA-03", "madinah", "Medina", 1925, "the Kingdom of Hejaz; Medina surrendered in December 1925"),
    ("SA-07", "tabuk", "Tabuk and the northern Hejaz", 1925, "the Kingdom of Hejaz (Aqaba and Ma'an went to Transjordan in 1925)"),
    ("SA-10", "najran", "Najran", 1934, "claimed by Yemen; taken in April 1934 and confirmed by the Treaty of Taif (June 1934)"),
    ("SA-09", "jazan", "Jazan", 1934,
     "the Idrisid Emirate of Asir: a Saudi protectorate from November 1930, annexed by the Treaty of Taif (1934)"),
]


def pieces():
    P = _parts()
    simple = shapely.coverage_simplify([P[r[0]] for r in REGIONS], 0.01)  # (shared borders stay shared: no seams)
    out = [tlkit.piece(pid, name, g, [(y, None)], clip=False, tol=0, base=1, **{"from": fr})
           for (part, pid, name, y, fr), g in zip(REGIONS, simple)]
    coast = P["T-YEM"].intersection(TIHAMAH)
    out.append(tlkit.piece("tihamah", "The Tihamah coast of Yemen, to Hodeida", coast, [(1934, 1934)], clip=False, tol=0.01,
                           **{"as": "Occupied by the Saudi state",
                              "from": "the Kingdom of Yemen: taken in April–May 1934, and handed back after the Treaty of Taif"}))
    return out


def today():
    """Today's border of Saudi Arabia (the map's own outline), drawn dashed to compare with."""
    g = tlkit.union([v for k, v in _parts().items() if k.startswith("SA-")]).simplify(0.02)
    lines = [list(p.exterior.coords) for p in getattr(g, "geoms", [g]) if p.area > 0.05]
    return tlkit.rounded(shapely.MultiLineString(lines))


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1902, "Ibn Saud and about 40 men retake Riyadh from the Rashidis"),
    (1906, "Victory in Qassim ends the Rashidis' rule there"),
    (1913, "Ibn Saud takes al-Hasa and Qatif from the Ottoman Empire"),
    (1915, "A treaty with Britain makes Ibn Saud's lands a British protectorate", F(("uk", "the United Kingdom"))),
    (1920, "Saudi forces take Abha, capital of the Asir highlands"),
    (1921, "Ha'il falls; Ibn Saud, now Sultan of Nejd, ends the Rashidi emirate", F(("nejd-1921", "the Sultanate of Nejd"))),
    (1922, "Al-Jawf joins; the Uqair conference draws borders with Kuwait and Iraq"),
    (1924, "Ibn Saud's forces take Ta'if and Mecca from the Kingdom of Hejaz"),
    (1925, "Medina and Jeddah surrender: all of the Hejaz is now Ibn Saud's"),
    (1926, "Ibn Saud is proclaimed King of the Hejaz", F(("hejaznejd-1926", "the Kingdom of Hejaz and Nejd"))),
    (1927, "In the Treaty of Jeddah, Britain recognises Ibn Saud's independence"),
    (1929, "His Ikhwan tribal army revolts and is defeated at Sabilla"),
    (1930, "The Idrisid emirate of Jazan becomes a Saudi protectorate"),
    (1932, "The kingdom is renamed Saudi Arabia", F(("sa-1932", "Saudi Arabia, 1932–1934"))),
    (1934, "After a short war with Yemen, the Treaty of Taif settles the south",
     F(("sa-1934", "Saudi Arabia, 1934–1938"), ("yemen-1927", "the Kingdom of Yemen"))),
    (1938, "Oil is found at Dammam", F(("sa-1938", "Saudi Arabia, 1938–1973"))),
    (1953, "Ibn Saud dies; his son Saud becomes king"),
    (2000, "A treaty with Yemen fixes the southern border"),
]
