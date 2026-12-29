"""How Qin made one China, 260–221 BC (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines, year by year.

Shapes: the outline of the seven states, and Qin, Chu, Qi and Yan, from Cliopatria (260 BC); Zhao, Wei and Han, between them, by hand, from the maps of the Warring States; approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Battle of Changping" (260 BC; the 400,000 dead are the figure of Sima Qian, writing some 150 years later, and are doubted), "Qin's wars of unification" (230 to 221 BC), "Qin Shi Huang" (born 259 BC, king from 246 or 247 BC, emperor 221, died 210 BC), "Li Mu", "Jing Ke" (227 BC),
"Wang Jian (Qin)", "Wang Ben" (the river turned on Daliang, 225 BC), "Terracotta Army" (over 8,000 soldiers), "Qin dynasty" (fell in 206 BC).
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, clio, cut, spans, stop

TITLE = "How Qin made one China, 260–221 BC"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "qin-unification"
MIN, MAX = -260, -205
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; the smaller states and front lines by hand, approximate."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Changping", "Handan", "Ji", "Daliang", "Chu's army"}

W = War(q={"n": "Qin", "col": "#5a6f9e", "taken": False, "note": "Say “chin”. The state in the west, behind the mountains. Its laws were strict, and its farmers were its soldiers."},
        others={"z": {"n": "Zhao", "col": "#c0564c"}, "h": {"n": "Han", "col": "#d08a3c", "note": "The smallest of the seven. The Han dynasty, which came after the Qin, isn't named after it."}, "w": {"n": "Wei", "col": "#8a63b8"},
                "y": {"n": "Yan", "col": "#7f95c0"}, "c": {"n": "Chu", "col": "#4f9a6a"}, "i": {"n": "Qi", "col": "#c9b04a"}})
HOLDERS = W.HOLDERS
P = shapely.Polygon
ZHAO = P([(111.0, 40.7), (110.7, 39.4), (111.2, 38.4), (111.4, 37.0), (112.2, 36.4), (112.6, 35.6), (113.6, 35.65), (114.3, 35.95), (115.3, 36.2), (115.9, 36.9), (115.9, 38.2), (115.5, 39.0), (114.9, 39.6), (115.6, 40.7), (113, 41.2)])
HAN = P([(111.3, 34.45), (112.2, 35.0), (112.7, 35.05), (113.4, 34.95), (114.0, 34.6), (114.0, 33.9), (113.2, 33.55), (112.2, 33.85)])
HAN30 = P([(112.9, 34.5), (113.4, 34.85), (114.0, 34.6), (114.0, 33.9), (113.2, 33.55), (112.6, 33.85)])
WEI = P([(113.4, 34.95), (112.7, 35.05), (112.6, 35.6), (113.6, 35.65), (114.3, 35.95), (115.3, 36.2), (116.0, 35.6), (116.1, 34.7), (115.4, 34.2), (114.2, 33.75), (114.0, 34.6)])
WEI30 = P([(114.0, 34.6), (113.8, 34.95), (114.6, 35.15), (115.4, 35.2), (116.0, 35.1), (116.1, 34.7), (115.4, 34.2), (114.2, 33.75)])
YANW = P([(115.5, 39.0), (116.6, 38.8), (118, 38.9), (118.5, 41.6), (116.4, 41.2), (115.6, 40.7), (114.9, 39.6)])
ZHAO30 = P([(112.6, 38.6), (113.3, 37.4), (113.8, 36.4), (114.1, 36.05), (115.3, 36.2), (115.9, 36.9), (115.9, 38.2), (115.5, 39.0), (114.9, 39.6), (115.6, 40.7), (113, 41.2), (111.6, 40.7), (111.9, 39.6)])
DAI = P([(113.3, 39.5), (113.9, 39.1), (114.9, 39.3), (114.9, 39.6), (115.6, 40.7), (113.6, 41.0), (113.0, 40.3)])
LIAO = P([(121.6, 40.2), (120.9, 38.4), (126, 39), (126, 43), (122.3, 42.4), (122.2, 41.2)])


@functools.cache
def war():
    U = tlkit.union
    q, ch, qi, ya, a, b, h, d, lu, ez = [clio(-260, n) for n in (1153, 192, 1151, 1559, 1528, 1580, 530, 1545, 884, 365)]
    seas = both(tlkit.land(), tlkit.box(100, 27, 126, 43))
    al = both(tlkit.polygonal(U(q, ch, qi, ya, a, b, h, d, lu, ez, both(ZHAO, tlkit.box(105, 36, 116, 40.9)), both(seas, P([(117, 38.4), (117, 40), (122, 41.4), (122.6, 39), (119, 36.8)]))).buffer(0.05).buffer(-0.05)), seas)
    zh, ha, we = both(al, ZHAO), both(al, HAN), both(al, WEI)
    ya = both(al, U(cut(ya, ZHAO), YANW, P([(117, 38.75), (117, 40), (119, 41.5), (122, 41.6), (123, 39)])))
    W.home("q", al)
    W.home("i", cut(both(al, tlkit.box(115.2, 35.2, 123, 38.85)), ZHAO, YANW, WEI), None, -220.95)
    W.home("c", both(al, U(ch, lu, P([(114.2, 33.8), (116.3, 34.6), (117, 35.3), (118, 34)]))), None, -222.95)
    W.home("i", both(al, U(qi, P([(115.9, 36.0), (115.9, 38.3), (117, 38.75), (119, 38.2), (118, 36)]))), None, -220.95)
    W.home("y", ya, None, -225.95)
    W.home("y", both(ya, LIAO), -225.95, -221.95)
    W.home("w", we, None, -240)
    W.home("w", both(al, WEI30), -240, -224.95)
    W.home("h", ha, None, -240)
    W.home("h", both(al, HAN30), -240, -229.95)
    W.home("z", zh, None, -240)
    W.home("z", both(al, ZHAO30), -240, -227.95)
    W.home("z", both(al, DAI), -227.95, -221.95)
    return W


V = tlkit.view
V_ALL, V_MID, V_WC, V_NE, V_SE = V(102.5, 27.8, 124.8, 42.0), V(108.0, 33.0, 117.4, 39.2), V(107.6, 32.4, 118.0, 40.8), V(111.4, 35.6, 125.0, 42.0), V(108.0, 29.0, 121.8, 37.0)
B = "battle"
XIA = ("capital", 108.9, 34.4, "Xianyang")
STOPS = [
    stop(-259.4, "China is seven states, at war with each other for over 200 years. In 260 BC, at Changping, Qin starves an army of Zhao until it gives up. It's said that some 400,000 prisoners are killed.", V_MID,
         [(B, 112.93, 35.8, "Changping"), XIA, ("city", 114.5, 36.6, "Handan")]),
    stop(-245.6, "In 246 BC a boy of 13, Ying Zheng, is king of Qin. Its laws are hard, and its soldiers rise by the number of enemies that they kill. A new canal feeds them all.", V_ALL,
         [XIA]),
    stop(-229.5, "At 29 he sets out to take all the others. Han, the smallest and the nearest, is the first to fall, in 230 BC.", V_MID,
         [("city", 113.73, 34.4, "Xinzheng"), XIA]),
    stop(-227.6, "Zhao has a great general, Li Mu. So Qin pays a minister to call him a traitor, and Zhao's own king has him killed. In 228 BC Qin takes the capital, Handan.", V_MID,
         [(B, 114.5, 36.6, "Handan"), XIA]),
    stop(-226.4, "In 227 BC Yan sends a man, Jing Ke, to kill the king of Qin. He unrolls a map for him, with a dagger hidden in it. The king tears loose, runs round a pillar, and draws his sword.", V_WC,
         [("capital", 116.35, 39.9, "Ji"), XIA]),
    stop(-225.6, "The king has his revenge. In 226 BC his army takes Yan's capital, Ji, where Beijing is now. Yan's king flees to the far north-east.", V_NE,
         [(B, 116.35, 39.9, "Ji")]),
    stop(-224.5, "In 225 BC it's Wei's turn. The walls of Daliang are too strong, so General Wang Ben turns a river on them. After three months they fall down.", V_MID,
         [(B, 114.3, 34.8, "Daliang"), XIA]),
    stop(-222.6, "Chu, in the south, is as large as Qin. It beats a first army. So old General Wang Jian asks for 600,000 men, and waits. When Chu's army turns for home, he strikes. In 223 BC Chu is gone.", V_SE,
         [("city", 116.78, 32.58, "Shouchun")]),
    stop(-221.5, "In 222 BC Wang Ben finishes off what's left of Yan and Zhao, in the north.", V_NE,
         [("city", 123.2, 41.27, "Liaodong"), ("city", 114.6, 39.85, "Dai")]),
    stop(-220.6, "Qi, the last, gives up in 221 BC without a battle. Ying Zheng calls himself the First Emperor. He gives China one way of writing, one kind of money, and one set of weights.", V_ALL,
         [XIA, ("city", 118.3, 36.85, "Linzi")]),
    stop(-205.6, "He's buried with over 8,000 soldiers of clay. Four years later, in 206 BC, the Qin have fallen. But from now on every strong ruler wants one China; its name may come from “Qin”.", V_ALL,
         [("city", 109.27, 34.38, "Clay army")]),
]
BRIEFS = """
Changping
A king of 13
Han falls
Zhao falls
A dagger in a map
Yan's capital falls
Wei is flooded
The war with Chu
The last of the north
The First Emperor
One China
"""
MOMENTS = [s["y"] for s in STOPS]
BLUE, PALE = "#cfd9f0", "#dfe6f5"
ROUTES = {
    "cp": arrow(BLUE, (110.6, 35.2), (111.6, 35.5), (112.7, 35.78), at=-259.4), "ha": arrow(BLUE, (110.6, 34.55), (112.0, 34.75), (113.5, 34.45), at=-229.5), "zh": arrow(BLUE, (112.8, 37.6), (113.8, 37.5), (114.4, 36.8), at=-227.6),
    "ji": arrow("#fff0c0", (115.6, 39.3), (113.6, 37.0), (112.2, 34.9), (109.2, 34.5), at=-226.4, name="Jing Ke"), "ya": arrow(BLUE, (114.6, 37.2), (115.4, 38.8), (116.2, 39.75), at=-225.6), "we": arrow(BLUE, (112.6, 34.7), (113.4, 34.9), (114.15, 34.82), at=-224.5),
    "ch": arrow(BLUE, (113.6, 34.0), (115.0, 33.4), (116.6, 32.7), at=-222.6), "li": arrow(BLUE, (117.0, 40.0), (119.6, 40.6), (122.9, 41.3), at=-221.5), "qi": arrow(BLUE, (117.0, 39.2), (117.4, 37.9), (118.2, 37.0), at=-220.6),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.02, tiny=0.01)


def FRONTS():
    """at two moments two armies face each other along a border; at the others a whole state has just fallen"""
    until = dict(spans(MOMENTS, -205))
    return [f for t, foe in ((-259.4, "z"), (-226.4, "y")) for f in war().fronts([(t, until[t])], pairs=(("q", foe),), least=0.4, slim=0.03, within=tlkit.box(110.5, 34.8, 114.0, 37.6) if foe == "z" else tlkit.box(114, 38.5, 116.3, 40))]
