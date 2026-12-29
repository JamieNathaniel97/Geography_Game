"""The Iran–Iraq War, 1980–1988 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: Iran and Iraq on the world map. What each army held of the other's land is by hand, from the towns the line ran by at each date: a strip seldom more than some 40 km wide, except in Khuzestan in 1980, so it's approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Iran–Iraq War" (around 500,000 dead, not counting the Anfal campaign), "Iranian Revolution", "Second Battle of Khorramshahr" (24 May 1982), "Operation Ramadan"
(13 July 1982), "First Battle of al-Faw" (9 February 1986), "Siege of Basra" (January 1987), "Tanker war", "Halabja massacre" (16 March 1988; 3,200 to 5,000 dead), "Second Battle of al-Faw" (17 April 1988, 35 hours), "Anfal campaign", "United Nations Security Council Resolution 598" (in force 20 August 1988).
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, soft, spans, spot, stop, zone

TITLE = "The Iran–Iraq War, 1980–1988"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "iran-iraq"
MIN, MAX = 1980, 1989
CREDIT = "Borders: the app's world map (Natural Earth); front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "The front lines are approximate."
OFF_FRONT = set()

W = War(a={"n": "Iran", "col": "#4f9a6a", "note": "The Islamic Republic, under Ruhollah Khomeini since the revolution of 1979. Its army fought beside the Revolutionary Guards and volunteers, the Basij."},
        b={"n": "Iraq", "col": "#c2793f", "note": "Ruled by Saddam Hussein. Kuwait and Saudi Arabia lent it money; the Soviet Union and France sold it most of its weapons; from 1982 the United States helped it as well."})
HOLDERS = W.HOLDERS
P = shapely.Polygon

IQ80 = [(45.3, 34.9), (45.75, 34.62), (46.05, 34.3), (45.95, 33.9), (46.25, 33.5), (46.55, 33.05), (47.2, 32.78), (47.75, 32.4), (48.1, 32.0), (48.0, 31.68), (48.3, 31.4), (48.55, 31.12), (48.5, 30.8), (48.62, 30.55), (48.5, 30.42), (48.25, 30.4)]
IQ82 = [(45.3, 34.9), (45.7, 34.55), (45.85, 34.25), (45.75, 33.95), (45.95, 33.6), (46.2, 33.25), (46.1, 33.05)]
BACK = [(44.6, 30.4), (44.6, 34.9)]
EAST = spot(48.02, 30.72, 0.22, 1.2)
MAJNOON = spot(47.7, 31.17, 0.32, 0.75)
FAW = P([(48.2, 30.22), (48.15, 30.0), (48.35, 29.75), (48.9, 29.8), (48.7, 30.2), (48.45, 30.3)])
SHAL = spot(48.03, 30.58, 0.2, 0.9)
NORTH83 = [P([(44.7, 36.85), (44.75, 36.55), (45.1, 36.45), (45.2, 36.9)]), P([(45.75, 35.85), (45.7, 35.55), (46.2, 35.45), (46.3, 35.85)])]
HAL = P([(45.75, 35.5), (45.75, 35.2), (45.85, 35.0), (46.3, 34.95), (46.4, 35.5)])


@functools.cache
def war():
    ir, iq = c("IRN"), c("IRQ")
    W.home("a", ir)
    W.home("b", iq)
    U = tlkit.union
    W.take("b", both(ir, zone(IQ80, *BACK)), 1980.73, 1982.36)
    W.take("b", both(ir, zone(IQ82, *BACK)), 1982.36, 1988.3)
    for g, a, b in ((EAST, 1982.53, 1984.1), (U(MAJNOON, *NORTH83), 1984.1, 1988.2), (FAW, 1986.11, 1988.29), (SHAL, 1987.02, 1988.4), (U(MAJNOON, *NORTH83, HAL), 1988.2, 1988.5)):
        W.take("a", both(iq, soft(g, 0.03)), a, b)
    return W


V = tlkit.view
V_ALL, V_S, V_FAW = V(41.5, 27.8, 53.5, 38.4), V(45.0, 29.2, 50.2, 33.4), V(46.6, 29.2, 49.6, 31.8)
B = "battle"
BAG, TEH, BAS, ABA = ("capital", 44.37, 33.31, "Baghdad"), ("capital", 51.42, 35.69, "Tehran"), ("city", 47.81, 30.51, "Basra"), ("city", 48.3, 30.35, "Abadan")
STOPS = [
    stop(1980.6, "In 1979 a revolution makes Iran an Islamic republic, which calls on Iraq's people to rise too. Saddam Hussein, Iraq's ruler, fears that, and sees Iran's army in disorder.", V_ALL,
         [TEH, BAG, ("flag", 44.6, 31.3, "iq-1963"), ("flag", 51.3, 33.0, "ir")]),
    stop(1980.85, "On 22 September 1980 Iraq invades, for the border river and the oil lands beside it. It takes the port of Khorramshahr after weeks of street fighting, and gets stuck.", V_S,
         [(B, 48.17, 30.44, "Khorramshahr"), ABA, ("city", 48.68, 31.32, "Ahvaz"), BAS]),
    stop(1982.39, "Iran strikes back. Volunteers, some of them children, run at the guns in waves, ahead of the army. On 24 May 1982 Khorramshahr is Iran's again.", V_S,
         [(B, 48.17, 30.44, "Khorramshahr"), ("city", 48.68, 31.32, "Ahvaz"), BAS]),
    stop(1982.55, "Saddam offers peace. Khomeini, Iran's leader, refuses, and in July 1982 sends his army into Iraq, towards Basra. It's stopped at once, but the war goes on for six more years.", V_FAW,
         [(B, 47.9, 30.6, "Basra")]),
    stop(1984.2, "Both armies sit in trenches, along a front of over 1,000 km. Iraq uses poison gas, again and again, against Iran's soldiers. The world says little. Each side attacks the other's oil tankers.", V_ALL,
         [(B, 47.6, 31.1, "Majnoon"), BAG, TEH, ("city", 50.32, 29.23, "Kharg")]),
    stop(1986.15, "In February 1986 Iran's soldiers cross the river at night, in the rain, and take al-Faw. Now Iraq is all but cut off from the sea.", V_FAW,
         [(B, 48.47, 29.98, "al-Faw"), BAS]),
    stop(1987.08, "In January 1987 Iran makes its greatest attack on Basra. It fails, and tens of thousands of its men are killed or wounded. Both sides fire missiles at each other's cities.", V_FAW,
         [(B, 48.0, 30.52, "Basra")]),
    stop(1988.21, "On 16 March 1988 Iraqi aircraft drop poison gas on Halabja, a town of Iraq's own Kurds, just taken by Iran and Kurdish rebels. It kills between 3,200 and 5,000 people.", V(43.2, 33.4, 48.0, 37.4),
         [("city", 45.99, 35.18, "Halabja"), ("city", 45.44, 35.56, "Sulaymaniyah")]),
    stop(1988.3, "In April 1988 Iraq takes al-Faw back in 35 hours, with gas and tanks. In the next weeks it wins back almost everything. Iran has no strength left.", V_FAW,
         [(B, 48.47, 29.98, "al-Faw"), BAS]),
    stop(1988.65, "On 20 August 1988 the guns stop. The border is where it was. Around 500,000 people are dead. Two years later Saddam invades Kuwait.", V_ALL,
         [TEH, BAG, ("capital", 47.98, 29.37, "Kuwait City")]),
]
BRIEFS = """
Two neighbours fall out
Iraq invades
Iran takes Khorramshahr back
Now Iran invades Iraq
Trenches, gas and tankers
Iran takes al-Faw
The battle for Basra
Poison gas on Halabja
Iraq takes it all back
The border is where it was
"""
MOMENTS = [s["y"] for s in STOPS]
SAND, GREEN = "#ffd9b0", "#c4f2d2"
ROUTES = {
    "kh": arrow(SAND, (47.7, 30.75), (47.95, 30.62), (48.12, 30.5), at=1980.85), "ah": arrow(SAND, (47.3, 31.6), (47.8, 31.5), (48.3, 31.45), at=1980.85), "de": arrow(SAND, (46.7, 32.5), (47.1, 32.55), (47.6, 32.42), at=1980.85),
    "ba": arrow(GREEN, (48.75, 31.1), (48.55, 30.85), (48.25, 30.52), at=1982.39), "ra": arrow(GREEN, (48.35, 30.75), (48.15, 30.7), (47.95, 30.63), at=1982.55),
    "maj": arrow(GREEN, (48.6, 31.5), (48.2, 31.3), (47.7, 31.13), at=1984.2), "faw": arrow(GREEN, (48.85, 30.25), (48.7, 30.15), (48.52, 30.03), at=1986.15),
    "k5": arrow(GREEN, (48.5, 30.75), (48.3, 30.62), (48.07, 30.55), at=1987.08), "hal": arrow(GREEN, (46.6, 35.3), (46.3, 35.25), (46.06, 35.2), at=1988.21), "iq": arrow(SAND, (47.95, 30.25), (48.15, 30.15), (48.38, 30.02), at=1988.3),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.008)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if 1980.7 < y < 1988.6], 1988.6), least=0.3, tol=0.01, slim=0.008)
