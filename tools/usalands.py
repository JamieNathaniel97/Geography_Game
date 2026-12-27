"""How the United States' land came together, as shapes: its states (Natural Earth, public domain) cut along the old borders, for the US timeline and the stories of the Americas.

    lands(grow)   orig        the United States of 1783 (Treaty of Paris): the thirteen states and the land west to the Mississippi
                  redriver    the basin of the Red River of the North (from Britain, 1818)
                  louisiana   the Louisiana Purchase (from France, 1803)
                  wflorida    West Florida, from the Mississippi to the Perdido (taken from Spain, 1810–1813)
                  florida     Florida (from Spain, 1819; handed over 1821)
                  texas       the Republic of Texas with the land it claimed, west to the Rio Grande (1845)
                  oregon      the Oregon Country south of 49° N (1846)
                  cession     the Mexican Cession (1848)
                  gadsden     the Gadsden Purchase (1853–1854)
                  alaska, hawaii

    canada_south()        the settled south of Britain's Canada, 1763–1867: Acadia, the St Lawrence and the lakes' northern shore (Newfoundland was a colony of its own)

Every bit of the 48 states is in exactly one of them. The lines are drawn by hand from the treaties' words: approximate. The Continental Divide is the west of the Louisiana Purchase north of 42° N;
the Adams–Onís line of 1819 (the 100th meridian, the Arkansas river, 42° N) parts it from Spain's, then Mexico's and Texas's, land; the Rio Grande, up to its source, is the west of Texas's claim.
Maine's north, disputed until 1842, is in the United States of 1783, and the Isle of Orleans in the Louisiana Purchase. Facts: English Wikipedia, "Territorial evolution of the United States".
"""
import functools
import math

import shapely
from shapely import Polygon, box

import tlkit
from timelines.mx import GILA

EAST = ["Maine", "New Hampshire", "Vermont", "Massachusetts", "Rhode Island", "Connecticut", "New York", "New Jersey", "Pennsylvania", "Delaware", "Maryland", "District of Columbia", "Virginia",
        "West Virginia", "North Carolina", "South Carolina", "Georgia", "Kentucky", "Tennessee", "Ohio", "Indiana", "Illinois", "Michigan", "Wisconsin", "Mississippi", "Alabama"]
# the basin of the Red River of the North, with the Souris's loop into North Dakota: along the watershed, between the towns whose rivers run either way (Browns Valley; Valley City on the
# Sheyenne and Jamestown on the James; Minot on the Souris; Fergus Falls and Detroit Lakes on the Red's side, Alexandria and Park Rapids on the Mississippi's)
RED = [(-95.15, 49.6), (-103.3, 49.6), (-103.2, 48.95), (-102.6, 48.55), (-102.0, 48.2), (-101.45, 47.93), (-101.05, 47.72), (-100.55, 47.52), (-99.95, 47.62), (-99.3, 47.75), (-98.85, 47.45), (-98.5, 47.15),
       (-98.33, 46.85), (-98.3, 46.5), (-97.95, 46.15), (-97.55, 45.92), (-97.3, 45.8), (-96.95, 45.62), (-96.83, 45.59), (-96.5, 45.72), (-96.15, 45.95), (-95.75, 46.12), (-95.45, 46.45), (-95.5, 46.85), (-95.3, 47.05), (-95.2, 47.24)]
# the Continental Divide, from the Canadian border to the Adams–Onís line at 42° N, by its passes (Swiftcurrent, Logan, Marias, Rogers, Mullan, MacDonald, Homestake, Pipestone, Deer Lodge,
# Chief Joseph; then Montana's border with Idaho; Craig, Two Ocean, Togwotee, Union, South)
DIVIDE = [(-114.06, 49.1), (-114.06, 49.0), (-113.92, 48.88), (-113.78, 48.785), (-113.72, 48.70), (-113.52, 48.57), (-113.354, 48.318), (-113.08, 47.95), (-112.96, 47.6), (-112.80, 47.3), (-112.62, 47.15), (-112.37, 47.078),
          (-112.44, 46.92), (-112.304, 46.647), (-112.307, 46.562), (-112.33, 46.3), (-112.45, 46.1), (-112.418, 45.924), (-112.449, 45.856), (-112.60, 45.78), (-112.72, 45.86), (-112.95, 45.88), (-113.1, 46.0), (-113.45, 45.93),
          (-113.68, 45.75), (-113.934, 45.685), (-113.8, 45.5), (-113.45, 45.05), (-113.0, 44.45), (-112.3, 44.55), (-111.5, 44.6), (-111.1, 44.5), (-110.95, 44.44), (-110.72, 44.44), (-110.5, 44.32), (-110.30, 44.15), (-110.17, 44.04),
          (-110.068, 43.754), (-109.87, 43.47), (-109.654, 43.184), (-109.35, 42.88), (-109.15, 42.62), (-108.885, 42.345), (-108.2, 42.25), (-107.4, 42.1), (-106.3, 42.0)]


