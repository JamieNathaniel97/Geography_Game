"""The Persian Wars in Greece, 499–449 BC (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines, year by year.

Shapes: the Persian Empire of 499 BC from Cliopatria; Greece from the app's map, divided by hand between the cities that fought Persia and those that joined it or stayed out; approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Greco-Persian Wars", "Ionian Revolt" (499 to 493 BC; Sardis burnt in 498, Miletus taken in 494), "Battle of Marathon" (August or September 490 BC), "Second Persian invasion of Greece" (modern estimates of the army: about 200,000), "Battle of Thermopylae" (about 7,000 Greeks; 300 Spartans and 700 Thespians at the end),
"Battle of Salamis" (480 BC), "Battle of Plataea" (August 479 BC), "Battle of Mycale", "Delian League", "Peace of Callias". Nearly all that's known comes from Greek writers, above all Herodotus.
"""
import functools

import shapely

import tlkit
from warstory import War, blob, arrow, both, c, clio, cut, ship, soft, spans, stop

TITLE = "The Persian Wars in Greece, 499–449 BC"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "greco-persian"
MIN, MAX = -499, -447
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Thermopylae", "Marathon", "Salamis", "Mycale", "Plataea", "Miletus", "Sardis", "Athens"}

W = War(p={"n": "Persian Empire", "by": "Persia", "col": "#c98f3f", "note": "The largest empire the world had seen, from the Aegean Sea to India, ruled by a king of kings: Darius I until 486 BC, then Xerxes I."},
        g={"n": "Greek cities at war with Persia", "short": "Greeks at war with Persia", "col": "#4a78c8", "taken": False, "note": "Each city was a state of its own. In 480 BC about 31 of some 700 fought: above all Sparta, on land, and Athens, at sea."},
        others={"n": {"n": "Others, who stay out of it or join Persia", "short": "Others", "col": "#9aa58a"}})
HOLDERS = W.HOLDERS
P = blob
IONIA = P([(26.0, 40.6), (27.0, 40.6), (28.3, 40.6), (28.3, 40.1), (27.0, 39.4), (27.4, 38.7), (27.7, 38.0), (28.0, 37.3), (28.6, 36.7), (27.2, 36.3), (25.4, 38.0), (25.2, 39.6)])
NORTH = P([(20.6, 41.9), (21.4, 40.1), (22.4, 39.95), (23.2, 39.7), (26.9, 40.1), (29.0, 41.2), (27.5, 42.5)])
SOUTHERN = P([(21.0, 36.0), (21.0, 38.4), (22.0, 38.35), (22.5, 38.6), (22.35, 38.95), (23.0, 39.05), (23.3, 39.15), (24.3, 38.6), (24.7, 37.8), (23.4, 36.0)])
THESS = P([(20.8, 40.2), (22.6, 40.1), (23.6, 39.3), (23.1, 39.05), (22.4, 38.78), (21.2, 38.9)])
MID480 = P([(20.8, 40.2), (22.6, 40.1), (24.3, 39.0), (24.8, 37.9), (24.1, 37.5), (23.45, 37.85), (23.1, 37.98), (22.7, 38.25), (21.7, 38.4), (21.2, 38.9)])


@functools.cache
def war():
    U = tlkit.union
    gr = c("GRC")
    pe = both(clio(-499, 46), tlkit.box(25, 29, 50, 42))
    asia = tlkit.polygonal(U(pe, both(c("TUR"), tlkit.box(25.5, 35.8, 40, 42)), both(gr, P([(25.9, 39.5), (26.7, 39.5), (28.5, 36.0), (27.0, 35.3), (26.6, 36.9), (25.7, 38.0)]))))
    grw = cut(gr, asia)
    thr = both(U(gr, c("MKD", "BGR"), c("TUR")), NORTH)
    W.home("n", grw)
    W.home("p", asia)
    W.other("n", thr, None, -492)
    W.home("p", thr, -492, -478.0)
    W.other("n", thr, -478.0)
    W.take("g", both(asia, IONIA), -499, -493.6)
    W.home("g", both(grw, P([(23.0, 38.35), (23.4, 38.6), (24.3, 38.6), (24.3, 37.6), (23.4, 37.8)])), -498.8, -479.9)
    W.home("g", cut(both(grw, SOUTHERN), P([(22.3, 37.8), (22.9, 37.85), (23.1, 37.4), (22.6, 37.35)])), -479.9)
    W.take("p", both(grw, THESS), -479.6, -479.34)
    W.take("p", both(grw, MID480), -479.34, -478.4)
    W.take("p", both(grw, P([(20.8, 40.2), (22.6, 40.1), (24.3, 39.0), (23.9, 38.35), (23.4, 38.3), (22.7, 38.2), (21.7, 38.4), (21.2, 38.9)])), -478.4, -478.3)
    from timelines import peloponnesianwar as pw
    W.home("n", grw, -477.9)
    W.take("g", U(both(asia, IONIA), pw.war().at(-430.6)["a"]), -477.9)  # (Athens's league, as the next war's story draws it)
    return W


