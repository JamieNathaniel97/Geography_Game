"""The Belgian colonial empire, 1885–1962 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Belgian Congo (state 112); Belgium, the Democratic Republic of the Congo, Rwanda and Burundi from the world map.

Facts: English Wikipedia, in my own words: "Belgian colonial empire", "Congo Free State" (1885–1908, the property of King Leopold II), "Atrocities in
the Congo Free State" (modern estimates of the fall in population: 1.2 to 10 million people), "Belgian Congo" (uranium for the bombs of 1945;
independent on 30 June 1960), "Ruanda-Urundi" (1922–1962).
"""
import functools

import tlkit
from empirestory import CREDIT as _CREDIT, cells, states, stop

TITLE = "The Belgian colonial empire, 1885–1962"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["belgium-empire"]
MIN, MAX = 1885, 1963
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "leopold": {"n": "Congo Free State, King Leopold's own", "short": "Leopold's Congo", "col": "#d9a441", "years": "1885–1908", "cap": "Boma",
        "note": "It belonged to the king himself, not to Belgium."},
    "belgium": {"n": "Belgium and its colonies", "short": "Belgium", "col": "#c9705a", "years": "1908–1962", "cap": "Brussels; Boma, then Léopoldville (Kinshasa)"},
    "free": {"n": "Independent", "short": "Independent", "col": "#7fae6a", "years": "from 1960 and 1962", "cap": "Léopoldville (Kinshasa), Kigali, Bujumbura"},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    BEL, COD, RU = tlkit.country("BEL"), tlkit.country("COD"), tlkit.union(tlkit.country("RWA"), tlkit.country("BDI"))
    return cells([
        (1885, {"belgium": BEL, "leopold": s(1892, 112)}),
        (1895, {"belgium": BEL, "leopold": s(1896, 112)}),
        (1908, {"belgium": tlkit.union(BEL, s(1912, 112))}),
        (1922, {"belgium": tlkit.union(BEL, s(1925, 112), RU)}),
        (1945, {"belgium": tlkit.union(BEL, s(1945, 112), RU)}),
        (1960.5, {"belgium": tlkit.union(BEL, RU), "free": cut(COD, RU)}),
        (1962.5, {"belgium": BEL, "free": tlkit.union(COD, RU)}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(-6, -15, 34, 53)
V_CON = V(10, -14.5, 33, 6.5)
STOPS = [
    stop(1885, "Belgium doesn't want colonies, but its king, Leopold II, does. In 1885 he gets the Congo as his own property. It's 76 times as large as Belgium.", V_ALL,
         [("capital", 4.35, 50.85, "Brussels"), ("city", 13.05, -5.85, "Boma")]),
    stop(1895, "His soldiers force villages to bring rubber. They kill people, and cut off hands. The number of people falls by between one and ten million.", V_CON,
         [("city", 18.27, 0.05, "Mbandaka")]),
    stop(1908, "Missionaries take photographs, and the world is shocked. In 1908 the king has to hand the Congo to the state of Belgium.", V_CON,
         [("city", 13.05, -5.85, "Boma")]),
    stop(1922, "After the First World War it also gets Rwanda and Burundi. It puts \"Hutu\" or \"Tutsi\" on people's identity cards.", V_CON,
         [("city", 30.06, -1.94, "Kigali"), ("city", 29.36, -3.38, "Usumbura")]),
    stop(1945, "Copper makes Belgium rich. Uranium from the Congo is in the atomic bombs dropped on Japan in 1945.", V_CON,
         [("city", 26.55, -11.05, "Shinkolobwe"), ("capital", 15.31, -4.32, "Léopoldville")]),
    stop(1960.5, "The Congo is independent on 30 June 1960. Within seven months its first prime minister, Patrice Lumumba, is murdered, with Belgian help.", V_CON,
         [("star", 15.31, -4.32, "Léopoldville")]),
    stop(1962.5, "Rwanda and Burundi are free in 1962. In 2020 Belgium's king told the Congo of his deepest regrets.", V_CON,
         [("star", 30.06, -1.94, "Kigali"), ("star", 29.36, -3.38, "Usumbura")]),
]
