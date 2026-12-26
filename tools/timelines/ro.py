"""How Romania's borders changed (Timelines.md priority 3, kind B): like Russia's timeline, on Romania's own map, the land of
the two principalities that chose one prince in 1859, and of the Romania they became: southern Bessarabia given up for
Dobruja (1878), Southern Dobruja (1913), Bessarabia, Bukovina and Transylvania (1918); all that it lost in the summer of 1940;
the war beside Germany, with Transnistria occupied (1941–1944); and the borders since.

Colours: Romania's own land in the map's history colour; Transnistria, which it ran but never annexed, in a second one (TINTS).

Shapes: Romania's own map and the grey land round it, cut along today's counties (Transylvania with the Banat, Crișana and
Maramureș; Dobruja), Bulgaria's provinces (Dobrich and Silistra), Ukraine's districts of 2006 (Khotyn, Kelmentsi, Sokyriany and
Novoselytsia with Bessarabia; Hertsa) and the Dniester and the Southern Bug (Natural Earth). By hand, from the towns on either side: the 1940
line through Transylvania, the 1856 one through Bessarabia, Bukovina's old border with Moldavia, Orșova, and the north of
Transnistria. Not drawn: the strips of the Carpathians ceded for a few months in 1918, the years the Central Powers held
Wallachia and Dobruja (1916–1918, a caption), Snake Island and the islands of the Danube.

Facts from English Wikipedia, in my own words: "Unification of Moldavia and Wallachia", "United Principalities", "Romanian War of
Independence", "Treaty of Berlin (1878)", "Southern Bessarabia", "Northern Dobruja", "Southern Dobruja", "Treaty of Bucharest
(1913)", "Romania in World War I", "Union of Bessarabia with Romania", "Union of Bukovina with Romania", "Union of
Transylvania with Romania", "Greater Romania", "Soviet occupation of Bessarabia and Northern Bukovina", "Hertsa region",
"Second Vienna Award", "Northern Transylvania", "Treaty of Craiova", "Romania in World War II", "Transnistria Governorate",
"The Holocaust in Romania", "1944 Romanian coup d'état", "Paris Peace Treaties, 1947", "Michael I of Romania", "Romanian
revolution" and "Flag of Romania", all read 2026-12-26.
"""
import functools

import shapely
from shapely.geometry import box

import tlkit

TITLE = "How Romania's borders changed"
KIND = "land"
MAP = "ro"
GROUP = "country"
SUBJECTS = ["ROU"]
MIN, MAX = 1859, 2024
INTRO = "Drag back through Romania's history"
WHO, WHOSE = "Romania", "Romania's"
NOTE = "Approximate: drawn along today's counties and districts, and by hand. Until 1878 Romania was under the Ottoman sultan."
SPEED = 1100
TWO_LINE = True
BOX = ((20.1, 43.2), (32.0, 49.3))  # (to the Southern Bug)
CREDIT = "Borders: the map's own, Natural Earth and geoBoundaries; some by hand; approximate. Flags: Wikimedia Commons."
HOLDERS = {}
TINTS = {"war": ("Held in war, not annexed", "#8a5cc7")}
TRANSYLVANIA = "AB AR BH BN BV CJ CS CV HD HR MM MS SB SJ SM TM".split()
# the Banat's strip along the Danube at the Iron Gates (Orșova), Hungary's until 1918, in today's Mehedinți
ORSOVA = shapely.Polygon([(21.9, 44.4), (22.3, 44.55), (22.47, 44.67), (22.49, 44.76), (22.43, 44.88), (22.4, 45.0), (22.35, 45.15), (21.9, 45.1)])
# Bukovina's south in today's Suceava: Rădăuți, Suceava, Câmpulung and Vatra Dornei; Moldavia's border with it, from the mountains to the Siret
SOUTH_BUKOVINA = shapely.Polygon([(24.7, 47.24), (25.0, 47.22), (25.2, 47.29), (25.36, 47.325), (25.5, 47.345), (25.68, 47.37), (25.85, 47.39), (25.98, 47.44), (26.1, 47.47), (26.12, 47.52), (26.2, 47.55),
                                  (26.33, 47.56), (26.36, 47.6), (26.3, 47.65), (26.27, 47.7), (26.27, 47.76), (26.18, 47.82), (26.14, 47.88), (26.1, 47.93), (26.1, 48.1), (24.7, 48.1)])
