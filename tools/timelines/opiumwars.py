"""The Opium Wars, 1839–1842 and 1856–1860 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map. They were wars of ships against ports and river forts, so there's no front line.

Shapes: the Qing empire story's (its own land, the Taiping Heavenly Kingdom, and what Russia took). The ports the British and French held are small circles by hand.

Facts: English Wikipedia, in my own words, read 2026-12-29: "First Opium War" (some 1,400 tons of opium a year by 1838; over 1,000 tons destroyed at Humen from 3 June 1839), "Lin Zexu", "Treaty of Nanking" (29 August 1842), "Second Opium War", "Arrow incident" (8 October 1856), "Treaty of Tientsin", "Old Summer Palace" (burnt in October 1860),
"Convention of Peking", "Amur Annexation". The deaths on each side are uncertain, and the captions give none.
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, ship, spot, stop, told

TITLE = "The Opium Wars, 1839–1860"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "first-opium"
MIN, MAX = 1839, 1861
CREDIT = "Borders: the app's world map (Natural Earth), Cliopatria (CC BY 4.0) and by hand; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

W = War(a={"n": "Britain, and from 1857 France", "by": "Britain and France", "short": "Britain (and France)", "col": "#c0564c", "taken": {"n": "Held by Britain, or Britain and France", "short": "Held by Britain (and France)"}, "note": "Britain sold China opium, grown in India, to pay for its tea. The trade was against China's law."},
        b={"n": "Qing Empire (China)", "short": "Qing China", "col": "#d9b15c", "taken": False, "note": "Ruled from Beijing by the Daoguang Emperor until 1850, and then the Xianfeng Emperor. From 1850 it was also fighting the Taiping, in the deadliest civil war of the century."},
        others={"t": {"n": "Taiping Heavenly Kingdom", "short": "Taiping", "col": "#8a7fb8", "note": "Rebels who ruled much of the lower Yangtze from 1853 to 1864."},
                "r": {"n": "Russian Empire", "col": "#5f8a5a", "note": "It got the land north of the Amur in 1858, and the coast down to Vladivostok in 1860, without a fight."}})
HOLDERS = W.HOLDERS
HK, ZHOU, CAN = spot(114.17, 22.3, 0.2, 0.8), spot(122.1, 30.05, 0.45, 0.8), spot(113.3, 23.15, 0.45, 0.8)
NAN42 = tlkit.union(spot(119.45, 32.2, 0.3, 0.8), spot(121.5, 31.25, 0.35, 0.8), spot(121.55, 29.9, 0.3, 0.8), spot(118.1, 24.48, 0.25, 0.8))
PEK = shapely.LineString([(117.75, 38.95), (117.2, 39.12), (116.7, 39.85), (116.35, 39.98)]).buffer(0.25)


@functools.cache
def war():
    Q = lambda y, *k: told("qingempire", y, *k)
    box = tlkit.box(72, 17, 146, 56)
    big = tlkit.union(Q(1759.6, "qing", "qingtibet"), Q(1842.7, "qing", "qingtibet"))
    late = Q(1860.9, "qing", "qingtibet", "taiping")
    ru = both(Q(1860.9, "russia"), tlkit.box(118, 42, 142, 56))
    ru58 = both(ru, shapely.Polygon([(118, 56), (118, 49), (127, 48.6), (130.8, 47.8), (134.7, 48.3), (137, 49.5), (141.5, 52), (142, 56)]))
    W.home("b", both(big, box))
    W.other("r", ru58, 1858.4)
    W.other("r", ru, 1860.87)
    W.other("t", Q(1853.3, "taiping"), 1853.22)
    W.take("a", both(big, HK), 1841.07)
    for g, a, b in ((ZHOU, 1840.5, 1841.15), (tlkit.union(ZHOU, NAN42), 1841.75, 1846.5), (CAN, 1857.99, 1861.8), (PEK, 1860.6, 1860.9)):
        W.take("a", both(big, g), a, b)
    return W


V = tlkit.view
V_CN, V_S, V_YZ, V_N = V(98, 17.5, 134.5, 50), V(108.6, 18.6, 118.6, 27.4), V(114.6, 26.6, 124.6, 35.4), V(114.0, 37.6, 119.8, 41.6)
B = "battle"
BEI, GUA, HON, NAN = ("capital", 116.4, 39.9, "Beijing"), ("city", 113.26, 23.13, "Guangzhou"), ("city", 114.16, 22.28, "Hong Kong"), ("city", 118.78, 32.05, "Nanjing")
STOPS = [
    stop(1839.45, "British traders bring China 1,400 tons of opium a year, and millions there are addicted. In June 1839 an honest official, Lin Zexu, has a year's worth destroyed on the beach at Humen.", V_S,
         [("city", 113.65, 22.82, "Humen"), GUA]),
    stop(1840.6, "Britain sends a fleet, with steamships of iron and guns that China can't match. In July 1840 it takes the island of Zhoushan, then sails north, towards the emperor.", V_CN,
         [(B, 122.1, 30.02, "Zhoushan"), BEI, GUA]),
    stop(1841.4, "In January 1841 the British take the island of Hong Kong. In May they stand before Guangzhou, which pays them 6 million silver dollars to go away.", V_S,
         [(B, 113.26, 23.13, "Guangzhou"), HON]),
    stop(1842.65, "In 1842 their ships go up the Yangtze. At Nanjing, on 29 August, China signs: Britain keeps Hong Kong, five ports open to its trade, and China pays for the war, and for the opium.", V_YZ,
         [("treaty", 118.78, 32.05, "Nanjing"), (B, 119.45, 32.2, "Zhenjiang"), ("city", 121.47, 31.23, "Shanghai")]),
    stop(1857.995, "Britain wants more. In 1856 China's police board a ship, the Arrow, and that's reason enough. France joins in. At the end of 1857 they shell Guangzhou, and take it.", V_S,
         [(B, 113.26, 23.13, "Guangzhou"), HON]),
    stop(1858.5, "In 1858 their fleet takes the forts that guard the way to Beijing. In the treaties made at Tianjin, China opens ten more ports; soon it has to let opium in. Russia gets the land north of the Amur.", V(108, 34, 142, 56),
         [("treaty", 117.2, 39.13, "Tianjin"), BEI]),
    stop(1860.79, "The war starts again. In October 1860 British and French troops loot the emperor's Summer Palace. After prisoners of theirs are tortured and killed, Britain's envoy has the palace burnt down.", V_N,
         [(B, 116.3, 40.0, "Summer Palace"), BEI, ("city", 117.2, 39.13, "Tianjin")]),
    stop(1860.95, "Britain gets Kowloon, by Hong Kong; Russia the coast where it builds Vladivostok. China remembers these as the first of its “unequal treaties”, and of a “century of humiliation”.", V_CN,
         [BEI, HON, ("city", 131.9, 43.12, "Vladivostok")]),
]
BRIEFS = """
Opium on the beach
Britain sends a fleet
Hong Kong and Guangzhou
The Treaty of Nanjing
The second war begins
The treaties of Tianjin
The Summer Palace burns
What China lost
"""
MOMENTS = [s["y"] for s in STOPS]
RED = "#ffc4b8"
ROUTES = {
    "op": ship("#e6d7ff", (112.0, 18.9), (113.2, 20.3), (113.62, 21.9), at=1839.45, name="Opium from India"),
    "zh": ship(RED, (112.5, 18.2), (117.6, 21.8), (122.2, 27.6), (122.5, 29.7), at=1840.6), "no": ship(RED, (122.9, 30.6), (123.3, 35.6), (119.2, 38.6), at=1840.6),
    "gu": ship(RED, (114.3, 21.3), (113.75, 22.2), (113.62, 22.75), at=1841.4),
    "ya": ship(RED, (123.6, 30.4), (122.3, 31.3), at=1842.65), "ya2": arrow(RED, (121.7, 31.5), (120.6, 32.0), (119.65, 32.22), at=1842.65),
    "gu2": ship(RED, (114.4, 21.4), (113.75, 22.2), (113.62, 22.75), at=1857.995), "ta": ship(RED, (123.9, 36.8), (121.4, 38.3), (118.1, 38.85), at=1858.5),
    "pe": arrow(RED, (117.6, 39.0), (117.0, 39.35), (116.5, 39.85), at=1860.79),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.02, tiny=0.004)
