"""The Kingdom of Macedon, 359–168 BC (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Macedonian Empire (state 888; its shape of 500 BC stands for 359 BC), Antigonid Macedonia (69) and Roman Republic. Alexander's
empire is only named here: it has a story of its own.

Facts: English Wikipedia, in my own words: "Philip II of Macedon" (king 359–336 BC; the long pike), "Macedonia (ancient kingdom)" (Pydna, 168 BC; four
republics; a province from 146 BC), "Battle of Chaeronea (338 BC)", "Alexander the Great".
"""
import functools

import isles
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Kingdom of Macedon, 359–168 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["macedonia"]
MIN, MAX = -359, -145
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "macedon": {"n": "Kingdom of Macedon", "short": "Macedon", "col": colour(888), "years": "about 800–168 BC", "cap": "Aigai, then Pella",
        "note": "A kingdom in the north of Greece."},
    "alexander": {"n": "Alexander's empire", "short": "Alexander's empire", "col": "#6f9fd8", "years": "336–323 BC", "cap": "Pella, Babylon"},
    "rome": {"n": "Roman Republic", "short": "Rome", "col": colour(1256), "cap": "Rome"},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
# (the League of Corinth's islands, which followed Philip and Alexander; then Rome's: Lesbos, Chios, Samos and Rhodes stayed free cities until after 146 BC)
ISLES = {"sets": "aegean ionian balearics", "own": {
    "euboea": [(-338, -197, "macedon"), (-146, None, "rome")], "corfu": [(-229, None, "rome")], "samos": [(-338, -322, "macedon")], "lefkada": [(-168, None, "rome")], "kythira": [(-146, None, "rome")],
    "sporades": [(-340, -197, "macedon"), (-146, None, "rome")], **isles.all_of("cephalonia zakynthos", (-338, -322, "macedon"), (-189, None, "rome")),
    **isles.all_of("thasos limnos tinos cyclades", (-338, -322, "macedon"), (-146, None, "rome"))}}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (-359, {"macedon": s(-500, 888)}),
        (-348, {"macedon": s(-350, 888)}),
        (-338, {"macedon": s(-337, 888)}),
        (-323, {"macedon": s(-337, 888), "alexander": s(-323, 29)}),
        (-277, {"macedon": s(-277, 69)}),
        (-197, {"macedon": s(-197, 69), "rome": s(-197, 1256)}),
        (-168, {"rome": s(-197, 1256)}),
        (-146, {"rome": s(-140, 1256)}),
    ], HOLDERS)


V = tlkit.view
V_G = V(18.5, 36, 29.5, 43)
V_ALL = V(18, 22, 77, 46)
V_W = V(8, 35.5, 29, 46)
STOPS = [
    stop(-359, "In 359 BC Philip II becomes king of Macedon, a poor kingdom that its neighbours are tearing apart.", V_G,
         [("capital", 22.52, 40.76, "Pella")]),
    stop(-348, "He gives his soldiers pikes more than four metres long, takes gold mines, and destroys the Greek city of Olynthus.", V_G,
         [("battle", 23.35, 40.29, "Olynthus")]),
    stop(-338, "In 338 BC he beats Athens and Thebes at Chaeronea. The Greek cities have to follow him, and he plans a war on Persia.", V_G,
         [battle("Battle of Chaeronea", "Chaeronea")]),
    stop(-336, "At his daughter's wedding, one of his bodyguards kills him. His son Alexander is king, aged 20.", V_G,
         [("city", 22.32, 40.48, "Aigai")]),
    stop(-323, "Alexander conquers Persia, and dies in Babylon in 323 BC. His generals fight over his empire for 40 years.", V_ALL,
         [("star", 44.42, 32.54, "Babylon")]),
    stop(-277, "From 277 BC the family of one of them, Antigonus, rules Macedon, and keeps soldiers in key Greek cities.", V_G,
         [("capital", 22.52, 40.76, "Pella")]),
    stop(-197, "Macedon had helped Hannibal. Rome beats it in 197 BC, and tells the Greeks that they're free.", V_W,
         [("battle", 22.55, 39.41, "Cynoscephalae")]),
    stop(-168, "At Pydna, in 168 BC, the Romans beat the last king, Perseus, and split Macedon into four republics.", V_W,
         [("battle", 22.62, 40.37, "Pydna")]),
    stop(-146, "After a revolt, it becomes a Roman province in 146 BC.", V_W,
         [("city", 22.94, 40.64, "Thessalonica")]),
]
