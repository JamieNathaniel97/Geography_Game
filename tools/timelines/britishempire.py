"""The British Empire, 1583–1997 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's British Empire (state 4) with England, Great Britain and Ireland from its own states and the world map. Its Canada (1870 on) is only
the south, so the world map's countries are used for the dominions, and for the mandates of 1920. India is its East India Company (143) and Raj (147).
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
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop
from timelines import ethiopia

TITLE = "The British Empire, 1583–1997"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["britain"]
MIN, MAX = 1583, 1997.5
CREDIT = _CREDIT + " Flags: Wikimedia Commons."
NOTE = "Borders are approximate. Many colonies controlled far less land than they claimed."

_F = [(1583, "england"), (1707.33, "gb-1707"), (1801, "uk")]
HOLDERS = {
    "britain": {"n": "British Empire", "short": "British Empire", "col": colour(4), "flags": _F, "years": "1583–1997", "cap": "London",
                "note": "England's, and from 1707 Britain's, colonies and protectorates. Local people were seldom asked, and many fought back."},
    "company": {"n": "Ruled by the East India Company", "short": "East India Company", "col": colour(4), "light": True, "hatch": True, "years": "1757–1858", "cap": "Calcutta",
                "note": "A trading company with its own army. It ruled much of India, partly through Indian princes, until the British government took over."},
    "dominion": {"n": "Self-governing dominion", "short": "Dominions", "col": colour(4), "light": True, "flags": [(1931, "uk")], "years": "fully self-governing from 1931",
                 "note": "Canada, Australia, New Zealand, South Africa, Newfoundland and the Irish Free State. They shared Britain's king, but made their own laws. "
                         "After 1947 they aren't coloured here."},
}


@functools.cache
def pieces():
    C = lambda *a: tlkit.union(*map(tlkit.country, a))
    dot = lambda x, y, r=0.5: shapely.Point(x, y).buffer(r)
    home = C("GBR", "IRL")
    eng = states((721, 1600))
    free_state = tlkit.polygonal(tlkit.country("IRL"))
    raj = C("IND", "PAK", "BGD", "MMR")
    india = lambda y: states((143, y))
    e = lambda y: tlkit.union(home, states((4, y)))
    less = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q).buffer(0.05)))
    italian = tlkit.admin1("SOM", ethiopia.SOMALIA)  # (Italy's trust territory until 1960)
    dom = C("CAN", "AUS", "NZL", "ZAF", "NAM")
    one = lambda g: {"britain": g}
    mandates = C("IRQ", "PSE", "ISR", "JOR", "TZA")
    return cells([
        (1583, one(eng)), (1607.4, one(tlkit.union(eng, dot(-76.8, 37.2)))), (1700, one(tlkit.union(eng, tlkit.polygonal(states((4, 1710)).intersection(tlkit.box(-100, 5, -30, 60))), C("JAM")))),
        (1763.1, {"company": india(1766), "britain": e(1765)}), (1783.7, {"company": india(1785), "britain": less(e(1785), india(1785))}),
        (1788.1, {"company": india(1789), "britain": tlkit.union(less(e(1789), india(1789)), dot(151.2, -33.8, 0.8))}),
        (1815.5, {"company": less(india(1816), tlkit.country("LKA")), "britain": less(e(1816), less(india(1816), tlkit.country("LKA")))}),
        (1858.9, one(tlkit.union(e(1860), states((147, 1870))))),
        (1902.4, one(tlkit.union(e(1904), dom.difference(tlkit.country("NAM")), states((147, 1900))))),
        (1920, one(tlkit.union(e(1921), dom, raj, mandates))),
        (1931.95, {"dominion": tlkit.union(dom, free_state), "britain": tlkit.union(tlkit.country("GBR"), less(tlkit.union(states((4, 1930)), raj, mandates), dom, tlkit.country("EGY"), free_state))}),
        (1947.62, one(less(tlkit.union(tlkit.country("GBR"), states((4, 1948))), raj, dom, free_state))),
        (1957.2, one(less(tlkit.union(tlkit.country("GBR"), states((4, 1958))), raj, dom, free_state, C("GHA", "SDN"), italian))),
        (1965, one(less(tlkit.union(tlkit.country("GBR"), states((4, 1965))), raj, dom, free_state, C("ZMB", "MWI", "MLT", "JAM", "TTO")))),
        (1997.5, one(less(tlkit.union(tlkit.country("GBR"), states((4, 1998))), free_state))),
    ], HOLDERS, tol=0.05, tiny=0.03)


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
    stop(1931.95, "The Statute of Westminster (1931) lets Canada, Australia, New Zealand, South Africa and the Irish Free State make their own laws.", V_DOM,
         [("capital", *LONDON, "London")]),
    stop(1947.62, "After decades of protest, India and Pakistan become independent in August 1947. Partition uproots 12 to 20 million people, and 200,000 to 2 million "
                  "are killed.", V_IND, [("capital", 77.21, 28.61, "Delhi"), ("capital", 67.0, 24.86, "Karachi")]),
    stop(1957.2, "The Suez Crisis (1956) shows that Britain is no longer a superpower. Ghana's independence in 1957 begins a wave across Africa.", V_AFR,
         [("capital", -0.19, 5.56, "Accra"), ("battle", 32.3, 31.26, "Suez Canal")]),
    stop(1965, "By the mid-1960s most African and Caribbean colonies are free. In Kenya and elsewhere, Britain first tried to stop it by force.", V_AFR,
         [("capital", 36.82, -1.29, "Nairobi")]),
    stop(1997.5, "Britain returns Hong Kong to China on 1 July 1997: for many, the empire's end. 14 small territories remain, and 56 countries are in the Commonwealth.",
         V_IO, [("city", 114.17, 22.3, "Hong Kong"), ("capital", *LONDON, "London")]),
]
