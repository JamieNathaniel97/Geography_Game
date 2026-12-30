"""The Russo-Japanese War, 1904–1905 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: Cliopatria's Russia, China, Korea and Japan; Manchuria, which Russia had occupied since 1900, is the difference between its Russia of 1903 and of 1905. The front lines are by hand, approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Russo-Japanese War" (8 February 1904 to 5 September 1905), "Battle of Port Arthur", "Battle of the Yalu River (1904)" (1 May), "Battle of Liaoyang", "Siege of Port Arthur" (August 1904 to 2 January 1905), "Battle of Mukden" (close to 550,000 troops, over 150,000 casualties), "Battle of Tsushima"
(27 to 28 May 1905; over 5,000 Russians and 117 Japanese dead; a voyage of 33,000 km), "Treaty of Portsmouth", "Russian Revolution of 1905".
"""
import functools

import tlkit
from warstory import War, arrow, both, c, clio, cut, ship, soft, spans, spot, stop, zone

TITLE = "The Russo-Japanese War, 1904–1905"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "russo-japanese"
MIN, MAX = 1903, 1906
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Tsushima"}

W = War(a={"n": "Russian Empire", "by": "Russia", "col": "#5f8a5a", "note": "Under Tsar Nicholas II. Its army had to come from Europe on one railway, over 9,000 km long."},
        b={"n": "Empire of Japan", "by": "Japan", "short": "Japan", "col": "#c0503f", "note": "Under Emperor Meiji: an industrial country, with a new navy and Britain as its ally."},
        others={"c": {"n": "Qing Empire (China)", "short": "Qing China", "col": "#d9b15c", "note": "It stayed out, though most of the war was fought on its land."},
                "k": {"n": "Korean Empire", "short": "Korea", "col": "#8a7fb8", "note": "It had said that it was neutral. Japan's army marched in all the same."}})
HOLDERS = W.HOLDERS

YALU = [(127.6, 41.9), (126.3, 41.5), (125.2, 41.0), (124.6, 40.9), (124.1, 40.6), (123.7, 40.2), (123.3, 39.7)]
SEP04 = [(127.8, 41.9), (126.4, 41.6), (125.3, 41.4), (124.5, 41.4), (123.9, 41.45), (123.3, 41.5), (122.7, 41.45), (122.1, 41.35), (121.6, 41.0)]
MAR05 = [(128.6, 42.1), (127.3, 42.4), (126.2, 42.7), (125.0, 42.95), (124.2, 43.0), (123.5, 42.95), (122.9, 42.8), (122.2, 42.4), (121.7, 41.6), (121.2, 41.0)]
SOUTH = [(119.5, 38.0), (130.5, 38.0), (130.5, 41.9)]


@functools.cache
def war():
    ru3, ru5, ch, ko, jp3, jp5 = clio(1903, 1260), clio(1905, 1260), clio(1905, 1155), clio(1903, 836), clio(1903, 391), clio(1905, 391)
    mk = tlkit.polygonal(both(ru3, ch).union(both(ru3, tlkit.box(120.5, 38.5, 123.5, 40))))
    mk = both(mk, mk.buffer(-0.05).buffer(0.06))  # (without threads along the Amur, where two years' borders differ a little)
    lease = both(jp5, tlkit.box(120.5, 38.4, 123.2, 40.0))
    far = tlkit.box(88, 30, 160, 72)
    W.home("a", both(ru5, far))
    W.home("c", ch)
    W.home("k", ko)
    W.home("b", both(jp3, tlkit.box(120, 20, 156, 47)))
    W.home("a", both(cut(jp5, jp3), tlkit.box(141, 45, 145, 51)), None, 1905.65)
    W.home("a", lease, None, 1905.65)
    W.home("b", lease, 1905.65)
    W.home("b", both(cut(jp5, jp3), tlkit.box(141, 45, 145, 51)), 1905.65)
    W.take("a", cut(mk, lease), None, 1905.65)
    W.take("b", ko, 1904.13)
    pa = spot(121.25, 38.88, 0.4, 0.7)
    for line, a, b, hole in ((YALU, 1904.3, 1904.6, None), (SEP04, 1904.6, 1905.15, pa), (MAR05, 1905.15, 1905.65, None)):
        z = both(tlkit.union(mk, lease), zone(line, *(SOUTH if line is not YALU else [(123.3, 38.5), (130.5, 38.5), (130.5, 41.9)])))
        W.take("b", cut(z, hole) if hole is not None and a < 1905 else z, a, b)
    W.take("b", both(cut(jp5, jp3), tlkit.box(141, 45, 145, 51)), 1905.52, 1905.65)
    W.take("b", ko, 1904.13)
    return W


