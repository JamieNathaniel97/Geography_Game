"""How Finland's borders changed (Timelines.md priority 3, kind B): like Russia's timeline, on Finland's own map, the land of the
Grand Duchy of Finland under Russia's tsars (1809–1917) and of independent Finland: Old Finland joined (1812), Petsamo
gained (1920), Karelia and part of Salla lost (1940), retaken with East Karelia occupied (1941), and lost again with
Petsamo (1944); the Soviet bases at Hanko (1940–1941) and Porkkala (1944–1956).

Colours: Finland's own land in the map's history colour; land it held in war but never made its own, East Karelia
(1941–1944) and Repola with Porajärvi (1918–1921), in a second one (TINTS).

Shapes: Finland's own map and the grey land round it. The lost lands' outer borders are drawn by hand (_nordic.py), to within
about 10 km; the inner ones are today's border. Their areas come out within a few per cent of the ones ceded. Not drawn: the
islands of the Gulf of Finland ceded in 1940 (specks), and the swap of Sestroretsk in 1864. The front of 1941–1944 is where
it stood in 1942–1943.

Facts from English Wikipedia, in my own words: "Grand Duchy of Finland", "Old Finland", "Finnish Civil War", "Treaty of Tartu
(Finland–Russia)", "Petsamo Province", "Reboly", "Åland Islands dispute", "Winter War" (12 per cent of the people left: 422,000
to 450,000), "Moscow Peace Treaty", "Continuation War", "Finnish military administration in Eastern Karelia", "Moscow
Armistice", "Porkkala Naval Base", "East Karelian Uprising" (Repola and Porajärvi) and "Finland–NATO relations", all read
2026-12-26. Jäniskoski, sold in 1947: "Petsamo Province".
"""
import functools

import shapely
from shapely.geometry import box

import tlkit
from timelines import _nordic as N

TITLE = "How Finland's borders changed"
KIND = "land"
MAP = "fi"
GROUP = "country"
SUBJECTS = ["FIN"]
MIN, MAX = 1809, 2024
INTRO = "Drag back through Finland's history"
WHO, WHOSE = "Finland", "Finland's"
NOTE = "Approximate: the old border in the east is drawn by hand. Until 1917 Finland was a grand duchy under Russia's tsars."
SPEED = 1100
TWO_LINE = True
BOX = ((18.6, 59.3), (35.3, 70.3))  # (to Lake Onega and Petsamo)
CREDIT = "Borders: the map's own and Natural Earth; the lost lands by hand; approximate. Flags: Wikimedia Commons."
HOLDERS = {}
TINTS = {"war": ("Held in war, not annexed", "#8a5cc7")}


@functools.cache
def _parts():
    return tlkit.map_parts("fi")


# the Soviet bases: Hanko's peninsula (1940–1941) and Porkkala (1944–1956: Kirkkonummi, Siuntio and Degerby)
HANKO = shapely.Polygon([(22.75, 59.72), (23.12, 59.72), (23.2, 59.86), (23.02, 59.94), (22.75, 59.88)])
PORKKALA = shapely.Polygon([(23.98, 59.8), (24.02, 60.02), (24.12, 60.12), (24.3, 60.17), (24.45, 60.17), (24.58, 60.1), (24.62, 59.85), (24.3, 59.8)])
JANISKOSKI = shapely.Polygon([(28.5, 68.86), (28.7, 68.84), (29.1, 68.88), (29.3, 69.0), (28.96, 69.06), (28.8, 69.0)])


@functools.cache
def lands():
    P = _parts()
    own = tlkit.union(*[g for k, g in P.items() if k.startswith("FI-")])
    hanko, porkkala, old = own.intersection(HANKO), own.intersection(PORKKALA), own.intersection(N.OLD_FINLAND)
    out = {"hanko": hanko, "porkkala": porkkala, "oldfinland": old, "finland": own.difference(tlkit.union(hanko, porkkala, old))}
    out = {k: tlkit.polygonal(g) for k, g in out.items()}
    out = dict(zip(out, [tlkit.polygonal(g) for g in shapely.coverage_simplify(list(out.values()), 0.005)]))  # (shared borders stay shared: no seams)
    rus = P["T-RUS"].difference(N.lake((29.5, 59.8, 33.2, 61.9), (34.0, 60.7, 36.6, 63.0)))
    out["karelia"], out["salla"] = rus.intersection(N.KARELIA), rus.intersection(N.SALLA)
    jan = rus.intersection(JANISKOSKI)
    pet = rus.intersection(N.PETSAMO).difference(jan)
    out["rybachy"] = pet.intersection(N.RYBACHY)
    out["petsamo"], out["janiskoski"] = pet.difference(N.RYBACHY), jan
    rep = rus.intersection(N.REPOLA).difference(N.KARELIA)
    out["repola"] = rep
    out["eastkarelia"] = rus.intersection(N.EAST_KARELIA).difference(tlkit.union(N.KARELIA, N.SALLA, rep))
    return {k: tlkit.polygonal(g) for k, g in out.items()}


