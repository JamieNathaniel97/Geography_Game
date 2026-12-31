"""The Imjin War: Japan's invasions of Korea, 1592–1598 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: Japan, Korea and Ming China of 1591 from Cliopatria. Front lines by hand, from the towns each side held; approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Japanese invasions of Korea (1592–1598)" (158,800 men; Busan on 23 and 24 May 1592; Pyongyang on 20 July; the second siege of Jinju, July 1593; the second invasion, 1597), "Battle of Hansan Island" (14 August 1592), "Siege of Pyongyang (1593)", "Mimizuka" (the noses of at least 38,000 Koreans and over 30,000 Chinese),
"Battle of Myeongnyang" (13 ships against at least 120, 26 October 1597), "Toyotomi Hideyoshi" (died on 18 September 1598), "Battle of Noryang" (16 December 1598), "Yi Sun-sin".
"""
import functools


import tlkit
from warstory import War, blob, arrow, both, clio, cut, ship, soft, spans, stop

TITLE = "The Imjin War, 1592–1598"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "imjin"
MIN, MAX = 1592, 1600
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Hansan", "Myeongnyang", "Noryang", "Pyongyang"}

W = War(j={"n": "Japan", "by": "Japan", "col": "#c0564c", "note": "Toyotomi Hideyoshi had just made it one country again, after more than a century of civil war."},
        k={"n": "Korea (Joseon)", "short": "Korea", "col": "#4a78c8", "taken": False},
        others={"m": {"n": "Ming China, Korea's ally", "short": "Ming China", "col": "#d9b15c", "note": "It sent some 166,000 soldiers to Korea in the course of the war."}})
HOLDERS = W.HOLDERS
P = blob
J92 = P([(124.6, 37.6), (125.0, 38.6), (125.5, 39.1), (126.2, 39.3), (127.0, 39.9), (128.2, 41.0), (129.6, 42.4), (130.4, 42.2), (130.2, 40.5), (128.2, 39.0), (129.8, 37.0), (130.2, 35.2), (129.0, 34.7), (128.45, 34.95), (128.2, 35.4), (127.7, 35.75), (127.2, 36.1), (126.3, 36.9), (125.8, 37.3)])
J93 = P([(125.8, 37.3), (126.3, 37.75), (126.9, 38.0), (127.6, 37.8), (128.2, 37.0), (128.9, 36.3), (129.9, 36.1), (130.2, 35.2), (129.0, 34.7), (128.45, 34.95), (128.2, 35.4), (127.7, 35.9), (127.1, 36.5)])
J94 = P([(128.0, 34.6), (127.9, 35.05), (128.4, 35.3), (129.0, 35.35), (129.3, 35.75), (129.9, 35.7), (129.6, 34.9), (129.0, 34.5)])
J97 = P([(126.0, 34.0), (125.9, 35.4), (126.4, 36.2), (126.9, 36.75), (127.4, 36.7), (127.9, 36.2), (128.4, 35.8), (129.0, 36.0), (129.9, 36.1), (130.0, 35.0), (128.6, 34.3), (127.5, 34.1)])
J98 = P([(127.3, 34.5), (127.4, 35.0), (128.0, 35.15), (128.5, 35.4), (129.1, 35.45), (129.3, 35.75), (129.9, 35.7), (129.6, 34.9), (128.6, 34.4)])


@functools.cache
def war():
    ja, ko, mi = clio(1591, 1525), clio(1591, 629), both(clio(1591, 937), tlkit.box(112, 27, 129, 46))
    W.home("j", ja)
    W.home("k", ko)
    W.other("m", mi)
    for g, a, b in ((J92, 1592.39, 1593.1), (J93, 1593.1, 1593.38), (J94, 1593.38, 1597.6), (J97, 1597.6, 1597.9), (J98, 1597.9, 1598.95)):
        W.take("j", both(ko, soft(g, 0.08)), a, b)
    return W


