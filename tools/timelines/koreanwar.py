"""The Korean War, 1950–1953 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: the two Koreas of the world map, split along the 38th parallel until the war. The front lines are by hand, from the towns each ran by on its date (approximate, within some 10 to 20 km); the last is today's line.
Not shown: guerrillas behind the lines, the islands off the west coast, and the war in the air and at sea.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Korean War" (21 countries in the UN's forces, about 90% of the troops American; "about 3 million people were killed", mostly civilians), "Battle of Pusan Perimeter" (a 230 km line), "Battle of Inchon" (75,000 troops,
15 September 1950), "Battle of Chosin Reservoir" (30,000 UN troops and about 120,000 Chinese), "Hungnam evacuation" (over 86,000 refugees), "Chinese spring offensive" (700,000 men), "Korean Armistice Agreement" (27 July 1953; no peace treaty since).
"""
import functools

import tlkit
from warstory import War, both, c, cut, route, spans, spot, stop, zone

TITLE = "The Korean War, 1950–1953"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "korean"
MIN, MAX = 1950, 1954
CREDIT = "Borders: the app's world map; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "The front lines are approximate."
OFF_FRONT = {"Seoul"}

W = War(
    a={"n": "South Korea and the United Nations", "by": "the South and the UN", "short": "South Korea and the UN", "col": "#4d7fd0", "note": "South Korea, and from July 1950 forces from 21 countries under the United Nations' flag. About nine in ten of their soldiers were American."},
    b={"n": "North Korea and China", "by": "the North and China", "short": "North Korea and China", "col": "#cf5a4a", "note": "North Korea, armed by the Soviet Union; and from October 1950 an army sent by China, soon much the larger."})
HOLDERS = W.HOLDERS

P38 = [(123.5, 38.0), (131.8, 38.0)]
SEOUL50 = [(125.9, 37.45), (126.7, 37.5), (127.0, 37.52), (127.6, 37.6), (128.2, 37.65), (128.8, 37.6), (129.4, 37.4)]
PUSAN = [(128.15, 34.6), (128.35, 35.0), (128.33, 35.25), (128.5, 35.42), (128.42, 35.7), (128.4, 35.98), (128.6, 36.12), (129.0, 36.15), (129.6, 36.2)]
OCT50 = [(124.5, 39.3), (125.4, 39.6), (125.9, 39.75), (126.4, 39.95), (127.0, 39.75), (127.5, 40.05), (128.0, 40.2), (129.0, 40.7), (130.0, 40.7)]
NOV50 = [(124.4, 39.4), (125.2, 39.75), (125.8, 39.95), (126.4, 40.1), (126.95, 40.2), (127.15, 40.55), (127.8, 40.9), (128.15, 41.42), (128.7, 41.3), (129.3, 41.65), (130.0, 41.95), (130.8, 41.9)]
DEC50 = [(125.0, 37.6), (126.3, 37.85), (126.9, 37.98), (127.6, 38.0), (128.3, 38.0), (129.3, 38.1)]
JAN51 = [(125.8, 36.8), (126.8, 37.0), (127.3, 37.03), (127.9, 37.15), (128.5, 37.2), (129.1, 37.35), (129.8, 37.3)]
APR51 = [(125.8, 37.5), (126.6, 37.68), (127.0, 37.72), (127.4, 37.65), (127.9, 37.8), (128.4, 38.0), (129.0, 38.15)]
JUL51 = [(125.8, 37.7), (126.65, 37.92), (126.95, 38.08), (127.15, 38.25), (127.5, 38.3), (127.9, 38.28), (128.15, 38.3), (128.32, 38.5), (128.9, 38.65)]
north = lambda line: zone(line, (133, 37), (133, 45), (122, 45), (122, 33))


