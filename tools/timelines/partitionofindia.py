"""The partition of India, 1946–1949 (Timelines.md, "C. World stories", 16): a story on the time machine's map.

Shapes: from Pakistan's story (its lands()), so the Kashmir line is the app's own: each side's part is shown as administered by it, disputed. Of the 565 princely states only Kashmir,
Hyderabad (Cliopatria) and Junagadh (a spot) are drawn apart.

Facts: English Wikipedia, in my own words: "Partition of India" (12 to 20 million displaced; deaths between 200,000 and 2 million; Punjab about 11 million, Bengal 3.3 million), "Direct Action Day",
"Mountbatten Plan", "Radcliffe Line" (published on 17 August), "Indo-Pakistani war of 1947–1948", "Annexation of Hyderabad", "Annexation of
Junagadh", "Princely state".
"""
import functools

import tlkit
from worldstory import discs, route, states, stop

TITLE = "The partition of India, 1947"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1946, 1972
CREDIT = "Borders: the app's world map, and Cliopatria (CC BY 4.0). Arrows drawn by hand."
NOTE = "Kashmir is disputed. Of 565 princely states, only three are shown apart."

HOLDERS = {
    "british": {"n": "British India", "short": "British India", "col": "#c8506e", "years": "to August 1947", "cap": "New Delhi", "note": "With 565 princely states, whose own rulers accepted Britain's power."},
    "princely": {"n": "Princely states that hadn't chosen in August 1947", "short": "Kashmir, Hyderabad, Junagadh", "col": "#b9a0d8", "note": "Jammu and Kashmir, Hyderabad and Junagadh. The others joined India or Pakistan at once or within months."},
    "india": {"n": "India", "short": "India", "col": "#e08a3a", "years": "since 15 August 1947", "cap": "New Delhi"},
    "pakistan": {"n": "Pakistan", "short": "Pakistan", "col": "#3f9e63", "years": "since 14 August 1947", "cap": "Karachi", "note": "In two parts, west and east, about 1,600 km apart."},
    "indadm": {"n": "Indian-administered Kashmir", "short": "Kashmir, run by India", "col": "#e08a3a", "light": True, "hatch": True, "note": "Claimed by Pakistan too."},
    "pakadm": {"n": "Pakistani-administered Kashmir", "short": "Kashmir, run by Pakistan", "col": "#3f9e63", "light": True, "hatch": True, "note": "Claimed by India too."},
    "bangladesh": {"n": "Bangladesh", "short": "Bangladesh", "col": "#3f9aa0", "years": "since 1971", "cap": "Dhaka"},
}


@functools.cache
def pieces():
    import importlib
    L = importlib.import_module("timelines.pakistan").lands()
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    hyd = tlkit.polygonal(states((569, 1947)).intersection(L["india"]))
    jun = tlkit.polygonal(discs([(70.6, 21.3)], 0.6).intersection(L["india"]))
    goa = L["goa"]  # (Portugal's until December 1961)
    ind, day = cut(L["india"], hyd, jun, goa, L["kashmirstate"]), 1947.62
    west = cut(tlkit.union(L["punjab"], L["sindh"], L["nwfp"], L["baloch47"], L["fata"]), L["kashmirstate"])
    P = lambda i, n, g, held: tlkit.piece(i, n, g, held, clip="110", tol=0.03)
    return [P("india", "India", ind, [(1946, day, "british"), (day, None, "india")]),
            P("west", "West Pakistan", west, [(1946, day, "british"), (day, None, "pakistan")]),
            P("east", "East Bengal, later East Pakistan and Bangladesh", L["bgd"], [(1946, day, "british"), (day, 1971.96, "pakistan"), (1971.96, None, "bangladesh")]),
            P("hyderabad", "Hyderabad", hyd, [(1946, 1948.72, "princely"), (1948.72, None, "india")]),
            P("junagadh", "Junagadh", jun, [(1946, 1947.86, "princely"), (1947.86, None, "india")]),
            P("goa", "Goa", goa, [(1961.97, None, "india")]),
            P("jk", "Jammu, the Kashmir valley and Ladakh", tlkit.union(L["jk"], L["siachen"]), [(1946, 1947.82, "princely"), (1947.82, None, "indadm")]),
            P("ajk", "Azad Kashmir and Gilgit-Baltistan", tlkit.union(L["ajk"], L["gb"]), [(1946, 1947.82, "princely"), (1947.82, None, "pakadm")])]


