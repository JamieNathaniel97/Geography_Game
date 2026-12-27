"""The Seljuk Empire, 1037–1194 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Seljuk Empire (state 507), Sultanate of Rum (1394) and Khwarazmian Empire (678).

Facts: English Wikipedia, in my own words: "Seljuk Empire" (Dandanaqan 1040; Baghdad 1055; Toghrul III killed 1194), "Alp Arslan", "Malik-Shah I", "Nizam
al-Mulk" (killed 1092), "Ahmad Sanjar" (Qatwan 1141; captured by the Oghuz 1153), "Battle of Manzikert" (1071).
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Seljuk Empire, 1037–1194"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["seljuk"]
MIN, MAX = 1037, 1195
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "seljuk": {"n": "Seljuk Empire", "short": "Seljuks", "col": colour(507), "years": "1037–1194", "cap": "Nishapur, Ray, Isfahan, Merv",
               "note": "Turks from the steppe near the Aral Sea, who had become Sunni Muslims. They used Persian at court."},
    "rum": {"n": "Seljuks of Rum", "short": "Rum", "col": colour(507), "light": True, "years": "about 1077–1308", "cap": "Nicaea, then Konya",
            "note": "A branch of the family in Anatolia. 'Rum' means Rome: the land had been Byzantine."},
    "khwarazm": {"n": "Khwarazmian Empire", "short": "Khwarazm", "col": "#7a5ba6", "years": "about 1077–1231", "cap": "Gurganj, Samarkand", "note": "Once governors for the Seljuks. The Mongols destroyed their empire from 1219."},
}


@functools.cache
def pieces():
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    c, A = tlkit.country, tlkit.admin1
    # (Cliopatria gives them all of Persia in 1040. They held only Khurasan: Gurgan came in 1041, Ray about 1042, Hamadan and Isfahan by about 1051, and Baghdad in 1055.
    #  It also gives them Lebanon's coast, Tripoli's Banu Ammar's and the Fatimids'; Trebizond, Theodore Gabras's; Damascus before 1075; and Oman before they took it in the 1060s)
    KHURASAN = tlkit.polygonal(states((507, 1042)).intersection(shapely.Polygon([(55.3, 38.4), (55.6, 36.6), (56.4, 34.6), (58.0, 33.0), (60.9, 32.6), (63.5, 34.0), (65.4, 35.4), (65.6, 38.5), (62.0, 40.0), (57.0, 39.6)])))
    COAST = tlkit.polygonal(tlkit.union(c("LBN"), A("SYR", ["Tartus", "Lattakia"])).intersection(tlkit.box(34.9, 33, 36.15, 36)))
    PONTUS = A("TUR", ["Trabzon", "Rize", "Giresun", "Artvin"])
    LEVANT = tlkit.union(tlkit.polygonal(c("SYR").intersection(tlkit.box(35, 32, 42.5, 34.6))), c("LBN"), c("JOR"), c("ISR"), c("PSE"))
    s = lambda y, *less: {"seljuk": cut(states((507, y)), COAST.buffer(0.1), *less)}
    rum = lambda y: {"rum": states((1394, y))}
    return cells([(1037, {"seljuk": KHURASAN}), (1055.9, s(1060, c("OMN").buffer(0.1))), (1071.7, s(1080, LEVANT)), (1075.9, s(1080)), (1090, s(1090, PONTUS)), (1099.5, {**s(1105), **rum(1100)}), (1141.7, {**s(1150), **rum(1140)}),
                  (1153, {**s(1160), **rum(1155)}), (1194.5, {"khwarazm": states((678, 1202)), **rum(1195)})], HOLDERS, tol=0.05)


V = tlkit.view
V_ALL = V(26, 22, 78, 46)
ISF = (51.67, 32.66)
STOPS = [
    stop(1040.4, "The brothers Tughril and Chaghri lead Turkish nomads into Persia. In 1040 they beat its rulers, the Ghaznavids, at Dandanaqan.", V_ALL,
         [("battle", 61.2, 37.1, "Dandanaqan")]),
    stop(1055.9, "Tughril enters Baghdad in 1055. The caliph gives him the title of sultan.", V_ALL, [("city", 44.37, 33.31, "Baghdad")]),
    stop(1071.7, "Alp Arslan beats the Byzantines at Manzikert in 1071, and captures their emperor. Turks move into Anatolia, today's Turkey.", V_ALL,
         [battle("Battle of Manzikert", "Manzikert")]),
    stop(1090, "The empire at its largest under Malik-Shah. His vizier Nizam al-Mulk founds schools, and the poet Omar Khayyam works on a new calendar.", V_ALL,
         [("capital", *ISF, "Isfahan")]),
    stop(1099.5, "Both die in 1092, and the family fights over the empire. So the First Crusade can take Jerusalem in 1099.", V_ALL,
         [("battle", 35.23, 31.78, "Jerusalem"), ("capital", *ISF, "Isfahan")]),
    stop(1141.7, "Sultan Sanjar holds the east together, but in 1141 he loses Central Asia to the Kara-Khitai, a people from the borders of China.", V_ALL,
         [("battle", 67.3, 39.8, "Qatwan"), ("capital", 62.19, 37.66, "Merv")]),
    stop(1153.5, "Turkish nomads rebel in 1153, capture Sanjar and hold him for three years. The east is lost.", V_ALL, [("battle", 62.19, 37.66, "Merv")]),
    stop(1194.5, "The shah of Khwarazm kills the last sultan in Persia in 1194. In Anatolia, a branch of the family rules for another century.", V_ALL,
         [("battle", 51.43, 35.59, "Ray"), ("capital", 32.49, 37.87, "Konya")]),
]
