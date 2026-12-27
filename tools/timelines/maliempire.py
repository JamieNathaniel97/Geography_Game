"""The Mali Empire, about 1235–1610 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Mali (state 907), Songhai (1341) and Morocco (1269, the Saadi Sultanate).

Facts: English Wikipedia, in my own words: "Mali Empire" (Kirina, about 1235; Timbuktu lost 1433–1434; 1599; 1610), "Mansa Musa" (the pilgrimage of 1324;
the gold price in Cairo; the Catalan Atlas of 1375), "Sundiata Keita", "Songhai Empire". Ibn Battuta was in Mali in 1352–1353.
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Mali Empire, about 1235–1610"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["mali"]
MIN, MAX = 1235, 1611
CREDIT = _CREDIT
NOTE = "Borders are approximate: few written sources tell where they ran."

HOLDERS = {
    "mali": {"n": "Mali Empire", "short": "Mali", "col": colour(907), "years": "about 1235–1610", "cap": "Niani (perhaps)",
             "note": "The empire of the Mandinka people. Its rulers had the title of mansa. The modern country of Mali took its name in 1960."},
    "songhai": {"n": "Songhai Empire", "short": "Songhai", "col": colour(1341), "years": "about 1464–1591", "cap": "Gao", "note": "Gao had been under Mali before it broke away."},
    "morocco": {"n": "Morocco (Saadi dynasty)", "short": "Morocco", "col": "#4f8a4c", "years": "in West Africa from 1591", "cap": "Marrakesh", "note": "It held the towns on the Niger, but little beyond them."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "bijagos plazas"}  # (nobody's here: the islands were never Mali's, nor Ceuta and Melilla the Saadis')


@functools.cache
def pieces():
    m = lambda y: states((907, y))
    s = lambda y: states((1341, y))
    return cells([
        (1235, {"mali": m(1300)}), (1375, {"mali": m(1420)}), (1433.5, {"mali": tlkit.polygonal(m(1465).difference(tlkit.box(-4.6, 15.4, 0, 19)))}), (1468.5, {"mali": m(1470), "songhai": s(1470)}),
        (1545, {"mali": m(1500), "songhai": s(1500)}), (1599.3, {"mali": m(1600), "morocco": states((1269, 1595))}), (1610.5, {"morocco": states((1269, 1595))}),
    ], HOLDERS, tol=0.05)


V = tlkit.view
V_NEAR = V(-19, 6, 5, 21)
V_ALL = V(-19, 5, 42, 37)
V_MOR = V(-19, 6, 6, 36)
TIM, NIANI = (-3.01, 16.77), (-8.39, 11.38)
STOPS = [
    stop(1235, "Prince Sundiata Keita beats the king of the Sosso at Kirina in about 1235, and founds the Mali Empire.", V_NEAR,
         [("battle", -8.0, 12.2, "Kirina")]),
    stop(1280, "Its wealth comes from gold and from trade across the Sahara: gold and enslaved people go north, salt and cloth come south.", V_MOR,
         [("city", -4.98, 23.6, "Taghaza salt"), ("city", *TIM, "Timbuktu")]),
    stop(1324.5, "Mansa Musa, among the richest people ever, sets out for Mecca. He gives away so much gold in Cairo in 1324 that its price falls.", V_ALL,
         [("city", 31.24, 30.05, "Cairo"), ("city", 39.83, 21.42, "Mecca"), ("capital", *NIANI, "Niani")]),
    stop(1330, "He brings scholars and builders home. Timbuktu gets its great mosque, and becomes a centre of learning.", V_NEAR, [("city", *TIM, "Timbuktu")]),
    stop(1352.5, "The Moroccan traveller Ibn Battuta visits in 1352. He praises Mali's justice, and says its roads are safe.", V_MOR,
         [("city", -5.0, 34.03, "Fez"), ("capital", *NIANI, "Niani")]),
    stop(1375, "Mapmakers in Majorca draw the king of Mali on his throne with a gold nugget, in the Catalan Atlas of 1375.", V(-19, 5, 8, 42),
         [("city", 2.65, 39.57, "Majorca"), ("capital", *NIANI, "Niani")]),
    stop(1433.5, "Quarrels over the throne weaken the empire. In 1433 or 1434 the Tuareg, desert nomads, take Timbuktu.", V_NEAR, [("battle", *TIM, "Timbuktu")]),
    stop(1468.5, "Songhai, once under Mali, takes Timbuktu from the Tuareg in 1468, and grows into the new great power.", V_NEAR,
         [("battle", *TIM, "Timbuktu"), ("capital", -0.04, 16.27, "Gao")]),
    stop(1545, "Songhai soldiers loot Mali's capital in about 1545. The empire has shrunk to the south-west.", V_NEAR, [("battle", *NIANI, "Niani")]),
    stop(1599.3, "Morocco has destroyed Songhai. Mali tries to win back the trading city of Djenné in 1599, and fails.", V_NEAR, [("battle", -4.55, 13.91, "Djenné")]),
    stop(1610.5, "The last mansa of all Mali dies in about 1610. His sons share out what is left.", V_NEAR, [("city", *NIANI, "Niani")]),
]