BASE = ("finland", "oldfinland", "hanko", "porkkala")
DUCHY = "Sweden, which ceded it to Russia in 1809: a grand duchy with its own laws, until it declared independence in 1917"
MOSCOW = "lost to the Soviet Union in 1940 (the Moscow Peace Treaty), retaken in 1941, and lost again in 1944"


def pieces():
    L = lands()

    def P(pid, name, held, fr, **k):
        base = {"base": 1} if pid in BASE else {}
        return tlkit.piece(pid, name, L[pid], held, clip=False, tol=0 if base else 0.006, **base, **{"from": fr}, **k)

    war = lambda what: {"as": what, "tint": "war"}
    return [
        P("finland", "Most of Finland", [(MIN, None)], DUCHY),
        P("oldfinland", "Old Finland: Hamina, Lappeenranta, Savonlinna", [(1812, None)], "Russia, which took it from Sweden in 1743 and joined it to the Grand Duchy in 1812"),
        P("hanko", "Hanko", [(MIN, 1940), (1941, None)], DUCHY + "; leased to the Soviet Union as a base, 1940–1941"),
        P("porkkala", "Porkkala", [(MIN, 1944), (1956, None)], DUCHY + "; leased to the Soviet Union as a base in 1944, and given back in 1956"),
        P("karelia", "Finnish Karelia, with Vyborg (Viipuri)", [(1812, 1940), (1941, 1944)], "Russia, which took it from Sweden in 1721 and joined it to the Grand Duchy in 1812; " + MOSCOW),
        P("salla", "The east of Salla and Kuusamo", [(MIN, 1940), (1941, 1944)], DUCHY + "; " + MOSCOW),
        P("petsamo", "Petsamo (Pechenga)", [(1920, 1944)], "Russia, by the Treaty of Tartu (1920); lost to the Soviet Union by the armistice of 1944"),
        P("rybachy", "The west of the Rybachy peninsula", [(1920, 1940), (1941, 1944)], "Russia, by the Treaty of Tartu (1920); " + MOSCOW),
        P("janiskoski", "Jäniskoski", [(1920, 1947)], "Russia, by the Treaty of Tartu (1920); sold to the Soviet Union in 1947, with its power station"),
        P("repola", "Repola and Porajärvi", [(1918, 1921), (1941, 1944)], "Russia: two parishes that voted to join Finland, and went back to Russia by the Treaty of Tartu; held again in the Continuation War",
          **war("Held by Finland")),
        P("eastkarelia", "East Karelia", [(1941, 1944)], "the Soviet Union, in the Continuation War; the Finnish army held it until the summer of 1944", **war("Occupied by Finland")),
    ]


def today():
    """Today's border of Finland, drawn dashed to compare with."""
    return tlkit.outline(tlkit.union(*[v for k, v in _parts().items() if k.startswith("FI-")]))


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1809, "Sweden loses Finland to Russia, as a grand duchy with its own laws"),
    (1812, "Russia joins Old Finland, with Vyborg, to the Grand Duchy"),
    (1899, "Russia begins to cut back Finland's right to run itself"),
    (1906, "All women win the vote, for the first time in Europe"),
    (1917, "Finland declares independence from Russia, on 6 December"),
    (1918, "Civil war: the Whites defeat the Reds; about 38,000 people die", F(("fi", "Finland, since 1918"))),
    (1920, "Soviet Russia accepts the border, and Finland gains Petsamo", F(("fi", "Finland"))),
    (1921, "The League of Nations decides that Åland stays Finnish, with self-rule"),
    (1939, "The Soviet Union attacks: the Winter War begins", F(("fi", "Finland"), ("su-1936", "the Soviet Union, 1936–1955"))),
    (1940, "Finland loses Karelia, with Vyborg; over 420,000 people have to move"),
    (1941, "Beside Germany, Finland retakes Karelia and occupies land beyond it"),
    (1944, "An armistice: Karelia is lost again, and so is Petsamo"),
    (1947, "The peace treaty of Paris confirms the new border"),
    (1956, "The Soviet Union gives back its base at Porkkala"),
    (1995, "Finland joins the European Union"),
    (2023, "Finland joins NATO"),
]
