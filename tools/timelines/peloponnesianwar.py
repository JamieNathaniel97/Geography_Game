"""The Peloponnesian War, 431–404 BC (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines, year by year.

Shapes: the app's map, divided by hand between the two leagues, from the maps of the war's histories; approximate. Hundreds of small cities chose their own sides, and some changed them often.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Peloponnesian War", "Plague of Athens" (75,000 to 100,000 dead, about a quarter of the people), "Battle of Sphacteria" (425 BC), "Battle of Amphipolis" (422 BC), "Peace of Nicias" (421 BC), "Siege of Melos" (416 BC), "Sicilian Expedition" (415 to 413 BC; 200 ships lost), "Battle of Aegospotami" (405 BC),
"Thirty Tyrants". The war is known above all from Thucydides, an Athenian general who was in it.
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, cut, ship, soft, spans, spot, stop

TITLE = "Athens against Sparta, 431–404 BC"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "peloponnesian"
MIN, MAX = -431, -402
CREDIT = "Borders: the app's world map (Natural Earth), divided by hand; approximate."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = {"Sphacteria", "Amphipolis", "Syracuse", "Aegospotami", "Melos", "Athens"}

W = War(a={"n": "Athens and its empire", "by": "Athens", "short": "Athens and its empire", "col": "#4a78c8", "taken": False, "note": "A democracy, for its male citizens, and the greatest sea power. Some 150 or more cities paid it for protection, and weren't allowed to leave."},
        s={"n": "Sparta and its allies", "by": "Sparta", "col": "#c0564c", "taken": False, "note": "The best army in Greece. All its citizens were soldiers; the helots, whom they had enslaved, did the farming. Corinth and Thebes were on its side."},
        others={"n": {"n": "Others, or neutral", "short": "Others, or neutral", "col": "#9aa58a"}, "p": {"n": "Persian Empire", "col": "#c98f3f", "note": "It paid for Sparta's fleet from 412 BC, to get the Greek cities of Asia back."}})
HOLDERS = W.HOLDERS
P = shapely.Polygon
PELO = P([(21.0, 36.0), (20.9, 37.95), (21.5, 38.2), (22.4, 38.2), (22.95, 38.02), (23.1, 37.9), (23.2, 37.75), (23.0, 36.0)])
ARGO = P([(22.4, 37.75), (22.85, 37.8), (23.0, 37.45), (22.6, 37.35)])
ACHA = P([(21.3, 38.4), (21.7, 38.0), (22.4, 37.98), (22.6, 38.2), (22, 38.4)])
MEGB = P([(22.95, 37.92), (23.35, 37.95), (23.5, 38.1), (23.75, 38.33), (23.6, 38.45), (23.0, 38.62), (22.3, 38.75), (22.1, 38.4), (22.6, 38.2), (23.05, 38.13)])
ATT = P([(23.35, 37.95), (23.5, 38.1), (23.75, 38.33), (24.15, 38.35), (24.2, 37.5), (23.3, 37.6)])
EUB = P([(22.8, 39.08), (23.4, 39.1), (24.75, 38.3), (24.7, 37.8), (24.1, 38.25), (23.65, 38.4), (23.3, 38.62)])
ISL = P([(24.2, 38.2), (25.0, 39.5), (25.0, 40.9), (27.4, 41.0), (29.0, 41.1), (29.1, 40.3), (27.5, 40.0), (27.1, 39.2), (27.3, 38.4), (27.9, 37.4), (28.5, 36.3), (27.5, 35.6), (25.3, 36.2), (24.7, 36.6), (24.1, 37.3)])
CHAL = P([(22.9, 40.45), (23.2, 40.6), (24.2, 40.95), (26, 41.0), (26, 40.4), (24.5, 39.8), (23.2, 39.85)])
MELOS = P([(24.2, 36.6), (24.65, 36.6), (24.65, 36.85), (24.2, 36.85)])
DECE = spot(23.8, 38.12, 0.13, 0.8)
IONW = P([(25.9, 38.65), (27.4, 38.65), (28.0, 37.3), (28.6, 36.2), (27.3, 35.6), (26.7, 36.9), (25.8, 38.1)])
ACAR = P([(20.6, 39.1), (21.6, 39.1), (21.5, 38.3), (20.9, 38.2), (20.4, 38.0)])
CORF = P([(19.5, 39.9), (20.2, 39.9), (20.2, 39.3), (19.6, 39.4)])


@functools.cache
def war():
    U = tlkit.union
    gr = c("GRC")
    asia = both(c("TUR"), tlkit.box(25.5, 35.8, 34, 42))
    sic = both(c("ITA"), tlkit.box(12.3, 36.4, 15.75, 38.4))
    W.home("n", U(both(gr, tlkit.box(19, 34.7, 27, 42)), both(c("TUR"), tlkit.box(25.5, 40.3, 29.2, 42)), both(c("BGR", "MKD", "ALB"), tlkit.box(19, 40, 29, 42)), sic))
    W.other("p", cut(asia, tlkit.box(25.5, 40.62, 29.05, 42)))
    lea = both(U(gr, c("TUR")), U(EUB, ISL, CHAL, ATT, ACAR, CORF))
    W.home("a", lea)
    W.home("s", both(gr, U(cut(PELO, ARGO, ACHA), MEGB, both(P([(20.55, 38.55), (20.85, 38.55), (20.85, 38.9), (20.55, 38.9)]), tlkit.box(20, 38, 21, 39)))))
    W.home("s", both(sic, P([(14.3, 36.5), (14.5, 37.2), (14.95, 37.45), (15.5, 37.4), (15.5, 36.5)])))
    W.home("n", both(gr, MELOS), None, -415.1)
    W.home("a", both(gr, MELOS), -415.1, -404.2)
    W.take("s", both(gr, P([(23.35, 38.02), (23.55, 38.02), (23.62, 38.12), (23.9, 38.12), (24.0, 38.3), (23.75, 38.33), (23.45, 38.2)])), -430.8, -429.6)
    W.take("a", both(gr, spot(21.7, 36.93, 0.09, 0.9)), -424.7, -408.8)
    W.take("a", both(gr, P([(22.8, 36.0), (23.2, 36.0), (23.2, 36.4), (22.8, 36.4)])), -423.8, -404.2)
    W.take("s", both(gr, P([(23.6, 40.65), (24.05, 40.65), (24.05, 41.0), (23.6, 41.0)])), -423.6, None)
    W.take("a", both(sic, spot(15.22, 37.02, 0.09, 0.9)), -413.6, -412.4)
    W.take("s", both(gr, DECE), -412.6, None)
    W.take("s", both(U(gr, c("TUR")), IONW), -411.6, -404.35)
    W.take("a", both(gr, P([(26.55, 37.6), (27.1, 37.6), (27.1, 37.85), (26.55, 37.85)])), -411.6, -404.2)
    W.take("s", both(U(gr, c("TUR")), U(ISL, CHAL, EUB)), -404.35, None)
    W.take("s", both(gr, ATT), -403.7, None)
    W.home("n", both(gr, U(ACAR, CORF)), -403.7)
    return W


V = tlkit.view
V_ALL, V_MID, V_ATT, V_SW, V_SIC, V_MEL, V_HEL = V(19.4, 35.4, 29.4, 41.4), V(20.6, 36.2, 24.9, 39.4), V(22.4, 37.3, 24.6, 38.7), V(20.7, 35.85, 24.4, 38.5), V(12.4, 35.6, 24.8, 40.2), V(22.4, 35.9, 26.4, 38.8), V(22.6, 37.4, 28.6, 41.4)
B = "battle"
ATH, SPA, COR = ("city", 23.73, 37.98, "Athens"), ("city", 22.43, 37.08, "Sparta"), ("city", 22.88, 37.91, "Corinth")
STOPS = [
    stop(-430.6, "Athens rules the sea, Sparta's army is the best on land, and each fears the other. In 431 BC it's war. Sparta burns the fields round Athens. The people crowd in behind its long walls.", V_ALL,
         [ATH, SPA, COR]),
    stop(-429.5, "In the packed city a plague breaks out, in 430 BC. It kills up to 100,000 people, about one in four. Pericles, who has led Athens for years, is one of them.", V_ATT,
         [("city", 23.73, 37.98, "Athens"), COR]),
    stop(-424.4, "In 425 BC Athens traps Spartan soldiers on the island of Sphacteria. 292 men give themselves up, 120 of them full citizens. Greece can't believe it: Spartans were supposed to die first.", V_SW,
         [(B, 21.67, 36.93, "Sphacteria"), SPA]),
    stop(-420.8, "Sparta takes Amphipolis, in the north, with the silver mines near it. Both sides have lost their keenest generals there, and in 421 BC they make peace. It doesn't last.", V_HEL,
         [("city", 23.84, 40.82, "Amphipolis"), ATH]),
    stop(-415.2, "The small island of Melos wants to stay neutral. In 416 BC Athens takes it, kills the men, and sells the women and children. The strong, it says, do what they can.", V_MEL,
         [("city", 24.42, 36.74, "Melos"), ATH]),
    stop(-412.45, "Then it reaches for Sicily. Two years later its whole great fleet lies trapped in the harbour of Syracuse. Some 200 ships and tens of thousands of men are lost, by 413 BC.", V_SIC,
         [(B, 15.28, 37.06, "Syracuse"), ATH]),
    stop(-411.4, "Now Persia pays for a Spartan fleet, and in 412 BC many of Athens's subject cities break away. A Spartan fort at Decelea cuts the city off from its farms and silver.", V_ALL,
         [("city", 23.8, 38.12, "Decelea"), ("city", 27.28, 37.53, "Miletus"), SPA]),
    stop(-404.3, "Athens lives on grain from the Black Sea. In 405 BC the Spartan Lysander catches its last fleet on a beach at Aegospotami, and takes some 170 ships.", V_HEL,
         [(B, 26.55, 40.25, "Aegospotami"), ATH]),
    stop(-403.6, "Starving, Athens gives up in 404 BC. Its walls are pulled down, to the music of flutes. But the war has worn out all of Greece, and 70 years later Macedon will rule it.", V_ALL,
         [ATH, SPA]),
]
OFF_FRONT |= {"Decelea"}
BRIEFS = """
Land against sea
The plague
Spartans surrender
A short peace
Melos
Disaster in Sicily
Persia's gold
The last fleet
The walls come down
"""
MOMENTS = [s["y"] for s in STOPS]
BLUE, RED = "#c3d3f2", "#ffc4b8"
ROUTES = {
    "in": arrow(RED, (22.6, 37.4), (22.95, 37.9), (23.45, 38.07), at=-430.6), "sp": ship(BLUE, (23.6, 37.6), (23.4, 36.2), (22.0, 36.25), (21.55, 36.8), at=-424.4), "me": ship(BLUE, (23.75, 37.6), (24.0, 37.2), (24.3, 36.88), at=-415.2),
    "si": ship(BLUE, (23.4, 37.5), (22.4, 35.95), (20.2, 38.0), (17.2, 38.4), (15.6, 37.2), at=-412.45), "ly": ship(RED, (26.2, 39.3), (25.9, 39.9), (26.45, 40.15), at=-404.3),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.01, tiny=0.003)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if y < -403.7], -403.7), pairs=("as",), least=0.15, tol=0.01, slim=0.004, within=tlkit.box(23.2, 37.8, 24.2, 38.37))