V = tlkit.view
V_ALL, V_MAN, V_LIAO = V(112, 30, 147, 55), V(119.0, 36.6, 130.5, 45.0), V(119.6, 37.8, 126.6, 43.6)
B = "battle"
TOK, PA, MUK, SEO = ("capital", 139.7, 35.7, "Tokyo"), ("city", 121.25, 38.81, "Port Arthur"), ("city", 123.43, 41.8, "Mukden"), ("capital", 126.98, 37.57, "Seoul")
STOPS = [
    stop(1904.0, "Since 1900 Russia's army has held Manchuria, the north-east of China, and Russia is looking at Korea. Japan wants Korea for itself. They talk for months, and agree on nothing.", V_ALL,
         [TOK, SEO, PA, ("city", 131.9, 43.1, "Vladivostok"), ("flag", 124.0, 53.4, "ru"), ("flag", 138.3, 41.5, "jp-1870")]),
    stop(1904.15, "On the night of 8 February 1904 Japanese torpedo boats attack Russia's fleet in Port Arthur. War is declared only afterwards. Japanese troops land in Korea, and march through it.", V_MAN,
         [(B, 121.25, 38.81, "Port Arthur"), ("city", 126.7, 37.46, "Incheon"), SEO]),
    stop(1904.36, "On 1 May 1904 the Japanese cross the river Yalu into Manchuria, and beat a Russian army there. Europe, sure that no Asian country could do it, is astonished.", V_LIAO,
         [(B, 124.4, 40.15, "Yalu"), PA, MUK]),
    stop(1904.7, "Russia's soldiers come 9,000 km on a single railway. In August and September they lose the great battle of Liaoyang. Port Arthur is cut off, and besieged.", V_LIAO,
         [(B, 123.17, 41.27, "Liaoyang"), (B, 121.25, 38.81, "Port Arthur"), MUK]),
    stop(1905.02, "For five months the Japanese run at Port Arthur's guns and barbed wire, and tens of thousands of them fall. On 2 January 1905 the town gives up.", V_LIAO,
         [(B, 121.25, 38.81, "Port Arthur"), MUK]),
    stop(1905.2, "At Mukden, in February and March 1905, more than half a million men fight for three weeks, along trenches. The Russians have to pull back, but aren't destroyed.", V_LIAO,
         [(B, 123.43, 41.8, "Mukden"), PA]),
    stop(1905.41, "Russia's Baltic fleet has sailed 33,000 km to help. In the strait of Tsushima, on 27 and 28 May, Japan sinks or takes almost all of it. Over 5,000 Russians and 117 Japanese die.", V(119.5, 28.8, 142.5, 44.5),
         [(B, 130.2, 34.6, "Tsushima"), ("city", 131.9, 43.1, "Vladivostok"), TOK]),
    stop(1905.7, "Peace is made in Portsmouth, in the United States. Japan gets Port Arthur, half of Sakhalin, and a free hand in Korea. In Russia, defeat has helped to start a revolution.", V_ALL,
         [TOK, SEO, PA, ("city", 142.7, 47.0, "Sakhalin")]),
]
OFF_FRONT |= {"Port Arthur"}
BRIEFS = """
Two empires want Korea
The attack on Port Arthur
Over the Yalu
Liaoyang
Port Arthur gives up
The Battle of Mukden
The Battle of Tsushima
Peace at Portsmouth
"""
MOMENTS = [s["y"] for s in STOPS]
RED, GREEN = "#ffc4b8", "#c9efc4"
ROUTES = {
    "pa": ship(RED, (125.0, 36.9), (123.0, 38.0), (121.5, 38.65), at=1904.15), "in": arrow(RED, (126.9, 37.7), (126.0, 38.8), (125.1, 39.7), at=1904.15),
    "ya": arrow(RED, (125.0, 39.75), (124.7, 40.0), (124.2, 40.4), at=1904.36), "la": ship(RED, (123.6, 38.6), (122.9, 39.1), (122.5, 39.45), at=1904.36),
    "li1": arrow(RED, (124.0, 40.5), (123.7, 40.9), (123.3, 41.18), at=1904.7), "li2": arrow(RED, (122.3, 39.9), (122.6, 40.6), (123.0, 41.12), at=1904.7),
    "mu1": arrow(RED, (124.6, 41.3), (124.3, 41.7), (123.7, 41.85), at=1905.2), "mu2": arrow(RED, (122.7, 41.4), (122.7, 41.9), (123.25, 42.0), at=1905.2),
    "ts": ship(GREEN, (123.4, 29.4), (126.6, 31.6), (129.4, 34.1), at=1905.41, name="Russia's Baltic fleet"), "to": ship(RED, (128.9, 35.0), (129.4, 34.9), (130.0, 34.7), at=1905.41),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.02)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if 1904.3 < y < 1905.65], 1905.65), least=0.5, slim=0.05, within=tlkit.box(120.8, 38.6, 129.5, 43.5))
