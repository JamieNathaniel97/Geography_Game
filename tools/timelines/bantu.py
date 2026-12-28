"""The Bantu expansion, 3000 BC to AD 1000 (Timelines.md, "C. World stories", 18): a story on the time machine's map.

Shapes: soft areas drawn by hand, very approximate: how the languages spread, and when, is still debated.

Facts: English Wikipedia, in my own words: "Bantu expansion" (between about 4000 BC and AD 500; central Angola by about 500 BC; South Africa probably by AD 300), "Bantu peoples" (about 350 million
speakers), "Urewe", "Khoisan", "Great Zimbabwe", "Swahili people".
"""
import functools

import tlkit
from worldstory import cells, discs, route, stop

TITLE = "The Bantu expansion"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = -3000, 2015
CREDIT = "Areas and arrows drawn by hand; very approximate."
NOTE = "Very approximate: when and how it happened is still debated."

HOLDERS = {
    "bantu": {"n": "Where Bantu languages were spoken, very roughly", "short": "Bantu languages", "col": "#d98a3a", "soft": True,
              "note": "A family of hundreds of related languages, such as Swahili, Zulu, Shona, Kongo and Kikuyu. Other peoples lived in these areas too, and still do."},
}


@functools.cache
def pieces():
    def near(*spots):
        return tlkit.union(*[discs([(x, y)], r) for x, y, r in spots])
    s = {-3000: near((10.3, 6.3, 1.8))}
    s[-1500] = tlkit.union(s[-3000], near((11, 4.3, 2.4), (12.5, 2, 2.4), (10.5, 1, 1.4), (15, 4, 2)))
    s[-500] = tlkit.union(s[-1500], near((13, -1.5, 3), (14.5, -5, 3), (15, -9, 2.4), (18, 2, 3), (23, 2, 3), (27.5, 1, 2.6), (30.5, -1.5, 2.4), (32, 0, 1.8)))
    s[100] = tlkit.union(s[-500], near((20, -3, 4.5), (24, -4, 4.5), (17, -9.5, 4), (31, -4.5, 3.4), (34, -1, 2.6), (37.5, -4.5, 2.6), (28, -7, 4), (24, -10, 4), (39, -7, 1.6)))
    s[400] = tlkit.union(s[100], near((36, -9, 4), (30, -12, 4.5), (35, -14, 3.4), (38.5, -14, 2.6), (30.5, -18, 3.6), (34, -19.5, 2.4), (32.5, -24, 2.4), (30, -25, 2), (31.4, -28.4, 1.4), (24, -14, 4), (17, -14, 3)))
    s[1100] = tlkit.union(s[400], near((29, -29.8, 2.2), (28, -32, 1.4), (27, -25, 2.6), (25, -21, 2.4), (18, -18, 2.4), (40, -3, 1.6), (37.5, -0.5, 2)))
    return cells([(y, {"bantu": g}) for y, g in s.items()], HOLDERS, tol=0.2, tiny=0.5, coast=False)


ROUTES = {
    "west": route([(10.3, 6.3), (11.5, 2.0), (13.0, -4.0), (15.5, -10.0), (17.5, -16.5)], [(-3000, 1), (-1500, 2), (-500, 4), (400, 5)], "#fff0a0", "Main directions", kind="arrow", slim=True),
    "east": route([(10.3, 6.3), (17.0, 3.2), (25.0, 2.2), (31.0, -1.0)], [(-1500, 2), (-500, 4)], "#fff0a0", "Main directions", kind="arrow", slim=True, to=500),
    "south": route([(31.0, -1.0), (33.5, -8.0), (33.0, -15.0), (31.5, -22.0), (31.0, -28.0)], [(-500, 1), (100, 2), (400, 5)], "#fff0a0", "Main directions", kind="arrow", slim=True),
}

V = tlkit.view
V_C = V(2, -14, 38, 14)
V_ALL = V(4, -35, 44, 13)
STOPS = [
    stop(-3000, "Around 3000 BC or earlier, farmers near today's border of Nigeria and Cameroon speak the first Bantu languages.", V_C, [("label", 10.3, 6.3, "Homeland")]),
    stop(-1500, "Over many generations, farming families move south and east. They grow oil palms and make pots. Hunter-gatherers already live in the rainforest.", V_C),
    stop(-500, "By about 500 BC they've reached Angola in the west and the Great Lakes in the east, where people learn to smelt iron.", V_ALL, [("city", 32.0, -0.5, "Urewe pottery")]),
    stop(100, "In the east they also grow millet and sorghum, and keep cattle. No single army or kingdom does this: it takes thousands of years.", V_ALL),
    stop(400, "By about AD 300 farmers speaking Bantu languages live in South Africa. Khoisan peoples have been there far longer.", V_ALL, [("label", 21.0, -30.0, "Khoisan peoples")]),
    stop(1100, "Towns and states grow. On the coast, trade with Arabia and Persia helps to make the Swahili towns. Great Zimbabwe's stone walls are begun.", V_ALL,
         [("city", 30.93, -20.27, "Great Zimbabwe"), ("city", 39.5, -8.96, "Kilwa")]),
    stop(2015, "Today about 350 million people, nearly a third of all Africans, speak a Bantu language: Swahili, Zulu, Shona, Kongo and hundreds more.", V_ALL),
]
