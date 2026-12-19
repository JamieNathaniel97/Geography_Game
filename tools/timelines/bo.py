"""How Bolivia lost its borderlands (Timelines.md priority 2, kind B): like Russia's timeline, on Bolivia's own map, the
land Bolivia held or claimed from independence (1825): Tarija joining (1826); the coast and the Puna de Atacama, taken
by Chile in the War of the Pacific (1879); Acre, ceded to Brazil (1903); and the Chaco Boreal, lost to Paraguay in the
Chaco War (1932–1935).

Shapes: Bolivia's own land is the map's departments, all from 1825 but Tarija (1826). The coast (the Litoral) is Chile's
Antofagasta region north of 24° S, the border of the 1866 treaty, from Chile's own map. The Puna de Atacama is
Argentina's Los Andes territory of 1900–1943, drawn by hand from its limits (about 62,600 km²) and cut at 27° S, where the
grey land round Bolivia's map ends. Acre is Brazil's state of Acre, and the Chaco Boreal Paraguay's three Chaco
departments (Boquerón, Alto Paraguay and Presidente Hayes), from Natural Earth. The Chaco is "Claimed by Bolivia":
Paraguay claimed it too, and held its river shore.

View: the map zooms out to show all of them (BOX) once you leave today: they lie beyond Bolivia's own map.

Not drawn: the Amazon land given up to Brazil in 1867 (102,400 km², a caption), the strip south of 24° S claimed until
1866, and the border with Peru (settled in 1909).

Death toll: the Chaco War, 50,000–80,000 Bolivians and 35,000–50,000 Paraguayans killed (English Wikipedia, "Chaco War",
its infobox, 2026-12-19).

Facts from "Treaty of Ayacucho", "Treaty of Petrópolis", "Acre War", "Chaco War", "War of the Pacific", "Treaty of Peace
and Friendship of 1904 between Chile and Bolivia" and "Puna de Atacama dispute" (English Wikipedia), and "Territorio
Nacional de Los Andes" (Spanish Wikipedia), all read 2026-12-19.
"""
import functools

import shapely
from shapely.geometry import box

import tlkit

TITLE = "How Bolivia lost its borderlands"
KIND = "land"
MAP = "bo"
GROUP = "country"
SUBJECTS = ["BOL"]
MIN, MAX = 1825, 2024
INTRO = "Drag back through Bolivia's history"
WHO, WHOSE = "Bolivia", "Bolivia's"
NOTE = "Approximate: drawn with today's departments and neighbours' regions."
SPEED = 1100
TWO_LINE = True
# the lost lands lie beyond Bolivia's own map (Acre to 7° S, the Puna to 27° S): the view zooms out to them all
BOX = ((-74.6, -27.7), (-56.6, -6.6))
CREDIT = "Borders: the map's own and Natural Earth; the Puna by hand; approximate. Flags: Wikimedia Commons."
HOLDERS = {}


@functools.cache
def _parts():
    return tlkit.map_parts("bo")


INDEPENDENCE = "Spain (Upper Peru) at independence, in 1825"
DEPARTMENTS = [  # (part, piece id, name, year, from)
    ("BO-L", "lapaz", "La Paz", 1825, INDEPENDENCE),
    ("BO-O", "oruro", "Oruro", 1825, INDEPENDENCE),
    ("BO-P", "potosi", "Potosí", 1825, INDEPENDENCE),
    ("BO-C", "cochabamba", "Cochabamba", 1825, INDEPENDENCE),
    ("BO-H", "chuquisaca", "Chuquisaca (Sucre)", 1825, INDEPENDENCE),
    ("BO-S", "santacruz", "Santa Cruz", 1825, INDEPENDENCE),
    ("BO-B", "beni", "Beni", 1825, INDEPENDENCE),
    ("BO-N", "pando", "Pando", 1825, INDEPENDENCE + "; its northern border was set by the 1903 treaty with Brazil"),
    ("BO-T", "tarija", "Tarija", 1826,
     "the United Provinces of the Río de la Plata (Argentina): Tarija chose Bolivia in 1826, and Argentina dropped its "
     "claim in 1889"),
]
# Argentina's Los Andes territory (1900–1943): its limits, by hand (the west is pushed into Chile, and cut by the border),
# to 27° S, where the grey land round Bolivia's map ends (the territory reached a little further south)
PUNA = [(-69.5, -22.9), (-66.5, -22.9), (-66.15, -23.3), (-66.25, -24.0), (-66.45, -24.5), (-66.7, -25.0), (-66.95, -25.5),
        (-67.0, -26.2), (-67.2, -26.8), (-67.4, -27.0), (-69.5, -27.0)]


