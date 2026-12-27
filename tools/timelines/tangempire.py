"""The Tang dynasty, 618–907 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Tang (state 1444; for 618 only today's Shaanxi, Shanxi and Sichuan, as rivals still held the rest), with Goguryeo's land (483) added for
668, which its Tang shape lacks, the Tibetan Empire (1464) and the Later Liang (854). What the source gets wrong is put right in tools/chinalands.py.

Facts: English Wikipedia, in my own words: "Tang dynasty", "Emperor Taizong of Tang" (the Xuanwu Gate, 626; the Eastern Turks, 630), "Tang campaigns
against the Western Turks" (657), "Wu Zetian" (690–705), "Battle of Talas" (751), "An Lushan rebellion" (755–763), "Huang Chao" (881).
"""
import functools

import chinalands
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Tang dynasty, 618–907"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["tang"]
MIN, MAX = 618, 908
CREDIT = _CREDIT
NOTE = "Borders are approximate. In Central Asia the Tang ruled mostly through local kings and khans."

HOLDERS = {
    "tang": {"n": "Tang dynasty", "short": "Tang", "col": colour(1444), "years": "618–907", "cap": "Chang'an (today's Xi'an)",
             "note": "Remembered as a golden age of Chinese poetry and art. Traders, monks and students came from all over Asia."},
    "tibet": {"n": "Tibetan Empire", "short": "Tibet", "col": "#8a5a3c", "years": "7th–9th centuries", "cap": "Lhasa",
              "note": "Tang China's great rival. It took much of the Silk Road after 755."},
    "liang": {"n": "Later Liang", "short": "Later Liang", "col": "#c9a227", "years": "907–923", "cap": "Kaifeng",
              "note": "The first of five short dynasties in the north. The south split into other kingdoms."},
}


ISLANDS = {(126.0, 33.0, 127.1, 33.7): None}  # (Jeju, a kingdom of its own)


@functools.cache
def pieces():
    # (Korea was the Tang's only from 660 to 676; the north of Mongolia, only from 646; and its garrisons in the far west held out, cut off, until about 790)
    t, tibet = chinalands.tang, chinalands.tibet
    return cells([
        (618, {"tang": tlkit.polygonal(t(626).intersection(tlkit.admin1("CHN", ["Shaanxi", "Shanxi", "Sichuan", "Chongqing"])))}), (626, {"tang": t(626)}), (640, {"tang": tlkit.polygonal(t(640).difference(tlkit.country("MNG")))}), (657, {"tang": tlkit.polygonal(t(661).difference(chinalands.korea().buffer(0.15)))}),
        (668.8, {"tang": tlkit.union(t(669), states((483, 667)))}), (690.8, {"tang": t(690)}), (750, {"tang": t(750)}), (763.8, {"tang": t(763), "tibet": tibet(763)}), (776, {"tang": t(779), "tibet": tibet(779)}), (790, {"tang": t(790), "tibet": tibet(790)}), (849, {"tang": t(850)}),
        (881, {"tang": t(880)}), (907.4, {"liang": states((854, 911))}),
    ], HOLDERS, tol=0.05)


V = tlkit.view
V_CH = V(95, 17, 130, 45)
V_ALL = V(62, 16, 134, 54)
CHANGAN = (108.9, 34.3)
STOPS = [
    stop(618.5, "The Sui dynasty falls apart after costly wars. One of its generals, Li Yuan, takes Chang'an and founds the Tang in 618.", V_CH,
         [("capital", *CHANGAN, "Chang'an")]),
    stop(626.6, "His son Li Shimin wins most of China for him, kills two of his own brothers, and takes the throne in 626: Emperor Taizong.", V_CH,
         [("capital", *CHANGAN, "Chang'an")]),
    stop(640, "Taizong beats the Eastern Turks in 630. The peoples of the steppe call him Heavenly Khan.", V_ALL, [("capital", *CHANGAN, "Chang'an")]),
    stop(657.9, "In 657 the Tang defeat the Western Turks too. Their power reaches far into Central Asia, though it is loose and short-lived.", V_ALL,
         [("city", 82.96, 41.72, "Kucha"), ("capital", *CHANGAN, "Chang'an")]),
    stop(668.8, "With the Korean kingdom of Silla, the Tang conquer Goguryeo in 668. Silla then drives them out of most of Korea.", V_ALL,
         [("battle", 125.75, 39.03, "Pyongyang")]),
    stop(690.8, "Wu Zetian takes the throne in 690. She is the only woman to rule China as emperor in her own name.", V_CH,
         [("capital", 112.45, 34.62, "Luoyang")]),
    stop(750, "Chang'an, with up to a million people, is one of the world's largest cities. It is the age of the poets Li Bai and Du Fu.", V_ALL,
         [("capital", *CHANGAN, "Chang'an")]),
    stop(751.6, "An Arab army beats the Tang at Talas in 751.", V_ALL, [battle("Battle of Talas", "Talas")]),
    stop(790.5, "General An Lushan's rebellion (755–763) costs millions of lives. The troops leave the west, and by about 790 Tibet has it.", V_ALL,
         [("battle", *CHANGAN, "Chang'an")]),
    stop(881, "Drought, taxes and salt smugglers' gangs feed a huge revolt. Its leader, Huang Chao, takes Chang'an in January 881.", V_CH,
         [("battle", *CHANGAN, "Chang'an")]),
    stop(907.4, "A general, Zhu Wen, removes the last Tang emperor in 907. China stays divided until the Song reunite most of it in the 970s.", V_CH,
         [("capital", 114.35, 34.79, "Kaifeng")]),
]
