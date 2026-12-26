"""The Fatimid Caliphate, 909–1171 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Fatimid Caliphate (state 404; its first shape, of 911, stands for 909), Abbasid Caliphate, Byzantine Empire, Great Seljuk Empire,
the crusader states and the Ayyubid Sultanate.

Facts: English Wikipedia, in my own words: "Fatimid Caliphate" (founded in 909; Egypt, 969; Al-Azhar; Badr al-Jamali; ended by Saladin in 1171),
"Al-Hakim bi-Amr Allah" (the Church of the Holy Sepulchre destroyed in 1009). The famine lasted from about 1065 to 1072.
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Fatimid Caliphate, 909–1171"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["fatimid"]
MIN, MAX = 909, 1172
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "fatimid": {"n": "Fatimid Caliphate", "short": "Fatimids", "col": colour(404), "years": "909–1171", "cap": "Mahdia, then Cairo",
        "note": "Shia Muslims, of the Ismaili branch. They said they came from Fatima, Muhammad's daughter."},
    "byzantium": {"n": "Byzantine Empire", "short": "Byzantium", "col": colour(154), "cap": "Constantinople"},
    "seljuk": {"n": "Great Seljuk Empire", "short": "Seljuks", "col": colour(507), "years": "1037–1194", "cap": "Isfahan and others",
        "note": "Turks and Sunni Muslims, who took over Baghdad in 1055."},
    "crusader": {"n": "Crusader states", "short": "Crusaders", "col": "#c9c2a0", "years": "from 1098", "cap": "Jerusalem"},
    "ayyubid": {"n": "Saladin's lands", "short": "Saladin", "col": colour(94), "years": "1171–1250", "cap": "Cairo"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    within = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    return cells([
        (909, {"fatimid": s(912, 404), "byzantium": s(912, 154)}),
        (969, {"fatimid": s(972, 404), "byzantium": s(972, 154)}),
        (1009, {"fatimid": s(1009, 404), "byzantium": s(1009, 154)}),
        (1070, {"fatimid": s(1068, 404), "byzantium": s(1068, 154), "seljuk": s(1073, 507)}),
        (1099, {"fatimid": s(1102, 404), "byzantium": s(1102, 154), "seljuk": s(1102, 507), "crusader": s(1102, 749, 1082, 227)}),
        (1153, {"fatimid": s(1153, 404), "byzantium": s(1153, 154), "crusader": s(1153, 749, 1082, 246)}),
        (1171, {"ayyubid": within(s(1177, 94), 24, 20, 34.95, 33), "crusader": s(1172, 749, 1082, 246), "byzantium": s(1172, 154)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-1, 14, 47, 42)
V_T = V(-1, 28, 20, 40)
V_E = V(20, 19, 46, 40)
STOPS = [
    stop(909, "A Shia army of Berbers wins today's Tunisia in 909. Its leader calls himself caliph, a rival to the Sunni caliph in Baghdad.", V_T,
         [("capital", 11.06, 35.5, "Mahdia")]),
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
    stop(1153, "The caliphs are often children now, and their ministers fight for power. Crusaders and Syria's ruler both send armies to Egypt.", V_E,
         [("capital", 31.25, 30.05, "Cairo")]),
    stop(1171, "One of the generals from Syria, Saladin, ends the caliphate in 1171. Egypt has been Sunni ever since.", V_E,
         [("capital", 31.25, 30.05, "Cairo")]),
]
