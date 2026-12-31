"""The Taiping Rebellion, 1851–1864 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: Qing China from the Qing empire story. What the Taiping held is by hand, from the towns each side had at each date; approximate: they held rivers and walled towns more than land.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Taiping Rebellion", "Hong Xiuquan", "Jintian Uprising" (11 January 1851), "Battle of Nanjing (1853)" (19 March 1853; the Manchus of the city killed), "Northern Expedition (Taiping)", "Tianjing incident" (September and October 1856), "Zeng Guofan", "Battle of Anqing" (September 1861),
"Ever Victorious Army", "Battle of Shanghai (1861)", "Third Battle of Nanking" (19 July 1864). Deaths: 20 to 30 million is the usual estimate, most of them by hunger and disease.
"""
import functools

import shapely

import tlkit
from warstory import War, blob, arrow, both, soft, spans, spot, stop, told

TITLE = "The Taiping Rebellion, 1851–1864"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "taiping"
MIN, MAX = 1850.9, 1865
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = set()

W = War(t={"n": "Taiping Heavenly Kingdom", "by": "the Taiping", "short": "Taiping", "col": "#c0564c", "note": "“Taiping” means “great peace”. Its ruler, Hong Xiuquan, had read Christian leaflets, and believed that he was the younger brother of Jesus. All land was to be shared; opium and the binding of girls' feet were banned.", "taken": False},
        q={"n": "Qing Empire", "short": "Qing China", "col": "#d9b15c", "taken": False, "note": "Ruled by the Manchus, from the north-east, since 1644. Its own army failed; new ones, raised in the provinces by Zeng Guofan and others, won the war."})
HOLDERS = W.HOLDERS
P = blob

Z51 = spot(110.35, 23.7, 0.75, 0.8)
Z53 = tlkit.union(P([(118.2, 31.4), (118.4, 32.2), (119.2, 32.65), (119.75, 32.5), (119.75, 32.05), (119.1, 31.9), (118.7, 31.3)]))
NORTH = shapely.LineString([(116.9, 38.95), (116.85, 38.6), (116.9, 38.25)]).buffer(0.3)
Z54 = P([(115.9, 28.9), (115.5, 29.6), (115.1, 30.1), (115.4, 30.7), (116.2, 31.2), (117.0, 32.1), (117.9, 32.1), (118.4, 32.3), (119.2, 32.6), (119.75, 32.5), (119.75, 32.05), (119.0, 31.6), (118.4, 30.9), (117.6, 30.3), (116.8, 29.6)])
Z56 = P([(114.0, 27.4), (114.4, 28.6), (113.9, 29.6), (113.7, 30.4), (114.3, 30.95), (115.4, 30.9), (116.3, 31.4), (117.0, 32.1), (118.4, 32.35), (119.2, 32.65), (119.75, 32.5), (119.75, 32.0), (119.2, 31.4), (118.5, 30.8), (117.6, 30.0), (117.2, 29.0), (117.2, 28.0), (116.6, 27.0), (115.3, 26.8)])
Z60 = P([(116.2, 30.2), (116.2, 30.8), (116.7, 31.6), (117.2, 32.6), (118.4, 32.5), (119.0, 32.35), (120.0, 32.05), (120.9, 31.95), (121.2, 31.5), (120.9, 30.95), (120.2, 30.7), (119.4, 30.8), (118.8, 30.6), (118.0, 30.2), (117.2, 29.9)])
Z62 = P([(117.4, 30.9), (117.2, 31.7), (117.4, 32.6), (118.4, 32.5), (119.0, 32.35), (120.0, 32.05), (120.9, 31.95), (121.35, 31.6), (121.2, 31.05), (121.8, 30.8), (122.2, 30.0), (121.8, 29.2), (121.2, 28.6), (120.2, 28.5), (119.2, 28.8), (118.9, 29.6), (118.3, 30.2)])
Z63 = P([(118.3, 31.3), (118.5, 32.15), (119.1, 32.15), (119.9, 31.95), (120.2, 31.6), (120.1, 31.0), (120.5, 30.7), (120.5, 30.15), (119.9, 30.0), (119.3, 30.5), (118.8, 30.9)])
Z64 = spot(118.78, 32.03, 0.3, 0.8)


@functools.cache
def war():
    q = tlkit.union(told("qingempire", 1842.7, "qing", "qingtibet"), told("qingempire", 1853.4, "taiping"))
    W.home("q", both(q, tlkit.box(96, 17, 126, 44)))
    for g, a, b in ((Z51, 1851, 1852.3), (Z53, 1853.2, 1854.8), (NORTH, 1853.8, 1854.2), (Z54, 1854.8, 1855.6), (Z56, 1855.6, 1856.95), (Z54, 1856.95, 1860.4), (Z60, 1860.4, 1861.9), (Z62, 1861.9, 1863.4), (Z63, 1863.4, 1864.4), (Z64, 1864.4, 1864.55)):
        W.take("t", both(q, soft(g, 0.08) if g.area > 0.6 else g), a, b)
    return W


