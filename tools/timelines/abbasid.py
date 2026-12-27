"""The Abbasid Caliphate, 750–1258 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Abbasid Caliphate (state 43; it has none from 970 to about 1200, when other rulers held Baghdad), Fatimids (404), Buyids (152),
Seljuks (507) and Mongols (943, without the Arabian coast). What the source gets wrong is put right in tools/chinalands.py and tools/medieval.py.

Facts: English Wikipedia, in my own words: "Abbasid Caliphate", "Battle of Talas" (751), "Harun al-Rashid" (786–809), "House of Wisdom", "Anarchy at
Samarra" (861–870: four caliphs killed), "Zanj Rebellion", "Buyid dynasty" (Baghdad, 945), "Siege of Baghdad" (1258).
"""
import functools

import chinalands
import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Abbasid Caliphate, 750–1258"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["abbasid"]
MIN, MAX = 750, 1259
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "abbasid": {"n": "Abbasid Caliphate", "short": "Abbasids", "col": colour(43), "years": "750–1258", "cap": "Baghdad from 762 (Samarra, 836–892)",
                "note": "A family descended from the Prophet Muhammad's uncle. Even without power, they were honoured as the heads of Sunni Islam."},
    "fatimid": {"n": "Fatimid Caliphate", "short": "Fatimids", "col": "#4f8a4c", "years": "909–1171", "cap": "Mahdia, then Cairo from 973",
                "note": "Shia rivals, who claimed descent from the Prophet's daughter Fatima."},
    "buyid": {"n": "Buyid dynasty", "short": "Buyids", "col": "#7a5ba6", "years": "934–1062", "cap": "Shiraz, Ray and Baghdad",
              "note": "Shia soldiers from northern Iran. They let the caliph keep his title."},
    "seljuk": {"n": "Seljuk Empire", "short": "Seljuks", "col": "#3e6fb0", "years": "1037–1194", "cap": "Isfahan and others",
               "note": "Sunni Turks from Central Asia. Their ruler took the title of sultan."},
    "mongol": {"n": "Mongol Empire", "short": "Mongols", "col": colour(943), "years": "1206–1368", "note": "Hulagu, a grandson of Genghis Khan, led the army that took Baghdad."},
}


@functools.cache
def pieces():
    a = lambda y: tlkit.polygonal(states((43, y)).difference(tlkit.box(22, 35.8, 35, 42)))
    s = lambda no, y: states((no, y))
    # (not Syria yet: the Mongols crossed the Euphrates in 1259–60)
    levant = tlkit.polygonal(tlkit.union(*map(tlkit.country, ("SYR", "LBN", "ISR", "PSE", "JOR"))).buffer(0.15).difference(tlkit.union(tlkit.country("IRQ"), tlkit.country("TUR"))))
    gulf = tlkit.union(chinalands._arabia(), levant)
    return cells([
        (750, {"abbasid": a(760)}), (762.6, {"abbasid": a(790)}), (825, {"abbasid": a(820)}), (870, {"abbasid": a(870)}), (909, {"fatimid": s(404, 920), "abbasid": a(920)}),
        (945.9, {"fatimid": s(404, 950), "buyid": s(152, 946)}), (1055.9, {"fatimid": medieval.fatimid(1055.9), "seljuk": s(507, 1060)}),
        (1200, {"abbasid": a(1240)}), (1258.1, {"mongol": tlkit.polygonal(s(943, 1260).difference(gulf))}),
    ], HOLDERS, tol=0.05)


V = tlkit.view
V_ALL = V(5, 12, 75, 46)
V_MID = V(28, 14, 68, 44)
BAGHDAD = (44.37, 33.31)
STOPS = [
    stop(750.3, "The Abbasids overthrow the Umayyads in 750, with support from Persia and from converts who were treated as second-class Muslims.", V_ALL,
         [("capital", 44.4, 32.03, "Kufa")]),
    stop(751.6, "Their army beats Tang China at Talas in 751.", V_ALL, [battle("Battle of Talas", "Talas")]),
    stop(762.6, "Al-Mansur founds a new capital, Baghdad, in 762. It grows into one of the world's biggest and richest cities.", V_ALL,
         [("capital", *BAGHDAD, "Baghdad")]),
    stop(800, "The court of Harun al-Rashid (786–809) lives on in the stories of the Thousand and One Nights.", V_ALL, [("capital", *BAGHDAD, "Baghdad")]),
    stop(825, "Scholars in Baghdad translate Greek, Persian and Indian books, and add to them. Al-Khwarizmi's work gives us the word 'algebra'.", V_ALL,
         [("capital", *BAGHDAD, "Baghdad")]),
    stop(870, "The caliphs' own Turkish soldiers kill four of them in nine years (861–870). In the south, enslaved Africans rise up in 869.", V_ALL,
         [("capital", 43.87, 34.2, "Samarra"), ("battle", 47.8, 30.5, "Basra")]),
    stop(909.5, "Provinces go their own way. In 909 the Fatimids, who are Shia Muslims, set up a rival caliphate in North Africa.", V_ALL,
         [("capital", *BAGHDAD, "Baghdad"), ("capital", 10.1, 35.67, "Kairouan")]),
    stop(945.9, "The Buyids, from northern Iran, take Baghdad in 945. The caliph keeps his palace and his title, but no power.", V_ALL, [("capital", *BAGHDAD, "Baghdad")]),
    stop(1055.9, "The Seljuk Turks drive the Buyids out of Baghdad in 1055. They rule in the caliph's name.", V_ALL, [("capital", *BAGHDAD, "Baghdad")]),
    stop(1200, "As the Seljuks weaken, the caliphs win back a small state of their own in Iraq.", V_MID, [("capital", *BAGHDAD, "Baghdad")]),
    stop(1258.2, "The Mongols take Baghdad in February 1258. They kill hundreds of thousands of its people, and the caliph.", V_MID,
         [battle("Siege of Baghdad", "Baghdad")]),
]
