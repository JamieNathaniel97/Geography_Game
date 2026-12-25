"""The Atlantic slave trade, 1501–1888 (Timelines.md, "C. World stories", 10): a story on the time machine's map.

Routes: from the main parts of Africa's coast where people were taken to the main places they were taken to, drawn by hand; the width of a line follows, roughly, how many were taken
that way. The third side of the 'triangle' (sugar, cotton, silver to Europe; goods to Africa) is a thin line.

Figures: the Trans-Atlantic Slave Trade Database's estimates (slavevoyages.org): 12.5 million people put on ships and 10.7 million landed alive, 1501 to 1866; almost 4.9 million of them in
Brazil (Emory Magazine, spring 2009), about 388,000 in what became the United States (Henry Louis Gates Jr., PBS). Facts: English Wikipedia, in my own words: "Atlantic slave trade", "Middle Passage",
"Zong massacre" (more than 130 killed), "Haitian Revolution", "Slave Trade Act 1807", "Slavery in Brazil", "Olaudah Equiano".
"""
import tlkit
from worldstory import route, stop

TITLE = "The Atlantic slave trade, 1501–1888"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1501, 1889
CREDIT = "Figures: Trans-Atlantic Slave Trade Database (slavevoyages.org). Routes drawn by hand; approximate."
NOTE = "The width of a line shows, roughly, how many people were taken that way."

HOLDERS = {}
PEOPLE, GOODS = "#d8453e", "#b9a46a"
N, G = "Enslaved people", "Goods"
SENEGAL, GOLD, BENIN, LUANDA, MOZ = (-17.6, 14.4), (-1.5, 4.6), (4.0, 5.9), (12.9, -8.8), (41.0, -15.2)


def _way(pts, at, w, **k):
    return route(pts, at, PEOPLE, N, kind="arrow", sea=True, w=w, **k)


ROUTES = {
    "senegal_carib": _way([SENEGAL, (-40.0, 16.0), (-61.5, 15.2), (-69.6, 17.4)], [(1510, 1), (1526, 4)], 2),
    "angola_carib": _way([LUANDA, (-20.0, -4.0), (-46.0, 7.0), (-61.8, 13.4), (-75.6, 10.8)], [(1580, 1), (1600, 5)], 2.4),
    "angola_brazil": _way([LUANDA, (-15.0, -11.0), (-38.0, -13.2)], [(1560, 1), (1600, 3)], 5),
    "angola_rio": _way([(13.2, -10.6), (-16.0, -19.0), (-42.8, -23.3)], [(1660, 1), (1720, 3)], 6),
    "benin_bahia": _way([BENIN, (-10.0, 0.0), (-30.0, -8.0), (-38.0, -13.2)], [(1660, 1), (1720, 4)], 3.6),
    "gold_carib": _way([GOLD, (-20.0, 4.0), (-45.0, 10.0), (-59.2, 13.1), (-76.4, 17.5)], [(1640, 1), (1690, 5)], 4.4),
    "benin_haiti": _way([BENIN, (-14.0, 3.0), (-42.0, 13.0), (-60.0, 17.8), (-72.8, 19.4)], [(1690, 1), (1720, 5)], 4.4),
    "senegal_us": _way([SENEGAL, (-45.0, 23.0), (-68.0, 29.0), (-79.4, 32.5)], [(1690, 1), (1720, 4)], 1.8),
    "gold_us": _way([GOLD, (-20.0, 4.0), (-48.0, 17.0), (-75.8, 36.8)], [(1690, 1), (1720, 4)], 1.3),
    "moz_rio": _way([MOZ, (34.0, -29.0), (18.0, -36.0), (-10.0, -30.0), (-42.8, -23.3)], [(1790, 1), (1820, 5)], 2.4),
    "benin_cuba": _way([BENIN, (-14.0, 4.0), (-42.0, 14.5), (-62.0, 18.6), (-72.0, 21.0), (-82.2, 23.4)], [(1807.5, 1), (1840, 6)], 3),
    "home": route([(-72.0, 21.5), (-50.0, 38.0), (-12.0, 49.0), (-3.4, 51.3)], [(1660, 1), (1720, 4)], GOODS, G + " (sugar, cotton, cloth, guns)", kind="arrow", sea=True, w=1.4, to=1888),
    "out": route([(-5.0, 49.8), (-13.0, 42.0), (-19.0, 28.0), (-19.0, 14.0), (-12.0, 5.0), (-3.0, 4.2)], [(1660, 1), (1720, 6)], GOODS, G + " (sugar, cotton, cloth, guns)", kind="arrow", sea=True, w=1.4, to=1888),
}


def pieces():
    return []


V = tlkit.view
V_ALL = V(-90, -36, 20, 48)
V_CAR = V(-90, 4, -15, 40)
V_BRA = V(-60, -35, 20, 12)
STOPS = [
    stop(1526, "From the early 1500s, European ships take enslaved Africans to the Americas. Disease and forced labour have killed most of the people of the Caribbean.", V_CAR,
         [("city", -69.9, 18.48, "Santo Domingo"), ("city", -17.4, 14.67, "Gorée")]),
    stop(1600, "Traders buy captives on the coast, many taken in wars or kidnapped inland. Portugal sends them to grow sugar in Brazil.", V_BRA, [("city", 13.23, -8.84, "Luanda"), ("city", -38.5, -12.97, "Salvador")]),
    stop(1690, "English, French and Dutch traders join in. On islands such as Barbados and Jamaica, sugar is grown by enslaved people, who often die young.", V_CAR,
         [("city", -59.6, 13.1, "Barbados"), ("city", -76.8, 17.97, "Jamaica")]),
    stop(1720, "People are chained below deck for weeks: the 'Middle Passage'. About one in seven dies on the way. Many resist, and some take over their ships.", V_ALL,
         [("city", 2.1, 6.35, "Ouidah"), ("city", -1.24, 5.1, "Cape Coast")]),
    stop(1781.95, "In 1781 the crew of the British ship Zong throw more than 130 people into the sea, then claim insurance for them.", V_CAR, [("ship", -72.5, 17.2, "The Zong")]),
    stop(1804, "In the 1780s and 1790s the trade is at its height. In Saint-Domingue enslaved people rise up, win, and found Haiti in 1804.", V_CAR, [("star", -72.7, 19.45, "Haiti")]),
    stop(1807.3, "After years of campaigning, by formerly enslaved people such as Olaudah Equiano too, Britain bans the trade in 1807. The USA's ban starts in 1808.", V_ALL,
         [("city", -0.12, 51.5, "London"), ("city", -77.04, 38.9, "Washington")]),
    stop(1840, "The trade goes on, mostly to Brazil and Cuba, though it's now against the law. British navy ships free some of the captives.", V_ALL,
         [("city", -43.2, -22.9, "Rio de Janeiro"), ("city", -82.38, 23.13, "Havana"), ("city", -13.23, 8.48, "Freetown")]),
    stop(1866.9, "In 350 years 12.5 million people were forced onto ships. 10.7 million landed: 4.9 million in Brazil, most others in the Caribbean, 388,000 in North America.", V_ALL),
    stop(1888.4, "Slavery itself ends later: in Britain's colonies in the 1830s, in the USA in 1865, and in Brazil, last of all, in 1888.", V_ALL, [("star", -43.2, -22.9, "Rio de Janeiro")]),
]