V = tlkit.view
V_CN, V_YZ, V_DELTA = V(104, 21, 123.6, 41.5), V(111.6, 25.4, 122.6, 34.4), V(116.2, 27.6, 122.6, 33.8)
B = "battle"
NAN, BEI, SHA, ANQ = ("capital", 118.78, 32.05, "Nanjing"), ("capital", 116.4, 39.9, "Beijing"), ("city", 121.47, 31.23, "Shanghai"), ("city", 117.05, 30.52, "Anqing")
STOPS = [
    stop(1851.03, "China is hungry, and its Qing rulers have lost a war to Britain. Hong Xiuquan, a failed exam student, dreams that he's Jesus's brother. In 1851 his poor followers rise, at Jintian.", V(104.5, 20.4, 118.5, 34.5),
         [(B, 110.1, 23.45, "Jintian")]),
    stop(1853.25, "They sweep north and down the Yangtze, more people at every town. On 19 March 1853 they take Nanjing, kill the Manchus who live there, and make it the capital of a Heavenly Kingdom.", V_CN,
         [NAN, (B, 114.3, 30.55, "Wuchang"), BEI]),
    stop(1853.85, "In 1853 an army of theirs marches on Beijing. It's cold and hungry when the emperor's horsemen stop it, near Tianjin. Almost none come back.", V(110.6, 29.4, 122.8, 41.2),
         [(B, 116.9, 38.85, "Jinghai"), NAN, BEI]),
    stop(1856.5, "On the Yangtze they do better. By 1856 they rule tens of millions of people. Then, that autumn, their leaders turn on each other, and more than 20,000 people are killed in Nanjing.", V_YZ,
         [NAN, ("city", 114.3, 30.55, "Wuchang"), ANQ, ("city", 115.9, 28.68, "Nanchang")]),
    stop(1860.5, "In 1860 they break the siege of Nanjing, and take the rich silk towns of the east, such as Suzhou. Refugees crowd into Shanghai.", V_DELTA,
         [(B, 120.6, 31.3, "Suzhou"), NAN, SHA, ANQ]),
    stop(1861.95, "Zeng Guofan, a scholar, raises a new army for the emperor. In September 1861 it takes Anqing, after a year's siege, and kills those left inside. The Taiping take Hangzhou.", V_DELTA,
         [(B, 117.05, 30.52, "Anqing"), (B, 120.15, 30.27, "Hangzhou"), NAN, SHA]),
    stop(1863.95, "Britain and France, just at war with the emperor, now help him, to keep their trade. Chinese troops with Western officers and guns win back the towns round Shanghai.", V_DELTA,
         [(B, 120.6, 31.3, "Suzhou"), SHA, NAN]),
    stop(1864.545, "Nanjing starves. Hong Xiuquan dies in June 1864. On 19 July Zeng's soldiers blow a hole in the wall, storm the city, and kill for days.", V_DELTA,
         [(B, 118.78, 32.05, "Nanjing"), ("city", 120.6, 31.3, "Suzhou"), SHA]),
    stop(1864.9, "It was the deadliest civil war in history. Some 20 to 30 million people have died, most of hunger and disease. The Qing live on until 1912, but the armies of the provinces have the power.", V_CN,
         [("city", 118.78, 32.05, "Nanjing"), BEI]),
]
OFF_FRONT |= {"Wuchang", "Anqing", "Suzhou", "Hangzhou"}
BRIEFS = """
The rising at Jintian
The Heavenly Kingdom
The march on Beijing
The leaders turn on each other
East to the silk towns
Zeng Guofan's army
Foreign guns
Nanjing falls
Twenty million dead
"""
MOMENTS = [s["y"] for s in STOPS]
RED, SAND = "#ffc4b8", "#f7e2ad"
ROUTES = {
    "up": arrow(RED, (110.5, 24.2), (111.0, 26.3), (112.7, 28.4), (114.0, 30.3), at=1853.25), "down": arrow(RED, (114.5, 30.5), (116.2, 29.95), (117.6, 31.0), (118.6, 31.9), at=1853.25),
    "bei": arrow(RED, (118.5, 32.3), (117.5, 32.85), (115.8, 33.85), (115.5, 34.4), (114.35, 34.7), (113.0, 34.8), (112.75, 35.15), (111.7, 35.3), (111.6, 36.1), (113.1, 36.4), (114.6, 36.8), (115.5, 38.0), (116.6, 38.7), land=(), at=1853.85),
    "su": arrow(RED, (119.0, 31.9), (119.9, 31.6), (120.45, 31.36), at=1860.5),
    "anq": arrow(SAND, (116.3, 30.05), (116.6, 30.3), (116.95, 30.47), at=1861.95), "han": arrow(RED, (119.2, 30.9), (119.7, 30.6), (120.05, 30.35), at=1861.95),
    "sha": arrow(SAND, (121.35, 31.2), (121.0, 31.2), (120.72, 31.28), at=1863.95),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.02, tiny=0.02)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if y < 1864.7], 1864.7), pairs=("tq",), least=0.3, slim=0.01)
