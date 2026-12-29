"""The American Civil War, 1861–1865 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: the states of the world map's own files (Natural Earth), which had their present borders by then but for West Virginia. The lines between the armies are by hand, from the towns each side held on a date (approximate, within some 30 km): much of
the South was held by neither side for long. Not shown: the wars with Native nations in the west in the same years (Minnesota 1862, Sand Creek 1864), New Mexico in 1862, Texas's coast, raids, and the blockade at sea.

Facts: English Wikipedia, in my own words, read 2026-12-29: "American Civil War" (eleven states; about 4 million people enslaved; an estimated 698,000 soldiers dead, long given as 620,000, and up to 850,000), "Battle of Fort Sumter", "First Battle of Bull Run", "Battle of
Fort Donelson", "Battle of Shiloh" (nearly 24,000 casualties), "Capture of New Orleans" (the Confederacy's largest city), "Battle of Antietam" (22,726 casualties in a day), "Confederate Heartland Offensive", "Emancipation Proclamation" (over 3.5 million people),
"Military history of African Americans in the American Civil War" (about 180,000 soldiers and 20,000 sailors), "Battle of Gettysburg" (46,000 to 51,000 casualties), "Siege of Vicksburg", "Chattanooga campaign", "Overland Campaign", "Siege of Petersburg" (nine months),
"Atlanta campaign", "Sherman's March to the Sea", "Battle of Appomattox Court House", "Assassination of Abraham Lincoln", "Juneteenth".
"""
import functools

import shapely

import tlkit
from warstory import War, both, c, cut, route, spans, spot, stop, zone

TITLE = "The American Civil War, 1861–1865"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "american-civil"
MIN, MAX = 1861, 1866
CREDIT = "Borders: Natural Earth; the lines between the armies by hand, approximate. Flags: Wikimedia Commons."
NOTE = "The lines between the armies are approximate."
OFF_FRONT = {"Fort Sumter", "New Orleans", "Savannah", "Nashville"}

W = War(
    a={"n": "The Union", "by": "the Union", "short": "Union", "col": "#4d7fd0", "note": "The United States under President Abraham Lincoln: 20 free states, and the slave states that stayed: Delaware, Maryland, Kentucky and Missouri. West Virginia left Virginia to join it in 1863."},
    b={"n": "The Confederacy", "by": "the Confederacy", "short": "Confederacy", "col": "#b9674b", "taken": {"n": "Held by the Confederacy", "short": "Held by the Confederacy"}, "note": "Eleven southern states that left the Union, above all to keep slavery, under President Jefferson Davis. No country recognised them."},
    others={"it": {"n": "Indian Territory", "short": "Indian Territory", "col": "#c2a35a", "light": True, "note": "Home of the Cherokee, Choctaw, Chickasaw, Creek and Seminole, who had been driven there from the south-east. Their governments signed treaties with the Confederacy, but many of their people fought for the Union."}})
HOLDERS = W.HOLDERS
NAMES = {"SC": "South Carolina", "MS": "Mississippi", "FL": "Florida", "AL": "Alabama", "GA": "Georgia", "LA": "Louisiana", "TX": "Texas", "VA": "Virginia", "AR": "Arkansas", "NC": "North Carolina", "TN": "Tennessee", "WV": "West Virginia", "OK": "Oklahoma"}

