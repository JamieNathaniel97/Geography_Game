"""Carthage, 814–146 BC (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Carthage (state 166), Roman Republic and Kingdom of Numidia. The founding of 814 BC is a legend's date, shown as a spot.

Facts: English Wikipedia, in my own words: "Ancient Carthage" (founded from Tyre, by tradition in 814 BC), "Punic Wars" (264–241, 218–201 and 149–146
BC), "Hannibal" (the Alps; Cannae), "Second Punic War", "Siege of Carthage (Third Punic War)" (about 50,000 sold as slaves).
"""
import functools

import shapely

import isles
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "Carthage, 814–146 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["carthage"]
MIN, MAX = -814, -145
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "carthage": {"n": "Carthage", "short": "Carthage", "col": colour(166), "years": "814–146 BC", "cap": "Carthage",
        "note": "Founded by Phoenicians, from today's Lebanon. \"Punic\" is the Romans' word for them."},
    "rome": {"n": "Roman Republic", "short": "Rome", "col": "#c0504a", "years": "509–27 BC", "cap": "Rome"},
    "numidia": {"n": "Numidia", "short": "Numidia", "col": "#c9a14a", "years": "202–46 BC", "cap": "Cirta",
        "note": "A Berber kingdom, Rome's ally after 206 BC."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "balearics aegean ionian", "own": {"ibiza": [(-654, -206, "carthage")], "mallorca": [(-500.5, -201, "carthage")], "corfu": [(-229, None, "rome")],
                                                     **isles.all_of("euboea sporades limnos thasos tinos cyclades kythira lefkada cephalonia zakynthos", (-146, None, "rome"))}}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    out = cells([
        (-814, {"carthage": shapely.Point(10.0, 36.7).buffer(0.45)}),
        (-500, {"carthage": s(-500, 166), "rome": s(-500, 1256)}),
        (-264, {"carthage": s(-264, 166), "rome": s(-264, 1256)}),
        (-238, {"carthage": s(-230, 166), "rome": s(-230, 1256)}),
        (-218, {"carthage": tlkit.polygonal(s(-218, 166).difference(tlkit.box(2, 43, 7, 47))), "rome": s(-218, 1256)}),
        (-201, {"carthage": s(-197, 166), "rome": s(-197, 1256), "numidia": s(-197, 784)}),
        (-146, {"rome": s(-140, 1256), "numidia": s(-140, 784)}),
    ], HOLDERS)
    return tlkit.join_to(out, (12.65, 38.0), tlkit.admin1("ITA", ["Palermo"]).intersection(tlkit.box(13.0, 37.98, 13.6, 38.35)))  # (Panormus, today's Palermo: the simpler coast leaves its shore out)


V = tlkit.view
V_T = V(5, 32, 16, 40)
V_ALL = V(-9, 32, 20, 46)
V_IT = V(3, 35, 19, 46)
STOPS = [
    stop(-814, "Traders from Tyre, in today's Lebanon, found Carthage. Legend says it was in 814 BC, by a queen called Dido.", V_T,
         [("capital", 10.32, 36.85, "Carthage")]),
    stop(-500, "Its ships and trading towns ring the western Mediterranean, from Tunisia to Spain. Traders bring in silver and tin.", V_ALL,
         [("capital", 10.32, 36.85, "Carthage")]),
    stop(-264, "In 264 BC it goes to war with Rome over Sicily. After 23 years and huge losses at sea, it loses the island.", V_IT,
         [("battle", 15.55, 38.19, "Messana")]),
    stop(-229, "Carthage builds a new empire in Spain, rich in silver, to pay what it owes to Rome.", V_ALL,
         [("city", -0.98, 37.6, "New Carthage")]),
    stop(-218, "In 218 BC Hannibal leads an army with elephants from Spain over the Alps, to attack Rome from the north.", V_ALL,
         [battle("Battle of the Trebia", "Trebia")]),
    stop(-216, "At Cannae he surrounds and kills perhaps 50,000 Romans in one day. But Rome won't give up.", V_IT,
         [battle("Battle of Cannae", "Cannae")]),
    stop(-201, "Rome lands in Africa and beats him at Zama in 202 BC. Carthage loses Spain, its fleet and its right to make war.", V_ALL,
         [battle("Battle of Zama", "Zama")]),
    stop(-146, "Carthage grows rich again, and Rome fears it. After a three-year siege the city is burnt, and 50,000 survivors are sold as slaves.", V_ALL,
         [("battle", 10.32, 36.85, "Carthage")]),
]
