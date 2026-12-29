"""The Gulf War, 1990–1991 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: Iraq, Kuwait and Saudi Arabia on the world map. The coalition's lines of 24 to 28 February 1991, and the parts of Iraq that rose in March, are by hand, approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Gulf War" (42 countries; 956,600 coalition troops, 73% of them American; over 100,000 sorties; 88 Scud missiles; a ground war of 100 hours; 379 coalition dead in the article's text, 358 in another place; 292 is the American dead alone (US Defense Department); 20,000 to 50,000 Iraqi soldiers dead by most estimates and some 3,664 civilians), "Invasion of Kuwait",
"Battle of 73 Easting" (26 February 1991), "Highway of Death" (26 to 27 February), "Kuwaiti oil fires" (605 to 732 wells; the last one out on 6 November 1991), "1991 Iraqi uprisings", "Iraqi no-fly zones conflict", "2003 invasion of Iraq".
"""
import functools

import shapely

import tlkit
from warstory import War, arrow, both, c, cut, soft, spans, stop, zone

TITLE = "The Gulf War, 1990–1991"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "gulf"
MIN, MAX = 1990, 1992
CREDIT = "Borders: the app's world map (Natural Earth); front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "The front lines are approximate."
OFF_FRONT = {"Riyadh", "Tel Aviv", "Kuwait City"}

W = War(
    a={"n": "Kuwait, Saudi Arabia and the coalition", "by": "the coalition", "short": "Kuwait, Saudi Arabia and the coalition", "col": "#4a78c8", "note": "42 countries, led by the United States, among them Saudi Arabia, the United Kingdom, Egypt, France and Syria, sent by the United Nations to free Kuwait."},
    b={"n": "Iraq", "col": "#c2793f", "note": "Ruled by Saddam Hussein, who said that Kuwait was Iraq's nineteenth province."},
    others={"r": {"n": "Risen against Saddam Hussein", "short": "Risen against Saddam", "col": "#4f9a6a", "note": "Shia Arabs in the south and Kurds in the north, March 1991. Which towns the rebels held changed from day to day."}})
HOLDERS = W.HOLDERS
P = shapely.Polygon

G28 = [(43.6, 29.6), (43.9, 30.3), (45.0, 30.9), (46.0, 30.75), (46.6, 30.6), (47.1, 30.45), (47.5, 30.2), (47.75, 30.1), (48.0, 30.05)]
SOUTH_R = P([(43.9, 32.75), (45.0, 32.7), (46.2, 32.7), (47.3, 32.3), (48.0, 31.2), (48.6, 30.2), (48.2, 29.8), (47.6, 30.2), (46.6, 30.9), (45.2, 31.0), (44.0, 31.4), (43.6, 32.2)])
NORTH_R = P([(42.2, 37.4), (43.0, 36.9), (43.9, 36.4), (44.0, 35.7), (44.3, 35.2), (44.9, 34.8), (45.6, 34.6), (46.6, 35.4), (46.0, 36.2), (45.0, 37.4)])
KURD = P([(42.2, 37.4), (43.0, 36.95), (43.9, 36.5), (44.4, 36.0), (44.9, 35.3), (45.4, 34.9), (46.6, 35.2), (46.0, 36.2), (45.0, 37.4)])


@functools.cache
def war():
    iq, kw, sa = c("IRQ"), c("KWT"), c("SAU")
    W.home("b", iq)
    W.home("a", tlkit.union(sa, kw))
    W.take("b", kw, 1990.585, 1991.158)
    W.take("a", both(tlkit.union(iq, kw), zone(G28, (49.0, 29.9), (49.0, 28.0), (43.6, 28.0))), 1991.152, 1991.2)
    W.take("r", both(iq, soft(tlkit.union(SOUTH_R, NORTH_R), .15)), 1991.2, 1991.3)
    W.take("r", both(iq, soft(KURD, .12)), 1991.8)
    return W


