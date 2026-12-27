"""The Mongol Empire, 1206–1368 (Timelines.md, "C. Empire stories", the first of the 43): a story on the time machine's map.

Shapes: Cliopatria's Mongol Empire (its strips along Arabia's Gulf coast left out: the Mongols held Persia's side only), and
from 1264 its four khanates by their shapes of 1300, with the principalities of Rus' that paid the Golden Horde tribute (tools/chinalands.py, which
also puts right what the source gets wrong: the Western Xia until 1227, the Eastern Xia, Novgorod). In 1258 Syria, taken in 1260, is left out. Cliopatria keeps the Yuan in
southern China until 1374; in 1368 only its land north of 40 N, less the Ming's and Korea, is left here (it had lost Tibet in 1354).

Facts: English Wikipedia, in my own words: "Mongol Empire" (the kurultai of 1206; the Jin ended in 1234; Karakorum the capital
from 1235; Kyiv sacked in the winter of 1240–1241; the peace of 1304; the Ilkhanate's fall 1335–1353; the largest contiguous
empire), "Genghis Khan" (Zhongdu 1215; the Khwarazmian war 1219–1221; died August 1227), "Mongol invasion of Europe" (Legnica
9 April and Mohi 11 April 1241), "Siege of Baghdad" (the caliph surrendered 10 February 1258; hundreds of thousands killed),
"Battle of Ain Jalut" (3 September 1260), "Division of the Mongol Empire" (Ariq Böke's surrender, 21 August 1264; the four
khanates), "Yuan dynasty" (1271–1368; the retreat to Mongolia), "Kublai Khan" (the Song's end, 1279).
"""
import functools

import chinalands
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Mongol Empire, 1206–1368"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["mongol"]
MIN, MAX = 1206, 1368
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "mongol": {"n": "Mongol Empire", "short": "Mongol Empire", "col": colour(943), "years": "1206–1368", "cap": "Karakorum from 1235",
               "note": "Founded by Genghis Khan in 1206. It became the largest empire of connected land in history."},
    "yuan": {"n": "Yuan dynasty (the Great Khan's own lands)", "short": "Yuan", "col": colour(943), "years": "1271–1368",
             "cap": "Khanbaliq (Dadu, today's Beijing)",
             "note": "Kublai Khan ruled Mongolia and China. He named his dynasty the Yuan in 1271."},
    "golden": {"n": "Golden Horde", "short": "Golden Horde", "col": "#3e6fb0", "years": "from the 1260s", "cap": "Sarai",
               "note": "The khanate of Genghis Khan's eldest son's family, on the steppe north of the Black and Caspian seas."},
    "rus": {"n": "Principalities of Rus'", "short": "Rus' princes", "col": "#3e6fb0", "light": True, "years": "under the Golden Horde from about 1240",
            "note": "They kept their princes and their church, but paid the Golden Horde tribute."},
    "ilkhan": {"n": "Ilkhanate", "short": "Ilkhanate", "col": "#a8343a", "years": "1256–1335", "cap": "Tabriz and others",
               "note": "Founded in Persia by Hulagu, Kublai's brother. It fell apart after 1335."},
    "chagatai": {"n": "Chagatai Khanate", "short": "Chagatai", "col": "#4f8a4c", "years": "from the 1220s",
                 "note": "The lands of Genghis Khan's second son and his family in Central Asia."},
}


@functools.cache
def shapes():
    gulf, m = chinalands._arabia(), chinalands.mongol
    levant = tlkit.polygonal(tlkit.union(*[tlkit.country(c) for c in ("SYR", "LBN", "ISR", "PSE", "JOR")]).buffer(0.15).difference(tlkit.union(tlkit.country("IRQ"), tlkit.country("TUR"))))
    kh = {"golden": states((486, 1300)), "ilkhan": tlkit.polygonal(states((576, 1300)).difference(gulf)), "chagatai": states((175, 1300))}
    west = tlkit.union(*kh.values())
    rest = lambda y: tlkit.polygonal(m(y).difference(west.buffer(0.3)).intersection(tlkit.box(76, 0, 180, 80)))
    return m, levant, kh, rest