# the Second Vienna Award's line (30 August 1940), from the plain south of Salonta to the Carpathians east of Brașov: Oradea, Huedin, Cluj, Târgu
# Mureș, Cristuru, Baraolt and Sfântu Gheorghe to its north, Beiuș, Turda, Sărmașu, Târnăveni, Sighișoara, Rupea and Brașov to its south
VIENNA = [(21.2, 46.62), (21.42, 46.66), (21.56, 46.72), (21.72, 46.75), (21.82, 46.85), (21.95, 46.95), (22.1, 46.98), (22.35, 46.97), (22.55, 46.93), (22.75, 46.88), (22.95, 46.79), (23.15, 46.74), (23.3, 46.71),
          (23.45, 46.71), (23.6, 46.71), (23.72, 46.73), (23.9, 46.71), (24.02, 46.74), (24.06, 46.84), (24.2, 46.85), (24.32, 46.76), (24.3, 46.6), (24.38, 46.5), (24.5, 46.46), (24.65, 46.42), (24.78, 46.36),
          (24.9, 46.27), (25.05, 46.22), (25.2, 46.14), (25.35, 46.09), (25.45, 46.02), (25.53, 45.95), (25.62, 45.87), (25.7, 45.8), (25.8, 45.755), (25.95, 45.75), (26.1, 45.76), (26.25, 45.72), (26.5, 45.76)]
NORTH_TRANSYLVANIA = shapely.Polygon(VIENNA + [(27.0, 45.8), (27.0, 48.6), (21.0, 48.6)])
# the south of Bessarabia, returned to Moldavia in 1856 (Cahul, Bolgrad and Izmail): from the Black Sea by Lake Burnas to the Prut at Cotul Morii
SOUTH_BESSARABIA = shapely.Polygon([(30.3, 45.7), (30.16, 45.86), (30.05, 45.96), (29.8, 45.95), (29.55, 45.89), (29.3, 45.85), (29.0, 45.81), (28.78, 45.8), (28.68, 45.9), (28.64, 46.05), (28.6, 46.25),
                                    (28.52, 46.42), (28.42, 46.6), (28.3, 46.78), (28.1, 46.9), (27.9, 46.9), (27.9, 45.0), (30.3, 45.0)])


@functools.cache
def _parts():
    return tlkit.map_parts("ro")


@functools.cache
def lands():
    P = _parts()
    own = lambda *ids: tlkit.union(*[P["RO-" + i] for i in ids])
    orsova, sbuk = own("MH").intersection(ORSOVA), own("SV").intersection(SOUTH_BUKOVINA)
    trans = tlkit.union(own(*TRANSYLVANIA), orsova)
    north = trans.intersection(NORTH_TRANSYLVANIA)
    out = {"dobruja": own("CT", "TL"), "bukovina": sbuk, "ntrans": north, "strans": trans.difference(north)}
    out["kingdom"] = tlkit.union(*[g for k, g in P.items() if k.startswith("RO-")]).difference(tlkit.union(*out.values()))
    out = {k: tlkit.polygonal(g) for k, g in out.items()}
    out = dict(zip(out, [tlkit.polygonal(g) for g in shapely.coverage_simplify(list(out.values()), 0.005)]))  # (shared borders stay shared: no seams)
    ukr, mda = P["T-UKR"], P["T-MDA"]
    dniester, bug = tlkit.river10("Dniester", 26.4, 46.0, 30.6, 48.7), tlkit.river10("Southern Bug", 28.2, 46.5, 32.2, 49.2)
    right = shapely.Polygon(dniester + [(30.6, 45.0), (25.5, 45.0), (25.5, 48.6)])  # (the Dniester's right bank)
    cher = tlkit.admin1("UKR", ["Chernivtsi"])
    khotyn = tlkit.districts("ua", "ADM2", "Khotyn, Kelmentsi, Sokyriany, Novoselytsia")
    hertsa = tlkit.districts("ua", "ADM2", "Hertsa")
    buk = tlkit.split(ukr.intersection(cher), {"hertsa": hertsa, "khotyn": khotyn,
                                               "nbukovina": tlkit.districts("ua", "ADM2", "Chernivtsi, Kitsman, Zastavna, Storozhynets, Vyzhnytsia, Putyla, Hlyboka")}, reach=0.2)
    out["hertsa"], out["nbukovina"] = buk["hertsa"], buk["nbukovina"]
    budjak = ukr.intersection(tlkit.admin1("UKR", ["Odessa"])).intersection(right)
    bess = tlkit.union(mda.intersection(right), budjak, buk["khotyn"])
    out["sbessarabia"] = bess.intersection(SOUTH_BESSARABIA)
    out["bessarabia"] = bess.difference(SOUTH_BESSARABIA)
    # Transnistria: from the Dniester to the Southern Bug, with Mohyliv-Podilskyi and Zhmerynka in the north
    trn = shapely.Polygon([p for p in dniester if p[0] > 27.56] + [(30.5, 45.9), (31.4, 46.3), (31.62, 46.6), (31.9, 46.75), (31.98, 46.95), (31.9, 47.1)]
                          + [p for p in bug[::-1] if p[1] < 49.08] + [(28.1, 49.09), (27.8, 49.02), (27.62, 48.9), (27.56, 48.7)])
    out["transnistria"] = tlkit.union(ukr, mda).intersection(trn).difference(tlkit.union(bess, box(31.95, 46.0, 33, 47.2)))
    out["sdobruja"] = P["T-BGR"].intersection(tlkit.admin1("BGR", ["Dobrich", "Silistra"]))
    return {k: tlkit.polygonal(g) for k, g in out.items()}


