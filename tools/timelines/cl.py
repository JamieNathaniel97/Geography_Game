"""How Chile grew (Timelines.md priority 2, kind B): like Russia's timeline, on Chile's own map, the land Chile held from
independence (1818): Valdivia (1820) and Chiloé (1826), taken from Spain; the Strait of Magellan (1843); the Occupation
of Araucanía, the Mapuche's land (1861–1883); the desert border with Bolivia (1866); the War of the Pacific (1879–1884),
which took Bolivia's coast and Peru's Tarapacá, Tacna and Arica; Aysén (1881); Easter Island (1888); and Tarata (1925)
and Tacna (the Treaty of Lima, 1929), returned to Peru.

Shapes: the map's own regions, cut by hand along straight lines where they were gained in parts: the Arauco coast
(south of 37.3° S, west of the Nahuelbuta range at 72.95° W), Araucanía at the Malleco (37.9° S) and the Cautín
(38.75° S), Los Lagos at 41.3° S (Chiloé's mainland to the south), and Antofagasta at 24° S (the 1866 border). Easter
Island is the map's inset. Tacna is Natural Earth's region of Peru south of the Sama river (drawn by hand), and Tarata
its province of that name south of that line (geoBoundaries, CC BY 3.0 IGO). Approximate: the frontier lines in
Araucanía moved in steps, and the north's colonial border with Bolivia was never fixed.

Facts from "Occupation of Araucanía", "War of the Pacific", "Treaty of Ancón", "Tacna–Arica compromise", "Chiloé
Archipelago", "Capture of Valdivia", "Fuerte Bulnes", "Magallanes Region", "Aysén Region", "Easter Island", "Boundary
treaty of 1881 between Chile and Argentina", "Treaty of Peace and Friendship of 1904 between Chile and Bolivia" and
"Puna de Atacama dispute" (English Wikipedia), and "Provincia de Tacna (Chile)" (Spanish Wikipedia), all read
2026-12-19; "Provincia de Tarata" (Spanish Wikipedia), read 2026-12-23.
"""
import functools

import shapely
from shapely.geometry import box

import tlkit

TITLE = "How Chile grew"
KIND = "land"
MAP = "cl"
GROUP = "country"
SUBJECTS = ["CHL"]
MIN, MAX = 1818, 2024
INTRO = "Drag back through Chile's history"
WHO, WHOSE = "Chile", "Chile's"
NOTE = "Approximate: drawn with today's regions, cut by hand where they were gained in parts."
SPEED = 1100
TWO_LINE = True
CREDIT = ("Borders: the map's own, Natural Earth and geoBoundaries (CC BY 3.0 IGO); approximate. Flag: Wikimedia "
          "Commons (public domain).")
HOLDERS = {}


@functools.cache
def _parts():
    return tlkit.map_parts("cl")