V = tlkit.view
V_ALL, V_KO, V_S, V_N = V(115.2, 29.5, 141.5, 43.5), V(123.6, 33.4, 131.0, 43.0), V(125.6, 33.7, 130.4, 37.9), V(123.2, 35.6, 130.8, 43.2)
B = "battle"
SEO, BUS, PYO, KYO = ("capital", 126.98, 37.57, "Seoul"), ("city", 129.04, 35.12, "Busan"), ("city", 125.75, 39.03, "Pyongyang"), ("capital", 135.77, 35.01, "Kyoto")
STOPS = [
    stop(1592.2, "Toyotomi Hideyoshi has joined Japan together after a century of war. Now he wants to conquer China. Korea, China's friend, won't let his army through.", V_ALL,
         [KYO, SEO, ("capital", 116.4, 39.9, "Beijing"), ("city", 129.87, 33.53, "Nagoya Castle")]),
    stop(1592.45, "In May 1592 some 158,000 men start to cross the sea, many with guns. Busan falls in a day, and Seoul in less than three weeks. The king flees north. By July they're in Pyongyang.", V_KO,
         [(B, 129.04, 35.12, "Busan"), SEO, PYO]),
    stop(1592.62, "But they need ships to feed them, and at sea they meet admiral Yi Sun-sin. On 14 August, off Hansan Island, his cannons sink most of a Japanese fleet. Korean farmers and monks fight on land.", V_S,
         [(B, 128.5, 34.75, "Hansan"), BUS, SEO]),
    stop(1593.12, "China sends an army. In February 1593 it takes Pyongyang back with its great cannons, and by May the hungry Japanese army has left Seoul, a ruined city.", V_N,
         [(B, 125.75, 39.03, "Pyongyang"), SEO]),
    stop(1593.57, "The Japanese go back to forts on the south coast. On the way they storm Jinju, and kill nearly everyone in it: some 60,000 people, Korean accounts say. Peace talks drag on for three years.", V_S,
         [(B, 128.08, 35.19, "Jinju"), BUS, SEO]),
    stop(1597.7, "The talks fail, and in 1597 the Japanese come again. As proof of how many they've killed, soldiers cut off noses and send them to Japan: tens of thousands, soldiers' and villagers'.", V_S,
         [(B, 127.38, 35.42, "Namwon"), BUS, SEO]),
    stop(1597.82, "Korea has only 13 warships left. On 26 October 1597, in the wild currents of a narrow strait at Myeongnyang, Yi Sun-sin holds off a fleet ten times as large.", V_S,
         [(B, 126.31, 34.57, "Myeongnyang"), BUS, SEO]),
    stop(1598.94, "Hideyoshi dies in September 1598, and his army is told to come home. On 16 December, at Noryang, Yi Sun-sin and the Chinese catch the fleet, and destroy half of it. Yi is shot dead.", V_S,
         [(B, 127.87, 34.95, "Noryang"), BUS, SEO]),
    stop(1599.5, "Nothing on the map has changed. But Korea is ruined: a million people may have died, and tens of thousands have been carried off to Japan, among them its finest potters.", V_ALL,
         [SEO, KYO, ("capital", 116.4, 39.9, "Beijing")]),
]
BRIEFS = """
Hideyoshi's plan
Seoul in three weeks
Admiral Yi
China comes to help
Jinju
The second invasion
Thirteen ships
Noryang
A ruined country
"""
MOMENTS = [s["y"] for s in STOPS]
RED, BLUE, SAND = "#ffc4b8", "#c3d3f2", "#f7e2ad"
ROUTES = {
    "bus": ship(RED, (129.9, 33.6), (129.5, 34.3), (129.1, 35.0), at=1592.45), "seo": arrow(RED, (129.0, 35.35), (128.3, 36.5), (127.2, 37.5), at=1592.45), "pyo": arrow(RED, (126.8, 37.75), (126.3, 38.4), (125.85, 38.95), at=1592.45),
    "yi": ship(BLUE, (127.7, 34.5), (128.1, 34.6), (128.42, 34.72), at=1592.62), "min": arrow(SAND, (124.5, 40.2), (125.1, 39.85), (125.65, 39.55), (125.75, 39.15), land=(), at=1593.12),
    "jin": arrow(RED, (128.85, 35.25), (128.5, 35.35), (128.18, 35.23), at=1593.57), "nam": arrow(RED, (128.4, 35.2), (127.9, 35.2), (127.47, 35.38), at=1597.7),
    "yi2": ship(BLUE, (126.0, 34.75), (126.15, 34.65), (126.28, 34.59), at=1597.82), "nor": ship(RED, (128.6, 34.75), (128.3, 34.85), (127.95, 34.93), at=1598.94),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.015, tiny=0.01)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if 1592.4 < y < 1598.9], 1598.9), pairs=("jk",), least=0.3, slim=0.01, within=cut(tlkit.box(124, 33, 132, 43), tlkit.box(128.3, 34.4, 129.0, 34.9)))  # (not from island to island round Hansan)