BASE = ("kingdom", "dobruja", "bukovina", "ntrans", "strans")
SOVIET = "taken by the Soviet Union in 1940, retaken beside Germany in 1941, and lost again in 1944"


def pieces():
    L = lands()

    def P(pid, name, held, fr, **k):
        base = {"base": 1} if pid in BASE else {}
        return tlkit.piece(pid, name, L[pid], held, clip=False, tol=0 if base else 0.006, **base, **{"from": fr}, **k)

    return [
        P("kingdom", "Wallachia and western Moldavia", [(MIN, None)], "two principalities under the Ottoman sultan, which elected the same prince in 1859"),
        P("dobruja", "Northern Dobruja", [(1878, None)], "the Ottoman Empire, by the Treaty of Berlin (1878), in return for southern Bessarabia"),
        P("strans", "Transylvania and the Banat", [(1918, None)], "Hungary, in Austria-Hungary: its Romanians voted for the union on 1 December 1918, and the Treaty of Trianon confirmed it in 1920"),
        P("ntrans", "Northern Transylvania", [(1918, 1940), (1944, None)],
          "Hungary, in Austria-Hungary (1918); given back to Hungary by Germany and Italy in 1940, retaken in 1944, and Romania's by the peace treaty of 1947"),
        P("bukovina", "Southern Bukovina", [(1918, None)], "Austria, in Austria-Hungary: a congress in Chernivtsi voted for the union in November 1918"),
        P("nbukovina", "Northern Bukovina", [(1918, 1940), (1941, 1944)], "Austria, in Austria-Hungary (1918); " + SOVIET),
        P("hertsa", "Hertsa", [(MIN, 1940), (1941, 1944)], "Moldavia; " + SOVIET),
        P("sbessarabia", "Southern Bessarabia", [(MIN, 1878), (1918, 1940), (1941, 1944)],
          "Russia, which returned it to Moldavia in 1856, took it back in 1878, and lost it with the rest of Bessarabia in 1918; " + SOVIET),
        P("bessarabia", "Bessarabia", [(1918, 1940), (1941, 1944)], "Russia: its council voted for the union in April 1918; " + SOVIET),
        P("sdobruja", "Southern Dobruja", [(1913, 1940)], "Bulgaria, by the Treaty of Bucharest (1913); returned to Bulgaria by the Treaty of Craiova (1940)"),
        P("transnistria", "Transnistria", [(1941, 1944)], "the Soviet Union, in the war; Romania ran it, and deported Jews and Roma there, where most of them died", **{"as": "Occupied by Romania", "tint": "war"}),
    ]


def today():
    """Today's border of Romania (the map's own outline), drawn dashed to compare with."""
    g = tlkit.union(*[v for k, v in _parts().items() if k.startswith("RO-")]).simplify(0.01)
    lines = [list(p.exterior.coords) for p in getattr(g, "geoms", [g]) if p.area > 0.02]
    return tlkit.rounded(shapely.MultiLineString(lines))


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1859, "Moldavia and Wallachia, under the Ottoman sultan, elect the same prince"),
    (1862, "The two become one country, soon called Romania"),
    (1866, "Carol, a German prince, is chosen to rule"),
    (1877, "Romania declares independence, and fights the Ottomans beside Russia"),
    (1878, "Independent, Romania must swap southern Bessarabia for Dobruja"),
    (1881, "Romania becomes a kingdom", F(("ro", "Romania"))),
    (1913, "After the Second Balkan War, Bulgaria gives up Southern Dobruja"),
    (1916, "Romania joins the First World War; the Central Powers take Bucharest"),
    (1918, "Bessarabia, Bukovina and Transylvania vote to join Romania"),
    (1920, "The Treaty of Trianon sets the border with Hungary"),
    (1940, "In one summer Romania loses a third of its land, to three neighbours"),
    (1941, "Beside Germany, Romania retakes Bessarabia, and goes on to the Bug"),
    (1942, "280,000 to 380,000 Jews are killed in the lands Romania holds, by 1944"),
    (1944, "King Michael changes sides; the Soviet Union keeps the lands to the east"),
    (1947, "A peace treaty sets today's borders; the communists end the monarchy"),
    (1989, "A revolution ends communist rule; over 1,000 people are killed", F(("ro-1965", "Romania, 1965–1989"))),
    (2007, "Romania joins the European Union", F(("ro", "Romania"))),
]
