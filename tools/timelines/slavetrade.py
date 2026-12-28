"""The Atlantic slave trade, 1501–1888 (Timelines.md, "C. World stories", 10): a story on the time machine's map.

Routes: from the main parts of Africa's coast where people were taken to the main places they were taken to, drawn by hand, each from a main port of its stretch of coast. The third side of the 'triangle' (sugar, cotton, silver to Europe; goods to Africa) is a thin line.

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
NOTE = "Dots mark a main port on each stretch of coast; there were many others."

HOLDERS = {}
PEOPLE, GOODS = "#d8453e", "#b9a46a"
N, G = "Enslaved people", "Goods"
# Gorée, Cape Coast, Ouidah, Luanda, Benguela, Mozambique Island
SENEGAL, GOLD, BENIN, LUANDA, BENGUELA, MOZ = (-17.45, 14.62), (-1.25, 4.8), (2.09, 6.25), (13.2, -8.82), (13.35, -12.58), (40.78, -15.04)


def _way(pts, at, **k):
    return route(pts, at, PEOPLE, N, kind="arrow", sea=True, slim=True, dot=True, **k)


# to: when each stopped (the user, 2026-12-28: an arrow that has stopped goes; one still going, but not new, is faded). Saint-Domingue: the rising of August 1791;
# Britain's islands: 1 May 1807; the USA: 1 January 1808; Spain's other colonies: 1820, by its treaty of 1817; Brazil: the early 1850s; Cuba: the last ship known, 1867.
ROUTES = {
    "senegal_carib": _way([SENEGAL, (-40.0, 16.0), (-61.5, 15.2), (-69.6, 17.4)], [(1510, 1), (1526, 4)], to=1820),
    "angola_carib": _way([LUANDA, (-20.0, -4.0), (-46.0, 7.0), (-61.8, 13.4), (-75.6, 10.8)], [(1580, 1), (1600, 5)], to=1820),
    "angola_brazil": _way([LUANDA, (-15.0, -11.0), (-38.0, -13.2)], [(1560, 1), (1600, 3)], to=1851),
    "angola_rio": _way([BENGUELA, (-16.0, -19.0), (-42.8, -23.3)], [(1660, 1), (1720, 3)], to=1851),
    "benin_bahia": _way([BENIN, (-10.0, 0.0), (-30.0, -8.0), (-38.0, -13.2)], [(1660, 1), (1720, 4)], to=1851),
    "gold_carib": _way([GOLD, (-20.0, 4.0), (-45.0, 10.0), (-59.2, 13.1), (-76.4, 17.5)], [(1640, 1), (1690, 5)], to=1807.33),
    "benin_haiti": _way([BENIN, (-14.0, 3.0), (-42.0, 14.0), (-61.0, 19.6), (-72.2, 19.9)], [(1690, 1), (1720, 5)], to=1791.7),
    "senegal_us": _way([SENEGAL, (-45.0, 23.0), (-68.0, 29.0), (-79.4, 32.5)], [(1690, 1), (1720, 4)], to=1808),
    "gold_us": _way([GOLD, (-20.0, 4.0), (-48.0, 17.0), (-75.8, 36.8)], [(1690, 1), (1720, 4)], to=1808),
    "moz_rio": _way([MOZ, (34.0, -29.0), (18.0, -36.0), (-10.0, -30.0), (-42.8, -23.3)], [(1790, 1), (1820, 5)], to=1851),
    "benin_cuba": _way([BENIN, (-14.0, 4.0), (-42.0, 14.5), (-62.0, 18.6), (-72.0, 21.0), (-82.2, 23.4)], [(1807.5, 1), (1840, 6)], to=1867.5),
    "home": route([(-72.0, 21.5), (-50.0, 38.0), (-12.0, 49.0), (-3.4, 51.3)], [(1660, 1), (1720, 4)], GOODS, G + " (sugar, cotton, cloth, guns)", kind="arrow", sea=True, slim=True, to=1888),
    "out": route([(-5.0, 49.8), (-13.0, 42.0), (-19.0, 28.0), (-19.0, 14.0), (-12.0, 5.0), (-3.0, 4.2)], [(1660, 1), (1720, 6)], GOODS, G + " (sugar, cotton, cloth, guns)", kind="arrow", sea=True, slim=True, to=1867.5),
}


def pieces():
    return []


V = tlkit.view
V_ALL = V(-90, -36, 20, 48)
V_CAR = V(-90, 4, -15, 40)
V_BRA = V(-80, -33, 18, 22)  # (Brazil, and the whole way to the Caribbean)
V_ISL = V(-86, 0, 2, 36)  # (the islands, and the Gold Coast)
# (sum: a moment that sums the story up has every route there has been, though most have stopped)
STOPS = [
    stop(1526, "From the early 1500s, European ships take enslaved Africans to the Americas. Disease and forced labour have killed most of the people of the Caribbean.", V_CAR,
         [("city", -69.9, 18.48, "Santo Domingo"), ("city", -17.4, 14.67, "Gorée")]),
    stop(1600, "Traders buy captives on the coast, many taken in wars or kidnapped inland. Portugal sends them to grow sugar in Brazil.", V_BRA, [("city", 13.23, -8.84, "Luanda"), ("city", -38.5, -12.97, "Salvador")]),
    stop(1690, "English, French and Dutch traders join in. On islands such as Barbados and Jamaica, sugar is grown by enslaved people, who often die young.", V_ISL,
         [("city", -59.6, 13.1, "Barbados"), ("city", -76.8, 17.97, "Jamaica")]),
    stop(1720, "People are chained below deck for weeks: the 'Middle Passage'. About one in seven dies on the way. Many resist, and some take over their ships.", V_ALL,
         [("city", 2.1, 6.35, "Ouidah")]),
    stop(1781.95, "In 1781 the crew of the British ship Zong throw more than 130 people into the sea, then claim insurance for them.", V_CAR, [("ship", -72.5, 17.2, "The Zong")]),
    stop(1804, "In the 1780s and 1790s the trade is at its height. In Saint-Domingue enslaved people rise up, win, and found Haiti in 1804.", V_CAR, [("star", -72.7, 19.45, "Haiti")]),
    stop(1807.3, "After years of campaigning, by formerly enslaved people such as Olaudah Equiano too, Britain bans the trade in 1807. The USA's ban starts in 1808.", V_ALL,
         [("city", -0.12, 51.5, "London"), ("city", -77.04, 38.9, "Washington")]),
    stop(1840, "The trade goes on, mostly to Brazil and Cuba, though it's now against the law. British navy ships free some of the captives.", V(-80, -36, 34, 48),
         [("city", -43.2, -22.9, "Rio de Janeiro"), ("city", -82.38, 23.13, "Havana"), ("city", -13.23, 8.48, "Freetown")]),
    stop(1866.9, "In 350 years 12.5 million people were forced onto ships. 10.7 million landed: 4.9 million in Brazil, most others in the Caribbean, 388,000 in North America.", V_ALL, sum=True),
    stop(1888.4, "Slavery itself ends later: in Britain's colonies in the 1830s, in the USA in 1865, and in Brazil, last of all, in 1888.", V_ALL, [("star", -43.2, -22.9, "Rio de Janeiro")]),
]
