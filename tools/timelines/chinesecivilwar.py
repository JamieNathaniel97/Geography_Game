"""The Chinese Civil War, 1927–1950 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: Cliopatria's Republic of China and Communist-held land (1933, 1948), and what Japan held from Japan's own story (tools/timelines/japan.py); the rest by hand, from the towns each side held on a date, approximate: the Communists held villages long before towns, and many lands had
no line at all. Taiwan, Hong Kong, Macau and Tibet as in China's own story (tools/timelines/china.py). Not shown: the warlords of the 1930s, the East Turkestan Republic in the north of Xinjiang (1944–1949).

Facts: English Wikipedia, in my own words, read 2026-12-29: "Chinese Civil War" (from 1 August 1927; some 1.6 million Nationalist troops attacked in July 1946), "Shanghai massacre" (12 April 1927; from some hundreds to 10,000 killed), "Long March" (about 100,000 set out, about 8,000 arrived;
10,000 km), "Siege of Changchun" (tens of thousands starved, or more), "Liaoshen campaign", "Huaihai campaign", "Pingjin campaign", "Yangtze River Crossing campaign" (from 20 April 1949), "Proclamation of the People's Republic of China" (1 October 1949), "Retreat of the government of the Republic of
China to Taiwan" (7 December 1949), "Taiwan" (about 2 million people), "Battle of Hainan Island".
"""
import functools

import shapely

import tlkit
from timelines import japan
from warstory import War, blob, both, c, clio, cut, route, soft, spans, stop, zone

TITLE = "The Chinese Civil War, 1927–1950"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "chinese-civil"
MIN, MAX = 1927, 1951
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "The lines are approximate: in much of the country there was no clear front."
OFF_FRONT = {"Shanghai", "Beijing"}

W = War(
    a={"n": "The Communists", "by": "the Communists", "short": "Communists", "col": "#c4454d", "taken": False, "note": "The Chinese Communist Party, led by Mao Zedong from 1935. Its army is called the People's Liberation Army. From October 1949 its state is the People's Republic of China."},
    b={"n": "The Nationalists", "by": "the Nationalists", "short": "Nationalists", "col": "#4d7fd0", "taken": False, "note": "The Kuomintang, led by Chiang Kai-shek, and the government of the Republic of China. Since December 1949 that government has been in Taiwan."},
    others={"j": {"n": "Held by Japan", "short": "Held by Japan", "col": "#c98a3c", "hatch": True, "note": "Manchuria from 1931, and much of China from 1937 to 1945; Taiwan was Japan's from 1895 to 1945."},
            "s": {"n": "Held by the Soviet Union", "short": "Held by the Soviet Union", "col": "#8e5aa8", "hatch": True, "note": "The Soviet army took Manchuria from Japan in August 1945, and left in May 1946."}})
HOLDERS = W.HOLDERS
P = blob

# what the Communists held, mid-1946: the north of Manchuria, the hills of the north, Shandong and north Jiangsu
MANCH46 = zone([(118.0, 46.6), (121.5, 45.8), (124.0, 45.1), (126.0, 44.9), (127.4, 44.4), (128.4, 43.2), (128.6, 42.0)], (136, 42), (136, 54), (117, 54), (115, 48))
NORTH46 = [P([(108.0, 38.4), (109.6, 38.6), (110.6, 37.6), (110.4, 36.2), (109.4, 35.4), (108.0, 35.6), (107.2, 36.6)]), P([(111.4, 41.6), (114.0, 42.4), (116.4, 42.6), (118.8, 42.9), (119.6, 41.9), (118.0, 40.6), (115.4, 40.0), (114.0, 38.6), (114.6, 37.4), (113.8, 36.4), (113.0, 36.2), (112.2, 37.4), (111.6, 39.6)]),
           P([(115.4, 37.8), (117.6, 38.2), (119.2, 37.6), (121.6, 37.6), (122.6, 37.0), (119.6, 35.4), (120.4, 33.6), (119.8, 32.9), (118.0, 33.6), (117.6, 35.2), (116.4, 36.0), (115.2, 36.2)])]
