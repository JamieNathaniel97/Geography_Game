"""The British Empire, 1583–1997 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: from 1859 today's countries and provinces, with the dates they were British (tools/colonies.py: Cliopatria's British Empire, state 4, has a third of Libya, Goa,
Cologne and Constantinople in 1920, and leaves out Natal and Nigeria's middle). Before, Cliopatria's colonies in North America, the Caribbean, Guiana and Africa, and its East
India Company (143), put right where the towns in them say so. Land Britain only claimed is hatched: Rupert's Land (drawn round the rivers that run to Hudson Bay; in 1858 all of
Canada's mainland beyond its colonies), the land between the Appalachians and the Mississippi (1763–1783), and Australia beyond its settlers' reach.
From 1931 the self-governing dominions are a lighter shade; from 1947 only what was still ruled from London is coloured.

Flags (Wikimedia Commons, already in the app): England's, Great Britain's of 1707, the Union Flag of 1801.

Facts: English Wikipedia, in my own words: "British Empire" (Gilbert at Newfoundland 1583; Jamestown 1607; Jamaica 1655; the Acts of Union 1707; British ships
carried about 3.5 million enslaved Africans; Paris 1763 and 1783; convicts to Australia 1788; the slave trade abolished 1807; 1858; by 1920 24% of the
land and in 1913 23% of the people; the Statute of Westminster 1931; Suez; "the wind of change"; Hong Kong; 14 overseas territories), "East India Company"
(Plassey), "Slavery Abolition Act 1833" (in force 1 August 1834; about 800,000 people freed), "First Fleet" (26 January 1788), "Partition of India" (12–20
million displaced; 200,000 to 2 million dead), "Scramble for Africa", "Commonwealth of Nations" (56 members).
"""
import functools

import shapely

import tlkit
from colonies import held, land
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop
from usalands import canada_south

TITLE = "The British Empire, 1583–1997"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["britain"]
MIN, MAX = 1583, 1997.5
CREDIT = _CREDIT + " Flags: Wikimedia Commons."
NOTE = "Borders are approximate, and small ports are drawn larger than they were."

