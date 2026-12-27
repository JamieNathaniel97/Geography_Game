"""The Rashidun Caliphate, 632–661 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Rashidun Caliphate (state 1159; its first shape, of 633, stands for 632), Sasanian Empire, Byzantine Empire and Umayyad
Caliphate, with Libya the caliphs' from 643 ("Muslim conquest of the Maghreb") and the coast west of it Byzantine.
What the source gets wrong is put right in tools/medieval.py.

Facts: English Wikipedia, in my own words: "Rashidun Caliphate" (Medina, then Kufa), "Early Muslim conquests" (Yarmuk, 636; Persia, 633–651), "First
Fitna" (Uthman killed in 656; Siffin, 657; Ali killed in 661).
"""
import functools

import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Rashidun Caliphate, 632–661"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["rashidun"]
MIN, MAX = 632, 662
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "caliph": {"n": "Rashidun Caliphate", "short": "Caliphate", "col": colour(1159), "years": "632–661", "cap": "Medina, then Kufa",
        "note": "\"Rashidun\" means \"rightly guided\": what Sunni Muslims call the first four caliphs."},
    "persia": {"n": "Sasanian Persian Empire", "short": "Persia", "col": colour(1286), "years": "224–651", "cap": "Ctesiphon"},
    "byzantium": {"n": "Byzantine Empire", "short": "Byzantium", "col": "#b07ac8", "cap": "Constantinople"},
    "umayyad": {"n": "Umayyads", "short": "Umayyads", "col": colour(1491), "years": "caliphs 661–750", "cap": "Damascus",
        "note": "Muawiya's family. He ruled Syria first, then the whole empire."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    africa = tlkit.polygonal(s(641, 154).intersection(tlkit.box(-7, 28, 11.6, 38)))  # (Byzantine until the 690s, which the source leaves out in 644–655)
    libya = tlkit.inside(s(650, 1159), "LBY")  # (the caliphs' from about 643)
    return cells([
        (632, {"caliph": s(633, 1159), "persia": s(633, 1286), "byzantium": s(633, 154)}),
        (636, {"caliph": s(636, 1159), "persia": s(636, 1286), "byzantium": s(636, 154)}),
        (637, {"caliph": s(639, 1159), "persia": s(639, 1286), "byzantium": s(639, 154)}),
        (642, {"caliph": s(642, 1159), "persia": s(642, 1286), "byzantium": s(642, 154)}),
        (651, {"caliph": s(650, 1159), "byzantium": tlkit.union(s(650, 154), africa)}),
        (656, {"caliph": tlkit.union(s(657, 1159), libya), "umayyad": s(657, 1491), "byzantium": s(657, 154)}),
        (661, {"umayyad": tlkit.union(medieval.umayyad(661), libya), "byzantium": s(668, 154)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(22, 11, 68, 43)
V_M = V(30, 22, 52, 40)
STOPS = [
    stop(632, "The prophet Muhammad dies in 632. His friend Abu Bakr becomes the first caliph, which means \"successor\", and holds Arabia together.", V_ALL,
         [("capital", 39.61, 24.47, "Medina")]),
    stop(636, "In 636 an Arab army beats Byzantium at the Yarmouk river. Syria and, soon after, Jerusalem open their gates.", V_M,
         [battle("Battle of Yarmouk", "Yarmouk")]),
    stop(637, "Persia is worn out after a long war with Byzantium. It's beaten at al-Qadisiyyah, and loses its capital, Ctesiphon.", V_M,
         [battle("Battle of al-Qadisiyyah", "al-Qadisiyyah"), ("city", 44.58, 33.09, "Ctesiphon")]),
    stop(642, "Egypt is taken by 642. Christians, Jews and others can keep their religion, but have to pay a tax of their own.", V_ALL,
         [("city", 29.92, 31.2, "Alexandria")]),
    stop(651, "The last Persian king is killed near Merv, in 651. In less than 20 years the caliphs have won an empire from Libya to Central Asia.", V_ALL,
         [("star", 62.19, 37.66, "Merv")]),
    stop(656, "Uthman, the third caliph, is killed by rebels in 656. Ali, Muhammad's cousin and son-in-law, follows him, and civil war begins.", V_M,
         [("capital", 39.61, 24.47, "Medina"), ("capital", 44.4, 32.05, "Kufa")]),
    stop(657, "At Siffin Ali fights Muawiya, the governor of Syria. Nobody wins.", V_M,
         [battle("Battle of Siffin", "Siffin")]),
    stop(661, "Ali is murdered in 661, and Muawiya founds the Umayyad dynasty. The split between Sunni and Shia Muslims goes back to these years.", V_ALL,
         [("capital", 36.31, 33.51, "Damascus")]),
]
