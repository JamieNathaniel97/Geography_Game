"""The Falklands War, 1982 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: Argentina, the Falkland Islands and South Georgia on the world map. The British lines on East Falkland are by hand, from the places each army stood at on its date.
The islands are a British territory that Argentina claims (as the Islas Malvinas): the story says so and takes no side.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Falklands War" (2 April to 14 June 1982, 74 days; 649 Argentine and 255 British servicemen and 3 islanders dead; a task force of 127 ships), "ARA General Belgrano" (2 May, 323 dead), "HMS Sheffield (D80)" (hit on 4 May, 20 dead), "Battle of San Carlos (1982)", "Battle of
Goose Green" (28 to 29 May), "Argentine surrender in the Falklands War", "Falkland Islands" and "2013 Falkland Islands sovereignty referendum" (99.8% to stay a British territory), "1983 Argentine general election" (30 October 1983).
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, cut, ship, spans, stop, zone

TITLE = "The Falklands War, 1982"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "falklands"
MIN, MAX = 1982, 1983
CREDIT = "Borders: the app's world map (Natural Earth); front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "The front lines are approximate."
OFF_FRONT = {"General Belgrano", "HMS Sheffield", "Grytviken", "Stanley"}

W = War(a={"n": "United Kingdom", "by": "the United Kingdom", "col": "#4a78c8", "note": "Has ruled the islands since 1833, and says that the islanders must choose their own future."},
        b={"n": "Argentina", "col": "#d3a24a", "note": "Calls the islands the Islas Malvinas. It says that it inherited them from Spain, and that Britain threw its people out in 1833; it claims them to this day."})
HOLDERS = W.HOLDERS
P = shapely.Polygon

BEACH = [(-59.25, -51.35), (-58.95, -51.42), (-58.88, -51.55), (-58.95, -51.66), (-59.25, -51.7)]
JUNE = [(-58.4, -51.25), (-58.18, -51.45), (-58.1, -51.6), (-58.14, -51.72), (-58.2, -51.85), (-58.2, -52.2)]
END = [(-58.2, -51.4), (-58.0, -51.55), (-57.97, -51.66), (-57.98, -51.72), (-58.05, -51.9)]


@functools.cache
def war():
    fk = tlkit._world("50m")["T-238"]
    sg = tlkit._world("50m")["T-239"]
    W.home("a", tlkit.union(fk, sg))
    W.home("b", c("ARG"))
    east = tlkit.union(*[g for g in fk.geoms if g.representative_point().x > -59.35])  # (East Falkland, and the small islands by it)
    W.take("b", fk, 1982.25, 1982.5)
    W.take("b", sg, 1982.255, 1982.313)
    W.take("a", both(east, zone(BEACH, (-59.6, -51.75), (-59.6, -51.3))), 1982.385, 1982.4)
    goose = P([(-59.3, -51.3), (-58.75, -51.35), (-58.55, -51.55), (-58.6, -51.8), (-58.75, -51.95), (-59.2, -51.95), (-59.5, -51.6)])
    W.take("a", both(east, goose), 1982.4, 1982.43)
    W.take("a", both(east, zone(JUNE, (-60.0, -52.6), (-60.0, -51.0))), 1982.43, 1982.45)
    W.take("a", fk, 1982.45)
    return W


V = tlkit.view
V_SEA, V_FAR, V_FK, V_EAST = V(-72, -58, -52, -45), V(-70, -58.5, -32, -40), V(-61.6, -52.7, -57.2, -50.7), V(-59.7, -52.35, -57.5, -51.2)
B = "battle"
STAN = ("capital", -57.86, -51.7, "Stanley")
STOPS = [
    stop(1982.253, "Britain has ruled the Falkland Islands since 1833. Argentina claims them, as the Malvinas. Its ruling generals need a success: on 2 April 1982 their troops land, and take the islands.", V_SEA,
         [(B, -57.86, -51.7, "Stanley"), ("flag", -69.2, -48.4, "ar-1861"), ("flag", -55.0, -50.4, "uk")]),
    stop(1982.32, "The next day they take South Georgia too. Britain sends 127 ships, 13,000 km from home. On 25 April its marines win back South Georgia.", V_FAR,
         [(B, -36.5, -54.28, "Grytviken")]),
    stop(1982.345, "On 2 May a British submarine sinks the cruiser General Belgrano: 323 men die. Two days later an Argentine missile hits HMS Sheffield, and 20 men die. Talks about a peace come to nothing.", V_SEA,
         [(B, -61.4, -55.4, "General Belgrano"), (B, -56.9, -53.1, "HMS Sheffield")]),
    stop(1982.392, "On 21 May British troops land at San Carlos. Argentine pilots fly in low over the hills, under the radar, and in five days sink four ships.", V_FK,
         [(B, -59.05, -51.55, "San Carlos"), STAN]),
    stop(1982.41, "On 28 and 29 May paratroopers take Goose Green, where 114 islanders have been locked in the village hall for a month. Then the army walks across the island, with its loads on its back.", V_EAST,
         [(B, -58.97, -51.83, "Goose Green"), STAN]),
    stop(1982.447, "From 11 to 14 June the British take the hills round Stanley, by night, often hand to hand. On 14 June 1982 Argentina's soldiers on the islands surrender.", V_EAST,
         [(B, -58.03, -51.67, "Mount Longdon"), STAN]),
    stop(1982.6, "649 Argentines, 255 British and 3 islanders have died in 74 days. In 1983 Argentina votes, and is a democracy again. It still claims the islands. Their people voted in 2013 to stay British.", V_SEA,
         [STAN, ("capital", -58.38, -34.6, "Buenos Aires")]),
]
STOPS[-1]["v"] = V(-76, -57, -50, -30)
BRIEFS = """
Argentina takes the islands
Britain sends its fleet
The Belgrano and the Sheffield
The landing at San Carlos
Goose Green, and the long walk
The hills round Stanley
What came after
"""
MOMENTS = [s["y"] for s in STOPS]
BLUE, SAND = "#bcd0ff", "#ffe0a8"
ROUTES = {
    "inv": ship(SAND, (-63.5, -45.5), (-58.5, -49.0), (-57.6, -51.4), at=1982.253),
    "sg": ship(BLUE, (-33.5, -44), (-35.0, -49.0), (-36.3, -53.9), at=1982.32), "fleet": ship(BLUE, (-34, -41), (-44.0, -46.5), (-54.0, -51.2), at=1982.32),
    "land": ship(BLUE, (-57.6, -50.85), (-59.0, -51.05), (-59.2, -51.42), at=1982.392), "air": arrow(SAND, (-61.5, -51.9), (-60.3, -51.75), (-59.25, -51.58), at=1982.392),
    "goose": arrow(BLUE, (-59.0, -51.58), (-58.98, -51.68), (-58.98, -51.79), at=1982.41), "yomp": arrow(BLUE, (-58.9, -51.5), (-58.6, -51.52), (-58.25, -51.6), at=1982.41),
    "hill": arrow(BLUE, (-58.35, -51.6), (-58.2, -51.63), (-58.08, -51.66), at=1982.447),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.004, tiny=0.0005)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if 1982.39 < y < 1982.45], 1982.45), least=0.08, tol=0.004, slim=0.004, within=tlkit.box(-59.55, -52.5, -57.5, -51.2))