# ----- the west: the land north of each line is the Union's, from Arkansas's border to the Cumberland Gap -----
_N = [(-83.0, 37.5), (-95.0, 37.5)]
FEB62 = [(-94.9, 36.25), (-92.0, 36.45), (-90.4, 36.45), (-89.6, 36.3), (-89.1, 35.7), (-88.5, 35.05), (-87.4, 35.05), (-86.7, 34.75), (-86.0, 35.1), (-85.6, 35.7), (-84.7, 36.45), (-83.6, 36.65)]
JUN62 = [(-94.9, 35.95), (-92.6, 35.8), (-91.3, 35.2), (-90.7, 34.5), (-90.2, 34.85), (-89.3, 34.8), (-88.5, 34.55), (-87.4, 34.6), (-86.4, 34.55), (-85.7, 34.95), (-85.4, 35.4), (-84.7, 36.0), (-83.6, 36.55)]
SEP62 = [(-94.9, 36.0), (-91.6, 35.6), (-90.7, 34.5), (-90.2, 34.85), (-88.5, 34.6), (-87.6, 35.1), (-86.9, 35.85), (-86.3, 36.1), (-85.9, 36.68)]
JAN63 = [(-94.9, 35.75), (-92.0, 35.5), (-90.8, 34.4), (-90.2, 34.75), (-89.4, 34.9), (-88.5, 34.65), (-87.6, 35.1), (-86.9, 35.6), (-86.35, 35.75), (-85.8, 36.1), (-85.2, 36.5), (-83.6, 36.65)]
JUL63 = [(-94.9, 35.6), (-92.3, 35.4), (-91.2, 34.7), (-90.9, 34.2), (-90.1, 34.8), (-88.5, 34.65), (-87.5, 34.9), (-86.5, 34.9), (-85.8, 35.05), (-85.4, 35.5), (-84.9, 36.1), (-83.6, 36.62)]
NOV63 = [(-94.9, 35.1), (-93.2, 34.85), (-92.3, 34.45), (-91.5, 34.1), (-90.9, 33.9), (-90.1, 34.7), (-88.5, 34.6), (-87.2, 34.65), (-86.0, 34.65), (-85.35, 34.75), (-84.9, 35.05), (-84.2, 35.5), (-83.6, 35.85), (-83.2, 36.3), (-82.9, 36.7)]
SEP64 = NOV63[:8] + [(-86.0, 34.5), (-85.4, 34.1), (-84.9, 33.6), (-84.4, 33.45), (-84.0, 33.75), (-84.1, 34.5), (-84.0, 35.0), (-83.4, 35.75), (-82.8, 36.2), (-82.4, 36.7)]
west = lambda line: zone(line, *_N)
# the Mississippi's banks, all the Union's from July 1863
RIVER = shapely.LineString([(-90.7, 34.5), (-91.1, 33.7), (-91.1, 33.0), (-90.95, 32.35), (-91.4, 31.6), (-91.5, 31.0), (-91.2, 30.5)]).buffer(0.28)

# ----- Virginia: the land of each polygon is the Union's -----
_VA = shapely.Polygon
NOVA61 = _VA([(-77.9, 39.4), (-77.55, 39.0), (-77.4, 38.8), (-77.25, 38.6), (-76.9, 38.6), (-76.9, 39.4)])
MONROE = _VA([(-76.45, 37.1), (-76.2, 37.1), (-76.2, 36.95), (-76.42, 36.95)])
TIDE62 = _VA([(-76.95, 37.75), (-77.3, 37.62), (-77.33, 37.45), (-76.95, 37.25), (-76.85, 36.8), (-76.7, 36.4), (-75.6, 36.4), (-75.5, 37.7)])
YORK = _VA([(-76.75, 37.4), (-76.75, 37.2), (-76.7, 36.9), (-76.75, 36.4), (-75.6, 36.4), (-75.5, 37.5)])
NORTH62 = _VA([(-79.2, 39.6), (-79.0, 38.8), (-78.5, 38.75), (-78.1, 38.6), (-77.7, 38.4), (-77.4, 38.2), (-77.0, 38.1), (-76.5, 38.5), (-76.9, 39.5)])
NORTH63 = _VA([(-78.6, 39.6), (-78.4, 39.15), (-78.1, 38.9), (-77.9, 38.5), (-77.5, 38.35), (-77.0, 38.15), (-76.5, 38.5), (-76.9, 39.5)])
VA64 = _VA([(-79.0, 39.5), (-78.6, 38.95), (-78.0, 38.45), (-77.75, 38.2), (-77.45, 37.85), (-77.28, 37.6), (-77.3, 37.42), (-77.4, 37.18), (-77.2, 37.0), (-76.95, 36.7), (-76.95, 36.4), (-75.4, 36.4), (-75.4, 38.3), (-76.9, 39.5)])
VA65 = _VA([(-79.5, 40.0), (-80.5, 38.5), (-80.0, 37.7), (-79.3, 37.45), (-78.95, 37.2), (-78.7, 36.4), (-75.4, 36.4), (-75.4, 38.3), (-76.9, 39.5)])
LEE62 = _VA([(-78.3, 39.72), (-77.6, 39.72), (-77.35, 39.45), (-77.35, 39.1), (-77.9, 38.9), (-78.6, 39.1)])
LEE63 = _VA([(-78.4, 39.6), (-78.1, 40.0), (-77.7, 40.1), (-77.25, 40.05), (-77.12, 39.85), (-77.25, 39.65), (-77.6, 39.4), (-77.9, 39.0), (-78.7, 39.1)])
KY62 = _VA([(-85.95, 36.5), (-86.0, 37.35), (-85.6, 37.95), (-84.95, 38.35), (-84.3, 38.4), (-83.8, 38.05), (-83.5, 37.3), (-83.6, 36.5)])
# ----- the coast -----
ACCOMACK = tlkit.box(-76.15, 37.0, -75.1, 38.1)
SEA_ISLANDS = tlkit.union(spot(-80.6, 32.35, 0.35), spot(-81.45, 30.7, 0.2))
SOUNDS = _VA([(-76.6, 36.6), (-76.8, 35.9), (-77.15, 35.2), (-77.0, 34.6), (-75.2, 34.5), (-75.2, 36.6)])
ORLEANS = _VA([(-91.4, 30.6), (-91.1, 30.0), (-91.4, 29.4), (-90.8, 28.8), (-88.8, 28.8), (-89.4, 30.15), (-90.3, 30.35), (-91.0, 30.65)])
PENSACOLA = spot(-87.2, 30.4, 0.3)
SAVANNAH = _VA([(-81.5, 32.3), (-81.4, 31.8), (-81.0, 31.6), (-80.5, 32.1), (-80.3, 32.6), (-80.9, 32.6)])
CAROL65 = _VA([(-78.8, 36.7), (-78.65, 36.1), (-78.75, 35.7), (-78.5, 35.0), (-78.6, 34.2), (-79.6, 33.4), (-80.3, 32.95), (-81.4, 32.5), (-81.5, 31.8), (-81.0, 31.2), (-77.0, 33.0), (-75.0, 35.0), (-75.0, 36.7)])
ALA65 = _VA([(-86.0, 34.6), (-87.0, 33.6), (-87.3, 32.4), (-86.3, 32.2), (-85.0, 32.4), (-84.0, 32.7), (-83.4, 32.8), (-83.6, 33.6), (-84.2, 34.6)])
MOBILE = spot(-88.0, 30.7, 0.5)


