"""The Fatimid Caliphate, 909–1171 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Fatimid Caliphate (state 404; its first shape, of 911, stands for 909), Emirate of Sicily (387), Byzantine Empire and Great Seljuk
Empire; from 1049 tools/medieval.py's Fatimids, crusader states and Ayyubids.

Facts: English Wikipedia, in my own words: "Fatimid Caliphate" (founded in 909; Egypt, 969; Al-Azhar; Badr al-Jamali; ended by Saladin in 1171),
"Al-Hakim bi-Amr Allah" (the Church of the Holy Sepulchre destroyed in 1009). The famine lasted from about 1065 to 1072.
"""
import functools

import medieval
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Fatimid Caliphate, 909–1171"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["fatimid"]
MIN, MAX = 909, 1172
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "fatimid": {"n": "Fatimid Caliphate", "short": "Fatimids", "col": colour(404), "years": "909–1171", "cap": "Raqqada, Mahdia, then Cairo",
        "note": "Shia Muslims, of the Ismaili branch. They said they came from Fatima, Muhammad's daughter."},
    "byzantium": {"n": "Byzantine Empire", "short": "Byzantium", "col": "#b07ac8", "cap": "Constantinople"},
    "seljuk": {"n": "Great Seljuk Empire", "short": "Seljuks", "col": colour(507), "years": "1037–1194", "cap": "Isfahan and others",
        "note": "Turks and Sunni Muslims, who took over Baghdad in 1055."},
    "crusader": {"n": "Crusader states", "short": "Crusaders", "col": "#c9c2a0", "years": "from 1098", "cap": "Jerusalem"},
    "ayyubid": {"n": "Saladin's lands", "short": "Saladin", "col": colour(94), "years": "1171–1250", "cap": "Cairo"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian balearics", "byz": "byzantium"}


# (the coast of the Gaza Strip with the land beside it: the coarse land leaves the strip out)
ISLANDS = {(34.2, 31.2, 34.6, 31.6): (34.72, 31.65)}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    now = lambda y, ref: {"crusader": medieval.crusader(y), "ayyubid": medieval.ayyubid(y), "fatimid": medieval.fatimid(y), "byzantium": medieval.byzantium(ref), "seljuk": tlkit.polity(507, ref)}
    sicily = s(972, 387)  # (its emirs, the Kalbids, served the Fatimids)
    return cells([
        (909, {"fatimid": s(912, 404), "byzantium": s(912, 154)}),
        (969, {"fatimid": tlkit.union(s(972, 404), sicily), "byzantium": s(972, 154)}),
        (1009, {"fatimid": tlkit.union(s(1009, 404), sicily), "byzantium": s(1009, 154)}),
        (1049, now(1060, 1049)), (1070, now(1070, 1068)), (1076.5, now(1077, 1077)), (1089.5, now(1090, 1090)), (1098.6, now(1098.7, 1098)), (1099, now(1099.6, 1102)),
        (1104.4, now(1104.4, 1107)), (1110.95, now(1111, 1115)), (1124.6, now(1124.6, 1130)), (1153, now(1153.7, 1153)), (1171, now(1171.8, 1172)),
    ], HOLDERS, tiny=0.02)


V = tlkit.view
V_ALL = V(-1, 14, 47, 42)
V_T = V(-1, 28, 20, 40)
V_E = V(20, 19, 46, 40)
STOPS = [
    stop(909, "A Shia army of Berbers wins today's Tunisia in 909. Its leader calls himself caliph, a rival to the Sunni caliph in Baghdad.", V_T,
         [("capital", 10.06, 35.6, "Raqqada")]),
    stop(969, "In 969 they conquer Egypt, and build a new capital beside the old one: Cairo.", V_ALL,
         [("capital", 31.25, 30.05, "Cairo")]),
    stop(1000, "Gold, and trade between the Mediterranean and India, make Cairo rich. Its mosque of al-Azhar, opened in 972, is still a great centre of learning.", V_ALL,
         [("star", 31.25, 30.05, "Cairo")]),
    stop(1009, "Many Christians and Jews serve the state. But in 1009 Caliph al-Hakim has the church of Jesus's tomb, in Jerusalem, pulled down.", V_E,
         [("star", 35.23, 31.78, "Jerusalem")]),
    stop(1070, "The Nile fails for seven years, and many people starve. Turkish and African soldiers fight each other, until a general takes charge.", V_ALL,
         [("capital", 31.25, 30.05, "Cairo")]),
    stop(1099, "Tunisia has gone its own way, and Syria is lost to the Turks. In 1099 crusaders take Jerusalem from the Fatimids.", V_ALL,
         [battle("Siege of Jerusalem", "Jerusalem")]),
    stop(1153, "The caliphs are often children now, and their ministers fight for power. In the 1160s crusaders and Syria's ruler both send armies to Egypt.", V_E,
         [("capital", 31.25, 30.05, "Cairo")]),
    stop(1171, "One of the generals from Syria, Saladin, ends the caliphate in 1171. Egypt has been Sunni ever since.", V_E,
         [("capital", 31.25, 30.05, "Cairo")]),
]
