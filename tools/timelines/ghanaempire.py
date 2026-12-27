"""The Ghana Empire, about 800–1235 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Ghana (state 475: one outline for 793 to 1201; its real borders are unknown), Sosso Empire (1342), Almoravids (60) and Mali (907).

Facts: English Wikipedia, in my own words: "Ghana Empire" (the Soninke; al-Bakri, writing in 1067–1068; the Almoravid conquest of 1076, which many
historians now doubt; the Sosso), "Koumbi Saleh", "Almoravid dynasty" (Awdaghust, 1054–1055), "Mali Empire".
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Ghana Empire, about 800–1235"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["ghana"]
MIN, MAX = 800, 1240
CREDIT = _CREDIT
NOTE = "Nobody knows Ghana's real borders: the shape is a guess around its known towns."

HOLDERS = {
    "ghana": {"n": "Ghana Empire (Wagadu)", "short": "Ghana", "col": colour(475), "years": "by the 8th century – about 1235", "cap": "Koumbi Saleh (probably)",
              "note": "The empire of the Soninke people, in today's Mauritania and Mali. The modern country of Ghana, far to the south-east, took its name in 1957."},
    "almoravid": {"n": "Almoravids", "short": "Almoravids", "col": "#4f8a4c", "years": "about 1040–1147", "cap": "Marrakesh",
                  "note": "A strict Muslim movement of Berbers from the Sahara. They went on to rule Morocco and southern Spain."},
    "sosso": {"n": "Sosso Empire", "short": "Sosso", "col": "#a8343a", "years": "about 1180–1235", "note": "A kingdom that had once paid tribute to Ghana."},
    "mali": {"n": "Mali Empire", "short": "Mali", "col": colour(907), "years": "about 1235–1610", "cap": "Niani (perhaps)", "note": "Ghana's kings lived on as its vassals."},
}


@functools.cache
def pieces():
    g = {"ghana": states((475, 1000))}
    a = lambda y: {**g, "almoravid": states((60, y))}
    return cells([(800, g), (1055, a(1058)), (1070, a(1070)), (1076, a(1080)), (1086, a(1090)), (1147.3, g), (1203, {"sosso": states((1342, 1210))}), (1240, {"mali": states((907, 1300))})],
                 HOLDERS, tol=0.05)


V = tlkit.view
V_NEAR = V(-18, 9, 3, 24)
V_ALL = V(-19, 6, 6, 36)
KOUMBI = (-7.97, 15.77)
STOPS = [
    stop(800, "Arab writers of the 8th century hear of a 'land of gold' south of the Sahara. It is Ghana, the kingdom of the Soninke people.", V_NEAR,
         [("capital", *KOUMBI, "Koumbi Saleh")]),
    stop(990, "Camel caravans bring salt south and take gold north. Ghana's kings grow rich by taxing the trade.", V_ALL,
         [("city", -10.4, 17.4, "Awdaghust"), ("capital", *KOUMBI, "Koumbi Saleh"), ("city", -4.28, 31.28, "Sijilmasa")]),
    stop(1055, "The Almoravids, a Muslim movement from the desert, take the trading town of Awdaghust in about 1055.", V_ALL, [("battle", -10.4, 17.4, "Awdaghust")]),
    stop(1068, "The scholar al-Bakri describes the king in 1068: he wears gold, his dogs have gold collars, and he has a great army.", V_NEAR,
         [("capital", *KOUMBI, "Koumbi Saleh")]),
    stop(1076, "Later writers say the Almoravids conquered Ghana in 1076. Many historians now doubt it, but its power fades.", V_ALL,
         [("capital", *KOUMBI, "Koumbi Saleh")]),
    stop(1203, "The Sosso, who once paid tribute to Ghana, take it over in about 1203.", V_NEAR, [("battle", *KOUMBI, "Koumbi Saleh")]),
    stop(1240, "Sundiata Keita beats the Sosso in about 1235. By 1240 Ghana is part of his new empire: Mali.", V_ALL, [("capital", *KOUMBI, "Koumbi Saleh")]),
]