def _river(name, start, *b):
    """a river's points in a box, from `start`: its pieces (lakes break it up) joined end to end (Natural Earth 1:10m)"""
    line = shapely.line_merge(shapely.union_all([g for k, g in tlkit._rivers10() if k == name])).intersection(box(*b))
    bits = [list(g.simplify(0.01).coords) for g in getattr(line, "geoms", [line]) if g.length > 0.05]
    out = [start]
    while bits:
        i, back = min(((i, back) for i in range(len(bits)) for back in (False, True)), key=lambda t: math.dist(out[-1], bits[t[0]][-1 if t[1] else 0]))
        out += bits.pop(i)[::-1 if back else 1]
    return out


@functools.cache
def areas():
    """{key: polygon}: the old borders, as areas to cut today's states with. mn_east: Minnesota in the United States of 1783, east of the Mississippi and of the line from its source north to the Lake
    of the Woods; red: the Red River's basin; wflorida: West Florida, below 31° N, east of the Mississippi, north of Bayou Manchac and the lakes; oregon: west of the Divide, north of 42° N;
    spain: south and west of the Adams–Onís line; claim: what Texas claimed, east of the Rio Grande to its source, then of a line north to 42° N; gila: the Gadsden Purchase"""
    upper = _river("Mississippi", (-95.2, 47.24), -96, 43.3, -91, 47.6)
    lower = _river("Mississippi", (-91.62, 31.0), -91.8, 30.33, -91.0, 31.0)
    rio = _river("Rio Grande", (-107.5, 37.75), -108, 31.75, -105, 38)
    arkansas = _river("Arkansas", (-106.38, 39.25), -107, 37.4, -100.0, 39.5)
    P = lambda pts: Polygon(pts).buffer(0)  # noqa: E731
    return {
        "mn_east": P([(-95.15, 49.6), *upper, (-91.2, 43.3), (-89.0, 43.0), (-89.0, 49.6)]),
        "red": P(RED),
        "wflorida": P([(-91.65, 31.0), *lower, (-91.18, 30.33), (-90.95, 30.33), (-90.6, 30.2), (-90.4, 30.27), (-90.1, 30.23), (-89.8, 30.13), (-89.62, 30.15), (-89.4, 29.9), (-87.4, 29.9), (-87.4, 31.0)]),
        "oregon": P(DIVIDE + [(-126.0, 42.0), (-126.0, 49.1)]),
        "spain": P([(-106.38, 42.0), *arkansas, (-100.0, 37.75), (-100.0, 30.0), (-125.0, 30.0), (-125.0, 42.0)]),
        "claim": P([(-107.5, 42.0), *rio, (-106.5, 31.6), (-99.0, 31.6), (-99.0, 42.0)]),
        "gila": P(GILA),
    }


@functools.cache
def lands(grow=0.0):
    A = lambda *names: tlkit.admin1("USA", list(names), grow)
    P = tlkit.polygonal
    cut = lambda g, *q: P(g.difference(tlkit.union(*q)))
    names = [n for n in tlkit.admin1_names("USA") if n not in ("Alaska", "Hawaii")]
    whole = A(*names)
    L, left, cuts = {}, whole, areas()

    def take(key, g):
        nonlocal left
        L[key] = P(g.intersection(left))
        left = cut(left, L[key])
    take("florida", A("Florida"))
    take("wflorida", P(A("Mississippi", "Alabama", "Louisiana").intersection(cuts["wflorida"])))
    take("orig", tlkit.union(A(*EAST), P(A("Minnesota").intersection(cuts["mn_east"]))))
    take("texas", A("Texas"))
    take("gadsden", P(A("Arizona", "New Mexico").intersection(cuts["gila"])))
    take("oregon", tlkit.union(A("Washington", "Oregon", "Idaho"), P(A("Montana", "Wyoming").intersection(cuts["oregon"]))))
    take("cession", A("California", "Nevada", "Utah", "Arizona"))
    spain = P(left.intersection(cuts["spain"]))
    take("tx2", P(spain.intersection(cuts["claim"])))
    take("cession2", spain)
    L["texas"], L["cession"] = tlkit.union(L["texas"], L.pop("tx2")), tlkit.union(L["cession"], L.pop("cession2"))
    take("redriver", P(A("North Dakota", "Minnesota", "South Dakota").intersection(cuts["red"])))
    L["louisiana"] = left
    L["alaska"], L["hawaii"] = A("Alaska"), A("Hawaii")
    return L


@functools.cache
def canada_south():
    line = Polygon([(-84.5, 41), (-84.5, 46.9), (-80, 47), (-77, 46.9), (-73, 48), (-70, 49.3), (-64, 50.6), (-57, 51.6), (-57, 47), (-66, 44.9), (-79, 41)])
    acadia = tlkit.admin1("CAN", ["Nova Scotia", "New Brunswick", "Prince Edward Island"])
    g = acadia.union(tlkit.admin1("CAN", ["Ontario", "Québec"]).intersection(line)).intersection(tlkit.country("CAN"))
    # (with the St Lawrence itself: the 1:50m map has water round Montreal, so the islands of Montreal and Laval were in nobody's hands)
    return tlkit.polygonal(g.union(g.buffer(0.12).buffer(-0.12)).difference(tlkit.country("USA")))
