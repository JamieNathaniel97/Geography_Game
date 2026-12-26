"""The Delhi Sultanate, 1206–1526 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Delhi Sultanate (state 9; its first shape, of 1210, stands for 1206), Mongol Empire, Bahmani Sultanate, Sultanate of Bengal,
Vijayanagara Empire, Timurid Empire and Mughal Empire.

Facts: English Wikipedia, in my own words: "Delhi Sultanate" (five dynasties), "Razia Sultana" (1236–1240), "Alauddin Khalji" (Malik Kafur's raids on
the south, 1308–1311), "Muhammad bin Tughluq" (Daulatabad, 1327; token coins). How many people Timur killed at Delhi in 1398 is disputed.
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Delhi Sultanate, 1206–1526"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["delhi"]
MIN, MAX = 1206, 1527
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "delhi": {"n": "Delhi Sultanate", "short": "Delhi", "col": colour(9), "years": "1206–1526", "cap": "Delhi",
        "note": "Five dynasties, one after another: Mamluk, Khalji, Tughlaq, Sayyid and Lodi. Most of the people they ruled were Hindus."},
    "south": {"n": "Bahmani Sultanate", "short": "Bahmanis", "col": colour(100), "years": "1347–1527", "cap": "Gulbarga, then Bidar"},
    "bengal": {"n": "Bengal Sultanate", "short": "Bengal", "col": colour(1375), "years": "1352–1576", "cap": "Gaur and others"},
    "vijaya": {"n": "Vijayanagara Empire", "short": "Vijayanagara", "col": colour(1519), "years": "1336–1646", "cap": "Vijayanagara",
        "note": "A Hindu empire in the south."},
    "timur": {"n": "Timur's empire", "short": "Timur", "col": colour(1466), "years": "1370–1507", "cap": "Samarkand"},
    "mughal": {"n": "Mughal Empire", "short": "Mughals", "col": colour(951), "years": "1526–1857", "cap": "Agra"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    return cells([
        (1206, {"delhi": s(1212, 9)}),
        (1236, {"delhi": s(1238, 9)}),
        (1296, {"delhi": s(1298, 9)}),
        (1311, {"delhi": s(1316, 9)}),
        (1327, {"delhi": s(1328, 9)}),
        (1352, {"delhi": s(1355, 9), "south": s(1355, 100), "bengal": s(1355, 1375), "vijaya": s(1355, 1519)}),
        (1398, {"delhi": s(1398, 9), "south": s(1398, 100), "bengal": s(1398, 1375), "vijaya": s(1398, 1519), "timur": s(1404, 1466)}),
        (1451, {"delhi": s(1484, 9), "south": s(1484, 100), "bengal": s(1484, 1375), "vijaya": s(1484, 1519)}),
        (1526, {"mughal": s(1530, 951)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(65, 6, 94, 36.5)
V_N = V(68, 20, 92, 36)
STOPS = [
    stop(1206, "Muslim armies from today's Afghanistan conquer northern India. In 1206 Aibak, once a slave, makes himself independent there.", V_N,
         [("city", 74.34, 31.55, "Lahore"), ("capital", 77.21, 28.61, "Delhi")]),
    stop(1236, "From 1236 Sultan Iltutmish's daughter Razia rules. He'd thought her abler than her brothers. After four years the nobles overthrow her.", V_N,
         [("capital", 77.21, 28.61, "Delhi")]),
    stop(1296, "The Mongols attack again and again. Sultan Alauddin Khalji beats them off, and fixes the price of food to pay for his army.", V_N,
         [("capital", 77.21, 28.61, "Delhi")]),
    stop(1311, "His slave general, Malik Kafur, raids the far south. Chronicles say that he brings back hundreds of elephants and tonnes of gold.", V_ALL,
         [("battle", 78.12, 9.93, "Madurai")]),
    stop(1327, "Muhammad bin Tughluq rules almost all of India. He makes people move from Delhi to a new capital, 1,000 km south. It fails.", V_ALL,
         [("capital", 75.21, 19.94, "Daulatabad"), ("city", 77.21, 28.61, "Delhi")]),
    stop(1352, "The empire was too big. Bengal, the Bahmani sultans and Hindu Vijayanagara are all free now.", V_ALL,
         [("capital", 77.21, 28.61, "Delhi")]),
    stop(1398, "Timur sacks Delhi in 1398, and kills a huge number of people. The city needs a century to recover.", V_ALL,
         [("battle", 77.21, 28.61, "Delhi")]),
    stop(1451, "The Lodis, an Afghan family, take the throne in 1451, and win back part of the north.", V_ALL,
         [("capital", 77.21, 28.61, "Delhi"), ("city", 78.02, 27.18, "Agra")]),
    stop(1526, "Babur comes from Kabul with cannon. He beats the last sultan at Panipat in 1526, and founds the Mughal Empire.", V_ALL,
         [battle("Battle of Panipat", "Panipat")]),
]
