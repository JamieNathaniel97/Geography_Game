"""The Chola Empire, about 850–1279 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Chola Empire (state 191), Western Chalukya Empire, Pandya Empire and Srivijaya.

Facts: English Wikipedia, in my own words: "Chola Empire" (Vijayalaya, about 850; ended by the Pandyas, 1279), "Rajaraja I" (985–1014), "Rajendra I"
(the Ganges; Gangaikonda Cholapuram), "Chola invasion of Srivijaya" (1025).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Chola Empire, about 850–1279"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["chola"]
MIN, MAX = 850, 1280
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "chola": {"n": "Chola Empire", "short": "Cholas", "col": colour(191), "years": "about 850–1279", "cap": "Thanjavur, then Gangaikonda Cholapuram",
        "note": "Tamil kings. An earlier Chola kingdom goes back to the 200s BC."},
    "chalukya": {"n": "Western Chalukya Empire", "short": "Chalukyas", "col": colour(1531), "years": "973–1189", "cap": "Manyakheta, then Kalyani"},
    "srivijaya": {"n": "Srivijaya", "short": "Srivijaya", "col": colour(1360), "years": "about 670–1290s", "cap": "Palembang",
        "note": "A rich trading empire of ports on Sumatra and the Malay coast."},
    "pandya": {"n": "Pandya Empire", "short": "Pandyas", "col": colour(1041), "cap": "Madurai"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    # the north of Sri Lanka, which they ruled from Polonnaruwa: along today's districts (the kingdom in the south held out)
    LANKA = tlkit.admin1("LKA", ["Yāpanaya", "Kilinŏchchi", "Mannārama", "Mulativ", "Vavuniyāva", "Anurādhapura", "Pŏḷŏnnaruva", "Trikuṇāmalaya", "Puttalama", "Maḍakalapuva"])
    return cells([
        (850, {"chola": s(850, 191)}),
        (907, {"chola": s(925, 191)}),
        (993, {"chola": tlkit.union(s(1003, 191), LANKA), "chalukya": s(1003, 1531), "srivijaya": s(1003, 1360)}),
        (1010, {"chola": tlkit.union(s(1012, 191), LANKA), "chalukya": s(1012, 1531), "srivijaya": s(1012, 1360)}),
        (1025, {"chola": s(1030, 191), "chalukya": s(1030, 1531), "srivijaya": s(1030, 1360)}),
        (1100, {"chola": s(1100, 191), "chalukya": s(1100, 1531), "srivijaya": s(1141, 1360)}),
        (1216, {"chola": s(1218, 191), "pandya": s(1218, 1041)}),
        (1279, {"pandya": s(1279, 1041)}),
    ], HOLDERS)


V = tlkit.view
V_S = V(73, 5, 86, 19.5)
V_ALL = V(72, -7, 110, 26)
STOPS = [
    stop(850, "In about 850 a Tamil chief, Vijayalaya, takes the town of Thanjavur, by the river Kaveri.", V_S,
         [("capital", 79.14, 10.79, "Thanjavur")]),
    stop(907, "Parantaka I rules for almost 50 years, and takes Madurai from the Pandyas. Village councils choose members by drawing lots.", V_S,
         [("capital", 79.14, 10.79, "Thanjavur"), ("battle", 78.12, 9.93, "Madurai")]),
    stop(993, "Rajaraja I builds a navy. In about 993 he attacks Sri Lanka, and takes its north.", V_S,
         [("battle", 80.4, 8.35, "Anuradhapura")]),
    stop(1010, "In 1010 he finishes a huge granite temple at Thanjavur, more than 60 metres high. It's still in use.", V_S,
         [("star", 79.13, 10.78, "Great Temple")]),
    stop(1025, "His son Rajendra marches to the Ganges. In 1025 his fleet crosses the ocean, and raids the ports of Srivijaya.", V_ALL,
         [("battle", 104.75, -2.99, "Palembang"), ("battle", 100.4, 6.1, "Kedah"), ("capital", 79.45, 11.21, "Gangaikonda Cholapuram")]),
    stop(1100, "Tamil merchants trade as far as China. Artists cast the dancing god Shiva in bronze, statues now famous all over the world.", V_ALL,
         [("capital", 79.45, 11.21, "Gangaikonda Cholapuram")]),
    stop(1216, "The Pandyas of Madurai, once their subjects, grow stronger, and sack the Chola capital.", V_S,
         [("battle", 79.14, 10.79, "Thanjavur")]),
    stop(1279, "The last Chola king is gone after 1279. The Pandyas rule the Tamil country.", V_S,
         [("capital", 78.12, 9.93, "Madurai")]),
]
