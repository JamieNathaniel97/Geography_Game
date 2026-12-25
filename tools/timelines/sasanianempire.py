"""The Sasanian Empire, 224–651 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Sasanian Empire (state 1286); for 619 its shapes of 620 and 627 together (it takes Egypt only as the Levant goes back); the Rashidun
Caliphate (1159).

Facts: English Wikipedia, in my own words: "Sasanian Empire", "Ardashir I", "Shapur I" (Valerian captured, 260), "Khosrow I" (531–579), "Byzantine–Sasanian War
of 602–628" (Jerusalem 614), "Muslim conquest of Persia" (al-Qadisiyyah, Nahavand 642, Yazdegerd III killed 651).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Sasanian Empire, 224–651"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["sasanian"]
MIN, MAX = 224, 652
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "sasanian": {"n": "Sasanian Empire", "short": "Sasanians", "col": colour(1286), "years": "224–651", "cap": "Ctesiphon (near today's Baghdad)",
                 "note": "The last Persian empire before Islam. Its people called it Eranshahr, the empire of the Iranians. The state supported the Zoroastrian faith."},
    "caliphate": {"n": "Rashidun Caliphate", "short": "Muslim Arabs", "col": "#4f8a4c", "years": "632–661", "cap": "Medina, then Kufa", "note": "The first caliphs after the Prophet Muhammad."},
}


@functools.cache
def pieces():
    s = lambda y: states((1286, y))
    one = lambda y: {"sasanian": s(y)}
    fars = tlkit.box(40, 24, 66, 50)
    return cells([
        (224, {"sasanian": tlkit.polygonal(s(250).intersection(fars))}), (260, one(260)), (363, one(368)), (484, one(500)), (550, one(550)), (575, one(580)),
        (619, {"sasanian": tlkit.union(s(620), s(627))}), (628.3, one(629)), (636.9, one(638)), (651, {"caliphate": states((1159, 655))}),
    ], HOLDERS, tol=0.05)


V = tlkit.view
V_ALL = V(26, 12, 74, 44)
CTES = (44.58, 33.09)
STOPS = [
    stop(224.5, "Ardashir, a local king in Persis, the old heartland of Persia, kills the last Parthian ruler in 224, and takes over his empire.", V_ALL,
         [("battle", 49.8, 31.3, "Hormozdgan"), ("capital", *CTES, "Ctesiphon")]),
    stop(260.5, "His son Shapur I defeats the Romans at Edessa in 260, and captures Emperor Valerian: the first emperor taken by an enemy.", V_ALL,
         [("battle", 38.79, 37.16, "Edessa")]),
    stop(363.5, "Emperor Julian invades and is killed in 363. To save his army, Rome gives up border lands and the fortress city of Nisibis.", V_ALL,
         [("city", 41.22, 37.07, "Nisibis"), ("capital", *CTES, "Ctesiphon")]),
    stop(484.5, "King Peroz dies in 484 fighting the Hephthalites, nomads in Central Asia. Persia has to pay them tribute.", V_ALL, [("battle", 66.9, 36.76, "Balkh")]),
    stop(550, "Khosrow I (531–579) reforms taxes and the army, and welcomes scholars. In his time, it is said, chess comes from India.", V_ALL,
         [("capital", *CTES, "Ctesiphon"), ("city", 48.52, 32.28, "Gundeshapur")]),
    stop(575, "In the 570s a Persian force takes Yemen, on the sea route to India.", V_ALL, [("city", 44.2, 15.35, "Sanaa")]),
    stop(619, "Khosrow II conquers Syria, Jerusalem (614) and Egypt (by about 620). Persia's western border is nearly that of Darius.", V_ALL,
         [("battle", 35.23, 31.78, "Jerusalem"), ("battle", 29.9, 31.2, "Alexandria")]),
    stop(628.3, "The Byzantines strike back deep into Persia. In 628 Khosrow is killed on his own son's orders, and everything is given back.", V_ALL,
         [("battle", 43.15, 36.36, "Nineveh"), ("capital", *CTES, "Ctesiphon")]),
    stop(636.9, "The new Muslim Arab armies win at al-Qadisiyyah in about 636, and take Ctesiphon.", V_ALL, [battle("Battle of al-Qadisiyyah", "al-Qadisiyyah"), ("battle", *CTES, "Ctesiphon")]),
    stop(651.5, "The last king, Yazdegerd III, flees east, and is murdered near Merv in 651. Persia slowly turns to Islam, but keeps its language.", V_ALL,
         [("city", 62.19, 37.66, "Merv")]),
]