INDEPENDENCE = "Spain: Chile declared its independence in February 1818"
# (piece id, name, the part it is cut from, the cut (a box, or None for the whole part), year held from, gained from)
SOUTH_OF_BIOBIO_COAST = box(-75.0, -38.6, -72.95, -37.3)
PIECES = [
    ("atacama", "Atacama (Copiapó)", "CL-AT", None, 1818, INDEPENDENCE + "; Bolivia claimed the desert north of Copiapó"),
    ("coquimbo", "Coquimbo", "CL-CO", None, 1818, INDEPENDENCE),
    ("valparaiso", "Valparaíso and the Juan Fernández Islands", "CL-VS", "mainland", 1818, INDEPENDENCE),
    ("santiago", "Santiago", "CL-RM", None, 1818, INDEPENDENCE),
    ("ohiggins", "O'Higgins", "CL-LI", None, 1818, INDEPENDENCE),
    ("maule", "Maule", "CL-ML", None, 1818, INDEPENDENCE),
    ("nuble", "Ñuble", "CL-NB", None, 1818, INDEPENDENCE),
    ("biobio", "Biobío (Concepción)", "CL-BI", "minus-arauco", 1818,
     INDEPENDENCE + "; south of the Biobío river, only the frontier forts and farms were Chile's"),
    ("arauco", "The Arauco coast (Lebu, Cañete)", "CL-BI", "arauco", 1862,
     "the Mapuche (the coast's Lafkenche): occupied from 1862, when Lebu was founded"),
    ("malleco", "Malleco (Angol)", "CL-AR", box(-74.0, -37.9, -70.5, -37.0), 1862,
     "the Mapuche: the army advanced to the Malleco river from 1861, and refounded Angol in 1862"),
    ("cautin", "Between the Malleco and the Cautín (Victoria, Temuco)", "CL-AR", box(-74.0, -38.75, -70.5, -37.9), 1881,
     "the Mapuche: taken in 1881, when Temuco was founded"),
    ("tolten", "South of the Cautín (Villarrica)", "CL-AR", box(-74.0, -40.0, -70.5, -38.75), 1883,
     "the Mapuche: taken in 1882–1883; the refounding of Villarrica in 1883 ended their independence"),
    ("valdivia", "Los Ríos (Valdivia)", "CL-LR", None, 1820, "Spain: Lord Cochrane's men took Valdivia's forts in February 1820"),
    ("osorno", "Osorno and Lake Llanquihue", "CL-LL", box(-75.0, -41.3, -71.0, -40.0), 1820,
     "Spain: taken in 1820, after Valdivia; German settlers came from the 1850s"),
    ("chiloe", "Chiloé and the mainland to its south", "CL-LL", box(-76.0, -44.5, -71.0, -41.3), 1826,
     "Spain: Chiloé, its last stronghold, surrendered in January 1826 (the Treaty of Tantauco)"),
    ("aysen", "Aysén", "CL-AI", None, 1881,
     "nearly empty (Melinka, on the Guaitecas islands, was settled in 1859): the 1881 treaty with Argentina left it to "
     "Chile, and a 1902 arbitration drew its border"),
    ("magallanes", "Magallanes and Chile's Tierra del Fuego", "CL-MA", None, 1843,
     "the Aónikenk, Selk'nam, Kawésqar and Yaghan peoples' land, claimed by Chile and Argentina: Chile founded Fort Bulnes on "
     "the Strait in 1843, and the 1881 treaty divided Tierra del Fuego"),
    ("rapanui", "Easter Island (Rapa Nui)", "CL-VS", "island", 1888, "the Rapa Nui people: annexed on 9 September 1888"),
    ("paposo", "Taltal and Paposo (24° to 25° S)", "CL-AN", box(-72.0, -26.5, -66.0, -24.0), 1866,
     "disputed with Bolivia, until the 1866 treaty set the border at 24° S"),
    ("litoral", "Antofagasta (Bolivia's coast)", "CL-AN", box(-72.0, -24.0, -66.0, -20.0), 1879,
     "Bolivia: occupied in February 1879; Chile kept it under the 1884 truce, and Bolivia ceded it in the 1904 treaty"),
    ("tarapaca", "Tarapacá (Iquique)", "CL-TA", None, 1879, "Peru: taken in November 1879, and ceded by the Treaty of Ancón (1883)"),
    ("arica", "Arica and Parinacota", "CL-AP", None, 1880,
     "Peru: taken in June 1880; the Treaty of Ancón (1883) left Tacna and Arica to Chile until a vote, which was never "
     "held; the Treaty of Lima (1929) kept Arica in Chile"),
]
EXTRA = {"arica": {"as": "Held by Chile", "as_to": 1929}}  # (held by Chile from 1880, Chile's from 1929)
EASTER_INSET = box(-82.5, -28.5, -80.5, -26.5)  # (the map draws Easter Island as an inset near the coast)
# Tacna (Chile's 1884–1929, north to the Sama river): the Sama, by hand, from its mouth to the Bolivian border
SAMA = [(-71.0, -18.12), (-70.85, -18.0), (-70.6, -17.75), (-70.35, -17.6), (-70.1, -17.48), (-69.9, -17.38), (-69.3, -17.2)]


def south_of_sama():
    return shapely.Polygon(SAMA + [(-69.3, -18.6), (-71.0, -18.6)])


