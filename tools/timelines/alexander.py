"""Alexander's empire, 336–301 BC (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's. It files Alexander's lands in Asia under states of other names: his whole empire of 326–324 BC is under the
Ptolemaic Kingdom's (state 1139), to which his Macedonia (888) is added here. The land he won year by year in
between is that empire cut along today's borders: Iraq and Syria by October 331 BC, Iran in 330, Central Asia and Afghanistan by 327. The successors of 300 BC are Cliopatria's, less a
strip of Cilicia it gives to Ptolemy and Cyprus, which was Demetrius's.

Facts: English Wikipedia, in my own words: "Alexander the Great" (king 336 BC; Granicus; Issus 333 BC; Tyre 332 BC; Alexandria;
Gaugamela 331 BC; Persepolis; Bessus; Roxana; the Hydaspes 326 BC; the mutiny at the Hyphasis; Susa 324 BC; died in Babylon 10/11
June 323 BC, aged 32), "Siege of Tyre (332 BC)" (seven months, a causeway, 30,000 sold into slavery), "Battle of Gaugamela"
(1 October 331 BC), "Partition of Babylon" (Perdiccas the regent), "Wars of the Diadochi" (Ipsus, 301 BC).
"""
import functools

import isles
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "Alexander's empire, 336–301 BC"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["macedon"]
MIN, MAX = -336, -300.5
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "alex": {"n": "Alexander's empire", "short": "Alexander", "col": colour(888), "years": "336–323 BC", "cap": "Pella; at the end, Babylon",
             "note": "Alexander III of Macedon became king at 20 and never lost a major battle. He died at 32."},
    "persia": {"n": "Achaemenid Persian Empire", "short": "Persia", "col": colour(46), "light": True, "years": "550–330 BC", "cap": "Persepolis, Susa and others",
               "note": "The largest empire of its time, ruled by Darius III when Alexander attacked."},
    "seleucid": {"n": "Seleucus's kingdom", "short": "Seleucus", "col": "#3e6fb0", "years": "312–63 BC",
                 "note": "Seleucus, one of Alexander's officers, won most of the Asian lands: the Seleucid Empire."},
    "ptolemy": {"n": "Ptolemy's kingdom", "short": "Ptolemy", "col": "#c9a227", "years": "305–30 BC", "cap": "Alexandria",
                "note": "Ptolemy, another of his generals, took Egypt. His family ruled it until Cleopatra."},
    "lysimachus": {"n": "Lysimachus's kingdom", "short": "Lysimachus", "col": "#4f8a4c", "years": "306–281 BC",
                   "note": "Thrace and, after the battle of Ipsus, much of Anatolia. It fell in 281 BC."},
    "cassander": {"n": "Cassander's kingdom", "short": "Cassander", "col": "#a8343a", "years": "305–297 BC", "cap": "Pella",
                  "note": "Cassander won Macedonia, Alexander's homeland."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
# (the Greek islands of the League of Corinth, which followed him; Persia's fleet had Lesbos, Chios and Rhodes until 332 BC. In 301 BC most of them were nobody's here)
ISLES = {"sets": "aegean ionian", "own": {
    "lesbos": [(-332.4, -301, "alex"), (-301, None, "lysimachus")], "limnos": [(-337, -301, "alex"), (-301, None, "lysimachus")], "chios": [(-332.4, -301, "alex")],
    "rhodes": [(-340, -332.4, "persia"), (-332.4, -301, "alex")], "euboea": [(-337, -301, "alex"), (-301, None, "cassander")],
    **isles.all_of("samos thasos sporades tinos cyclades cephalonia zakynthos", (-337, -301, "alex"))}}


@functools.cache
def pieces():
    mac = states((888, -337))
    full = tlkit.union(states((1139, -325)), mac)
    cut = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    persia = tlkit.polygonal(states((46, -337)).difference(tlkit.box(15, 29.5, 24.5, 34)))  # (without a strip of Cyrenaica's shore)
    levant = tlkit.union(*[tlkit.country(c) for c in ("SYR", "LBN", "ISR", "PSE", "JOR")])
    west = states((888, -332))
    egypt = tlkit.union(mac, states((1139, -330)))
    by = lambda *cs: tlkit.polygonal(full.intersection(tlkit.union(*map(tlkit.country, cs)).buffer(0.05)))
    babylon = by("IRQ", "KWT", "SYR", "LBN", "TUR", "JOR")
    iran = tlkit.union(by("IRN", "ARM", "AZE", "GEO"), tlkit.polygonal(full.intersection(tlkit.box(48.6, 25.5, 57, 30.6))))  # (with the Gulf's coast as the coarse land has it)
    east = by("TKM", "AFG", "UZB", "TJK", "KGZ")
    # by 332 BC: the coast from Cilicia to Egypt, along today's borders and Syria's western provinces (the rest is Persian until 331)
    syria = tlkit.admin1("SYR", ["Aleppo", "Idlib", "Lattakia", "Tartus", "Hamah", "Homs (Hims)", "Damascus", "Rif Dimashq", "Quneitra", "Dar`a", "UNDOF"])
    coast = tlkit.union(west, tlkit.inside(egypt, "EGY", "LBY", "SDN", "LBN", "ISR", "PSE", "TUR"), tlkit.polygonal(egypt.intersection(syria)))
    cyprus = tlkit.country("CYP")  # (its kings joined him, with their ships, at the siege of Tyre)
    coast = tlkit.union(coast, cyprus)
    left = tlkit.polygonal(persia.difference(tlkit.union(coast, *map(tlkit.country, ("EGY", "LBY", "LBN", "ISR", "PSE")))))  # (Cyrene sent him gifts and made peace)
    # (Gaza held out until the autumn of 332 BC: Egypt and the land before it are Persia's until then)
    south = tlkit.union(*[tlkit.country(c) for c in ("EGY", "LBY", "SDN", "ISR", "PSE")])
    tyre = tlkit.polygonal(coast.difference(south.buffer(0.1)))
    left2 = tlkit.polygonal(left.difference(tlkit.union(levant, tlkit.country("SAU")).buffer(0.1)))
    at = lambda g, p=persia: {"alex": g, "persia": p}
    return cells([
        (-336, at(mac)),         (-332.2, at(tlkit.polygonal(west.difference(levant.buffer(0.1))))),
        (-331.6, at(tyre, tlkit.union(left, tlkit.polygonal(persia.intersection(south.buffer(0.1)).difference(tyre))))), (-331.3, at(coast, left)), (-330.3, at(tlkit.union(egypt, babylon, cyprus), left2)),
        (-329.6, at(tlkit.union(egypt, babylon, iran, cyprus), left2)), (-328.5, {"alex": tlkit.union(egypt, babylon, iran, east, cyprus)}), (-325.6, {"alex": tlkit.union(full, cyprus)}),
        (-300.5, {"cassander": cut(states((888, -300)), 10, 30, 28, 50), "lysimachus": states((768, -300)), "seleucid": states((1305, -300)),
                  "ptolemy": tlkit.polygonal(states((1139, -300)).difference(tlkit.box(25, 36, 40, 42)))}),
    ], HOLDERS, tol=0.04)


V = tlkit.view
V_ALL = V(18, 20, 78, 46)
V_AEG = V(18, 33, 38, 44)
V_LEV = V(24, 26, 46, 42)
V_MID = V(26, 24, 60, 42)
V_EAST = V(46, 20, 78, 44)
BABYLON = (44.42, 32.54)
STOPS = [
    stop(-335.8, "Philip II of Macedon, who dominated Greece, is murdered in 336 BC. His son Alexander, aged 20, becomes king.", V_ALL,
         [("capital", 22.52, 40.76, "Pella")]),
    stop(-333.6, "In 334 BC he crosses into Asia to fight the huge Persian Empire, and wins his first battle there at the Granicus.",
         V_AEG, [battle("Battle of the Granicus", "Granicus")]),
    stop(-332.2, "At Issus (333 BC) he defeats the Persian king, Darius III, who flees and leaves his family behind.", V_LEV,
         [battle("Battle of Issus", "Issus")]),
    stop(-331.5, "The island city of Tyre holds out for seven months in 332 BC. Alexander builds a causeway to reach it; some 30,000 "
                 "people are sold as slaves.", V_LEV, [("battle", 35.2, 33.27, "Tyre")]),
    stop(-331.2, "Egypt gives in without a fight. On its coast he founds Alexandria, one of more than 20 cities he starts.", V_LEV,
         [("star", 29.9, 31.2, "Alexandria")]),
    stop(-330.25, "At Gaugamela (1 October 331 BC) he beats Darius again, and takes Babylon.", V_MID,
         [battle("Battle of Gaugamela", "Gaugamela"), ("city", *BABYLON, "Babylon")]),
    stop(-329.6, "In 330 BC his army loots Persepolis and burns its palace. Darius is killed by one of his own governors, Bessus.",
         V_MID, [("battle", 52.89, 29.93, "Persepolis")]),
    stop(-328.0, "Three hard years of war in Central Asia follow. He marries Roxana, a Sogdian nobleman's daughter.", V_EAST,
         [("city", 66.97, 39.65, "Maracanda (Samarkand)")]),
    stop(-325.6, "In India he defeats King Porus at the Hydaspes (326 BC). At the Hyphasis his exhausted army refuses to go on, and he "
                 "turns back.", V_EAST, [battle("Battle of the Hydaspes", "Hydaspes")]),
    stop(-322.6, "Alexander dies in Babylon in June 323 BC, aged 32, with no heir able to rule. His empire reaches from Greece to the Indus.",
         V_ALL, [("capital", *BABYLON, "Babylon")]),
    stop(-300.5, "His generals fight over it for decades. After the battle of Ipsus (301 BC) it is split for good into rival kingdoms.",
         V_ALL, [("battle", 30.7, 38.7, "Ipsus"), ("capital", 29.9, 31.2, "Alexandria")]),
]
