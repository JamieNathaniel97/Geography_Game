"""The Soviet–Afghan War, 1979–1989 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map. It had no front line: the Soviet army and Kabul's government held the towns
and the main roads, the mujahideen the land between.

Shapes: Afghanistan on the world map; the towns, roads and valleys that Kabul held are drawn round the ring road by hand, very rough. The Soviet Union is Cliopatria's.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Soviet–Afghan War" (1 to 3 million Afghans dead by the article; other counts from 562,000; some 115,000 Soviet troops by the mid-1980s; almost 15,000 Soviet dead), "Saur Revolution" (April 1978), "Operation Storm-333" (27 December 1979), "Panjshir offensives (Soviet–Afghan War)"
(nine of them, 1980 to 1985), "Afghan refugees" (over 6 million by some estimates), "Operation Cyclone", "Soviet withdrawal from Afghanistan" (15 May 1988 to 15 February 1989), "Afghan Civil War (1989–1992)", "Fall of Kabul (1996)".
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, clio, soft, stop

TITLE = "The Soviet–Afghan War, 1979–1989"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "soviet-afghan"
MIN, MAX = 1979, 1993
CREDIT = "Borders: the app's world map (Natural Earth) and Cliopatria (CC BY 4.0); who held what by hand, very approximate. Flags: Wikimedia Commons."
NOTE = "Who held what is very approximate: the war had no front line."

W = War(
    a={"n": "Afghanistan's Communist government and the Soviet army", "short": "The government and the Soviets", "col": "#c0504a", "taken": False, "note": "The People's Democratic Party of Afghanistan, in power from 1978 to 1992, and the Soviet army, which kept it there from 1979 to 1989."},
    b={"n": "The mujahideen", "short": "Mujahideen", "col": "#4f9a6a", "taken": False, "note": "“Those who fight for the faith”: many separate groups of Afghans, armed by Pakistan, the United States, Saudi Arabia, China and Iran, and often at odds with each other."},
    others={"s": {"n": "The Soviet Union", "short": "Soviet Union", "col": "#8a4a5a"}})
HOLDERS = W.HOLDERS
RING = [(69.17, 34.53), (69.1, 35.0), (69.0, 35.35), (68.7, 35.95), (68.0, 36.25), (67.1, 36.71), (66.0, 36.7), (65.2, 36.2), (64.78, 35.93)]
SOUTH = [(69.17, 34.53), (68.75, 34.0), (68.42, 33.55), (67.4, 32.45), (66.9, 32.1), (65.7, 31.62), (64.6, 31.8), (63.5, 32.1), (62.3, 33.2), (62.2, 34.35), (62.25, 35.25)]
EAST, NORTH, KUNDUZ = [(69.17, 34.53), (69.9, 34.4), (70.45, 34.43), (71.05, 34.2)], [(67.1, 36.71), (67.4, 37.1), (67.35, 37.3)], [(68.7, 35.95), (68.87, 36.73), (68.7, 37.2)]
L = lambda p, r: shapely.LineString(p).buffer(r)


@functools.cache
def war():
    af = c("AFG")
    su = tlkit.polygonal(clio(1985, 1494).intersection(tlkit.box(44, 34, 90, 56)).difference(af))
    W.other("s", su, None, 1991.9)
    W.home("b", af)
    U = tlkit.union
    r1 = U(L(RING, .32), L(SOUTH, .26), L(EAST, .24), L(NORTH, .25), L(KUNDUZ, .25), shapely.Point(65.7, 31.6).buffer(.4), shapely.Point(62.2, 34.3).buffer(.45), shapely.Point(69.17, 34.5).buffer(.45))
    r0 = soft(U(r1, L(RING, .9), L(SOUTH, .6), L(EAST, .5)), .3)
    r2 = U(L(RING, .3), L(KUNDUZ, .15), L(NORTH, .25), shapely.Point(65.7, 31.6).buffer(.3), shapely.Point(62.2, 34.3).buffer(.4), shapely.Point(70.45, 34.4).buffer(.2), shapely.Point(68.42, 33.55).buffer(.15), shapely.Point(69.22, 33.6).buffer(.15), L(SOUTH[8:], .2), shapely.Point(69.17, 34.5).buffer(.4))
    for g, a, b in ((r0, None, 1981.0), (r1, 1981.0, 1988.7), (r2, 1988.7, 1992.32)):
        W.take("a", both(af, g), a, b)
    return W


V = tlkit.view
V_ALL, V_E = V(59.2, 28.6, 75.6, 39.4), V(67.4, 32.6, 73.0, 37.4)
B = "battle"
KAB = ("capital", 69.17, 34.53, "Kabul")
STOPS = [
    stop(1979.98, "In 1978 Communists seize power in Kabul, and kill thousands; much of the country rises. At the end of December 1979 the Soviet army comes in, kills the president, and puts in another.", V_ALL,
         [(B, 69.17, 34.53, "Kabul"), ("city", 67.27, 37.22, "Termez"), ("city", 62.2, 34.35, "Herat"), ("flag", 63.4, 38.4, "su"), ("flag", 65.4, 32.6, "af-1978")]),
    stop(1981.5, "Some 100,000 Soviet soldiers hold the towns and the main roads. In the mountains and villages are the mujahideen, “those who fight for the faith”. There's no front line.", V_ALL,
         [KAB, ("city", 65.71, 31.61, "Kandahar"), ("city", 62.2, 34.35, "Herat"), ("city", 67.11, 36.71, "Mazar-i-Sharif")]),
    stop(1982.5, "From the Panjshir valley Ahmad Shah Massoud's men attack the Soviets' road to Kabul. Nine times the Soviets drive them out of it. Each time, they come back.", V_E,
         [(B, 69.55, 35.3, "Panjshir"), KAB, ("city", 69.05, 35.32, "Salang Pass")]),
    stop(1984.5, "Soviet aircraft bomb villages, fields and canals, so that nobody can feed the fighters. By the end of the war some 5 million people, about one Afghan in three, have fled the country.", V_ALL,
         [KAB, ("city", 71.52, 34.01, "Peshawar"), ("city", 67.0, 30.18, "Quetta"), ("city", 59.6, 36.3, "Mashhad")]),
    stop(1986.8, "The United States, Saudi Arabia and China send weapons, through Pakistan. From September 1986 American Stinger missiles, fired from the shoulder, bring down Soviet helicopters.", V_E,
         [KAB, ("city", 71.52, 34.01, "Peshawar"), ("city", 70.45, 34.43, "Jalalabad")]),
    stop(1988.75, "The Soviet leader, Mikhail Gorbachev, calls the war a “bleeding wound”. In 1988 a peace is signed in Geneva, and on 15 May the Soviet army starts to go home.", V_ALL,
         [KAB, ("city", 67.27, 37.22, "Termez"), ("city", 62.25, 35.25, "Torghundi")]),
    stop(1989.13, "On 15 February 1989 the last column crosses the bridge at Termez. Almost 15,000 Soviet soldiers have died, and perhaps more than a million Afghans; no one counted them.", V_ALL,
         [("city", 67.27, 37.22, "Termez"), KAB]),
    stop(1992.35, "Afghanistan has no peace. In April 1992 the government in Kabul falls, and the mujahideen fight each other for the city. In 1996 the Taliban take it.", V_ALL,
         [(B, 69.17, 34.53, "Kabul")]),
]
OFF_FRONT = {m[3] for s in STOPS for m in s["m"] if m[0] == B}
BRIEFS = """
The Soviet army comes in
Towns and roads, hills and villages
The Panjshir valley
Millions flee
Weapons from abroad
The Soviets start to leave
The last soldier goes home
The war goes on
"""
MOMENTS = [s["y"] for s in STOPS]
RED, GREEN, SAND = "#ffc4b8", "#c4f2d2", "#ffe3a3"
ROUTES = {
    "in1": arrow(RED, (67.2, 37.9), (68.2, 36.5), (69.1, 34.85), at=1979.98), "in2": arrow(RED, (62.3, 36.2), (62.3, 35.2), (62.2, 34.55), at=1979.98),
    "pan": arrow(RED, (69.2, 34.9), (69.3, 35.08), (69.48, 35.24), at=1982.5),
    "pk1": arrow(SAND, (69.9, 34.3), (70.6, 34.25), (71.35, 34.03), at=1984.5, name="People fleeing"), "pk2": arrow(SAND, (66.0, 31.4), (66.5, 30.9), (66.92, 30.32), at=1984.5), "ir": arrow(SAND, (62.0, 34.5), (61.1, 35.3), (59.9, 36.1), at=1984.5),
    "st1": arrow(GREEN, (71.4, 34.1), (70.9, 34.45), (70.3, 34.75), at=1986.8, name="Weapons from Pakistan"), "st2": arrow(GREEN, (70.6, 33.5), (70.0, 33.75), (69.35, 33.95), at=1986.8),
    "out1": arrow(RED, (68.9, 35.6), (67.9, 36.5), (67.35, 37.35), at=1988.75), "out2": arrow(RED, (62.2, 34.6), (62.3, 35.2), (62.3, 35.9), at=1988.75),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.015)