@functools.cache
def tarata():
    """Tarata, the province of Peru's Tacna region that came back first, in 1925 (geoBoundaries' provinces, fitted to
    the region as Peru's own map has it). Chile held its part south of the Sama."""
    provinces = tlkit.ROOT / "tools/downloads/pe/geoboundaries/PER_ADM2_simplified.geojson"
    return tlkit.cut_subparts("pe", provinces, "shapeName",
                              {"PE-TAC": ["Tarata", "Tacna", "Jorge Basadre", "Candarave"]})["Tarata"]


def _shape(part, cut):
    g = _parts()[part]
    if cut is None:
        return g
    if cut == "mainland":
        return g.difference(EASTER_INSET)
    if cut == "island":
        return g.intersection(EASTER_INSET)
    if cut == "arauco":
        return g.intersection(SOUTH_OF_BIOBIO_COAST)
    if cut == "minus-arauco":
        return g.difference(SOUTH_OF_BIOBIO_COAST)
    return g.intersection(cut)


def pieces():
    P = _parts()
    own = [_shape(part, cut) for _, _, part, cut, _, _ in PIECES]
    simple = shapely.coverage_simplify(own, 0.01)  # (shared borders stay shared: no seams)
    out = [tlkit.piece(pid, name, g, [(y, None)], clip=False, tol=0, base=1, **{"from": fr}, **EXTRA.get(pid, {}))
           for (pid, name, part, cut, y, fr), g in zip(PIECES, simple)]
    chile = tlkit.union([v for k, v in P.items() if k.startswith("CL-")])
    both = tlkit.admin1("PER", ["Tacna"]).intersection(south_of_sama()).difference(chile.buffer(0.005))
    tacna, tar = shapely.coverage_simplify(
        [tlkit.polygonal(g) for g in (both.difference(tarata()), both.intersection(tarata()))], 0.01)
    out.append(tlkit.piece("tacna", "Tacna", tacna, [(1880, 1929)], clip=False, tol=0,
                           **{"as": "Held by Chile",
                              "from": "Peru: taken in May 1880, held until a vote that was never held, and returned by the "
                                      "Treaty of Lima (1929)"}))
    out.append(tlkit.piece("tarata", "Tarata", tar, [(1880, 1925)], clip=False, tol=0,
                           **{"as": "Held by Chile",
                              "from": "Peru: taken in 1880 and held with Tacna, though Peru said the Treaty of Ancón "
                                      "didn't cover it; returned on 1 September 1925, by a ruling of the US president, "
                                      "Calvin Coolidge"}))
    return out


def today():
    """Today's border of Chile (the map's own outline), drawn dashed to compare with."""
    g = tlkit.union([v for k, v in _parts().items() if k.startswith("CL-")]).simplify(0.02)
    lines = [list(p.exterior.coords) for p in getattr(g, "geoms", [g]) if p.area > 0.05]
    return tlkit.rounded(shapely.MultiLineString(lines))


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1818, "Chile declares its independence; victory at Maipú secures it", F(("cl", "Chile"))),
    (1820, "Lord Cochrane's ships take Valdivia, Spain's fortress in the south"),
    (1826, "Chiloé, Spain's last stronghold, surrenders and joins Chile"),
    (1843, "Fort Bulnes claims the Strait of Magellan for Chile"),
    (1862, "The army advances into Mapuche land: the Occupation of Araucanía (1861–1883)"),
    (1866, "A treaty with Bolivia sets the border in the desert at 24° S"),
    (1879, "The War of the Pacific: Chile takes Bolivia's coast and Peru's Tarapacá"),
    (1880, "Chile takes Tacna and Arica from Peru, and in 1881 occupies Lima"),
    (1881, "The army founds Temuco; a treaty with Argentina sets the Andes as the border"),
    (1883, "Peace with Peru, which cedes Tarapacá; Villarrica falls, ending Mapuche independence"),
    (1888, "Chile annexes Easter Island (Rapa Nui)"),
    (1902, "A British arbitration draws the southern border with Argentina"),
    (1904, "Bolivia, in a peace treaty, cedes its coast and is left landlocked"),
    (1925, "A US ruling returns Tarata to Peru; the vote on Tacna and Arica is never held"),
    (1929, "The Treaty of Lima: Tacna returns to Peru, and Arica stays Chilean"),
    (1984, "A treaty with Argentina, brokered by the Pope, settles the Beagle Channel islands"),
]