V = tlkit.view
V_ALL, V_KW, V_G = V(36.5, 23.0, 52.0, 37.6), V(46.0, 28.2, 49.2, 30.8), V(42.8, 27.6, 49.6, 32.4)
B = "battle"
BAG, KUW, RIY = ("capital", 44.37, 33.31, "Baghdad"), ("capital", 47.98, 29.37, "Kuwait City"), ("capital", 46.72, 24.68, "Riyadh")
STOPS = [
    stop(1990.59, "Iraq owes Kuwait billions from its war with Iran, and says that Kuwait is stealing its oil. On 2 August 1990 it invades, and in two days it holds the whole country.", V_G,
         [(B, 47.98, 29.37, "Kuwait City"), ("city", 47.81, 30.51, "Basra"), ("flag", 45.2, 31.3, "iq-1963"), ("flag", 48.75, 28.75, "kw")]),
    stop(1990.9, "The United Nations tells Iraq to leave by 15 January 1991, or be made to. Nearly a million soldiers from 42 countries gather in Saudi Arabia, most of them American.", V_ALL,
         [BAG, KUW, RIY, ("city", 50.1, 26.4, "Dammam")]),
    stop(1991.06, "On 17 January 1991 the bombing starts. In six weeks, aircraft fly 100,000 times against Iraq's army, bridges and power stations. Iraq fires missiles at Israel and Saudi Arabia.", V(33.5, 22.6, 51.5, 37.0),
         [("city", 44.37, 33.31, "Baghdad"), (B, 34.8, 32.08, "Tel Aviv"), (B, 46.72, 24.68, "Riyadh")]),
    stop(1991.153, "On 24 February the armies attack, straight at Kuwait, and round behind it through Iraq's desert. After 100 hours Kuwait is free, and the coalition stops.", V_G,
         [(B, 46.75, 29.87, "73 Easting"), KUW, ("city", 47.81, 30.51, "Basra")]),
    stop(1991.159, "Iraqis fleeing from Kuwait City are bombed on the road, over 1,400 vehicles in one long jam. As they left they set fire to more than 600 oil wells. The last is put out in November.", V_KW,
         [KUW, ("city", 47.65, 29.42, "Highway 80"), ("city", 47.98, 28.95, "Burgan oil field")]),
    stop(1991.22, "In March Shia Arabs in Iraq's south and Kurds in its north rise against Saddam. No help comes. His army kills tens of thousands, and more than a million Kurds flee to the mountains.", V(41.4, 29.0, 49.0, 38.2),
         [BAG, ("city", 44.02, 32.61, "Karbala"), ("city", 44.39, 35.47, "Kirkuk"), ("city", 47.81, 30.51, "Basra")]),
    stop(1991.85, "Tens of thousands of Iraqis have died, and under 400 of the coalition's soldiers. The Kurds rule themselves in the north. Saddam stays in power until the United States invades in 2003.", V_ALL,
         [BAG, KUW, ("city", 44.01, 36.19, "Erbil")]),
]
BRIEFS = """
Iraq takes Kuwait
Soldiers from 42 countries
Six weeks of bombing
A hundred hours
The burning oil wells
The risings
What came after
"""
MOMENTS = [s["y"] for s in STOPS]
BLUE, SAND = "#bcd0ff", "#ffd9b0"
ROUTES = {
    "kw1": arrow(SAND, (47.4, 30.6), (47.6, 30.1), (47.92, 29.5), at=1990.59), "kw2": arrow(SAND, (46.4, 30.0), (46.9, 29.4), (47.8, 28.85), at=1990.59),
    "sc1": arrow(SAND, (40.6, 33.6), (37.8, 33.4), (35.05, 32.2), at=1991.06, name="Iraq's missiles"), "sc2": arrow(SAND, (46.4, 30.6), (46.9, 27.6), (46.75, 25.0), at=1991.06),
    "g1": arrow(BLUE, (47.7, 28.35), (47.8, 28.8), (47.92, 29.22), at=1991.153), "g2": arrow(BLUE, (45.3, 28.8), (45.7, 29.6), (46.6, 29.92), at=1991.153), "g3": arrow(BLUE, (43.7, 28.9), (44.1, 30.0), (45.7, 30.85), at=1991.153),
    "k1": arrow("#ffe3a3", (44.2, 36.0), (43.6, 36.8), (43.2, 37.35), at=1991.22, name="Kurds fleeing"), "k2": arrow("#ffe3a3", (44.7, 35.6), (45.3, 35.75), (45.9, 35.85), at=1991.22),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.01, tiny=0.01)


def FRONTS():
    return war().fronts([(1990.9, 1991.153), (1991.153, 1991.159), (1991.159, 1991.2)], least=0.3, tol=0.01, slim=0.01, within=tlkit.box(43.0, 28.4, 48.2, 31.5))
