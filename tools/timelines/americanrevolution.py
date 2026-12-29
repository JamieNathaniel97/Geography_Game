"""The American Revolutionary War, 1775–1783 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: the thirteen colonies, Canada and the Floridas from Cliopatria (its United States of 1783 and British Empire of 1774); the land between the mountains and the Mississippi is what the treaty of 1783 added, on the world map. What the British army held is by hand, approximate: it was seldom more than the ports and a strip round them.

Facts: English Wikipedia, in my own words, read 2026-12-29: "American Revolutionary War", "Battles of Lexington and Concord" (19 April 1775), "Boston campaign" (the British leave on 17 March 1776), "Battle of Quebec (1775)" (31 December), "United States Declaration of Independence", "New York and New Jersey campaign", "Battle of Trenton" (26 December 1776),
"Battles of Saratoga" (Burgoyne surrenders on 17 October 1777), "Valley Forge" (1,700 to 2,000 dead of disease), "Treaty of Alliance (1778)", "Sullivan Expedition" (40 Haudenosaunee villages burnt, 1779), "Siege of Charleston" (12 May 1780), "Dunmore's Proclamation", "Siege of Yorktown" (19 October 1781), "Treaty of Paris (1783)" (3 September), "Loyalist (American Revolution)".
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, clio, cut, ship, soft, spans, spot, stop

TITLE = "The American Revolution, 1775–1783"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "american-revolution"
MIN, MAX = 1775, 1784
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Quebec", "Newtown"}

W = War(
    a={"n": "The Thirteen Colonies, then the United States", "by": "the Americans", "short": "United States", "col": "#4a78c8", "note": "Thirteen British colonies with some 2.5 million people, about one in five of them enslaved. Perhaps a fifth of the white colonists stayed loyal to Britain. France joined the war on their side in 1778, and Spain fought Britain from 1779."},
    b={"n": "British Empire", "by": "the British", "col": "#c0564c", "note": "With some 30,000 hired soldiers from Hesse and other German states, American Loyalists, and most of the Native nations that took a side."},
    others={"n": {"n": "Native nations", "col": "#b59a5a", "note": "The Haudenosaunee, Shawnee, Lenape, Cherokee, Creek, Choctaw and many others. In 1763 Britain had closed this land to settlers."},
            "w": {"n": "Given to the United States by Britain; home of Native nations", "short": "Given to the US; Native nations' land", "col": "#4a78c8", "hatch": True, "light": True, "note": "Britain signed away the land as far as the Mississippi in 1783. The nations who lived there weren't asked."},
            "s": {"n": "Spanish Florida", "short": "Spanish", "col": "#d9b15c"}})
HOLDERS = W.HOLDERS
P = shapely.Polygon

BOSTON, NEWPORT, YORK = spot(-71.05, 42.35, 0.17, 0.75), spot(-71.3, 41.5, 0.16, 0.8), spot(-76.5, 37.23, 0.2, 0.75)
CANADA = P([(-75.2, 44.9), (-73.0, 44.9), (-71.9, 45.8), (-71.0, 46.6), (-71.1, 46.82), (-72.6, 46.6), (-74.0, 45.9), (-75.0, 45.4)])
NYC = P([(-74.3, 40.45), (-74.22, 40.6), (-74.03, 40.72), (-73.97, 40.95), (-73.7, 41.02), (-73.0, 40.98), (-71.8, 41.2), (-71.7, 40.9), (-73.9, 40.4)])
JERSEY = P([(-74.3, 40.35), (-74.75, 40.0), (-74.92, 40.2), (-74.7, 40.45), (-74.45, 40.65), (-74.25, 41.0), (-73.9, 41.02), (-73.8, 40.5)])
PHILA = P([(-75.6, 39.65), (-75.45, 40.0), (-75.25, 40.15), (-75.0, 40.1), (-74.85, 39.9), (-75.3, 39.6)])
BURG = P([(-73.9, 45.05), (-73.75, 44.2), (-73.85, 43.5), (-73.7, 42.98), (-73.5, 42.95), (-73.25, 43.4), (-73.15, 44.2), (-73.1, 45.05)])
GEORGIA = P([(-81.2, 32.8), (-81.9, 32.7), (-82.1, 32.1), (-81.8, 31.5), (-81.2, 31.2), (-80.7, 32.0)])
CAROLINA = P([(-79.0, 33.2), (-79.3, 33.8), (-80.2, 34.45), (-80.9, 34.6), (-81.9, 34.4), (-82.3, 33.9), (-82.2, 33.2), (-81.6, 32.6), (-80.6, 31.9), (-79.5, 32.5)])
SOUTH81 = tlkit.union(spot(-79.98, 32.85, 0.35, 0.8), spot(-81.1, 32.05, 0.3, 0.8), spot(-77.95, 34.15, 0.22, 0.8))


@functools.cache
def war():
    U = tlkit.union
    us, br74, br83 = U(clio(1783, 1503), clio(1783, 1517)), clio(1774, 142), clio(1783, 142)
    can = both(br83, tlkit.box(-80, 42, -55, 53))
    fl = cut(both(br74, tlkit.box(-92, 24, -79.5, 32.7)), us)
    west = cut(both(c("USA"), P([(-91.2, 31.0), (-91.4, 33.0), (-90.2, 35.0), (-89.2, 36.9), (-90.2, 38.7), (-91.2, 40.5), (-90.3, 42.0), (-91.2, 43.5), (-92.8, 44.8), (-93.5, 46.0), (-95.0, 47.2), (-95.0, 49.3), (-75, 49.0), (-74.5, 44.0), (-79, 38.0), (-80.0, 30.5), (-85.0, 30.5)])), us, fl)
    W.other("n", west, None, 1783.67)
    W.other("w", west, 1783.67)
    W.home("a", us)
    W.home("b", can)
    W.home("b", fl, None, 1783.67)
    W.other("s", fl, 1783.67)
    for g, a, b in ((BOSTON, 1775.3, 1776.21), (NYC, 1776.7, 1783.9), (NEWPORT, 1776.93, 1779.8), (JERSEY, 1776.9, 1777.03), (PHILA, 1777.73, 1778.46), (BURG, 1777.52, 1777.85), (GEORGIA, 1778.99, 1781.5), (CAROLINA, 1780.36, 1781.5), (U(SOUTH81), 1781.5, 1782.9), (YORK, 1781.6, 1781.85)):
        W.take("b", both(us, soft(g, 0.03) if g.area > 0.3 else g), a, b if b < 1783.6 else 1783.65)
    W.take("a", both(can, CANADA), 1775.87, 1776.45)
    return W


V = tlkit.view
V_ALL, V_NE, V_MID, V_NY, V_S = V(-92.5, 26.0, -61.0, 48.5), V(-76.6, 40.2, -68.4, 47.4), V(-77.4, 38.4, -71.0, 42.6), V(-76.4, 39.4, -71.4, 42.2), V(-84.6, 30.4, -75.0, 38.2)
B = "battle"
NY, PH, BO = ("city", -74.0, 40.71, "New York"), ("capital", -75.16, 39.95, "Philadelphia"), ("city", -71.06, 42.36, "Boston")
STOPS = [
    stop(1775.2, "Britain makes laws and taxes for 13 colonies in America, whose people have no vote in its parliament. They stop buying its tea, then start to store guns.", V_ALL,
         [BO, NY, PH, ("flag", -80.6, 37.0, "gb-1707")]),
    stop(1775.31, "On 19 April 1775 British soldiers march out of Boston to seize the guns at Concord. At Lexington somebody fires. By night the soldiers are back in Boston, and shut in.", V(-73.4, 41.2, -69.6, 43.6),
         [(B, -71.23, 42.45, "Lexington"), BO]),
    stop(1775.99, "The Americans march to Canada, to win it over. They take Montreal, but on the last night of 1775, in a snowstorm, their attack on Quebec fails.", V_NE,
         [(B, -71.21, 46.81, "Quebec"), ("city", -73.57, 45.5, "Montreal"), BO]),
    stop(1776.51, "The British leave Boston. On 4 July 1776, in Philadelphia, the colonies declare that they're free, for “all men are created equal”. The half a million people they enslave are not.", V_MID,
         [PH, NY]),
    stop(1776.72, "Britain sends the largest army it has ever sent abroad. It takes New York, and chases General George Washington's shrinking army across New Jersey.", V_NY,
         [(B, -73.95, 40.65, "Long Island"), PH]),
    stop(1776.985, "On Christmas night Washington's men row back over the icy river Delaware, and at Trenton take some 900 of Britain's German soldiers by surprise. The army will live on.", V_NY,
         [(B, -74.76, 40.22, "Trenton"), NY, PH]),
    stop(1777.79, "In 1777 a British army comes down from Canada, to cut the colonies in two. In the woods near Saratoga it's surrounded, and on 17 October all of it surrenders.", V(-77.0, 40.4, -70.6, 46.0),
         [(B, -73.63, 43.0, "Saratoga"), NY]),
    stop(1778.1, "The British hold Philadelphia. Washington's army spends the winter at Valley Forge, where up to 2,000 men die of disease. But Saratoga has convinced France: it joins the war.", V_MID,
         [("city", -75.45, 40.1, "Valley Forge"), PH, NY]),
    stop(1779.68, "Most Native nations that take a side take Britain's, to keep settlers off their land. In 1779 Washington's soldiers burn 40 villages of the Haudenosaunee, and their food for the winter.", V(-80.2, 39.8, -72.6, 45.0),
         [(B, -76.73, 42.05, "Newtown"), ("city", -79.05, 43.25, "Fort Niagara")]),
    stop(1780.65, "Now the British try the south. They take Charleston and its army of 5,000 men. Thousands of people enslaved by rebels run to the British, who promise to free them.", V_S,
         [(B, -79.93, 32.78, "Charleston"), (B, -80.6, 34.27, "Camden"), ("city", -81.09, 32.08, "Savannah")]),
    stop(1781.8, "In 1781 the southern British army digs in at Yorktown, by the sea. A French fleet shuts the bay; Washington and the French march south. On 19 October 1781 it surrenders.", V(-79.4, 35.6, -73.2, 41.4),
         [(B, -76.5, 37.23, "Yorktown"), NY]),
    stop(1783.7, "In September 1783 Britain accepts the United States, as far as the Mississippi. The Native nations there aren't asked. Some 60,000 people loyal to Britain leave, many for Canada.", V_ALL,
         [NY, PH, ("flag", -78.6, 36.6, "us-1777")]),
]
OFF_FRONT |= {"Camden"}
BRIEFS = """
Thirteen colonies
Lexington and Concord
Quebec in the snow
Independence
New York is lost
Over the Delaware
Saratoga
Valley Forge, and France
The Haudenosaunee
War in the south
Yorktown
The United States
"""
MOMENTS = [s["y"] for s in STOPS]
BLUE, RED, WHITE = "#c3d3f2", "#ffc4b8", "#f1f1f1"
ROUTES = {
    "lex": arrow(RED, (-71.1, 42.39), (-71.23, 42.47), (-71.34, 42.46), at=1775.31),
    "mon": arrow(BLUE, (-73.4, 43.9), (-73.4, 44.9), (-73.52, 45.42), at=1775.99), "que": arrow(BLUE, (-69.8, 44.3), (-70.3, 45.5), (-71.15, 46.72), at=1775.99),
    "ny": ship(RED, (-72.2, 39.6), (-73.4, 40.2), (-73.95, 40.5), at=1776.72), "nj": arrow(BLUE, (-74.05, 40.85), (-74.45, 40.5), (-74.85, 40.25), at=1776.72),
    "tr": arrow(BLUE, (-74.95, 40.4), (-74.87, 40.32), (-74.79, 40.25), at=1776.985),
    "bur": arrow(RED, (-73.35, 45.3), (-73.35, 44.2), (-73.58, 43.12), at=1777.79),
    "sul": arrow(BLUE, (-75.9, 41.25), (-76.45, 41.8), (-76.85, 42.6), at=1779.68),
    "cha": ship(RED, (-76.2, 31.5), (-78.2, 32.0), (-79.75, 32.62), at=1780.65), "cam": arrow(RED, (-80.0, 33.1), (-80.3, 33.7), (-80.56, 34.18), at=1780.65),
    "yor": arrow(BLUE, (-74.4, 41.0), (-75.8, 39.4), (-76.75, 38.2), (-76.65, 37.4), at=1781.8), "gra": ship(WHITE, (-74.2, 35.9), (-75.2, 36.5), (-75.95, 36.98), at=1781.8, name="France's fleet"),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.015, tiny=0.005)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if 1775.3 < y < 1783], 1783), least=0.15, tol=0.01, slim=0.01, within=lambda t: tlkit.box(-75.3, 41, -70.5, 46.95) if 1775.9 < t < 1776.4 else cut(tlkit.box(-84, 30.9, -68, 44.95), tlkit.box(-78, 43.4, -74.4, 45.2)))
