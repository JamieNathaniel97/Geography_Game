"""The Songhai Empire, about 1464–1591 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Songhai (state 1341), Mali (907) and Morocco (1269, the Saadi Sultanate).

Facts: English Wikipedia, in my own words: "Songhai Empire", "Sunni Ali" (1464–1492; Timbuktu 1468; Djenné), "Askia Muhammad I" (1493–1529; the pilgrimage of
1496–1498), "Battle of Tondibi" (13 March 1591).
"""
import functools

import shapely

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Songhai Empire, 1464–1591"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["songhai"]
MIN, MAX = 1464, 1592
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "songhai": {"n": "Songhai Empire", "short": "Songhai", "col": colour(1341), "years": "about 1464–1591", "cap": "Gao",
                "note": "One of the largest states in African history, along the great bend of the river Niger."},
    "mali": {"n": "Mali Empire", "short": "Mali", "col": colour(907), "years": "about 1235–1610", "cap": "Niani (perhaps)", "note": "It had ruled Gao before Songhai grew strong."},
    "morocco": {"n": "Morocco (Saadi dynasty)", "short": "Morocco", "col": "#4f8a4c", "years": "in West Africa from 1591", "cap": "Marrakesh", "note": "It held the towns on the Niger, but little beyond them."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "bijagos plazas"}  # (nobody's here: the islands were never Mali's, nor Ceuta and Melilla the Saadis')


@functools.cache
def pieces():
    p = lambda y: {"songhai": states((1341, y)), "mali": states((907, y))}
    dendi = shapely.Point(2.9, 12.6).buffer(1.2)  # (roughly where it was)
    return cells([(1464, {**p(1465), "mali": tlkit.polygonal(states((907, 1465)).difference(tlkit.box(-4.6, 15.4, 0, 19)))}), (1468.5, p(1470)), (1475, p(1490)), (1493.3, p(1500)), (1549, p(1549)),
                  (1591.3, {"songhai": dendi, "morocco": states((1269, 1595))})], HOLDERS, tol=0.05)


V = tlkit.view
V_NEAR = V(-18, 8, 6, 21)
V_ALL = V(-19, 5, 42, 37)
V_MOR = V(-18, 8, 6, 34)
TIM, GAO, DJENNE = (-3.01, 16.77), (-0.04, 16.27), (-4.55, 13.91)
STOPS = [
    stop(1464.5, "Sunni Ali becomes king of Songhai, at Gao on the river Niger, in about 1464. He has a strong army, and a fleet of war canoes.", V_NEAR,
         [("capital", *GAO, "Gao")]),
    stop(1468.5, "He takes Timbuktu from the Tuareg in 1468. Many of its scholars flee, or are killed.", V_NEAR, [("battle", *TIM, "Timbuktu"), ("capital", *GAO, "Gao")]),
    stop(1475, "The rich trading city of Djenné, protected by the river's floods, falls after a long siege, in the 1470s.", V_NEAR, [("battle", *DJENNE, "Djenné")]),
    stop(1493.3, "Sunni Ali dies in 1492. A general, Askia Muhammad, drives out his son in 1493 and takes the throne.", V_NEAR, [("capital", *GAO, "Gao")]),
    stop(1497, "Askia Muhammad, a devout Muslim, goes on pilgrimage to Mecca with hundreds of soldiers and a fortune in gold.", V_ALL,
         [("city", 39.83, 21.42, "Mecca"), ("city", 31.24, 30.05, "Cairo"), ("capital", *GAO, "Gao")]),
    stop(1510, "Timbuktu is a city of schools and books again. Songhai's traders deal in gold, salt and enslaved people.", V_NEAR, [("city", *TIM, "Timbuktu")]),
    stop(1549, "Under Askia Daoud (1549–1582) the empire is at its height. But after him, his sons fight over the throne.", V_NEAR, [("capital", *GAO, "Gao")]),
    stop(1591.3, "A Moroccan army with guns crosses the Sahara, and wins at Tondibi in March 1591.", V_MOR,
         [("battle", 0.0, 16.6, "Tondibi"), ("capital", -7.98, 31.63, "Marrakesh")]),
    stop(1592, "The empire falls apart. A small Songhai kingdom, Dendi, lives on down the Niger, and Morocco's hold soon weakens.", V_NEAR,
         [("city", *TIM, "Timbuktu")]),
]