@functools.cache
def lands():
    S = {k: tlkit.admin1("USA", [n]) for k, n in NAMES.items()}
    us = both(c("USA"), tlkit.box(-125, 24, -66, 50))
    return S, us


@functools.cache
def war():
    S, us = lands()
    U = tlkit.union
    first, later = U(*[S[k] for k in ("SC", "MS", "FL", "AL", "GA", "LA", "TX")]), (("VA", 1861.29), ("AR", 1861.35), ("NC", 1861.38), ("TN", 1861.43))
    W.home("a", us)
    W.home("it", S["OK"])
    W.home("b", first)
    for k, t in later:
        W.home("b", S[k], t)
    W.home("b", S["WV"], 1861.29, 1863.47)
    south = U(first, *[S[k] for k, _ in later])
    W.take("a", S["WV"], 1861.5, 1863.47)
    for g, a, b in ((west(FEB62), 1862.12, 1862.35), (west(JUN62), 1862.35, 1862.66), (west(SEP62), 1862.66, 1862.8), (west(JAN63), 1862.8, 1863.45), (west(JUL63), 1863.45, 1863.72), (west(NOV63), 1863.72, 1864.67), (west(SEP64), 1864.67, None),
                    (NOVA61, 1861.4, 1862.3), (MONROE, 1861.3, 1862.35), (TIDE62, 1862.35, 1862.6), (YORK, 1862.6, 1864.4), (NORTH62, 1862.3, 1862.62), (NOVA61, 1862.62, 1862.8), (NORTH63, 1862.8, 1864.4), (VA64, 1864.4, 1865.26), (VA65, 1865.26, None),
                    (ACCOMACK, 1861.88, None), (SEA_ISLANDS, 1861.86, None), (SOUNDS, 1862.2, None), (ORLEANS, 1862.33, None), (PENSACOLA, 1862.36, None), (RIVER, 1863.51, None), (SAVANNAH, 1864.96, None), (CAROL65, 1865.18, None), (ALA65, 1865.26, None), (MOBILE, 1865.27, None)):
        W.take("a", both(south, g), a, b)
    W.take("b", both(us, KY62), 1862.66, 1862.8)
    W.take("b", both(us, LEE62), 1862.68, 1862.73)
    W.take("b", both(us, LEE63), 1863.48, 1863.52)
    W.take("a", south, 1865.45)
    return W