@functools.cache
def war():
    KR, KP = c("KOR"), c("PRK")
    k = tlkit.union(KR, KP)
    k = k.buffer(0.02).buffer(-0.02)
    n38 = tlkit.box(120, 38, 135, 45)
    W.home("a", cut(k, n38), None, 1953.565)
    W.home("b", both(k, n38), None, 1953.565)
    W.home("a", KR, 1953.565)
    W.home("b", KP, 1953.565)
    for line, a, b in ((SEOUL50, 1950.483, 1950.55), (PUSAN, 1950.55, 1950.735), (OCT50, 1950.79, 1950.86), (NOV50, 1950.86, 1950.93), (DEC50, 1950.93, 1951.0), (JAN51, 1951.0, 1951.2), (APR51, 1951.2, 1951.45), (JUL51, 1951.45, 1953.565)):
        z = north(line)
        W.take("b", both(k, z), a, b)
        W.take("a", cut(k, z), a, b)
    W.take("a", both(k, spot(126.75, 37.45, 0.28)), 1950.704, 1950.735)
    W.take("a", both(k, spot(127.6, 39.85, 0.3)), 1950.93, 1950.985)
    return W


V = tlkit.view
V_ALL, V_SOUTH, V_MID, V_NORTH = V(123.8, 34.0, 131.2, 43.0), V(125.2, 34.2, 130.6, 38.9), V(125.4, 36.2, 130.0, 39.2), V(123.6, 37.4, 131.0, 43.0)
B = "battle"
SEOUL, PYONG = ("capital", 126.98, 37.57, "Seoul"), ("capital", 125.75, 39.02, "Pyongyang")
STOPS = [
    stop(1950.4, "In 1945 the Soviet Union and the United States split Korea along the 38th parallel. Two governments grow up, one Communist and one not. Each says that all of Korea is its own.", V_ALL,
         [SEOUL, PYONG, ("flag", 127.9, 36.2, "kr-1949"), ("flag", 126.6, 40.6, "kp-1948")]),
    stop(1950.49, "On 25 June 1950 North Korea's army, with Soviet tanks, attacks the South. In three days it has Seoul. The United Nations asks its members to help the South, and 21 countries send soldiers.", V_SOUTH,
         [(B, 126.98, 37.57, "Seoul"), ("city", 129.05, 35.15, "Busan")]),
    stop(1950.65, "By August the South and its allies hold only a corner round the port of Busan, behind a line 230 km long. There, with new troops landing every day, they hold out.", V_SOUTH,
         [(B, 128.5, 35.85, "Daegu"), ("city", 129.05, 35.15, "Busan"), SEOUL]),
    stop(1950.71, "On 15 September 1950 the American general MacArthur lands 75,000 men at Incheon, far behind the North's army. Seoul is retaken, and the North's army falls apart.", V_SOUTH,
         [(B, 126.62, 37.46, "Incheon"), SEOUL, ("city", 129.05, 35.15, "Busan")]),
    stop(1950.81, "The UN's army goes on into the North, to unite Korea by force. On 19 October it takes Pyongyang. China has warned that it won't stand by.", V_NORTH,
         [PYONG, SEOUL, ("city", 127.45, 39.15, "Wonsan")]),
    stop(1950.9, "By late November the UN's troops are close to China. But hundreds of thousands of Chinese soldiers have crossed the river Yalu by night, unseen, and now they attack.", V_NORTH,
         [(B, 126.1, 40.0, "Chongchon"), PYONG, ("city", 128.17, 41.4, "Hyesan")]),
    stop(1950.96, "At the Chosin Reservoir 30,000 UN soldiers fight their way out through 120,000 Chinese, in bitter cold. From Hungnam ships take off the army, and over 86,000 civilians with it.", V_NORTH,
         [(B, 127.62, 39.83, "Hungnam"), ("city", 127.25, 40.45, "Chosin Reservoir"), PYONG]),
    stop(1951.05, "China's army doesn't stop at the parallel. On 4 January 1951 it takes Seoul, the city's third change of hands in six months. Crowds of people flee south through the snow.", V_SOUTH,
         [(B, 127.95, 37.34, "Wonju"), SEOUL, ("city", 129.05, 35.15, "Busan")]),
    stop(1951.35, "In March 1951 the UN's army takes Seoul back. In April and May China throws 700,000 men at it, its biggest attack of the war. The line bends, holds, and moves north again.", V_MID,
         [(B, 126.95, 37.7, "Seoul"), ("city", 127.52, 37.83, "Gapyeong")]),
    stop(1951.56, "In July 1951 the two sides start to talk. While they talk, for two years, they fight over the same few hills from trenches. The line hardly moves.", V_MID,
         [("treaty", 126.56, 37.97, "Kaesong"), (B, 128.02, 38.25, "Heartbreak Ridge"), SEOUL]),
    stop(1952.6, "American bombers destroy almost every large town in the North. The talks stick on one question: must prisoners go home if they don't want to?", V_ALL,
         [PYONG, ("city", 127.54, 39.92, "Hamhung"), ("city", 129.78, 41.8, "Chongjin")]),
    stop(1953.57, "On 27 July 1953 the guns stop, near where the war began. About 3 million people are dead, most of them civilians. No peace has ever been signed, and the line still divides Korea.", V_ALL,
         [("treaty", 126.68, 37.95, "Panmunjom"), SEOUL, PYONG]),
]
BRIEFS = """
Korea is split in two
North Korea attacks
The corner round Busan
The landing at Incheon
North to Pyongyang
China attacks
Chosin and Hungnam
Seoul falls again
Seoul is retaken; China's great attack
Talks, and trenches
Bombs on the North
The guns stop; no peace is signed
"""
MOMENTS = [s["y"] for s in STOPS]
AR = lambda col, *p, at, name=None, **k: route(list(p), at, col, name, kind="arrow", slim=True, sea=False, **k)
SEA = lambda col, *p, at, name=None: route(list(p), at, col, name, kind="arrow", slim=True, sea=True)
RED, BLUE = "#ffb9ac", "#a9c8ff"
ROUTES = {
    "n1": AR(RED, (127.1, 38.4), (127.1, 38.0), (127.02, 37.7), at=1950.49), "n2": AR(RED, (128.4, 38.4), (128.7, 38.0), (128.9, 37.7), at=1950.49),
    "p1": AR(RED, (127.2, 37.1), (127.6, 36.4), (128.2, 36.0), at=1950.65), "p2": AR(RED, (126.9, 36.2), (126.9, 35.4), (128.1, 35.2), at=1950.65),
    "inc": SEA(BLUE, (125.2, 35.6), (125.6, 36.9), (126.5, 37.4), at=1950.71), "out": AR(BLUE, (128.4, 35.9), (127.8, 36.4), (127.3, 36.9), at=1950.71),
    "py": AR(BLUE, (126.9, 37.8), (126.2, 38.4), (125.85, 38.9), at=1950.81), "won": AR(BLUE, (128.4, 38.3), (128.2, 38.65), (127.8, 38.95), (127.4, 39.15), (127.5, 39.85), land=(), at=1950.81),
    "cn1": AR(RED, (125.0, 40.9), (125.6, 40.6), (126.0, 40.15), at=1950.9), "cn2": AR(RED, (126.6, 41.7), (126.9, 41.2), (127.05, 40.7), at=1950.9),
    "hun": SEA(BLUE, (127.8, 39.7), (129.2, 38.9), (129.8, 37.7), at=1950.96), "cn3": AR(RED, (125.9, 39.9), (126.2, 39.2), (126.7, 38.2), at=1950.96),
    "cn4": AR(RED, (126.9, 38.2), (127.0, 37.7), (127.05, 37.15), at=1951.05), "flee": AR("#ffe3a3", (127.3, 36.9), (127.9, 36.2), (128.8, 35.4), at=1951.05, name="People fleeing"),
    "cn5": AR(RED, (126.8, 38.2), (126.85, 38.0), (126.92, 37.78), at=1951.35), "cn6": AR(RED, (127.9, 38.4), (127.8, 38.15), (127.6, 37.85), at=1951.35),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.01)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if y > 1950.45], 1953.6), least=0.3, within=tlkit.box(125.5, 34, 131.5, 43))