JAN49 = [(107.6, 41.6), (107.4, 39.0), (107.2, 36.8), (107.8, 35.4), (109.6, 34.9), (110.6, 34.2), (111.4, 33.0), (112.2, 32.2), (113.6, 31.6), (115.0, 31.2), (116.2, 31.2), (117.2, 31.6), (118.4, 32.3), (119.6, 32.4), (120.8, 32.1), (122.4, 31.9)]
JUN49 = [(106.6, 41.4), (106.8, 38.6), (107.0, 35.8), (107.2, 34.4), (109.4, 33.4), (110.8, 32.4), (111.4, 31.2), (112.6, 30.2), (113.8, 29.4), (114.4, 28.0), (115.4, 27.2), (117.2, 27.2), (118.6, 27.0), (120.0, 27.2), (121.4, 27.4)]
OCT49 = [(88.0, 48.8), (90.0, 45.0), (94.5, 42.4), (96.5, 40.0), (100.6, 37.6), (103.0, 35.2), (104.6, 34.0), (106.6, 33.8), (109.0, 32.4), (110.2, 30.8), (110.4, 29.0), (110.4, 27.4), (111.4, 25.8), (112.0, 24.4), (112.4, 23.0), (112.8, 21.4)]
_E = [(126.0, 28.0), (126.0, 38.6), (136.0, 42.0), (136.0, 54.0), (112.0, 54.0)]


@functools.cache
def lands():
    J = japan.lands()
    cn = tlkit.union(c("CHN"), both(c("TWN"), tlkit.box(118.0, 24.2, 118.6, 24.7)))
    hk = both(cn, tlkit.box(113.5, 22.1, 114.45, 22.56))
    # Tibet as Cliopatria has it: ruled from Lhasa until 1951
    return {"cn": cut(cn, hk, clio(1948, 1463), J["kwantung"]), "tw": J["taiwan"], "mk": tlkit.union(japan.manchukuo(), both(japan.manchukuo().buffer(0.12), cn)), "kw": J["kwantung"], "hainan": both(cn, tlkit.box(108.3, 18.0, 111.2, 20.17)),
            "coast": tlkit.union(both(cn, tlkit.box(118.0, 24.2, 118.6, 24.6)), both(cn, tlkit.box(121.7, 29.6, 123.0, 30.6)))}


@functools.cache
def war():
    L = lands()
    U = tlkit.union
    cn, mk = L["cn"], L["mk"]
    W.home("b", cn)
    W.home("j", U(L["tw"], L["kw"]), None, 1945.8)
    W.home("b", L["tw"], 1945.8)
    W.home("a", L["kw"], 1945.8)
    W.take("j", mk, 1931.9, 1945.62)
    for a, b in ((1937.9, 1938.9), (1938.9, 1944.7), (1944.7, 1945.62)):
        W.take("j", U(mk, both(japan.front(a + 0.01), cn)), a, b)
    W.take("s", mk, 1945.62, 1946.35)
    reds33 = both(clio(1933, 208), cn)
    W.take("a", both(clio(1932, 208), cn), 1928.0, 1932.0)
    W.take("a", reds33, 1932.0, 1934.85)
    yan = both(soft(P([(107.4, 37.4), (109.0, 38.0), (110.4, 37.6), (110.2, 36.0), (109.2, 35.2), (107.8, 35.4), (107.0, 36.4)])), cn)
    W.take("a", yan, 1935.8, 1946.35)
    W.take("a", both(cn, U(MANCH46, *[soft(g) for g in NORTH46])), 1946.35, 1947.3)
    c48 = both(U(clio(1948, 208), MANCH46), cn)
    towns = U(*[shapely.Point(x, y).buffer(r) for x, y, r in ((123.4, 41.8, 0.6), (125.3, 43.9, 0.45), (121.1, 41.1, 0.45), (117.0, 36.65, 0.35), (112.55, 37.85, 0.5))])
    beiping = both(cn, P([(113.6, 41.4), (116.0, 41.2), (118.4, 40.4), (119.8, 40.0), (119.0, 38.9), (117.4, 38.6), (115.2, 39.0), (114.0, 40.2)]))
    W.take("a", cut(c48, towns, beiping), 1947.3, 1948.87)
    n49 = both(cn, zone(JAN49, *_E))
    W.take("a", cut(U(n49, both(c48, tlkit.box(112, 36, 136, 54))), both(cn, shapely.Point(112.55, 37.85).buffer(0.5)), beiping), 1948.87, 1949.06)
    W.take("a", cut(U(n49, both(c48, tlkit.box(112, 36, 136, 54))), both(cn, shapely.Point(112.55, 37.85).buffer(0.5))), 1949.06, 1949.31)
    W.take("a", U(both(cn, zone(JUN49, *_E)), both(c48, tlkit.box(112, 36, 136, 54))), 1949.31, 1949.73)
    W.take("a", cut(both(cn, zone(OCT49, (119.0, 20.8), (126.0, 24.0), *_E)), L["coast"], L["hainan"]), 1949.73, 1949.9)
    W.take("a", cut(cn, L["coast"], L["hainan"]), 1949.9, 1950.33)
    W.take("a", cut(cn, both(cn, tlkit.box(118.0, 24.2, 118.6, 24.6))), 1950.33)
    return W