V = tlkit.view
V_US, V_EAST, V_WEST, V_VA, V_GA = V(-101, 25.5, -69, 45), V(-98, 27.5, -73.5, 41.5), V(-92.5, 33.2, -82.2, 39.2), V(-80.3, 36.2, -75.2, 40.4), V(-88.5, 30.8, -78.8, 37)
B = "battle"
WASH, RICH = ("capital", -77.04, 38.9, "Washington"), ("capital", -77.44, 37.54, "Richmond")
STOPS = [
    stop(1861.28, "Abraham Lincoln, who wants no more slave states, is elected president. Seven southern states leave the Union to keep slavery. On 12 April 1861 their guns fire on Fort Sumter: it's war.", V_EAST,
         [(B, -79.87, 32.75, "Fort Sumter"), WASH, ("flag", -88.0, 40.5, "us-1861"), ("capital", -86.3, 32.38, "Montgomery")]),
    stop(1861.55, "Four more states join them, eleven in all: the Confederacy. Its capital, Richmond, is only 150 km from Washington. In July 1861, at Bull Run, the Union's first attack fails.", V(-84, 33.5, -74, 41),
         [(B, -77.52, 38.81, "Bull Run"), WASH, RICH]),
    stop(1862.27, "In the west the Union does better. In February 1862 general Grant opens the way to Nashville. In April he wins at Shiloh, where nearly 24,000 men are killed, wounded or missing in two days.", V_WEST,
         [(B, -88.33, 35.15, "Shiloh"), ("city", -86.78, 36.16, "Nashville"), ("city", -87.86, 36.49, "Fort Donelson")]),
    stop(1862.42, "In April 1862 the Union's ships fight their way up the Mississippi and take New Orleans, the South's biggest city. Along the coast, its navy cuts the South off from the sea.", V(-94, 27.5, -75, 37.5),
         [(B, -90.07, 29.95, "New Orleans"), ("city", -90.05, 35.15, "Memphis"), ("city", -79.93, 32.78, "Charleston")]),
    stop(1862.49, "In the east the Union's army comes by sea, and gets to within 10 km of Richmond. In late June the Confederate general Robert E. Lee attacks for seven days, and drives it off.", V_VA,
         [(B, -77.3, 37.55, "Seven Days"), RICH, WASH]),
    stop(1862.715, "Now Lee marches north. On 17 September 1862 he is stopped at Antietam: 22,700 men are killed, wounded or missing, the bloodiest day in American history.", V_VA,
         [(B, -77.74, 39.47, "Antietam"), WASH, RICH]),
    stop(1863.0, "On 1 January 1863 Lincoln declares free all the people enslaved in the rebel states: over 3.5 million. Wherever the Union's army comes, they are. About 200,000 black men will serve in its forces.", V_EAST,
         [WASH, RICH, (B, -86.4, 35.85, "Stones River")]),
    stop(1863.505, "In the summer of 1863 Lee goes north again, to win the war there. From 1 to 3 July, at Gettysburg, he loses it instead: some 50,000 men are killed, wounded or missing in three days.", V_VA,
         [(B, -77.23, 39.82, "Gettysburg"), WASH, RICH]),
    stop(1863.53, "The next day, 4 July 1863, Vicksburg surrenders to Grant after a long siege. The Union has the whole Mississippi, and the Confederacy is cut in two.", V(-95.5, 28.5, -84, 37),
         [(B, -90.88, 32.35, "Vicksburg"), ("city", -91.27, 30.68, "Port Hudson"), ("city", -90.07, 29.95, "New Orleans")]),
    stop(1863.91, "In November 1863 Grant wins at Chattanooga, in the mountains: the gate to Georgia, with its farms, factories and railways.", V_WEST,
         [(B, -85.31, 35.03, "Chattanooga"), ("city", -83.92, 35.96, "Knoxville"), ("city", -84.39, 33.75, "Atlanta")]),
    stop(1864.5, "Lincoln gives Grant all the armies. In May and June 1864 he attacks Lee again and again, loses some 55,000 men, and won't turn back. At Petersburg both sides dig trenches, for nine months.", V_VA,
         [(B, -77.4, 37.22, "Petersburg"), ("city", -77.75, 38.32, "The Wilderness"), RICH, WASH]),
    stop(1864.69, "General Sherman pushes from Chattanooga to Atlanta. It falls on 2 September 1864. The North can see the end now, and in November it elects Lincoln again.", V_GA,
         [(B, -84.39, 33.75, "Atlanta"), ("city", -85.31, 35.03, "Chattanooga")]),
    stop(1864.98, "Sherman's army marches some 450 km to the sea. It burns and wrecks whatever feeds the war, on a path up to 100 km wide. On 21 December it takes Savannah.", V_GA,
         [("city", -81.1, 32.08, "Savannah"), ("city", -84.39, 33.75, "Atlanta"), ("city", -83.23, 33.08, "Milledgeville")]),
    stop(1865.28, "Richmond falls on 3 April 1865. On 9 April, at Appomattox, Lee surrenders to Grant. Five days later a supporter of the South shoots Lincoln, in a theatre in Washington.", V_VA,
         [("treaty", -78.8, 37.38, "Appomattox"), RICH, WASH]),
    stop(1865.5, "The last armies give up. About 700,000 soldiers have died, more Americans than in any other war. Slavery is over: 4 million people are free, and begin a long fight for equal rights.", V_US,
         [WASH, ("city", -94.8, 29.3, "Galveston"), ("city", -84.39, 33.75, "Atlanta")]),
]
BRIEFS = """
Seven states leave; Fort Sumter
Bull Run
Grant wins at Shiloh
New Orleans falls
The Seven Days: Richmond holds
Antietam
Lincoln declares the enslaved free
Gettysburg
Vicksburg: the South is cut in two
Chattanooga
Grant against Lee; Petersburg
Atlanta falls
Sherman's March to the Sea
Lee surrenders; Lincoln is shot
Slavery is over
"""
MOMENTS = [s["y"] for s in STOPS]
AR = lambda col, *p, at, name=None: route(list(p), at, col, name, kind="arrow", slim=True, sea=False)
SEA = lambda col, *p, at, name=None: route(list(p), at, col, name, kind="arrow", slim=True, sea=True)
RED, BLUE = "#ffc3ae", "#a9c8ff"
ROUTES = {
    "br": AR(BLUE, (-77.1, 38.87), (-77.3, 38.88), (-77.46, 38.83), at=1861.55),
    "gr1": AR(BLUE, (-88.6, 37.0), (-88.0, 36.6), (-86.9, 36.2), at=1862.27), "gr2": AR(BLUE, (-88.0, 36.9), (-88.1, 36.0), (-88.3, 35.3), at=1862.27),
    "no": SEA(BLUE, (-88.2, 27.9), (-89.0, 28.7), (-89.9, 29.75), at=1862.42), "mem": AR(BLUE, (-89.3, 36.7), (-89.6, 36.0), (-90.0, 35.3), at=1862.42),
    "pen": SEA(BLUE, (-76.4, 38.6), (-76.1, 37.6), (-76.35, 37.1), at=1862.49), "pen2": AR(BLUE, (-76.4, 37.15), (-76.8, 37.35), (-77.2, 37.5), at=1862.49),
    "lee1": AR(RED, (-77.6, 38.4), (-77.75, 39.0), (-77.45, 39.35), at=1862.715),
    "lee2": AR(RED, (-77.9, 38.4), (-78.2, 39.1), (-77.85, 39.8), (-77.35, 39.87), at=1863.505),
    "vic": AR(BLUE, (-91.1, 32.9), (-91.2, 32.1), (-90.5, 32.2), (-90.8, 32.35), at=1863.53),
    "cha": AR(BLUE, (-86.6, 35.9), (-86.0, 35.3), (-85.45, 35.05), at=1863.91),
    "ovl": AR(BLUE, (-77.8, 38.45), (-77.5, 37.95), (-77.25, 37.55), (-77.32, 37.28), at=1864.5),
    "atl": AR(BLUE, (-85.2, 34.95), (-84.95, 34.4), (-84.5, 33.88), at=1864.69),
    "sea": AR(BLUE, (-84.3, 33.65), (-83.3, 33.1), (-82.2, 32.7), (-81.25, 32.15), at=1864.98),
    "app": AR(BLUE, (-77.5, 37.2), (-78.1, 37.3), (-78.65, 37.35), at=1865.28),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.02)


def FRONTS():
    # not round the islands off the coast, or New Orleans and the sounds of Carolina, which no army faced; nor the border with the free west
    land = tlkit.box(-94.6, 32.0, -76.0, 41).difference(tlkit.box(-82, 30, -76.6, 33.5)).difference(tlkit.box(-77.4, 34.4, -75, 36.5))
    return war().fronts(spans([y for y in MOMENTS if 1861.4 < y < 1865.4], 1865.4), least=0.8, within=land)
