"""The Three Kingdoms of China, 184–280 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines, year by year.

Shapes: the Han Empire (200) and Wu (263) from Cliopatria; the warlords' lands, and the border between Wei and Shu, by hand, from the maps of the period; approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Yellow Turban Rebellion" (184), "Dong Zhuo" (Luoyang burnt, 190 to 191), "Battle of Guandu" (200), "Battle of Red Cliffs" (winter of 208; 50,000 against a claimed 800,000, more likely some 220,000), "Three Kingdoms", "Battle of Xiaoting" or Yiling (222), "Zhuge Liang" (died 234),
"Conquest of Shu by Wei" (263), "Conquest of Wu by Jin" (1 May 280), "Romance of the Three Kingdoms" (14th century). The census counted some 56 million people in 157 and 16 million in 280: many had died, many others weren't counted.
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, clio, cut, ship, soft, spans, stop

TITLE = "The Three Kingdoms of China, 184–280"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "three-kingdoms"
MIN, MAX = 184, 281
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; the warlords' lands and front lines by hand, approximate."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Wuzhang", "Chengdu", "Jianye", "Yiling", "Guandu", "Red Cliffs"}

W = War(w={"n": "Cao Cao, then Wei, then Jin", "short": "Cao Cao, then Wei, then Jin", "col": "#5a7fc0", "taken": False, "note": "Say “tsow tsow”. He kept the last Han emperor as his guest, and gave orders in his name. His son founded Wei; a general's family took it over in 266, and called it Jin."},
        s={"n": "Liu Bei, then Shu", "col": "#4f9a6a", "taken": False, "note": "A distant relative, he said, of the Han emperors. His kingdom, in today's Sichuan, called itself Han too."},
        u={"n": "Sun Quan, then Wu", "col": "#c0564c", "taken": False, "note": "The south, behind the Yangtze, with the strongest fleet."},
        others={"h": {"n": "The Han Empire", "short": "Han Empire", "col": "#c9a24a", "note": "It had ruled China for almost 400 years."}, "t": {"n": "The Yellow Turbans' rising", "short": "Yellow Turbans", "col": "#e0c84a"},
                "y": {"n": "Yuan Shao", "col": "#9a78c0"}, "o": {"n": "Other warlords", "col": "#a08a6a"}})
HOLDERS = W.HOLDERS
P = shapely.Polygon
YTN = P([(114.0, 38.6), (116.0, 38.8), (116.9, 37.3), (115.8, 35.7), (114.2, 35.7), (113.9, 37.0)])
YTS = P([(111.8, 33.5), (113.0, 34.5), (114.6, 34.3), (115.2, 33.0), (113.4, 32.3), (112.0, 32.3)])
CAO200 = P([(110.4, 34.35), (112.4, 35.1), (113.5, 34.98), (114.3, 35.2), (115.6, 35.9), (117.0, 36.0), (118.3, 35.8), (119.8, 35.3), (120.6, 33.4), (118.6, 32.9), (116.5, 32.0), (114.6, 31.9), (113.6, 32.9), (112.0, 33.6), (110.6, 33.7)])
YUAN = P([(110.4, 40.0), (111.0, 38.0), (110.6, 35.6), (110.4, 34.9), (112.4, 35.1), (113.5, 34.98), (114.3, 35.2), (115.6, 35.9), (117.0, 36.0), (118.3, 35.8), (119.8, 35.3), (123.5, 37), (121.5, 39.0), (120.5, 41.8), (117, 43), (112, 41.5)])
SUN200 = P([(115.8, 29.8), (116.6, 31.0), (118.0, 32.0), (119.5, 32.3), (123, 32.5), (123, 28.0), (119.5, 24.8), (116.6, 25.5), (115.2, 27.0)])
LIU208 = P([(113.7, 30.35), (113.9, 31.0), (114.9, 31.0), (115.2, 30.2), (114.4, 29.9)])
CAO208 = P([(100, 44), (100, 40), (105, 37.9), (108.3, 38), (107.6, 35.6), (107.8, 34.0), (109.4, 33.3), (110.2, 32.0), (111.0, 30.7), (111.4, 30.1), (113.0, 29.75), (113.7, 30.35), (113.9, 31.0), (115.0, 31.2), (116.6, 31.3), (118.0, 32.1), (119.5, 32.4), (123, 32.8), (124, 36), (127, 38), (127, 44)])
SHU = P([(98, 32.5), (103.2, 33.6), (104.7, 33.4), (106.2, 33.75), (107.8, 33.75), (108.9, 33.1), (109.7, 31.9), (110.4, 31.3), (111.0, 30.0), (111.0, 22.0), (98, 22)])


@functools.cache
def war():
    U = tlkit.union
    han = both(clio(200, 531), tlkit.box(96, 17, 127.5, 43))
    wu = both(han, both(clio(263, 364), tlkit.box(104, 17, 124, 33)))
    shu = cut(both(han, SHU), wu)
    W.other("h", han, None, 189)
    for g in (YTN, YTS):
        W.other("t", both(han, soft(g, 0.4)), 184, 185)
    W.other("o", han, 189, 220)
    W.other("y", both(han, YUAN), 199, 205)
    W.home("w", both(han, CAO200), 199, 205)
    W.home("u", both(han, SUN200), 199, 212)
    W.home("w", both(han, CAO208), 205, 212)
    W.home("s", both(han, LIU208), 205, 212)
    W.home("w", han, 220)
    W.home("u", wu, 220, 280.3)
    W.home("s", shu, 220, 263.85)
    return W


V = tlkit.view
V_ALL, V_N, V_MID, V_RC, V_YI, V_WZ, V_SHU = V(98.5, 19.5, 124.6, 42.6), V(106.0, 31.6, 121.0, 40.6), V(107.6, 32.4, 116.4, 37.4), V(108.6, 27.2, 119.4, 34.6), V(105.6, 27.6, 116.6, 34.2), V(102.6, 29.4, 111.4, 36.4), V(101.4, 28.6, 111.6, 36.0)
B = "battle"
LUO, CHA, CHE, JIA = ("capital", 112.45, 34.65, "Luoyang"), ("city", 108.94, 34.27, "Chang'an"), ("capital", 104.07, 30.67, "Chengdu"), ("capital", 118.78, 32.06, "Jianye")
STOPS = [
    stop(184.3, "For almost 400 years China has been one empire, under the Han. In 184, after floods and hunger, hundreds of thousands of farmers rise, in yellow headscarves. Armies put them down.", V_ALL,
         [LUO]),
    stop(190.3, "The generals keep their armies. In 190 one of them, Dong Zhuo, drags off the boy emperor, and burns the capital, Luoyang. Every governor is now a warlord, for himself.", V_MID,
         [("city", 112.45, 34.65, "Luoyang"), CHA]),
    stop(200.8, "Cao Cao, a clever general and poet, has the emperor, and gives orders in his name. In 200, at Guandu, he burns the food stores of Yuan Shao, whose army is much larger. The north will be his.", V_N,
         [(B, 114.0, 34.75, "Guandu"), LUO]),
    stop(208.9, "In 208 he comes south, with 200,000 men or more. Sun Quan and Liu Bei have 50,000. At Red Cliffs, on the Yangtze, they let burning ships drift into his fleet. He has to go home.", V_RC,
         [(B, 113.6, 29.87, "Red Cliffs")]),
    stop(221.5, "Cao Cao's son sends the last Han emperor away in 220, and rules as emperor of Wei. In 221 Liu Bei says that he's the emperor: of Shu. In the south Sun Quan has Wu.", V_ALL,
         [LUO, CHE, ("capital", 114.88, 30.4, "Wuchang")]),
    stop(222.6, "Wu has killed Liu Bei's oldest friend, Guan Yu. In 222 he marches down the Yangtze to take revenge. At Yiling Wu sets fire to his camps in the forest. He dies the next year.", V_YI,
         [(B, 111.3, 30.75, "Yiling")]),
    stop(234.7, "Shu is the smallest, but it has Zhuge Liang, the wisest minister of his time. Five times he attacks Wei, over the mountains. In 234 he dies in his camp, worn out.", V_WZ,
         [("city", 107.62, 34.25, "Wuzhang"), CHE, CHA]),
    stop(263.9, "In 263 Wei strikes back. While one army holds Shu's men at the passes, another climbs through empty mountains, and comes out behind them. Shu's emperor gives up.", V_SHU,
         [(B, 104.07, 30.67, "Chengdu"), CHA]),
    stop(280.35, "A family of generals has taken over Wei, and calls it Jin. In 280 its fleets come down the Yangtze, and Wu gives up. After almost 100 years China is one again.", V_ALL,
         [(B, 118.78, 32.06, "Jianye"), LUO]),
    stop(280.95, "The count that year finds 16 million people; there were 56 million before. Many died, many weren't counted. The heroes live on, in one of China's best-loved novels.", V_ALL,
         [LUO]),
]
BRIEFS = """
The Yellow Turbans
The capital burns
Cao Cao takes the north
Red Cliffs
Three kingdoms
Revenge for a friend
Zhuge Liang
Shu falls
Wu falls
What was left
"""
MOMENTS = [s["y"] for s in STOPS]
BLUE, GREEN, RED, OCH = "#cbdaf5", "#cfe8c8", "#ffc4b8", "#f0e0b8"
ROUTES = {
    "dz": arrow(OCH, (112.3, 34.6), (111.0, 34.7), (109.15, 34.33), at=190.3), "ys": arrow("#e0d0f5", (114.6, 36.4), (114.7, 35.6), (114.1, 34.88), at=200.8), "cc": arrow(BLUE, (112.2, 32.0), (112.2, 30.4), (113.4, 29.9), at=208.9),
    "lb": arrow(GREEN, (108.4, 30.9), (110.0, 31.0), (111.1, 30.78), at=222.6), "lu": arrow(RED, (113.3, 30.3), (112.3, 30.2), (111.45, 30.68), at=222.6), "zl": arrow(GREEN, (104.4, 31.0), (106.0, 32.5), (107.1, 33.2), (107.55, 34.1), at=234.7),
    "zh": arrow(BLUE, (108.7, 34.1), (107.3, 33.2), (105.9, 32.5), at=263.9), "da": arrow(BLUE, (104.6, 34.5), (104.4, 33.2), (104.75, 32.2), (104.2, 30.85), at=263.9),
    "j1": arrow(BLUE, (107.4, 29.9), (110.4, 31.0), (112.6, 29.9), (114.6, 30.4), (116.6, 30.2), (118.55, 31.95), at=280.35),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.02, tiny=0.02)


def FRONTS():
    out = war().fronts(spans([200.8, 208.9], 212), pairs=("wy", "wu", "ws"), least=0.6, slim=0.03)
    return out + war().fronts([(221.5, 222.6), (222.6, 234.7), (234.7, 263.9)], pairs=("ws", "wu", "su"), least=0.6, slim=0.03, within=tlkit.box(100, 24, 122.5, 36)) + war().fronts([(263.9, 280.35)], pairs=("wu",), least=0.6, slim=0.03, within=tlkit.box(106, 24, 122.5, 36))