def pieces():
    P = _parts()
    simple = shapely.coverage_simplify([P[d[0]] for d in DEPARTMENTS], 0.01)  # (shared borders stay shared: no seams)
    out = [tlkit.piece(pid, name, g, [(y, None)], clip=False, tol=0, base=1, **{"from": fr})
           for (part, pid, name, y, fr), g in zip(DEPARTMENTS, simple)]
    bolivia = tlkit.union([v for k, v in P.items() if k.startswith("BO-")]).buffer(0.005)
    coast = tlkit.map_parts("cl")["CL-AN"].intersection(box(-72.0, -24.0, -66.0, -20.0))
    out.append(tlkit.piece("litoral", "The Litoral (Bolivia's coast, around Antofagasta)", coast, [(1825, 1879)], clip=False,
                           tol=0.01, **{"from": INDEPENDENCE + "; occupied by Chile in February 1879, left to it by the 1884 "
                                                              "truce, and ceded in the 1904 treaty"}))
    puna = tlkit.country("ARG").intersection(shapely.Polygon(PUNA)).difference(bolivia)
    out.append(tlkit.piece("puna", "The Puna de Atacama", puna, [(1825, 1879)], clip=False, tol=0.01,
                           **{"from": INDEPENDENCE + " (part of its Atacama province); occupied by Chile in 1879, given up "
                                                     "to Argentina in an 1889 treaty, and divided by an 1899 arbitration, "
                                                     "most of it going to Argentina"}))
    acre = tlkit.admin1("BRA", ["Acre"]).difference(bolivia)
    out.append(tlkit.piece("acre", "Acre", acre, [(1825, 1903)], clip=False, tol=0.01,
                           **{"from": INDEPENDENCE + ", confirmed by the 1867 treaty with Brazil; Brazilian rubber tappers "
                                                     "rose in 1899, and Bolivia ceded it in the Treaty of Petrópolis (1903)"}))
    chaco = tlkit.admin1("PRY", ["Boquerón", "Alto Paraguay", "Presidente Hayes"]).difference(bolivia)
    out.append(tlkit.piece("chaco", "The Chaco Boreal", chaco, [(1825, 1935)], clip=False, tol=0.01,
                           **{"as": "Claimed by Bolivia",
                              "from": "claimed by both Bolivia and Paraguay, which held the river shore; Paraguay won it in "
                                      "the Chaco War (1932–1935), and the 1938 treaty gave it three-quarters of the disputed land"}))
    return out


def today():
    """Today's border of Bolivia (the map's own outline), drawn dashed to compare with."""
    g = tlkit.union([v for k, v in _parts().items() if k.startswith("BO-")]).simplify(0.02)
    lines = [list(p.exterior.coords) for p in getattr(g, "geoms", [g]) if p.area > 0.05]
    return tlkit.rounded(shapely.MultiLineString(lines))


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1825, "Upper Peru becomes independent as Bolivia, named after Simón Bolívar", F(("bo-1825", "Bolivia, 1825–1826"))),
    (1826, "Tarija chooses to join Bolivia", F(("bo-1826", "Bolivia, 1826–1851"))),
    (1836, "Bolivia and Peru are joined in one confederation, until 1839"),
    (1866, "A treaty with Chile sets the border in the desert at 24° S"),
    (1867, "A treaty with Brazil keeps Acre for Bolivia, but gives up Amazon land north of it"),
    (1879, "Chile occupies Bolivia's coast: the War of the Pacific", F(("bo", "Bolivia, since 1851"), ("cl", "Chile"))),
    (1884, "A truce leaves the coast to Chile, cutting Bolivia off from the sea"),
    (1889, "Bolivia gives up the Puna de Atacama to Argentina, which drops its claim to Tarija"),
    (1899, "Brazilian rubber tappers in Acre rise against Bolivia: the Acre War"),
    (1903, "The Treaty of Petrópolis: Bolivia cedes Acre to Brazil"),
    (1904, "The peace treaty cedes the coast to Chile, which builds Bolivia a railway to the sea"),
    (1932, "The Chaco War with Paraguay begins, over land thought to hold oil", F(("py-1842", "Paraguay, 1842–1954"))),
    (1935, "The war ends with Paraguay holding most of the Chaco: 85,000 to 130,000 killed"),
    (1938, "The peace treaty gives Paraguay three-quarters of the disputed Chaco"),
]
