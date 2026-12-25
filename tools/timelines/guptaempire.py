"""The Gupta Empire, about 319–550 (Timelines.md, "C. Empire stories"): a story on the time machine's map.

Shapes: Cliopatria's Gupta Empire (state 519).

Facts: English Wikipedia, in my own words: "Gupta Empire", "Samudragupta" (the Allahabad pillar), "Chandragupta II" (about 375–415; the Western Satraps;
Faxian), "Alchon Huns" (Toramana, Mihirakula). Aryabhata's book is of 499.
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, colour, states, stop

TITLE = "The Gupta Empire, about 319–550"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["gupta"]
MIN, MAX = 319, 551
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "gupta": {"n": "Gupta Empire", "short": "Gupta Empire", "col": colour(519), "years": "about 319–550", "cap": "Pataliputra (today's Patna)",
              "note": "Often called a golden age of Indian art, science and Sanskrit literature. Many defeated kings kept their lands and paid tribute."},
}


@functools.cache
def pieces():
    g = lambda y: {"gupta": states((519, y))}
    return cells([(319, g(330)), (350, g(365)), (380, g(380)), (409, g(430)), (460, g(460)), (499, g(480)), (515, g(520)), (550, g(545))], HOLDERS, tol=0.05)


V = tlkit.view
V_ALL = V(64, 6, 94, 37)
PAT = (85.14, 25.61)
STOPS = [
    stop(319.5, "Chandragupta I makes his family's small kingdom on the Ganges into a great power. Its calendar starts in 319.", V_ALL, [("capital", *PAT, "Pataliputra")]),
    stop(350, "His son Samudragupta fights kings all over India. A pillar in Allahabad still carries the long list of those he beat.", V_ALL,
         [("city", 81.85, 25.43, "Allahabad"), ("capital", *PAT, "Pataliputra")]),
    stop(380, "Chandragupta II rules from about 375 to 415. The great Sanskrit poet Kalidasa probably lives in his time.", V_ALL, [("capital", *PAT, "Pataliputra")]),
    stop(409, "By about 409 he has conquered the west coast and its sea trade. Faxian, a Chinese monk, finds a peaceful, prosperous land.", V_ALL,
         [("city", 75.78, 23.18, "Ujjain"), ("capital", *PAT, "Pataliputra")]),
    stop(460, "Skandagupta drives back the Hunas, nomads from Central Asia, in the 450s. But the wars drain the treasury.", V_ALL, [("capital", *PAT, "Pataliputra")]),
    stop(499, "The astronomer Aryabhata writes in 499 that the Earth spins. India's mathematicians are developing the numbers we use today.", V_ALL,
         [("city", *PAT, "Pataliputra")]),
    stop(515, "The Alchon Huns conquer much of the north-west in the early 500s, and governors break away.", V_ALL, [("battle", 78.23, 24.09, "Eran")]),
    stop(550, "By about 550 the empire is gone. India's numbers, with zero, later reach the Arab world, and then Europe.", V_ALL, [("city", *PAT, "Pataliputra")]),
]
