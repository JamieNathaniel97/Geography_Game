"""The Umayyad Caliphate, 661–750, and its last branch in Spain (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: tools/medieval.py, from Cliopatria's Umayyad Caliphate (state 1491), with North Africa won step by step, and its Abbasid Caliphate (43). Morocco, lost in the Berber Revolt of 740, is taken out by hand.

Facts: English Wikipedia, in my own words: "Umayyad Caliphate" (Damascus; 11.1 million km²; most people weren't Muslims), "Early Muslim conquests",
"Battle of Karbala" (680), "Umayyad conquest of Hispania" (711), "Siege of Constantinople (717–718)", "Battle of Tours" (732), "Abbasid Revolution" (750).
"""
import functools

import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Umayyad Caliphate, 661–750"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["umayyad"]
MIN, MAX = 661, 757
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "umayyad": {"n": "Umayyad Caliphate", "short": "Umayyads", "col": colour(1491), "years": "661–750", "cap": "Damascus (Harran from 744)",
                "note": "Ruled by one family from Mecca. A caliph claimed to lead all Muslims after the Prophet Muhammad."},
    "abbasid": {"n": "Abbasid Caliphate", "short": "Abbasids", "col": "#5b5fa8", "years": "750–1258", "cap": "Kufa, then Baghdad from 762",
                "note": "A family descended from the Prophet's uncle, al-Abbas."},
    "cordoba": {"n": "Umayyads of Córdoba", "short": "Córdoba", "col": colour(1491), "light": True, "years": "756–1031", "cap": "Córdoba",
                "note": "Founded by a prince who escaped the killing of his family. Its rulers called themselves caliphs from 929."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "balearics"}  # (nobody's here: they weren't conquered until 902)


@functools.cache
def pieces():
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    anatolia, u = tlkit.box(22, 35.8, 35, 42), medieval.umayyad
    one = lambda g: {"umayyad": g}
    iberia = tlkit.polygonal(u(720).intersection(tlkit.union(tlkit.country("ESP"), tlkit.country("PRT")).buffer(0.05)).intersection(tlkit.box(-10, 35.95, 5, 44)))
    abb = lambda y: cut(states((43, y)), anatolia)
    return cells([
        (661, one(u(661))), (670.5, one(u(671))), (683.8, one(u(684))), (692, one(u(692))), (694, one(u(694))), (698.6, one(u(698.6))), (703.8, one(u(704))), (709.5, one(u(709.6))),
        (711.6, one(u(712))), (712.8, one(u(713))), (717.7, one(u(720))),
        (740.5, one(cut(u(740), cut(tlkit.country("MAR").buffer(0.3), tlkit.box(-7, 35.97, -4, 37))))), (750.2, {"abbasid": abb(760), "umayyad": iberia}),
        (756.5, {"abbasid": abb(760), "cordoba": iberia}),
    ], HOLDERS, tol=0.05)


V = tlkit.view
V_ALL = V(-11, 10, 75, 48)
V_W = V(-10, 26, 48, 50)
V_MID = V(26, 14, 66, 42)
DAMASCUS = (36.3, 33.51)
STOPS = [
    stop(661.6, "Arab armies united by Islam had conquered lands from Egypt to Persia. After a civil war, Muawiya becomes caliph in 661, in Damascus.", V_ALL,
         [("capital", *DAMASCUS, "Damascus"), ("city", 39.83, 21.42, "Mecca")]),
    stop(680.8, "Husayn, the Prophet Muhammad's grandson, is killed by Umayyad troops at Karbala in 680. Shia Muslims still mourn him every year.", V_MID,
         [battle("Battle of Karbala", "Karbala")]),
    stop(692, "Abd al-Malik wins a second civil war in 692. He has the Dome of the Rock built, and makes Arabic the language of government.", V_ALL,
         [("city", 35.24, 31.78, "Jerusalem"), ("capital", *DAMASCUS, "Damascus")]),
    stop(711.6, "In 711 an army of Berbers and Arabs crosses to Spain and beats the Visigoth king. Another conquers Sindh, in today's Pakistan.", V_ALL,
         [battle("Battle of Guadalete", "Guadalete"), ("battle", 67.52, 24.75, "Debal")]),
    stop(717.7, "A great siege of Constantinople fails (717–718): winter, hunger and 'Greek fire' beat it.", V_W,
         [battle("Siege of Constantinople", "Constantinople")]),
    stop(720, "The caliphate at its largest: about 11 million km², from Spain to the Indus. Most of its people are not Muslims, and pay a special tax.", V_ALL,
         [("capital", *DAMASCUS, "Damascus")]),
    stop(732.8, "A raid far into Gaul is beaten by the Franks at Tours (732).", V_W, [battle("Battle of Tours", "Tours")]),
    stop(740.5, "Berbers in North Africa, treated as second-class Muslims, rebel in 740. Morocco is lost for good.", V_W, [("battle", -5.81, 35.77, "Tangier")]),
    stop(750.2, "The Abbasids lead a revolt from the east, and win at the river Zab in 750. They hunt down and kill most of the Umayyad family.", V_ALL,
         [("battle", 43.4, 36.0, "The Zab"), ("capital", 44.4, 32.03, "Kufa")]),
    stop(756.5, "One prince, Abd al-Rahman, escapes to Spain. His family rules from Córdoba from 756 until 1031.", V_W, [("capital", -4.78, 37.88, "Córdoba")]),
]