V = tlkit.view
V_CN, V_NE, V_MID = V(98, 19, 134, 50), V(109, 31, 132, 48), V(103, 22, 124, 38)
B = "battle"
BJ, NJ = ("city", 116.4, 39.9, "Beijing"), ("capital", 118.8, 32.06, "Nanjing")
STOPS = [
    stop(1927.6, "Communists and Nationalists fight side by side to unite China. In April 1927 Chiang Kai-shek, the Nationalists' leader, turns on his allies: in Shanghai and other cities, thousands are killed.", V_MID,
         [("city", 121.47, 31.23, "Shanghai"), NJ, ("flag", 113.4, 35.4, "roc-1912")]),
    stop(1934.0, "The Communists who are left go to the hills, and share out the landlords' fields. By 1934 the largest of their lands, in Jiangxi, is surrounded by Chiang's armies.", V_MID,
         [("city", 116.03, 25.88, "Ruijin"), NJ]),
    stop(1935.8, "In October 1934 about 100,000 of them break out. For a year they march, some 10,000 km, over mountains and swamps. About 8,000 reach the north: the Long March. Mao Zedong is their leader now.", V(100.5, 22, 124, 38),
         [("city", 116.03, 25.88, "Ruijin"), ("city", 106.9, 27.7, "Zunyi"), ("city", 109.49, 36.6, "Yan'an")]),
    stop(1941.0, "In 1937 Japan attacks, and the two sides agree to fight it instead. The Communists do so from the villages, behind Japan's lines. By 1945 their army has grown from 40,000 to over a million.", V_CN,
         [("city", 109.49, 36.6, "Yan'an"), ("capital", 106.55, 29.56, "Chongqing"), BJ]),
    stop(1946.55, "Japan is beaten, and talks to share power fail. In July 1946 Chiang attacks with 1.6 million men. He takes the towns; the Communists keep the countryside, and give land to the peasants.", V_CN,
         [("city", 126.64, 45.75, "Harbin"), ("city", 109.49, 36.6, "Yan'an"), NJ, BJ]),
    stop(1948.8, "In 1948 it's the Communists who attack. For five months they let no food into Changchun, and no one out: tens of thousands of people starve. By November all Manchuria is theirs.", V_NE,
         [(B, 125.32, 43.88, "Changchun"), (B, 123.43, 41.8, "Shenyang"), (B, 121.13, 41.1, "Jinzhou"), BJ]),
    stop(1949.07, "In the winter of 1948–49 the Nationalists lose over half a million men in the plains round Xuzhou. In January 1949 Beijing gives up without a fight.", V(105.5, 26.5, 123.5, 42),
         [(B, 117.28, 32.9, "Huaihai"), BJ, NJ]),
    stop(1949.42, "On the night of 20 April 1949 the Communists' army crosses the Yangtze, much of it in small wooden boats. Nanjing, Chiang's capital, falls in three days, and Shanghai in May.", V_MID,
         [NJ, ("city", 121.47, 31.23, "Shanghai"), ("city", 113.26, 23.13, "Guangzhou")]),
    stop(1949.78, "On 1 October 1949, in Beijing, Mao Zedong proclaims the People's Republic of China. The Nationalists still hold the south-west.", V_CN,
         [("capital", 116.4, 39.9, "Beijing"), ("city", 106.55, 29.56, "Chongqing"), ("flag", 117.0, 43.5, "prc")]),
    stop(1950.0, "In December 1949 Chiang's government moves to Taiwan. About 2 million people go there too, most of them soldiers. The war has cost millions of lives.", V(100, 17, 126, 36),
         [("city", 121.55, 25.03, "Taipei"), ("city", 104.07, 30.67, "Chengdu"), ("city", 110.35, 20.02, "Haikou")]),
    stop(1950.45, "By the summer of 1950 the Communists have Hainan too. No peace has ever been signed. The People's Republic of China claims Taiwan, which has governed itself ever since, and is a democracy today.", V_CN,
         [("capital", 116.4, 39.9, "Beijing"), ("city", 121.55, 25.03, "Taipei")]),
]
BRIEFS = """
The Nationalists turn on the Communists
The Communists in the hills
The Long March
A pause, to fight Japan
The war begins again
Manchuria falls to the Communists
Huaihai; Beijing gives up
Across the Yangtze
The People's Republic of China
The Nationalists go to Taiwan
No peace was ever signed
"""
MOMENTS = [s["y"] for s in STOPS]
AR = lambda col, *p, at, name=None, dot=False, **k: route(list(p), at, col, name, kind="arrow", slim=True, sea=False, dot=dot, **k)
RED, BLUE = "#ffc0c0", "#bcd4ff"
ROUTES = {
    "march": AR("#ffd0a0", (115.4, 25.95), (113.5, 25.4), (111.0, 25.85), (109.1, 26.2), (106.9, 27.7), (105.8, 28.1), (106.6, 26.8), (105.0, 25.6), (103.0, 25.4), (102.4, 26.3), (102.2, 27.9), (102.23, 29.9), (102.7, 30.9), (103.0, 32.3), (103.3, 33.6), (104.1, 34.3), (106.2, 35.7), (108.2, 36.9), land=(), at=1935.8, name="The Long March", dot=True),
    "n46": AR(BLUE, (120.9, 40.75), (121.4, 41.25), (123.0, 42.0), (125.2, 43.9), land=(), at=1946.55), "n46b": AR(BLUE, (115.4, 34.2), (116.4, 35.0), (117.4, 36.0), at=1946.55),
    "lia": AR(RED, (124.6, 45.2), (122.6, 43.2), (121.4, 41.4), at=1948.8),
    "hua": AR(RED, (116.6, 35.4), (116.9, 34.4), (117.2, 33.3), at=1949.07), "bei": AR(RED, (120.6, 40.9), (118.6, 40.3), (116.8, 40.0), at=1949.07),
    "yz1": AR(RED, (118.0, 32.9), (118.3, 32.5), (118.7, 32.15), at=1949.42), "yz2": AR(RED, (117.0, 31.2), (118.4, 30.4), (121.0, 31.1), at=1949.42),
    "sw": AR(RED, (112.4, 28.6), (109.6, 28.9), (107.0, 29.4), at=1949.78), "nw": AR(RED, (104.6, 36.0), (99.6, 39.0), (93.0, 42.4), at=1949.78),
    "tw": route([(121.8, 30.9), (122.0, 28.0), (121.7, 25.5)], 1950.0, BLUE, "The Nationalists", kind="arrow", slim=True, sea=True), "hai": AR(RED, (110.2, 21.3), (110.25, 20.7), (110.3, 20.2), at=1950.45),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.03)


def FRONTS():
    t = spans([y for y in MOMENTS if 1948.5 < y < 1949.95], 1949.95)
    return war().fronts(t, least=1.5, within=tlkit.box(85, 21, 135, 50), tol=0.03)
