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

import shapely
from shapely import Polygon

import tlkit
from timelines.mx import ARKANSAS, GILA

EAST = ["Maine", "New Hampshire", "Vermont", "Massachusetts", "Rhode Island", "Connecticut", "New York", "New Jersey", "Pennsylvania", "Delaware", "Maryland", "District of Columbia", "Virginia",
        "West Virginia", "North Carolina", "South Carolina", "Georgia", "Kentucky", "Tennessee", "Ohio", "Indiana", "Illinois", "Michigan", "Wisconsin", "Mississippi", "Alabama"]
# Minnesota east of the Mississippi, and of the line from its source north to the Lake of the Woods
MN_EAST = Polygon([(-95.15, 49.6), (-95.2, 47.24), (-94.9, 47.45), (-94.2, 47.4), (-93.6, 47.25), (-93.7, 46.6), (-94.3, 46.35), (-94.4, 45.95), (-94.15, 45.6), (-93.3, 45.1), (-93.15, 44.9), (-92.8, 44.74),
                   (-91.9, 44.3), (-91.2, 43.5), (-89.0, 43.0), (-89.0, 49.6)])
# the basin of the Red River of the North, with the Souris's loop into North Dakota
RED = Polygon([(-95.15, 49.6), (-102.6, 49.6), (-102.3, 48.7), (-101.2, 47.95), (-100.3, 47.75), (-99.5, 47.3), (-98.9, 46.75), (-98.2, 46.3), (-97.6, 45.75), (-96.9, 45.5), (-96.3, 45.7), (-96.0, 46.2),
               (-95.4, 46.6), (-95.2, 47.24)])
# West Florida: below 31° N, east of the Mississippi, north of Bayou Manchac and the lakes
FLA31 = Polygon([(-91.65, 31.0), (-91.5, 30.85), (-91.3, 30.65), (-91.22, 30.45), (-91.2, 30.33), (-90.95, 30.33), (-90.6, 30.2), (-90.4, 30.27), (-90.1, 30.23), (-89.8, 30.13), (-89.62, 30.15), (-89.4, 29.9), (-87.4, 29.9), (-87.4, 31.0)])
# the Continental Divide, from the Canadian border to the Adams–Onís line at 42° N, and everything west of it
DIVIDE = [(-114.05, 49.1), (-114.05, 49.0), (-113.75, 48.65), (-113.35, 48.3), (-113.0, 47.85), (-112.85, 47.45), (-112.6, 47.1), (-112.35, 46.75), (-112.4, 46.35), (-112.6, 46.05), (-113.1, 45.95), (-113.6, 45.75),
          (-113.95, 45.69), (-113.8, 45.5), (-113.45, 45.05), (-113.0, 44.45), (-112.3, 44.55), (-111.5, 44.6), (-111.1, 44.5), (-110.7, 44.35), (-110.2, 44.1), (-109.95, 43.65), (-109.65, 43.15), (-109.2, 42.7),
          (-108.9, 42.4), (-108.2, 42.25), (-107.4, 42.1), (-106.3, 42.0)]
WEST = Polygon(DIVIDE + [(-126.0, 42.0), (-126.0, 49.1)])
SPAIN = Polygon(ARKANSAS)  # (south and west of the Adams–Onís line)
# the Rio Grande from El Paso to its source, then north to 42° N (the west of what Texas claimed)
RIO = [(-106.5, 31.6), (-106.53, 31.78), (-106.64, 32.0), (-106.8, 32.3), (-107.15, 32.8), (-107.2, 33.3), (-106.9, 33.75), (-106.87, 34.1), (-106.75, 34.6), (-106.65, 35.1), (-106.3, 35.6), (-106.1, 35.95),
       (-105.95, 36.2), (-105.7, 36.7), (-105.75, 37.0), (-105.85, 37.5), (-106.35, 37.67), (-106.9, 37.7), (-107.45, 37.75), (-107.45, 42.0)]
CLAIM = Polygon(RIO + [(-99.0, 42.0), (-99.0, 31.6)])


@functools.cache
def lands(grow=0.0):
    A = lambda *names: tlkit.admin1("USA", list(names), grow)
    P = tlkit.polygonal
    cut = lambda g, *q: P(g.difference(tlkit.union(*q)))
    names = [n for n in tlkit.admin1_names("USA") if n not in ("Alaska", "Hawaii")]
    whole = A(*names)
    L, left = {}, whole

    def take(key, g):
        nonlocal left
        L[key] = P(g.intersection(left))
        left = cut(left, L[key])
    take("florida", A("Florida"))
    take("wflorida", P(A("Mississippi", "Alabama", "Louisiana").intersection(FLA31)))
    take("orig", tlkit.union(A(*EAST), P(A("Minnesota").intersection(MN_EAST))))
    take("texas", A("Texas"))
    take("gadsden", P(A("Arizona", "New Mexico").intersection(Polygon(GILA))))
    take("oregon", tlkit.union(A("Washington", "Oregon", "Idaho"), P(A("Montana", "Wyoming").intersection(WEST))))
    take("cession", A("California", "Nevada", "Utah", "Arizona"))
    spain = P(left.intersection(SPAIN))
    take("tx2", P(spain.intersection(CLAIM)))
    take("cession2", spain)
    L["texas"], L["cession"] = tlkit.union(L["texas"], L.pop("tx2")), tlkit.union(L["cession"], L.pop("cession2"))
    take("redriver", P(A("North Dakota", "Minnesota", "South Dakota").intersection(RED)))
    L["louisiana"] = left
    L["alaska"], L["hawaii"] = A("Alaska"), A("Hawaii")
    return L


@functools.cache
def canada_south():
    line = Polygon([(-84.5, 41), (-84.5, 46.9), (-80, 47), (-77, 46.9), (-73, 48), (-70, 49.3), (-64, 50.6), (-57, 51.6), (-57, 47), (-66, 44.9), (-79, 41)])
    acadia = tlkit.admin1("CAN", ["Nova Scotia", "New Brunswick", "Prince Edward Island"])
    return tlkit.polygonal(acadia.union(tlkit.admin1("CAN", ["Ontario", "Québec"]).intersection(line)).intersection(tlkit.country("CAN")))