_F = [(1583, "england"), (1707.33, "gb-1707"), (1801, "uk")]
HOLDERS = {
    "britain": {"n": "British Empire", "short": "British Empire", "col": colour(4), "flags": _F, "years": "1583–1997", "cap": "London",
                "note": "England's, and from 1707 Britain's, colonies and protectorates. Local people were seldom asked, and many fought back."},
    "company": {"n": "Ruled by the East India Company", "short": "East India Company", "col": colour(4), "light": True, "years": "1757–1858", "cap": "Calcutta",
                "note": "A trading company with its own army. It ruled much of India, partly through Indian princes, until the British government took over."},
    "claim": {"n": "Claimed by Britain", "short": "Claimed by Britain", "col": colour(4), "light": True, "hatch": True, "years": "until its settlers and soldiers took it",
              "note": "Home to First Nations, Aboriginal and other Native peoples. The British had only a few posts here."},
    "dominion": {"n": "Self-governing dominion", "short": "Dominions", "col": colour(4), "light": True, "flags": [(1931, "uk")], "years": "fully self-governing from 1931",
                 "note": "Canada, Australia, New Zealand, South Africa, Newfoundland and the Irish Free State. They shared Britain's king, but made their own laws. "
                         "After 1947 they aren't coloured here."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py (the Ionian Islands, Britain's from 1809-1814 to 1864)
ISLES = {"sets": "ionian", "britain": "britain"}
# (Socotra with the coast of its sultans, Perim with Aden, Rodrigues with Mauritius)
ISLANDS = {(53.2, 12.3, 54.6, 12.8): (51.5, 16.0), (43.3, 12.6, 43.5, 12.7): (45.0, 12.9), (63.2, -19.9, 63.6, -19.5): (57.55, -20.3)}


@functools.cache
def pieces():
    C = lambda *a: tlkit.union(*map(tlkit.country, a))
    dot = lambda x, y, r=0.35: shapely.Point(x, y).buffer(r)
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    within = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    crown = C("T-831", "T-832", "T-833")  # (Guernsey, Jersey and the Isle of Man: the Crown's, and never in the United Kingdom)
    home, IRL, GB = tlkit.union(C("GBR", "IRL"), crown), tlkit.country("IRL"), tlkit.union(tlkit.country("GBR"), crown)
    eng = tlkit.union(states((721, 1600)), crown)
    # England's (1700: all of Ireland too), before the union with Scotland
    eng1700 = tlkit.union(eng, IRL, *[p for p in tlkit.country("GBR").geoms if p.intersects(shapely.Point(-7, 54.7))])
    guinea, coast = tlkit.union(dot(-1.25, 5.15), dot(-16.4, 13.4, 0.3)), tlkit.union(dot(72.95, 19.1, 0.3), dot(80.15, 12.95, 0.4))  # (Cape Coast and the Gambia; Bombay and Madras, the Company's)
    calcutta = dot(88.35, 22.6, 0.3)  # (from 1690)
    bencoolen, penang = dot(102.25, -3.8, 0.3), land("MYS:Pulau_Pinang")  # (the Company's too: Bencoolen in Sumatra, 1685–1824; Penang from 1786)
    ports = tlkit.union(guinea, coast, calcutta, bencoolen)
    FRENCH = tlkit.union(dot(79.78, 11.95, 0.2), dot(79.8, 10.95, 0.13))  # (Pondicherry and Karaikal, France's again from 1816 to 1954)
    MENORCA = within(tlkit.country("ESP"), 3.7, 39.7, 4.45, 40.2)  # (1708-1756 and 1763-1782)
    america = lambda y: cut(within(states((4, y)), -170, 0, -30, 75), tlkit.country("T-850"))  # (Cliopatria's, without Suriname, the Netherlands' again from 1816, and St Croix, St Thomas and St John, Denmark's to 1917)
    CARIBBEAN = land("KNA ATG BRB JAM BHS T-660 T-500 T-092 T-136 T-796 T-060")
    WIN = tlkit.union(CARIBBEAN, C("GRD", "VCT", "DMA"))  # (from 1763)
    old = lambda y: cut(america(y), tlkit.country("LCA"))  # (St Lucia was France's until 1803)
    USA, CAN = C("USA"), C("CAN")
    main = tlkit.union(max(CAN.geoms, key=lambda g: g.area), within(CAN, -134, 48.2, -123, 54.8))  # (Canada without its islands, but for those of the Pacific coast)
    # (Cliopatria has trading posts as dots in the west, and leaves out the land north of Lakes Erie and Ontario: Quebec's from 1774)
    ISLE, both = shapely.Polygon([(-60, 46.3), (-60, 47.9), (-57.2, 51.3), (-56.4, 51.62), (-55, 51.9), (-52, 50.5), (-52, 46.3)]), tlkit.admin1("CAN", ["Newfoundland and Labrador"])
    newfoundland, labrador = tlkit.polygonal(tlkit.union(CAN, both).intersection(ISLE)), cut(both, ISLE)
    canada = tlkit.union(canada_south(), newfoundland)
    ontario = tlkit.polygonal(canada_south().intersection(tlkit.admin1("CAN", ["Ontario"])).intersection(tlkit.box(-85, 41, -74.7, 48)))
    isles = lambda y: within(cut(old(y) if y < 1803 else america(y), USA, CAN, C("SUR")), -100, 0, -50, 33)  # (the Caribbean's; not the slivers of coast Cliopatria's lines leave farther north)
    west_africa = land("o-13.1,8.4,0.3 o-1.25,5.15,0.3 o-0.2,5.6,0.3 o-16.6,13.45,0.25")
    india = lambda y: states((143, y))
    delhi = tlkit.union(tlkit.admin1("IND", ["Delhi", "Haryana", "Uttarakhand"]), within(tlkit.admin1("IND", ["Punjab"]), 73.8, 29, 77, 30.95))
    RUPERT = land("@ruperts_land")
    AUS = tlkit.country("AUS")
    east = within(AUS, 135, -44, 154, -10)  # (the claim of 1788: New South Wales, as far as 135° east)
    tasmania = tlkit.admin1("AUS", ["Tasmania"])
    settled = {y: tlkit.union(*[g for g in (within(states((4, y)), 112, -45, 155, -9),) if not g.is_empty]) for y in (1834, 1860)}
    swan = tlkit.union(dot(116.0, -32.0, 0.7), dot(117.9, -34.9, 0.4))  # (Perth and Albany)
    cape = cut(held("britain", 1816.7), penang)
    labuan = tlkit.admin1("MYS", ["Labuan"])  # (from 1846)
    MONTREAL = tlkit.union(within(canada_south(), -74.6, 45.0, -72.9, 46.3), within(tlkit.admin1("CAN", ["Nova Scotia"], grow=0.02), -61.3, 45.42, -60.8, 45.64))  # (with the river round it and Laval: water on the 1:50m map; and Isle Madame, by Cape Breton)
    north, cape_town, south = tlkit.union(C("CAN", "IRL"), MONTREAL), C("ZAF", "NAM"), C("AUS", "NZL", "PNG", "WSM")  # (the dominions, in three steps of the story)
    one = lambda *g: {"britain": tlkit.union(*g)}
    return cells([
        (1583, one(eng)), (1607.4, one(eng1700, dot(-76.8, 37.2, 0.5))),  # (all of Ireland since 1603)
        (1700, one(eng1700, old(1710), CARIBBEAN, ports, tlkit.country("T-654"))),
        (1763.1, {"company": tlkit.union(india(1763), coast, bencoolen), "britain": tlkit.union(home, cut(old(1765), RUPERT, tlkit.box(-96, 51, -76, 63), ontario, labrador.buffer(0.05)), newfoundland, WIN, guinea, MENORCA, tlkit.country("T-654")), "claim": tlkit.union(RUPERT, land("@indian_reserve"), ontario, labrador)}),
        (1783.7, {"company": tlkit.union(india(1785), coast, bencoolen), "britain": tlkit.union(home, isles(1785), canada, WIN, guinea, tlkit.country("T-654")), "claim": tlkit.union(RUPERT, labrador)}),
        (1788.1, {"company": tlkit.union(india(1789), coast, bencoolen, penang), "britain": tlkit.union(home, isles(1789), canada, WIN, west_africa, dot(151.0, -33.8, 0.6), tlkit.country("T-654")), "claim": tlkit.union(RUPERT, labrador, east)}),
        (1815.5, {"company": tlkit.union(cut(india(1816), tlkit.country("LKA").buffer(0.2)), delhi, coast, bencoolen, penang), "claim": tlkit.union(RUPERT, labrador, cut(east, dot(150.9, -33.7, 0.9), dot(147.2, -42.7, 0.5), dot(147.1, -41.3, 0.4))),
                  "britain": tlkit.union(home, isles(1816), canada, cape, west_africa, dot(150.9, -33.7, 0.9), dot(147.2, -42.7, 0.5), dot(147.1, -41.3, 0.4))}),
        (1834.6, {"company": tlkit.union(cut(india(1834), tlkit.country("LKA").buffer(0.2), FRENCH), delhi, coast, land("SGP MYS:Melaka+Pulau_Pinang")),
                  "britain": tlkit.union(home, isles(1834), canada, cut(held("britain", 1834.6), AUS), settled[1834], tasmania, swan), "claim": tlkit.union(main, AUS)}),
        (1858.9, {"britain": tlkit.union(home, isles(1860), canada, cut(held("britain", 1858.9), AUS, FRENCH), settled[1860], tasmania, swan, labuan, tlkit.polygonal(tlkit.union(dot(-123.0, 49.1, 0.5), dot(-123.6, 48.6, 0.35)).intersection(CAN))), "claim": tlkit.union(main, AUS)}),
        (1902.4, one(home, held("britain", 1902.4), MONTREAL)), (1920, one(home, held("britain", 1920), MONTREAL)),
        (1931.95, {"dominion": north, "britain": tlkit.union(GB, cape_town, south, held("britain", 1931.95))}),
        (1931.96, {"dominion": tlkit.union(north, cape_town), "britain": tlkit.union(GB, south, held("britain", 1931.95))}),
        (1931.97, {"dominion": tlkit.union(north, cape_town, south), "britain": tlkit.union(GB, held("britain", 1931.95))}),
        (1947.62, one(GB, held("britain", 1947.62))), (1957.2, one(GB, held("britain", 1957.2))),
        (1965, one(GB, held("britain", 1965))), (1966.95, one(GB, held("britain", 1966.95))), (1997.5, one(GB, held("britain", 1997.5))),
    ], HOLDERS, tol=0.05, tiny=0.03, clip="110+")


V = tlkit.view
V_NA = V(-95, 8, -48, 58)
V_ATL = V(-88, 2, 6, 60)
V_IND = V(62, 4, 102, 38)
V_AUS = V(100, -46, 180, -4)
V_IO = V(-20, -40, 155, 60)
V_AFR = V(-20, -36, 60, 36)
V_DOM = V(-128, 36, 8, 66)
LONDON = (-0.12, 51.5)
STOPS = [
    stop(1583.6, "Humphrey Gilbert claims Newfoundland for England in 1583. It is only a flag on a beach: he drowns on the way home.", V_ATL,
         [("ship", -52.7, 47.56, "St John's"), ("capital", *LONDON, "London")]),
    stop(1607.4, "Jamestown, in Virginia, becomes England's first lasting settlement in the Americas (1607), on land of the Powhatan people.", V_ATL,
         [("city", -76.78, 37.21, "Jamestown")]),
    stop(1700, "Sugar and tobacco make fortunes, grown by enslaved Africans. British ships carry about 3.5 million of them across the Atlantic before 1807.", V_ATL,
         [("city", -76.8, 17.97, "Jamaica"), ("capital", *LONDON, "London")]),
    stop(1763.1, "England and Scotland have been one country since 1707. Victory over France in the Seven Years' War wins Canada (1763).", V_NA,
         [battle("Battle of the Plains of Abraham", "Quebec")]),
    stop(1765.6, "In India the East India Company, a trading firm with an army, takes control of rich Bengal after winning at Plassey (1757).", V_IND,
         [battle("Battle of Plassey", "Plassey")]),
    stop(1783.7, "Thirteen American colonies declare independence in 1776, and win it: Britain accepts the United States in 1783.", V_NA,
         [battle("Siege of Yorktown", "Yorktown")]),
    stop(1788.1, "Britain starts sending convicts to Australia (January 1788). Its settlers take land where Aboriginal people have lived for over 50,000 years.", V_AUS,
         [("ship", 151.21, -33.86, "Sydney Cove")]),
    stop(1815.5, "With Napoleon beaten, Britain's navy rules the seas. It has added the Cape, Ceylon and more of India.", V_IO,
         [("city", 18.42, -33.92, "Cape Town"), ("capital", *LONDON, "London")]),
    stop(1834.6, "Slavery is abolished in most of the empire from 1 August 1834. The owners are paid compensation; the 800,000 people freed get none.", V_ATL,
         [("capital", *LONDON, "London")]),
    stop(1858.9, "Indian soldiers mutiny, and much of north India rebels (1857–1858). Britain crushes the rising and takes over from the Company: the British Raj.", V_IND,
         [("battle", 77.21, 28.65, "Delhi")]),
    stop(1902.4, "In the 'Scramble for Africa' Europe's powers carve up a continent. By 1902 Britain has beaten the Boers and holds land from Egypt to the Cape.", V_AFR,
         [battle("Battle of Omdurman", "Omdurman"), ("city", 28.19, -25.75, "Pretoria")]),
    stop(1920, "The largest empire in history: 24% of the world's land by 1920, and nearly a quarter of its people.", V_IO, [("capital", *LONDON, "London")]),
    stop(1931.95, "The Statute of Westminster (1931) lets Britain's dominions make their own laws. Canada and the Irish Free State are two of them.", V_DOM,
         [("capital", *LONDON, "London")]),
    stop(1931.96, "South Africa is another. The law counts there at once too.", V(8, -38, 44, -10), [("capital", 28.19, -25.75, "Pretoria")]),
    stop(1931.97, "Australia and New Zealand are dominions as well. But Australia only takes up the law in 1942, and New Zealand in 1947.", V(108, -49, 180, -2),
         [("capital", 149.13, -35.28, "Canberra"), ("capital", 174.78, -41.29, "Wellington")]),
    stop(1947.62, "After decades of protest, India and Pakistan become independent in August 1947. Partition uproots 12 to 20 million people, and 200,000 to 2 million "
                  "are killed.", V_IND, [("capital", 77.21, 28.61, "Delhi"), ("capital", 67.0, 24.86, "Karachi")]),
    stop(1957.2, "The Suez Crisis (1956) shows that Britain is no longer a superpower. Ghana's independence in 1957 begins a wave across Africa.", V_AFR,
         [("capital", -0.19, 5.56, "Accra"), ("battle", 32.3, 31.26, "Suez Canal")]),
    stop(1965, "By the mid-1960s most of Britain's African colonies are free. In Kenya and elsewhere, Britain first tried to stop it by force.", V_AFR,
         [("capital", 36.82, -1.29, "Nairobi")]),
    stop(1966.95, "In the Caribbean, Jamaica and Trinidad and Tobago are free in 1962, and Guyana and Barbados in 1966.", V(-82, 0, -54, 26),
         [("capital", -76.79, 18.0, "Kingston"), ("capital", -61.52, 10.65, "Port of Spain"), ("capital", -58.16, 6.8, "Georgetown"), ("capital", -59.62, 13.1, "Bridgetown")]),
    stop(1997.5, "Britain returns Hong Kong to China on 1 July 1997: for many, the empire's end. 14 small territories remain, and 56 countries are in the Commonwealth.",
         V_IO, [("city", 114.17, 22.3, "Hong Kong"), ("capital", *LONDON, "London")]),
]