V = tlkit.view
V_ALL, V_ION, V_GR, V_MID, V_ATT = V(20.0, 33.6, 41.0, 43.0), V(24.6, 36.0, 30.0, 40.6), V(20.4, 36.0, 29.0, 42.0), V(21.6, 37.0, 24.9, 39.6), V(22.2, 37.2, 24.6, 38.8)
B = "battle"
ATH, SPA, SAR, MIL = ("city", 23.73, 37.98, "Athens"), ("city", 22.43, 37.08, "Sparta"), ("capital", 28.04, 38.49, "Sardis"), ("city", 27.28, 37.53, "Miletus")
STOPS = [
    stop(-498.4, "The Persian Empire, the largest the world has seen, rules the Greek cities of Asia. In 499 BC they rise. Athens sends 20 ships to help, and Sardis, Persia's capital there, goes up in flames.", V_ALL,
         [MIL, SAR, ATH, SPA]),
    stop(-493.7, "Persia takes five years to put them down. In 494 BC it beats the Greek ships, and destroys Miletus, the leading city. King Darius hasn't forgotten Athens.", V_ION,
         [(B, 27.28, 37.53, "Miletus"), SAR]),
    stop(-489.3, "In 490 BC his army sails across the sea, and lands at Marathon. Some 10,000 men of Athens, and a few from little Plataea, charge at a run, and beat it. The modern race is named after it.", V_GR,
         [(B, 23.98, 38.12, "Marathon"), ATH, SPA]),
    stop(-479.6, "Ten years later his son Xerxes comes himself, with perhaps 200,000 men and hundreds of ships. They cross from Asia on two bridges made of boats. Many Greek cities join him.", V_GR,
         [("city", 26.4, 40.2, "Hellespont"), ATH, SPA]),
    stop(-479.35, "At the narrow pass of Thermopylae some 7,000 Greeks hold him up for three days, until he's shown a path round them. Sparta's king, Leonidas, stays to the end, with 300 Spartans and 700 Thespians.", V_MID,
         [(B, 22.54, 38.8, "Thermopylae"), ATH]),
    stop(-479.3, "The way is open. The people of Athens have fled to the islands. Xerxes burns the city, with the temples on its hill, the Acropolis.", V_ATT,
         [(B, 23.73, 37.98, "Athens"), ("city", 22.88, 37.91, "Corinth")]),
    stop(-479.25, "But the Greek ships wait in the narrow water by the island of Salamis. The Persian fleet is larger, and can't turn. By evening some 200 or more of its ships are lost. Xerxes goes home.", V_ATT,
         [(B, 23.55, 37.95, "Salamis"), ATH]),
    stop(-478.35, "He leaves an army behind. In 479 BC, at Plataea, Greeks from 31 cities, led by Sparta, destroy it. At about the same time others burn the last Persian ships, across the sea at Mycale.", V_GR,
         [(B, 23.27, 38.22, "Plataea"), (B, 27.15, 37.67, "Mycale"), ATH, SPA]),
    stop(-448.5, "Athens leads the war for 30 more years, and the cities of Asia are free. Then its league turns into an empire of its own. That will bring the next war: with Sparta.", V_ALL,
         [ATH, SPA, MIL]),
]
BRIEFS = """
The Greeks of Asia rise
Miletus is destroyed
Marathon
Xerxes crosses over
Thermopylae
Athens burns
Salamis
Plataea and Mycale
Athens in the lead
"""
MOMENTS = [s["y"] for s in STOPS]
GOLD, BLUE = "#ffe2a8", "#c3d3f2"
ROUTES = {
    "ath": ship(BLUE, (24.2, 37.8), (25.6, 37.6), (26.9, 37.75), at=-498.4), "mar": ship(GOLD, (26.9, 37.3), (25.6, 37.3), (24.75, 37.9), (24.15, 38.12), at=-489.3),
    "xer": arrow(GOLD, (28.0, 38.5), (27.2, 39.1), (27.0, 39.65), (26.45, 40.1), (26.45, 40.3), (26.8, 40.6), (26.3, 40.9), (25.0, 41.0), (23.95, 40.85), (23.7, 40.5), (22.95, 40.65), (22.5, 40.5), (22.45, 40.1), (22.4, 39.7), land=(4, 5), at=-479.6), "flt": ship(GOLD, (26.0, 40.0), (24.6, 39.8), (23.5, 39.5), at=-479.6),
    "the": arrow(GOLD, (22.35, 39.5), (22.3, 39.0), (22.48, 38.84), at=-479.35), "bur": arrow(GOLD, (22.75, 38.6), (23.2, 38.35), (23.66, 38.06), at=-479.3), "sal": ship(GOLD, (24.0, 37.6), (23.8, 37.75), (23.63, 37.89), at=-479.25),
    "pla": arrow(BLUE, (22.5, 37.4), (22.95, 37.9), (23.24, 38.12), at=-478.35), "myc": ship(BLUE, (25.3, 37.4), (26.2, 37.5), (27.0, 37.63), at=-478.35),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.012, tiny=0.004)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if y < -478], -478.2), pairs=("pg",), least=0.2, tol=0.01, slim=0.004, within=lambda t: tlkit.box(25, 36, 30, 40.7) if t < -493 else tlkit.box(21, 37.5, 24.2, 39.2) if -479.8 < t else shapely.Polygon())
