"""The Han dynasty, 202 BC – AD 220 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Han (state 531), Xin (1554), Cao Wei and Shu Han; Eastern Wu has the rest of the Han's land (Cliopatria leaves
most of its south out). What the source gets wrong is put right in tools/chinalands.py.

Facts: English Wikipedia, in my own words: "Han dynasty" (the census of AD 2: 57.7 million people; paper, AD 105), "Emperor Gaozu of Han" (born a
peasant), "Emperor Wu of Han" (141–87 BC), "Han conquest of Gojoseon" (108 BC), "Protectorate of the Western Regions" (60 BC), "Xin dynasty"
(AD 9–23), "Yellow Turban Rebellion" (184), "End of the Han dynasty" (220).
"""
import functools

import chinalands
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Han dynasty, 202 BC – AD 220"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["han"]
MIN, MAX = -202, 221
CREDIT = _CREDIT
NOTE = "Borders are approximate. In the far west the Han held forts and towns along the Silk Road rather than all the land."

HOLDERS = {
    "han": {"n": "Han dynasty", "short": "Han", "col": colour(531), "years": "202 BC – AD 220", "cap": "Chang'an, then Luoyang from AD 25",
            "note": "China's biggest ethnic group still calls itself Han, after this dynasty."},
    "xin": {"n": "Xin dynasty", "short": "Xin", "col": "#7a5ba6", "years": "AD 9–23", "cap": "Chang'an", "note": "Wang Mang, a relative of the Han emperors by marriage, took the throne."},
    "wei": {"n": "Cao Wei", "short": "Wei", "col": "#3e6fb0", "years": "220–266", "cap": "Luoyang", "note": "The northern and strongest of the Three Kingdoms."},
    "shu": {"n": "Shu Han", "short": "Shu", "col": "#4f8a4c", "years": "221–263", "cap": "Chengdu", "note": "The western of the Three Kingdoms. Its ruler claimed to carry on the Han."},
    "wu": {"n": "Eastern Wu", "short": "Wu", "col": "#c9a227", "years": "222–280", "cap": "Jianye (Nanjing)", "note": "The southern of the Three Kingdoms."},
}


@functools.cache
def pieces():
    h = lambda y: {"han": chinalands.han(y)}
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    # (Sichuan was another emperor's, Gongsun Shu, until 36, and the west and north their own warlords': "Emperor Guangwu of Han")
    WARLORDS = tlkit.admin1("CHN", ["Sichuan", "Chongqing", "Guizhou", "Yunnan", "Gansu", "Ningxia", "Inner Mongol"], grow=0.05)
    # (Wei sent an officer back to the west only in 222, and to Turfan, not the towns of the Tarim)
    WEI = cut(states((161, 230)), chinalands.tarim())
    return cells([
        (-202, h(-195)), (-121, h(-121)), (-108, h(-91)), (-60, h(-50)), (2, h(2)), (9, {"xin": chinalands.xin()}), (25.6, {"han": cut(chinalands.han(40), WARLORDS)}), (36.98, h(40)), (94, h(100)), (184, h(184)), (208, h(184)),
        (220.9, {"wei": WEI, "shu": states((1319, 230)), "wu": tlkit.polygonal(states((531, 184)).difference(states((161, 230), (1319, 230))))}),
    ], HOLDERS, tol=0.04)


V = tlkit.view
V_CH = V(95, 17, 128, 45)
V_ALL = V(72, 16, 130, 48)
CHANGAN, LUOYANG = (108.9, 34.3), (112.45, 34.7)
STOPS = [
    stop(-201.5, "The Qin dynasty collapses. Liu Bang, a farmer's son, beats his rival at Gaixia and becomes emperor in 202 BC.", V_CH,
         [battle("Battle of Gaixia", "Gaixia"), ("capital", *CHANGAN, "Chang'an")]),
    stop(-107.5, "Emperor Wu fights the Xiongnu, the nomads of the northern steppe, and conquers the far south and the north of Korea by 108 BC.", V_ALL,
         [("capital", *CHANGAN, "Chang'an")]),
    stop(-59.5, "His envoys had opened the way west. From 60 BC a Han governor watches over the oasis towns of the Silk Road.", V_ALL,
         [("city", 84.25, 41.77, "Wulei"), ("capital", *CHANGAN, "Chang'an")]),
    stop(2, "A census counts 57.7 million people in AD 2, one of the oldest whose results survive.", V_ALL, [("capital", *CHANGAN, "Chang'an")]),
    stop(9.5, "Wang Mang, a minister, makes himself emperor in AD 9. Floods, famine and rebellions bring him down in 23.", V_CH,
         [("capital", *CHANGAN, "Chang'an")]),
    stop(25.6, "A Han prince, Liu Xiu, makes himself emperor in AD 25, at Luoyang. By 36 he has won back all of China.", V_CH, [("capital", *LUOYANG, "Luoyang")]),
    stop(100, "General Ban Chao wins the west back. In 105 a court official, Cai Lun, presents a better way to make paper.", V_ALL,
         [("city", 75.99, 39.47, "Kashgar"), ("capital", *LUOYANG, "Luoyang")]),
    stop(184.5, "Hungry farmers led by the Yellow Turbans, a religious movement, rebel in 184. The generals who crush them become warlords.", V_CH,
         [("battle", 114.5, 36.6, "Yellow Turbans"), ("capital", *LUOYANG, "Luoyang")]),
    stop(208.9, "The warlord Cao Cao controls the emperor and the north. Two rivals stop him at Red Cliffs, on the Yangtze (208–209).", V_CH,
         [battle("Battle of Red Cliffs", "Red Cliffs")]),
    stop(220.9, "Cao Cao's son makes the last Han emperor step down in 220. China splits into the Three Kingdoms.", V_CH,
         [("capital", *LUOYANG, "Luoyang"), ("capital", 104.07, 30.66, "Chengdu"), ("capital", 118.78, 32.06, "Jianye")]),
]
