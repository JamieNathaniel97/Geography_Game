"""Safavid Persia, 1501–1736 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Safavid Dynasty (state 1271), with its Iraq of 1513 added for 1623 to 1638, when Abbas and his heir held Baghdad (and left out in 1603), and Kandahar, which they held from 1622 to 1638; Afsharid Iran (51) for 1736.

Facts: English Wikipedia, in my own words: "Safavid Iran", "Ismail I" (shah at 14, 1501), "Safavid conversion of Iran to Shia Islam", "Battle of Chaldiran"
(1514), "Abbas the Great" (1588–1629; Isfahan 1598; Hormuz 1622), "Siege of Isfahan" (1722). The Treaty of Zuhab: 1639.
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "Safavid Persia, 1501–1736"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["safavid"]
MIN, MAX = 1501, 1737
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "safavid": {"n": "Safavid Persia", "short": "Safavids", "col": colour(1271), "years": "1501–1736", "cap": "Tabriz, Qazvin, then Isfahan from 1598",
                "note": "The dynasty that brought Iran together again, and made it mostly Shia Muslim, as it is today."},
    "afshar": {"n": "Afsharid Iran (Nader Shah)", "short": "Nader Shah", "col": "#4d6fb5", "years": "1736–1796", "cap": "Mashhad"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "hormuz", "persia": [("safavid", None, 1722.9), ("afshar", 1736.1, None)]}  # (Portugal's until 1622)


@functools.cache
def pieces():
    s = lambda y: {"safavid": states((1271, y))}
    # (Basra was its own lords' and then the Ottomans', and Kandahar the Mughals' until 1558)
    iraq = tlkit.polygonal(states((1271, 1513)).intersection(tlkit.country("IRQ")).difference(tlkit.admin1("IRQ", ["Al-Basrah"])))
    y1603 = {"safavid": tlkit.polygonal(states((1271, 1610)).difference(tlkit.union(tlkit.country("IRQ"), tlkit.country("KWT"))))}
    kandahar = tlkit.admin1("AFG", ["Kandahar", "Hilmand", "Uruzgan", "Zabul"])
    return cells([(1501, s(1504)), (1510, s(1513)), (1514.7, s(1530)), (1555, {"safavid": tlkit.polygonal(states((1271, 1558)).difference(kandahar))}), (1558.5, s(1558)), (1590, s(1590)), (1603, y1603), (1623, {"safavid": tlkit.union(tlkit.polygonal(states((1271, 1625)).difference(tlkit.union(tlkit.admin1("IRQ", ["Al-Basrah"]), tlkit.country("KWT")))), iraq, kandahar)}), (1639, s(1645)),
                  (1722.8, s(1725)), (1736, {"afshar": states((51, 1736))})], HOLDERS, tol=0.04)


V = tlkit.view
V_ALL = V(40, 23, 68, 44)
TAB, ISF = (46.29, 38.08), (51.67, 32.66)
STOPS = [
    stop(1501.6, "Ismail, aged 14, leads his red-hatted Turkic warriors, the Qizilbash, to victory. In 1501 he is crowned shah in Tabriz.", V_ALL,
         [("capital", *TAB, "Tabriz")]),
    stop(1510.9, "He conquers all of Persia by 1510, and forces its people, then mostly Sunni, to become Shia Muslims.", V_ALL,
         [("battle", 62.19, 37.66, "Merv"), ("capital", *TAB, "Tabriz")]),
    stop(1514.7, "The Ottomans, champions of Sunni Islam, beat Ismail with cannon at Chaldiran in 1514, and take land in the west.", V_ALL,
         [battle("Battle of Chaldiran", "Chaldiran")]),
    stop(1555.4, "After decades of war, the two empires make peace at Amasya in 1555. Persia's capital is moved to Qazvin, further from the border.", V_ALL,
         [("capital", 50.0, 36.27, "Qazvin")]),
    stop(1590, "Abbas I becomes shah in 1588, still a teenager, and is attacked from both sides. In 1590 he gives the Ottomans the west to win time.", V_ALL,
         [("capital", 50.0, 36.27, "Qazvin")]),
    stop(1603.9, "With a new army and guns he wins the land back from 1603. His new capital, Isfahan, is one of the most beautiful cities in the world.", V_ALL,
         [("capital", *ISF, "Isfahan"), ("battle", *TAB, "Tabriz")]),
    stop(1623, "In 1622, with help from English ships, Abbas takes the island of Hormuz from the Portuguese. In 1623 he takes Baghdad.", V_ALL,
         [("battle", 56.46, 27.06, "Hormuz"), ("battle", 44.37, 33.31, "Baghdad")]),
    stop(1639.4, "Baghdad is lost again in 1638. The border agreed in 1639 is close to that of Iran and Iraq today.", V_ALL,
         [("treaty", 45.86, 34.5, "Zuhab"), ("capital", *ISF, "Isfahan")]),
    stop(1722.8, "Afghan rebels besiege Isfahan in 1722. Tens of thousands starve before the shah gives up his crown.", V_ALL, [("battle", *ISF, "Isfahan")]),
    stop(1736.2, "A general, Nader, drives the Afghans out, and in 1736 makes himself shah. The Safavids are gone, but Iran stays Shia.", V_ALL,
         [("city", 59.6, 36.3, "Mashhad")]),
]