HS, MU = "Hindus and Sikhs, to India", "Muslims, to Pakistan"
# to: when each stopped (the user, 2026-12-28: an arrow that has stopped goes; one still going, but not new, is faded). Punjab: over by about the end of 1947; Sindh's
# Hindus: most left in the first half of 1948; Muslims to Karachi, and Hindus from East Bengal, kept coming until 1971 (Wikipedia: "Muhajir (Pakistan)", "Sindhi Hindus", "East Bengali refugees").
ROUTES = {
    "h1": route([(73.2, 31.6), (75.4, 30.6), (77.2, 28.7)], [(1947.62, 1), (1947.75, 3)], "#ffd166", HS, kind="arrow", slim=True, to=1948),
    "h2": route([(69.3, 25.9), (71.2, 24.6), (72.6, 23.0), (73.1, 21.6), (73.0, 20.6)], [(1947.62, 1), (1948.05, 5)], "#ffd166", HS, kind="arrow", slim=True, land=(), to=1948.6),
    "h3": route([(90.4, 23.9), (89.2, 23.3), (88.0, 22.8)], [(1947.62, 1), (1948.05, 3)], "#ffd166", HS, kind="arrow", slim=True, to=1971.9),
    "m1": route([(76.8, 29.9), (75.4, 31.6), (73.2, 32.4)], [(1947.62, 1), (1947.75, 3)], "#b8f2c8", MU, kind="arrow", slim=True, to=1948),
    "m2": route([(78.0, 27.2), (73.0, 26.6), (67.4, 25.2)], [(1947.62, 1), (1948.05, 3)], "#b8f2c8", MU, kind="arrow", slim=True, to=1971.9),
    "m3": route([(86.4, 25.2), (88.4, 24.9), (90.0, 24.6)], [(1947.62, 1), (1948.05, 3)], "#b8f2c8", MU, kind="arrow", slim=True, to=1965),
}

V = tlkit.view
V_ALL = V(61, 7, 97, 37)
V_N = V(64, 21, 93, 37)
V_K = V(70, 28, 82, 37.4)
STOPS = [
    stop(1946.65, "Britain, worn out by war, agrees to leave India. The Muslim League fears Hindu rule, and wants its own country. In August 1946 thousands die in riots in Calcutta.", V_ALL,
         [("capital", 77.21, 28.61, "New Delhi"), ("battle", 88.36, 22.57, "Calcutta")]),
    stop(1947.43, "On 3 June 1947 the last viceroy, Lord Mountbatten, announces a plan: two countries, India and Pakistan, in August. That's ten weeks away.", V_ALL, [("capital", 77.21, 28.61, "New Delhi")]),
    stop(1947.63, "Pakistan is born on 14 August, India on 15 August. Pakistan's two halves are about 1,600 km apart.", V_ALL, [("star", 67.01, 24.86, "Karachi"), ("star", 77.21, 28.61, "New Delhi")]),
    stop(1947.76, "The border is published on 17 August. It cuts Punjab and Bengal in two. Hindus, Sikhs and Muslims flee across it, on foot and in packed trains.", V_N,
         [("city", 74.35, 31.55, "Lahore")]),
    stop(1947.8, "People of each religion kill people of the others. Between 200,000 and 2 million die, and tens of thousands of women are kidnapped.", V_N),
    stop(1947.9, "Kashmir's Hindu ruler, with mostly Muslim subjects, hasn't chosen. Fighters from Pakistan attack in October. He joins India, and war begins.", V_K, [("battle", 74.8, 34.08, "Srinagar")]),
    stop(1948.1, "Mahatma Gandhi, who fasted to stop the killing, is shot dead on 30 January 1948 by a Hindu extremist. In all, 12 to 20 million people are uprooted.", V_ALL,
         [("battle", 77.21, 28.61, "New Delhi")]),
    stop(1949.05, "India's army takes Hyderabad in September 1948. A ceasefire on 1 January 1949 leaves Kashmir divided, as it still is. Both countries claim it.", V_ALL, [("battle", 78.47, 17.38, "Hyderabad")]),
    stop(1971.97, "In 1971, after another war, East Pakistan becomes Bangladesh. Where British India was, there are now three countries.", V_ALL, [("star", 90.41, 23.81, "Dhaka")]),
]