def pieces():
    m, levant, kh, rest = shapes()
    one = lambda g: {"mongol": g}
    ming = states((937, 1400))
    rus = chinalands.rus
    lost = tlkit.union(tlkit.box(22, 48.3, 36.5, 55), tlkit.box(24, 45.5, 28.9, 48.6))  # (Kyiv and Podolia to Lithuania, 1362; Moldavia free from 1359)
    return cells([
        (1206, one(m(1206))), (1215.4, one(m(1217))), (1221, one(m(1225))), (1227.6, one(m(1230))),
        (1234, one(m(1234))),
        (1240.9, one(m(1241))),  # (without Tibet, which submitted about 1250)
        (1258.1, one(tlkit.polygonal(m(1260).difference(levant)))), (1260.2, one(m(1260))),
        (1264.6, {"rus": rus(1264), **kh, "yuan": rest(1265)}), (1279.2, {"rus": rus(1279), **kh, "yuan": rest(1280)}),
        (1335, {"rus": rus(1335), "golden": states((486, 1340)), "chagatai": states((175, 1340)), "yuan": rest(1280)}),
        (1368, {"rus": rus(1368), "golden": tlkit.polygonal(states((486, 1360)).difference(lost)), "chagatai": states((175, 1360)),
                "yuan": tlkit.polygonal(states((1567, 1360)).intersection(tlkit.box(76, 40, 150, 80)).difference(tlkit.union(ming, *map(tlkit.country, ("KOR", "PRK")))))}),
    ], HOLDERS, tol=0.06)


V = tlkit.view
V_HOME = V(88, 32, 126, 56)
V_EAST = V(72, 28, 132, 58)
V_ASIA = V(44, 24, 136, 62)
V_ALL = V(22, 18, 140, 62)
V_WEST = V(14, 38, 62, 62)
V_MID = V(28, 24, 64, 46)
KARAKORUM, BEIJING = (102.84, 47.2), (116.4, 39.9)
STOPS = [
    stop(1206, "Temüjin unites the peoples of the Mongolian steppe. In 1206 an assembly proclaims him Genghis Khan, ruler of the "
               "Great Mongol Nation.", V_HOME, [("crown", 110.0, 48.0, "")]),
    stop(1215.4, "His horse archers break into northern China, ruled by the Jin dynasty, and take its capital Zhongdu, today's "
                 "Beijing, in 1215.", V_EAST, [("battle", *BEIJING, "Zhongdu")]),
    stop(1221, "War with Khwarazm (1219–1221): Bukhara, Samarkand and other great cities fall, and huge numbers of people are "
               "killed.", V_ASIA, [("battle", 66.97, 39.65, "Samarkand")]),
    stop(1227.6, "Genghis Khan dies in August 1227. His empire already reaches from the Pacific to the Caspian Sea.",
         V_ASIA, [("capital", 110.0, 48.0, "")]),
    stop(1234, "His son Ögedei destroys the Jin dynasty in 1234, and in 1235 makes Karakorum the capital.",
         V_EAST, [("capital", *KARAKORUM, "Karakorum")]),
    stop(1240.9, "Batu's armies conquer the lands of the Rus', and sack Kyiv in December 1240.", V_WEST, [("battle", 30.52, 50.45, "Kyiv")]),
    stop(1241.3, "They crush Polish and Hungarian armies within three days in April 1241, but turn back the next year.",
         V_WEST, [battle("Battle of Legnica", "Legnica"), battle("Battle of Mohi", "Mohi")]),
    stop(1258.1, "Hulagu takes Baghdad in February 1258, ending the Abbasid Caliphate there. The last caliph and perhaps "
                 "hundreds of thousands of people are killed.", V_MID, [battle("Siege of Baghdad", "Baghdad")]),
    stop(1260.67, "The Mamluks of Egypt defeat a Mongol army at Ain Jalut (3 September 1260), the first major halt to the Mongol "
                  "advance.", V_MID, [battle("Battle of Ain Jalut", "Ain Jalut")]),
    stop(1264.6, "After four years of civil war Kublai is Great Khan (1264), but the empire is now, in practice, four khanates.",
         V_ALL, [("capital", *BEIJING, "")]),
    stop(1279.2, "Kublai, who named his dynasty the Yuan in 1271, completes the conquest of Song China in 1279. Mongol rule "
                 "is at its widest.", V_ALL, [("capital", *BEIJING, "Khanbaliq"), ("battle", 113.07, 22.23, "Yamen")]),
    stop(1335, "Trade and ideas crossed Asia under Mongol rule. After 1335 the Ilkhanate in Persia falls apart.", V_ALL),
    stop(1368, "The Ming drive the Yuan out of China in 1368, and the Mongol court retreats to the steppe. The Golden Horde "
               "lasts until about 1500.", V_ALL, [("capital", *BEIJING, "Khanbaliq")]),
]
