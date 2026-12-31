"""The Second World War in Europe and North Africa, 1939–1945 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: Cliopatria's states of 1939 and 1940. The front lines are by hand, from the towns each ran by on its date (approximate, within some 20 to 30 km), after English Wikipedia's articles on the battles below. Not shown: partisans' land
(Yugoslavia's until the autumn of 1944), the war in East Africa, Syria, Iraq and Iran in 1941, Vichy France's own colonies, and small places the Germans held to the end (Brittany's ports, the Channel Islands, western Crete).

Facts: English Wikipedia, in my own words, read 2026-12-29: "World War II" (60 to 75 million deaths), "Invasion of Poland", "Winter War" (9% of Finland), "Norwegian campaign", "Battle of France", "Dunkirk evacuation" (338,226), "The Blitz"
(over 40,000 civilians killed by bombing in the whole war), "Greco-Italian War", "Invasion of Yugoslavia", "Battle of Crete", "Operation Barbarossa" (3.8 million men), "Siege of Leningrad" (872 days), "Battle of Moscow" (29 km from the
Kremlin), "The Holocaust" (about six million, two thirds of Europe's Jews), "Case Blue", "Battle of Stalingrad", "Second Battle of El Alamein", "Operation Torch", "Tunisian campaign" (over 260,000 prisoners), "Battle of the Atlantic" (3,500
merchant ships), "Bombing of Hamburg in World War II" (35,000 to 40,000), "Battle of Kursk", "Allied invasion of Sicily", "Allied invasion of Italy", "Battle of Monte Cassino", "Normandy landings", "Operation Bagration" (about 450,000 German
casualties), "Warsaw Uprising" (150,000 to 200,000 civilians), "Liberation of Paris", "King Michael's Coup", "Battle of the Bulge", "Vistula–Oder offensive", "Auschwitz concentration camp" (1.1 million murdered), "Battle of Berlin", "End of
World War II in Europe", "World War II casualties of the Soviet Union" (about 27 million).
"""
import functools

import tlkit
from warstory import War, both, c, clio, cut, route, spans, spot, stop, zone

TITLE = "The Second World War in Europe, 1939–1945"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "ww2"
MIN, MAX = 1939, 1946
CREDIT = "Borders: Cliopatria (CC BY 4.0) and the app's world map; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "The front lines are approximate."
OFF_FRONT = {"London", "Hamburg", "Crete", "Warsaw", "Narvik", "Viipuri", "Tobruk"}  # (bombed from the air; landings; a rising behind the front; a line this map is too coarse for; a town the front had passed)

W = War(
    a={"n": "The Allies", "by": "the Allies", "short": "Allies", "col": "#4d7fd0", "note": "Poland, Britain and France from September 1939, with Britain's empire; then the countries Germany and Italy attacked. The Soviet Union joined them in June 1941 and the United States in December 1941. Egypt, where Britain kept its army, is shown with them."},
    b={"n": "The Axis", "by": "the Axis", "short": "Axis", "col": "#a87b45", "note": "Germany, with Slovakia; Italy from June 1940; Hungary and Romania from November 1940; Bulgaria from March 1941; Finland fought beside Germany from June 1941 to September 1944."},
    s={"n": "The Soviet Union", "by": "the Soviet Union", "short": "Soviet Union", "col": "#c4454d", "note": "Until June 1941 it had a pact with Germany, and took land of its own under it. From then on it was one of the Allies."},
    others={"v": {"n": "Vichy France", "short": "Vichy France", "col": "#8d86a8", "note": "The part of France that Germany didn't occupy in 1940, and most of its colonies, under a government in the town of Vichy that worked with Germany."},
            "out": {"n": "Out of the war", "short": "Out of the war", "col": "#8b8f98", "note": "Finland made peace with the Soviet Union in September 1944."}})
HOLDERS = W.HOLDERS

# ----- the eastern front, north to south: the Axis side is west of it -----
_B = [(30.5, 43.0), (30.0, 38.0), (3.0, 38.0), (3.0, 60.6)]
_B2 = [(12.0, 40.5), (3.0, 43.0), (3.0, 60.6)]  # (from the autumn of 1944, when the line runs through the Balkans)
POLAND39 = [(23.2, 54.2), (22.9, 53.6), (23.1, 53.1), (22.9, 52.6), (22.6, 52.2), (22.3, 51.7), (22.4, 51.1), (22.9, 50.6), (23.4, 50.2), (23.8, 49.8), (23.4, 49.4), (22.9, 49.0)]
JUL41 = [(24.4, 59.0), (25.5, 58.5), (26.8, 58.4), (27.6, 58.2), (28.4, 57.8), (29.5, 57.7), (29.2, 57.0), (29.0, 56.3), (30.0, 55.7), (31.0, 55.2), (32.2, 54.8), (31.8, 54.1), (30.4, 53.9), (30.0, 53.1), (29.7, 52.5), (28.6, 52.1), (28.4, 51.4), (28.9, 50.6), (30.0, 50.3),
         (29.0, 49.9), (28.0, 49.2), (27.8, 48.5), (28.0, 47.9), (28.3, 47.2), (28.2, 46.3), (28.2, 45.5), (30.2, 45.1)]
SEP41 = [(29.4, 59.95), (30.2, 59.8), (30.6, 59.75), (31.1, 59.95), (31.4, 59.6), (32.0, 59.4), (31.6, 58.9), (31.4, 58.5), (31.5, 58.0), (32.3, 57.5), (32.9, 57.1), (32.0, 56.3), (32.2, 55.5), (32.8, 55.0), (33.2, 54.5), (33.0, 53.9), (33.6, 53.0), (33.7, 52.2), (33.6, 51.7), (34.4, 51.0), (34.6, 50.2),
         (34.8, 49.5), (35.1, 48.9), (35.2, 48.5), (35.3, 47.8), (35.4, 47.0), (34.9, 46.2), (33.8, 46.05), (32.6, 45.9)]
DEC41 = [(29.4, 59.95), (30.2, 59.8), (30.6, 59.75), (31.1, 59.95), (32.1, 59.85), (33.2, 59.9), (33.8, 59.6), (33.0, 58.9), (31.9, 58.7), (31.5, 58.4), (31.6, 57.9), (32.6, 57.5), (33.2, 57.2), (34.2, 57.0), (35.3, 56.95), (36.0, 56.85), (36.8, 56.7), (37.2, 56.4), (37.15, 56.05), (36.9, 55.8), (36.6, 55.5), (36.8, 55.1),
         (37.2, 54.75), (37.4, 54.3), (37.8, 54.3), (38.2, 54.65), (38.8, 54.1), (38.7, 53.3), (38.4, 52.6), (37.6, 51.8), (37.0, 51.3), (36.9, 50.6), (37.0, 49.9), (37.3, 49.2), (38.0, 48.6), (38.2, 48.1), (38.4, 47.6), (39.0, 47.3), (39.1, 46.8), (37.4, 44.7), (33.3, 43.8)]
MAY42 = [(29.4, 59.95), (30.2, 59.8), (30.6, 59.75), (31.1, 59.95), (31.9, 59.4), (31.7, 58.9), (31.4, 58.5), (31.5, 57.9), (33.0, 57.6), (32.0, 57.0), (31.0, 57.1), (30.6, 56.4), (31.1, 55.8), (31.9, 55.7), (32.8, 56.2), (34.3, 56.35), (34.9, 56.0), (35.0, 55.5), (34.6, 55.0), (34.3, 54.4), (34.9, 53.9), (36.2, 53.6), (36.9, 52.9),
         (37.1, 52.2), (37.0, 51.5), (36.9, 50.7), (36.9, 50.1), (36.6, 49.4), (37.6, 48.9), (38.2, 48.3), (38.5, 47.8), (39.0, 47.3), (39.1, 46.8), (37.4, 44.7), (33.3, 43.8)]
SEP42 = MAY42[:23] + [(37.5, 52.2), (38.7, 52.0), (39.2, 51.6), (39.4, 51.0), (40.2, 50.1), (41.5, 49.65), (42.6, 49.5), (43.6, 49.35), (44.4, 49.1), (44.6, 48.75), (44.5, 48.3), (44.8, 47.5), (45.3, 46.3), (45.2, 45.0), (45.0, 43.9), (44.5, 43.4), (43.6, 43.2), (42.4, 43.3), (41.0, 43.6), (40.0, 43.95), (38.9, 44.3), (37.9, 44.6), (33.3, 43.8)]
FEB43 = [(29.4, 59.95), (30.2, 59.8), (30.6, 59.75), (31.2, 59.8)] + MAY42[4:22] + [(36.9, 52.9), (37.4, 52.3), (37.5, 51.7), (37.4, 51.0), (37.6, 50.3), (37.9, 49.6), (38.5, 49.0), (39.4, 48.6), (40.3, 48.0), (40.4, 47.4), (39.9, 47.0), (39.0, 46.9), (38.3, 46.3), (38.9, 45.6), (39.2, 45.0), (38.4, 44.5), (37.4, 44.5), (33.3, 43.8)]
JUL43 = [(29.4, 59.95), (30.2, 59.8), (30.6, 59.75), (31.2, 59.8), (31.9, 59.4), (31.6, 58.9), (31.4, 58.5), (31.4, 57.8), (31.4, 57.1), (30.7, 56.5), (30.9, 55.8), (31.7, 55.5), (32.9, 55.3), (33.4, 55.0), (34.2, 54.5), (34.3, 54.1), (34.9, 53.8), (35.9, 53.8), (36.7, 53.4), (37.1, 52.8), (36.8, 52.35), (35.8, 52.35), (34.9, 52.2),
         (34.3, 52.0), (34.3, 51.4), (34.6, 51.0), (35.4, 50.85), (36.4, 50.75), (36.9, 50.5), (36.9, 49.9), (37.0, 49.4), (37.9, 48.95), (38.5, 48.8), (38.5, 48.3), (38.8, 47.9), (38.8, 47.3), (38.3, 46.6), (37.9, 45.6), (37.9, 44.8), (37.2, 44.5), (33.3, 43.8)]
JAN44 = [(28.4, 59.9), (28.7, 59.4), (29.5, 59.0), (30.4, 58.6), (31.0, 58.3), (31.0, 57.7), (30.6, 57.0), (29.9, 56.6), (29.9, 56.0), (30.3, 55.5), (30.6, 55.2), (30.9, 54.6), (30.7, 53.9), (30.7, 53.2), (30.0, 52.7), (29.4, 52.2), (28.5, 51.6), (27.2, 51.3), (26.7, 50.8), (27.4, 50.2), (28.5, 49.9), (29.2, 49.4), (30.2, 49.3), (31.2, 49.3),
         (31.9, 48.9), (32.4, 48.3), (33.4, 47.9), (34.4, 47.6), (33.9, 47.1), (33.0, 46.7), (32.4, 46.55), (31.4, 46.5)]
JUN44 = [(28.0, 59.9), (28.1, 59.4), (27.6, 58.7), (28.1, 57.9), (28.8, 57.3), (28.9, 56.5), (29.6, 55.9), (30.3, 55.4), (30.8, 54.6), (30.7, 53.9), (30.2, 53.0), (29.6, 52.4), (28.5, 52.1), (27.0, 51.9), (25.3, 51.6), (24.8, 51.2), (24.8, 50.6), (25.2, 50.0), (25.2, 49.4), (25.0, 48.7), (25.2, 48.2), (25.7, 47.7), (26.3, 47.35),
         (27.3, 47.35), (28.3, 47.15), (29.2, 46.95), (29.6, 46.7), (30.3, 46.1)]
AUG44 = [(27.8, 59.8), (27.9, 59.35), (27.4, 58.7), (27.2, 58.0), (26.2, 57.3), (25.4, 56.7), (24.2, 56.5), (23.4, 56.4), (22.9, 55.9), (22.8, 55.2), (22.9, 54.7), (22.7, 54.2), (22.6, 53.5), (22.3, 52.9), (21.8, 52.6), (21.15, 52.4), (21.15, 52.0), (21.6, 51.6), (21.8, 51.2), (21.4, 50.8), (21.3, 50.2), (21.6, 49.7), (22.4, 49.3), (23.3, 48.95), (24.3, 48.5),
         (25.2, 47.9), (26.3, 47.35), (27.3, 47.35), (28.3, 47.15), (29.2, 46.95), (29.6, 46.7), (30.3, 46.1)]
NOV44 = [(20.6, 55.8), (21.3, 55.6), (22.2, 55.1), (22.6, 54.7), (22.3, 54.1), (22.0, 53.5), (21.5, 53.0), (21.1, 52.65), (20.95, 52.35), (21.15, 52.0), (21.6, 51.6), (21.8, 51.2), (21.4, 50.8), (21.3, 50.2), (21.4, 49.6), (22.1, 49.2), (22.2, 48.6), (21.5, 48.2), (20.8, 47.8), (20.0, 47.4), (19.4, 47.2), (19.0, 46.6), (18.9, 46.0), (18.9, 45.5), (19.1, 45.0), (19.2, 44.4),
         (19.8, 43.7), (20.3, 43.3), (20.7, 42.9), (21.3, 42.3), (21.7, 41.6), (21.4, 40.9)]
DEC44 = NOV44[:17] + [(20.6, 48.3), (19.6, 48.2), (18.8, 47.95), (18.4, 47.5), (18.1, 46.9), (17.6, 46.4), (17.3, 45.95), (18.3, 45.5), (19.0, 45.1), (18.9, 44.4), (18.5, 43.8), (17.9, 43.4), (17.5, 43.0), (16.0, 43.0)]
FEB45 = [(19.6, 54.6), (19.2, 54.1), (18.6, 53.6), (17.5, 53.5), (16.3, 53.3), (15.3, 53.15), (14.6, 53.0), (14.6, 52.5), (14.7, 52.1), (14.8, 51.6), (15.1, 51.2), (16.0, 50.95), (16.9, 50.7), (17.7, 50.3), (18.6, 49.9), (19.2, 49.4), (19.6, 48.9), (19.0, 48.5), (18.6, 47.9), (18.4, 47.5), (18.1, 46.9), (17.6, 46.4), (17.3, 45.95), (18.3, 45.5), (19.0, 45.1), (18.9, 44.4), (18.4, 43.9), (17.6, 43.7), (16.0, 43.8), (15.0, 44.2)]
APR45 = [(14.4, 54.0), (14.35, 53.4), (13.9, 52.95), (13.3, 52.8), (12.8, 52.7), (12.75, 52.35), (13.0, 52.1), (13.0, 51.6), (13.5, 51.3), (14.3, 51.1), (15.1, 51.0), (16.2, 50.8), (17.0, 50.45), (17.9, 49.95), (17.6, 49.4), (16.9, 49.2), (16.5, 49.05), (16.4, 48.7), (15.8, 48.35), (15.6, 47.8), (15.9, 47.3), (16.2, 46.8), (16.6, 46.4), (17.0, 45.9), (16.8, 45.3), (16.0, 45.0), (15.1, 45.1), (14.3, 45.2), (13.6, 44.6)]
_C = [(9.0, 44.0), (4.0, 50.0), (6.0, 56.0)]
MAY45 = [(16.6, 50.9), (17.0, 50.45), (17.4, 49.8), (17.0, 49.4), (16.4, 49.2), (15.9, 48.8), (15.4, 48.3), (15.3, 47.7), (15.6, 47.1), (15.9, 46.5), (15.5, 45.9), (14.6, 45.6)]
FINLAND = [(28.0, 59.95), (29.9, 60.15), (30.6, 60.25), (31.6, 60.7), (32.9, 60.85), (34.0, 60.95), (35.4, 61.0), (35.2, 62.0), (34.6, 62.9), (33.2, 63.2), (32.0, 64.0), (31.2, 65.0), (31.6, 66.0), (32.0, 67.0), (32.0, 68.3), (31.9, 69.4), (31.9, 70.2)]


@functools.cache
def lands():
    y = 1939
    L = {"de": clio(y, 975, 433), "pl": clio(y, 1301), "su": clio(y, 1494), "su40": clio(1940, 1494), "fi": clio(y, 1194), "fi40": clio(1940, 1194), "ro": clio(y, 799), "hu": clio(y, 741), "bg": clio(y, 702), "yu": clio(y, 826), "gr": clio(y, 733), "it": clio(y, 746), "libya": clio(y, 594),
         "eg": clio(y, 720), "fr": clio(y, 455), "vichy": clio(1940, 1518), "naf": clio(y, 442, 20), "uk": clio(y, 1499), "no": clio(y, 783), "dk": clio(y, 275), "nl": clio(y, 982), "be": clio(y, 694), "lu": clio(y, 885), "balt": clio(y, 399, 1207, 1209), "lev": clio(y, 144), "syr": clio(y, 453)}
    eu = tlkit.box(-11, 34.3, 46, 72)
    for k in ("de", "pl", "fi", "ro", "hu", "bg", "yu", "gr", "it", "fr", "vichy", "uk", "no", "dk", "nl", "be", "lu", "balt"):
        L[k] = both(L[k], eu)
    L["al"] = c("ALB")
    L["it"] = tlkit.union(cut(L["it"], L["al"]), cut(c("ITA"), L["fr"], L["yu"], L["de"]))
    L["dod"] = both(clio(y, 746), tlkit.box(26.0, 35.2, 29.0, 38.0))  # (the Dodecanese, Italy's)
    L["gr"] = cut(c("GRC"), L["dod"])
    L["de"] = both(L["de"], tlkit.box(5, 45.5, 25, 56))  # (Cliopatria has the Cyclades as Germany's)
    L["corsica"] = both(c("FRA"), tlkit.box(8.3, 41.2, 9.8, 43.2))
    L["fr"] = tlkit.union(L["fr"], L["corsica"])
    L["libya"] = both(L["libya"], c("LBY"))
    L["naf"] = both(L["naf"], c("DZA", "TUN", "MAR"))
    L["malta"] = c("MLT")
    return L


FRANCE_FALLS, IT_IN, BARB = 1940.475, 1940.44, 1941.475
END = 1945.352


@functools.cache
def war():
    L = lands()
    fr0 = L["fr"]
    # ----- whose land it is -----
    W.home("a", tlkit.union(L["pl"], L["uk"], L["eg"], L["lev"], L["malta"]))
    W.home("a", tlkit.union(fr0, L["naf"], L["syr"]), None, FRANCE_FALLS)
    W.home("a", tlkit.union(fr0, L["naf"]), FRANCE_FALLS)
    W.home("a", tlkit.union(L["no"], L["dk"]), 1940.27)
    W.home("a", tlkit.union(L["nl"], L["be"], L["lu"]), 1940.36)
    W.home("a", L["gr"], 1940.82)
    W.home("a", L["yu"], 1941.26)
    W.home("a", L["balt"], 1941.475)
    W.home("a", L["al"], 1941.0)
    W.home("v", tlkit.union(L["vichy"], L["corsica"], L["naf"]), FRANCE_FALLS, 1942.86)
    W.home("v", L["syr"], FRANCE_FALLS, 1941.53)
    W.home("a", L["syr"], 1941.53)
    W.home("b", L["de"])
    W.home("b", tlkit.union(L["it"], L["libya"], L["al"], L["dod"]), IT_IN)
    W.home("a", L["al"], 1944.9)
    W.home("b", tlkit.union(L["hu"], L["ro"]), 1940.89)
    W.home("b", L["bg"], 1941.17)
    W.home("b", L["fi"], BARB, 1944.72)
    W.home("out", L["fi40"], 1944.72)
    W.home("s", L["su"])
    # ----- the east -----
    east = tlkit.union(L["su"], L["su40"], L["balt"], L["pl"], L["ro"], L["fi"])
    W.take("b", both(zone(POLAND39, (12, 49), (12, 56), (20.5, 55.2), (22.9, 54.4)), L["pl"]), 1939.69, 1939.74)
    W.take("a", both(spot(21.0, 52.27, 0.35), L["pl"]), 1939.69, 1939.74)
    W.take("b", L["pl"], 1939.74, 1944.0)
    W.take("s", both(L["pl"], cut(L["su40"], L["de"])), 1939.74, BARB)
    W.take("s", both(L["fi"], cut(L["su40"], L["fi40"])), 1940.2, BARB)
    W.take("s", both(tlkit.union(L["balt"], L["ro"]), L["su40"]), 1940.5, BARB)
    everything = tlkit.union(L["su"], L["su40"], L["balt"], L["pl"], L["ro"], L["de"], L["hu"], L["bg"], L["yu"], c("SVK", "CZE", "AUT"))
    KEY = ((JUL41, BARB, 1941.6), (SEP41, 1941.6, 1941.85), (DEC41, 1941.85, 1942.05), (MAY42, 1942.05, 1942.6), (SEP42, 1942.6, 1942.95), (FEB43, 1942.95, 1943.3), (JUL43, 1943.3, 1943.7), (JAN44, 1943.7, 1944.3), (JUN44, 1944.3, 1944.55), (AUG44, 1944.55, 1944.75), (NOV44, 1944.75, 1944.93), (DEC44, 1944.93, 1945.05),
           (FEB45, 1945.05, 1945.26), (APR45, 1945.26, 1945.34), (MAY45, 1945.34, END))
    box, BACK = tlkit.box(5, 38, 48, 62), lambda a: _B if a < 1944.7 else _B2 if a < 1945.2 else _C
    for line, a, b in KEY:
        back = BACK(a)
        z = zone(line, *back)
        W.take("s", cut(both(everything, box), z), a, b)
        W.take("b", both(both(everything, z), box), a, b)
    W.take("s", both(everything, box), END)
    # (what the Soviet Union's armies never came to: Greece, and Yugoslavia and Albania west and south of their line)
    W.take("a", L["yu"], END)
    W.take("a", both(L["yu"], cut(box, zone(NOV44, *_B2))), 1944.75, 1944.93)
    W.take("a", both(L["yu"], cut(box, zone(DEC44, *_B2))), 1944.93, 1945.05)
    W.take("a", both(L["yu"], cut(box, zone(FEB45, *_B2))), 1945.05, 1945.26)
    W.take("a", both(L["yu"], cut(box, zone(APR45, *_C))), 1945.26, 1945.34)
    W.take("a", both(L["yu"], cut(box, zone(MAY45, *_C))), 1945.34, END)
    # Crimea: Sevastopol; cut off in the winter of 1943–44
    crimea = tlkit.polygonal(tlkit.box(32.3, 44.2, 36.7, 46.1))
    W.take("s", both(L["su"], spot(33.55, 44.62, 0.35)), 1941.85, 1942.5)
    W.take("b", both(L["su"], crimea), 1943.7, 1944.36)
    # cut off by the sea, from the autumn of 1944: Courland, and East Prussia in 1945
    courland = zone([(23.0, 57.8), (23.1, 57.1), (22.9, 56.75), (22.3, 56.5), (21.6, 56.35), (20.8, 56.2)], (20.5, 57.9))
    W.take("b", both(L["balt"], courland), 1944.78, END)
    W.take("b", both(L["de"], zone([(19.4, 54.3), (20.1, 54.1), (20.8, 54.3), (20.9, 54.7), (20.4, 55.2)], (19.6, 55.2))), 1945.05, 1945.26)
    # Finland's war, 1941–1944
    fin = zone(FINLAND, (24.0, 70.5), (22.0, 65.0), (21.0, 59.8))
    W.take("b", both(tlkit.union(L["su"], L["fi"], L["fi40"]), fin), BARB, 1944.5)
    W.take("s", both(cut(L["su40"], L["fi40"]), tlkit.box(28, 60.0, 37, 71)), 1944.5)
    # Leningrad: cut off by land, never taken
    W.take("s", both(L["su"], zone([(29.0, 60.05), (29.4, 59.9), (30.2, 59.8), (30.6, 59.75), (31.1, 59.95)], (31.3, 60.3), (30.6, 60.35), (29.8, 60.25), smooth=0)), 1941.6, 1944.07)
    # ----- the north and the west -----
    W.take("b", L["dk"], 1940.27, 1945.343)
    W.take("b", both(L["no"], tlkit.box(4, 57, 13.2, 65.2)), 1940.27, 1940.44)
    W.take("b", L["no"], 1940.44, END)
    W.take("a", both(L["no"], tlkit.box(26, 69, 32, 72)), 1944.85)  # (east Finnmark, freed by the Soviet army in October 1944)
    low = tlkit.union(L["nl"], L["be"], L["lu"], fr0)
    jun40 = zone([(1.4, 50.1), (1.65, 50.12), (2.3, 49.93), (2.9, 49.85), (3.4, 49.55), (4.0, 49.45), (4.9, 49.5), (5.3, 49.55), (6.0, 49.48), (6.4, 49.45)], (7.5, 49.5), (8.0, 54.0), (2.0, 54.0), (1.2, 51.2))
    W.take("b", both(low, jun40), 1940.38, 1940.44)
    W.take("a", both(low, spot(2.4, 51.05, 0.38)), 1940.38, 1940.44)
    W.take("b", tlkit.union(low, L["corsica"]), 1942.86, 1944.4)
    W.take("b", cut(low, L["vichy"], L["corsica"]), 1940.44, 1942.86)
    W.take("a", L["corsica"], 1943.76)
    W.take("b", low, 1944.4, 1944.67)
    W.take("a", both(fr0, zone([(-2.0, 49.4), (-1.65, 49.3), (-1.4, 49.15), (-0.9, 49.1), (-0.55, 49.15), (-0.25, 49.2), (-0.1, 49.4)], (-0.2, 49.8), (-1.5, 49.9), smooth=0)), 1944.4, 1944.67)
    lowde = tlkit.union(low, L["de"], c("AUT"))
    W1 = [(3.4, 51.6), (3.6, 51.25), (4.4, 51.3), (5.3, 51.1), (5.8, 50.6), (6.0, 50.1), (6.2, 49.6), (6.0, 49.1), (6.1, 48.6), (5.9, 48.0), (5.6, 47.5), (6.3, 47.35), (7.0, 47.4)]
    W2 = [(3.2, 51.65), (4.2, 51.7), (5.0, 51.75), (5.8, 51.9), (6.1, 51.5), (6.15, 51.15), (6.35, 50.9), (6.3, 50.6), (6.2, 50.3), (6.15, 49.9), (6.4, 49.6), (6.7, 49.3), (7.3, 49.1), (8.0, 49.0), (8.15, 48.9), (7.8, 48.6), (7.6, 48.35), (7.1, 48.2), (7.1, 47.95), (7.5, 47.75), (7.55, 47.55)]
    W3 = W2[:8] + [(6.05, 50.45), (5.8, 50.38), (5.4, 50.32), (4.98, 50.22), (5.3, 49.98), (5.8, 49.86), (6.15, 49.85)] + W2[10:]
    W4 = [(3.2, 51.65), (4.2, 51.7), (5.0, 51.75), (5.8, 51.95), (6.05, 51.8), (6.2, 51.5), (6.2, 51.15), (6.5, 50.9), (6.45, 50.55), (6.3, 50.2), (6.2, 49.9), (6.45, 49.6), (6.7, 49.3), (7.3, 49.1), (8.0, 49.0), (8.15, 48.9), (7.85, 48.5), (7.6, 47.9), (7.55, 47.55)]
    W5 = [(4.2, 52.0), (5.4, 52.0), (5.45, 52.4), (6.0, 52.9), (7.1, 53.1), (7.9, 53.1), (8.6, 53.15), (9.3, 53.35), (10.1, 53.4), (10.7, 53.3), (11.3, 53.05), (11.9, 52.8), (12.0, 52.4), (11.8, 52.1), (12.1, 51.87), (12.7, 51.75), (12.95, 51.6), (12.7, 51.2), (12.75, 50.8), (12.4, 50.3), (12.7, 49.8), (13.0, 49.3), (13.2, 48.9), (12.5, 49.05), (12.0, 48.9), (11.3, 48.7), (10.6, 48.5), (10.2, 48.3), (9.8, 47.9), (9.3, 47.5)]
    W6 = [(11.4, 54.1), (11.45, 53.6), (11.6, 53.2), (11.9, 52.9), (12.0, 52.4), (11.9, 52.1), (12.1, 51.87), (12.7, 51.75), (12.7, 51.2), (12.9, 50.75), (13.0, 50.3), (13.45, 49.75), (14.0, 49.3), (14.5, 48.9), (14.6, 48.2), (14.5, 47.7), (14.4, 47.2), (13.9, 46.8), (13.7, 46.5)]
    sw = [(9.0, 40.0), (-7.0, 40.0), (-7.0, 53.0)]
    ALLW = tlkit.union(lowde, c("CZE", "CHE"))
    for line, a, b, back in ((W1, 1944.67, 1944.85, sw), (W2, 1944.85, 1944.95, sw), (W3, 1944.95, 1945.05, sw), (W4, 1945.05, 1945.2, sw), (W5, 1945.2, 1945.34, sw), (W6, 1945.34, None, [(13.5, 46.0), (9.0, 45.0)] + sw + [(3.0, 55.0), (8.0, 55.4)])):
        z = zone(line, *back)
        W.take("a", both(ALLW, z), a, b)
        if b and b < 1945.2:
            W.take("b", cut(low, z), a, b)
    W.take("b", cut(both(L["nl"], tlkit.box(4, 52.0, 8, 54)), zone(W5, *sw)), 1945.2, 1945.34)
    # ----- Italy and the Balkans -----
    W.take("b", tlkit.union(L["yu"], L["gr"], L["al"]), 1941.33, 1944.75)
    alb = zone([(19.6, 40.1), (20.0, 40.3), (20.4, 40.55), (20.7, 40.95)], (21.5, 40.8), (21.2, 39.0), (19.3, 39.5))
    W.take("a", both(L["al"], alb), 1940.95, 1941.33)
    W.take("b", both(L["gr"], tlkit.box(23.3, 34.6, 24.6, 35.8)), 1944.75, END)  # (Crete's west, held to the end)
    W.take("a", L["gr"], 1944.84)
    IT = {k: zone(v, (17.5, 43.0), (20.0, 40.0), (16.5, 34.0), (6.0, 36.5), (6.0, 41.4), (11.0, 41.0)) for k, v in {
        "sal": [(12.9, 41.0), (14.0, 41.1), (14.4, 41.2), (14.9, 41.55), (15.2, 42.1)], "win": [(12.9, 40.9), (13.75, 41.2), (13.85, 41.48), (14.1, 41.75), (14.3, 42.05), (14.6, 42.5)],
        "jun": [(11.0, 42.3), (11.7, 42.45), (12.4, 42.65), (13.2, 42.75), (14.2, 42.9)]}.items()}
    goth = zone([(9.9, 43.95), (10.3, 43.97), (11.0, 44.1), (11.5, 44.2), (12.0, 44.35), (12.5, 44.5)], (17.5, 43.5), (20.0, 40.0), (16.5, 34.0), (6.0, 36.5), (6.0, 43.4))
    po = zone([(8.6, 44.2), (9.5, 44.7), (10.3, 45.0), (11.1, 45.1), (11.9, 45.0), (12.6, 44.95)], (17.5, 43.5), (20.0, 40.0), (16.5, 34.0), (6.0, 36.5), (6.0, 43.4))
    sicily = tlkit.box(11.8, 36.0, 15.66, 38.5)
    W.take("a", both(L["it"], sicily), 1943.6, 1943.69)
    for z, a, b in ((IT["sal"], 1943.69, 1943.87), (IT["win"], 1943.87, 1944.42), (IT["jun"], 1944.42, 1944.6), (goth, 1944.6, 1945.28), (po, 1945.28, 1945.335)):
        W.take("a", both(L["it"], z), a, b)
    W.take("a", tlkit.union(L["it"], L["dod"]), 1945.335)
    # ----- North Africa: from the sea to the desert; the line's west is the Axis's -----
    def desert(*l):
        return zone(l, (l[-1][0], 19.0), (5.0, 19.0), (5.0, 38.5), smooth=0)
    north = tlkit.union(L["eg"], L["libya"], L["naf"])
    bar, agh, sol, ala, gaz = desert((26.0, 32.2), (25.95, 31.4), (25.6, 30.6)), desert((19.15, 31.2), (19.2, 30.2), (19.6, 29.0)), desert((25.2, 32.5), (25.15, 31.5), (24.9, 30.8)), desert((29.0, 31.6), (28.95, 30.8), (28.6, 29.9), (26.0, 28.8)), desert((23.0, 33.2), (23.0, 32.2), (22.6, 31.0))
    EG, LI = L["eg"], L["libya"]
    for z, a, b in ((bar, 1940.7, 1940.94), (agh, 1940.94, 1941.27), (sol, 1941.27, 1941.95), (agh, 1941.95, 1942.1), (gaz, 1942.1, 1942.48), (ala, 1942.48, 1942.845), (gaz, 1942.845, 1942.93)):
        W.take("b", both(EG, z), a, b)
        W.take("a", cut(LI, z), a, b)
    W.take("a", both(LI, spot(23.9, 32.05, 0.4)), 1941.3, 1941.95)  # (Tobruk, besieged from April to November 1941)
    W.take("a", LI, 1942.93)
    tun = c("TUN")
    tunis = zone([(8.9, 37.4), (9.2, 36.9), (9.4, 36.5), (9.3, 35.8), (8.9, 35.0), (8.9, 34.2), (9.6, 33.6), (10.3, 33.4), (10.9, 33.5)], (12.0, 35.0), (11.5, 37.6))
    W.take("b", both(tun, tunis), 1942.86, 1943.34)
    return W


V = tlkit.view
V_EU, V_POL, V_FIN, V_NOR = V(-9, 36, 42, 62), V(14, 48.8, 26, 55.6), V(20, 59.4, 35, 70), V(3.5, 54.5, 25, 70.5)
V_FR, V_WEST, V_UK, V_BALK = V(-4.5, 42.5, 9, 53.6), V(1.5, 48.3, 9.5, 52.6), V(-7, 49.5, 9.5, 59), V(13, 34.6, 30, 47)
V_EAST, V_NAF, V_IT = V(20, 43.5, 41, 60.5), V(8, 27.5, 33, 38.5), V(7.5, 36.3, 19, 46.5)
B = "battle"
STOPS = [
    stop(1939.7, "On 1 September 1939 Hitler's Germany attacks Poland. Two days later Britain and France go to war with Germany. In two weeks German tanks and aircraft have cut Poland's armies to pieces.", V_POL,
         [(B, 21.01, 52.23, "Warsaw"), ("flag", 15.3, 51.3, "de-1935"), ("flag", 23.6, 51.6, "pl-1928")]),
    stop(1939.78, "Germany and the Soviet Union have a secret deal to share out eastern Europe. On 17 September Soviet troops march in from the east, and by 6 October Poland is gone.", V(16, 48.6, 30, 55.8),
         [("capital", 21.01, 52.23, "Warsaw"), ("city", 23.69, 52.1, "Brest"), ("city", 24.03, 49.84, "Lviv")]),
    stop(1940.2, "In November 1939 the Soviet Union attacks Finland, which holds out for over three months in the snow. The peace of March 1940 costs Finland 9% of its land.", V_FIN,
         [("capital", 24.94, 60.17, "Helsinki"), (B, 28.75, 60.71, "Viipuri"), ("city", 30.32, 59.94, "Leningrad")]),
    stop(1940.35, "In April 1940 Germany takes Denmark in a day and lands all along Norway's coast, to keep Sweden's iron ore coming through Narvik. In June Norway falls too.", V_NOR,
         [("capital", 10.75, 59.91, "Oslo"), (B, 17.4, 68.44, "Narvik"), ("capital", 12.57, 55.68, "Copenhagen")]),
    stop(1940.42, "On 10 May 1940 Germany attacks in the west. Its tanks come through the Ardennes hills and reach the sea in ten days. From Dunkirk, ships take 338,000 trapped soldiers to England.", V_WEST,
         [(B, 2.38, 51.04, "Dunkirk"), (B, 4.95, 49.7, "Sedan"), ("capital", 2.35, 48.86, "Paris")]),
    stop(1940.48, "Paris falls on 14 June, and on 22 June France signs an armistice. Germany occupies the north and the coast; the rest is ruled from the town of Vichy. Italy has joined Germany.", V_FR,
         [("treaty", 2.9, 49.43, "Compiègne"), ("capital", 2.35, 48.86, "Paris"), ("city", 3.42, 46.13, "Vichy")]),
    stop(1940.74, "Britain fights on, with its empire. In the summer of 1940 its fighter planes beat back Germany's air force. Germany bombs its cities instead: in the war over 40,000 civilians are killed.", V_UK,
         [(B, -0.13, 51.51, "London"), ("city", -1.51, 52.41, "Coventry")]),
    stop(1941.1, "Italy attacks Egypt, and is thrown back across Libya. It attacks Greece from Albania, and is thrown back there too. Germany sends troops to help its ally.", V(13, 27.5, 34, 42.5),
         [(B, 23.95, 32.08, "Tobruk"), (B, 20.3, 40.15, "Klisura"), ("capital", 23.73, 37.98, "Athens")]),
    stop(1941.42, "In April 1941 Germany and its allies overrun Yugoslavia in twelve days, and Greece in three weeks. In May German parachute troops take the island of Crete.", V_BALK,
         [("capital", 20.46, 44.8, "Belgrade"), ("capital", 23.73, 37.98, "Athens"), (B, 24.0, 35.4, "Crete")]),
    stop(1941.54, "On 22 June 1941 Germany breaks its pact and attacks the Soviet Union, with 3.8 million men: the largest attack in history. In three weeks it's at Smolensk.", V_EAST,
         [(B, 31.6, 54.78, "Smolensk"), ("capital", 37.62, 55.75, "Moscow"), ("city", 27.56, 53.9, "Minsk")]),
    stop(1941.75, "By September 1941 Leningrad is cut off. The siege lasts 872 days, and hunger kills most of those who die. At Kyiv over 450,000 soldiers are surrounded, the most ever in one battle.", V_EAST,
         [(B, 30.6, 59.8, "Leningrad"), ("city", 30.52, 50.45, "Kyiv"), ("capital", 37.62, 55.75, "Moscow")]),
    stop(1941.94, "In early December 1941 German troops are under 30 km from the Kremlin, freezing. Then the Red Army strikes back, and Moscow is saved. On 11 December Germany declares war on the United States.", V(27, 50.5, 43, 60.5),
         [(B, 37.5, 55.9, "Moscow"), ("city", 30.32, 59.94, "Leningrad"), ("city", 32.05, 54.78, "Smolensk")]),
    stop(1942.3, "Behind the front, Nazi Germany and its helpers murder about six million Jews, two in three of Europe's, by shooting, hunger and gas: the Holocaust. Roma, Poles and many others are murdered too.", V(9, 45.5, 34, 57.5),
         [("city", 19.18, 50.03, "Auschwitz"), ("city", 22.05, 52.63, "Treblinka"), ("city", 23.59, 51.45, "Sobibor"), ("city", 30.45, 50.47, "Babyn Yar")]),
    stop(1942.72, "In the summer of 1942 Germany drives south for the Caucasus and its oil. By September its soldiers are fighting from house to house in Stalingrad, on the Volga.", V(31, 42.5, 50, 54),
         [(B, 44.51, 48.71, "Stalingrad"), ("city", 45.7, 43.32, "Grozny"), ("city", 39.7, 47.23, "Rostov")]),
    stop(1942.88, "In North Africa the Axis gets to El Alamein, 240 km from Cairo. In November 1942 the British break through there, and American and British troops land in Morocco and Algeria.", V(-12, 26.5, 34, 40),
         [("city", 28.95, 30.83, "El Alamein"), ("city", 3.06, 36.75, "Algiers"), ("city", -7.6, 33.6, "Casablanca")]),
    stop(1943.09, "At Stalingrad the Red Army surrounds the attackers. The last of them, frozen and starving, surrender on 2 February 1943. From now on Germany is retreating in the east.", V(31, 43.5, 48, 54),
         [("city", 44.51, 48.71, "Stalingrad"), (B, 40.0, 47.25, "Rostov"), ("city", 36.23, 49.99, "Kharkiv")]),
    stop(1943.37, "In May 1943 the last Axis troops in Africa surrender at Tunis: over 260,000 are taken prisoner in the campaign. In the Atlantic, the Allies are at last sinking the submarines that hunt their ships.", V(-32, 27, 20, 57),
         [("city", 10.18, 36.8, "Tunis"), ("ship", -24, 48, "")]),
    stop(1943.53, "In July 1943 Germany attacks at Kursk, in what may be the largest battle ever fought. The Red Army holds, and then drives forward itself. It won't stop until Berlin.", V(29, 46.5, 42, 56.5),
         [(B, 36.4, 50.8, "Kursk"), ("city", 36.23, 49.99, "Kharkiv"), ("city", 36.07, 52.97, "Orel")]),
    stop(1943.58, "British and American bombers attack Germany's cities, by night and by day. In one week of July 1943, 35,000 to 40,000 people die in Hamburg, most of them in a storm of fire.", V(-3, 48.5, 16, 56.5),
         [(B, 9.99, 53.55, "Hamburg"), ("city", 6.96, 50.94, "Cologne"), ("capital", 13.4, 52.52, "Berlin")]),
    stop(1943.78, "The Allies land in Sicily in July 1943, and in Italy in September. Mussolini falls, and Italy surrenders. German troops take over most of the country and fight on in the mountains.", V_IT,
         [(B, 14.6, 41.15, "Volturno"), ("capital", 12.5, 41.9, "Rome"), ("city", 14.77, 40.68, "Salerno")]),
    stop(1944.08, "In November 1943 the Red Army takes back Kyiv. On 27 January 1944 the siege of Leningrad ends. Up to 1.5 million people, soldiers and civilians, have died in it.", V_EAST,
         [("city", 30.32, 59.94, "Leningrad"), ("city", 30.52, 50.45, "Kyiv"), (B, 31.5, 49.25, "Korsun")]),
    stop(1944.45, "On 6 June 1944, D-Day, the Allies land in Normandy: the largest landing from the sea in history. Two days before, after months stuck below Monte Cassino, they have taken Rome.", V(-6, 40.5, 15.5, 53),
         [(B, -0.7, 49.15, "Normandy"), ("capital", 12.5, 41.9, "Rome"), ("capital", -0.13, 51.51, "London")]),
    stop(1944.62, "On 22 June 1944 the Red Army attacks in Belarus. In two months it breaks a whole German army group, and goes some 600 km, to the river Vistula: Germany's worst defeat.", V(17, 48.5, 34, 60),
         [(B, 21.4, 51.5, "Vistula"), ("city", 27.56, 53.9, "Minsk"), ("city", 30.2, 55.19, "Vitebsk")]),
    stop(1944.655, "On 1 August 1944 Warsaw rises against the Germans, with the Red Army close by. After 63 days the Germans crush it. 150,000 to 200,000 civilians die, and the city is razed.", V(17, 49.8, 25.5, 55),
         [(B, 21.01, 52.23, "Warsaw"), ("city", 22.57, 51.25, "Lublin")]),
    stop(1944.69, "The Allies break out of Normandy, and land in the south of France too. Paris is freed on 25 August 1944, and Brussels on 3 September.", V_FR,
         [("capital", 2.35, 48.86, "Paris"), ("capital", 4.35, 50.85, "Brussels"), ("city", 5.37, 43.3, "Marseille")]),
    stop(1944.86, "Germany's allies change sides as the Red Army comes: Romania in August 1944, Bulgaria and Finland in September. The Germans leave Greece, and Yugoslavia's partisans take Belgrade with Soviet help.", V(13, 35.5, 32, 49.5),
         [("capital", 26.1, 44.43, "Bucharest"), ("capital", 23.32, 42.7, "Sofia"), ("capital", 20.46, 44.8, "Belgrade"), ("capital", 23.73, 37.98, "Athens")]),
    stop(1944.98, "In December 1944 Germany throws its last reserves at the Americans in the Ardennes. It drives a bulge about 90 km deep into their line, runs out of fuel, and is pushed back.", V(2.8, 48.8, 8.6, 52.2),
         [(B, 5.72, 50.0, "Bastogne"), ("city", 4.4, 51.22, "Antwerp"), ("capital", 6.13, 49.61, "Luxembourg")]),
    stop(1945.12, "In January 1945 the Red Army goes from the Vistula to the Oder in just over two weeks. On 27 January it frees Auschwitz, where 1.1 million people were murdered. Millions of Germans flee west.", V(10.5, 46.5, 24, 56.5),
         [(B, 14.65, 52.58, "Oder"), ("city", 19.18, 50.03, "Auschwitz"), ("capital", 13.4, 52.52, "Berlin"), ("city", 20.5, 54.71, "Königsberg")]),
    stop(1945.31, "In March 1945 the Allies cross the Rhine. On 25 April Americans and Soviets shake hands at Torgau on the Elbe: Germany is cut in two. On the way they find the camps, full of the dead and dying.", V(4, 46.5, 18, 55.2),
         [("city", 13.01, 51.56, "Torgau"), (B, 13.4, 52.52, "Berlin"), ("city", 9.91, 52.76, "Bergen-Belsen"), ("city", 11.25, 51.02, "Buchenwald")]),
    stop(1945.345, "Hitler kills himself in Berlin on 30 April, and the city falls on 2 May. On 8 May 1945 Germany surrenders. It's the end of the war in Europe; against Japan it goes on until September.", V_EU,
         [("capital", 13.4, 52.52, "Berlin"), ("capital", 14.42, 50.09, "Prague")]),
    stop(1945.5, "In the whole war 60 to 75 million people have died, most of them civilians; 27 million were Soviet. The armies have met in the middle of Europe, and it will stay divided for over 40 years.", V_EU,
         [("capital", 13.4, 52.52, "Berlin"), ("capital", 21.01, 52.23, "Warsaw"), ("capital", 2.35, 48.86, "Paris"), ("capital", 37.62, 55.75, "Moscow")]),
]
BRIEFS = """
Germany attacks Poland
Poland is shared out
The Winter War in Finland
Denmark and Norway fall
Dunkirk
France falls
The Battle of Britain
Italy is thrown back
Yugoslavia, Greece and Crete fall
Germany attacks the Soviet Union
Leningrad is cut off; Kyiv falls
Moscow is saved
The Holocaust
Stalingrad and the Caucasus
El Alamein, and landings in Africa
Germany surrenders at Stalingrad
The end in Africa; the Atlantic
Kursk
Bombs on Germany's cities
Italy surrenders
The siege of Leningrad ends
D-Day
The Red Army reaches the Vistula
Warsaw rises
Paris is free
Germany's allies change sides
The Battle of the Bulge
From the Vistula to the Oder
The armies meet on the Elbe
Germany surrenders
Over 60 million dead; Europe divided
"""
MOMENTS = [s["y"] for s in STOPS]
AR = lambda col, *p, at, to=None, name=None, dot=False, **k: route(list(p), at, col, name, kind="arrow", slim=True, to=to, dot=dot, sea=False, **k)
SEA = lambda col, *p, at, name=None, dot=False: route(list(p), at, col, name, kind="arrow", slim=True, dot=dot, sea=True)
BROWN, BLUE, RED = "#ffd9a0", "#a9c8ff", "#ffb3b3"
ROUTES = {
    "pl1": AR(BROWN, (17.0, 51.2), (18.6, 51.6), (20.4, 52.0), at=1939.7), "pl2": AR(BROWN, (20.6, 53.8), (21.3, 53.2), (21.6, 52.6), at=1939.7),
    "su39": AR(RED, (28.5, 53.6), (26.0, 53.0), (24.0, 52.3), at=1939.78), "su39b": AR(RED, (27.5, 49.8), (26.0, 49.8), (24.4, 49.85), at=1939.78),
    "win": AR(RED, (31.3, 60.1), (30.0, 60.4), (28.95, 60.65), at=1940.2),
    "nor": SEA(BROWN, (9.0, 54.6), (6.0, 58.0), (5.0, 60.3), at=1940.35), "nar": SEA(BROWN, (4.8, 61.5), (9.5, 66.5), (15.6, 68.3), at=1940.35),
    "sed": AR(BROWN, (6.6, 50.2), (4.9, 49.75), (3.2, 49.9), (1.8, 50.2), at=1940.42), "dun": SEA(BLUE, (2.3, 51.1), (1.45, 51.15), at=1940.42),
    "fr1": AR(BROWN, (2.5, 50.0), (2.0, 48.0), (0.0, 46.0), (-1.0, 44.2), at=1940.48), "fr2": AR(BROWN, (4.6, 49.4), (4.8, 47.8), (4.8, 46.4), at=1940.48),
    "blz": AR(BROWN, (2.6, 50.6), (1.2, 51.1), (0.2, 51.45), over=True, at=1940.74), "blz2": AR(BROWN, (3.4, 51.4), (1.5, 52.2), (-1.1, 52.4), over=True, at=1940.74),
    "lib": AR(BLUE, (26.6, 31.2), (24.0, 31.7), (21.0, 31.4), (19.6, 30.5), at=1941.1), "alb": AR(BLUE, (21.2, 39.7), (20.8, 40.0), (20.4, 40.4), at=1941.1),
    "yu": AR(BROWN, (22.9, 42.6), (21.8, 43.4), (20.7, 44.5), at=1941.42), "gr": AR(BROWN, (23.0, 41.6), (22.4, 40.0), (23.5, 38.3), at=1941.42), "crete": AR(BROWN, (23.6, 37.6), (23.8, 36.6), (24.0, 35.7), over=True, at=1941.42),
    "bar1": AR(BROWN, (21.7, 55.0), (24.5, 56.6), (28.0, 57.6), at=1941.54), "bar2": AR(BROWN, (22.8, 52.6), (27.0, 53.8), (31.0, 54.7), at=1941.54), "bar3": AR(BROWN, (23.8, 50.4), (26.5, 50.6), (29.6, 50.3), at=1941.54),
    "len": AR(BROWN, (27.9, 57.5), (29.0, 58.6), (30.5, 59.5), at=1941.75), "kyi": AR(BROWN, (32.6, 53.5), (33.0, 52.0), (33.2, 50.3), at=1941.75),
    "mos": AR(BROWN, (33.0, 55.0), (35.0, 55.3), (36.5, 55.65), at=1941.94),
    "blue1": AR(BROWN, (37.4, 50.2), (40.5, 49.2), (43.9, 48.75), at=1942.72), "blue2": AR(BROWN, (38.8, 47.6), (40.6, 46.4), (43.6, 44.0), at=1942.72),
    "ala": AR(BLUE, (28.95, 30.7), (26.5, 31.1), (23.6, 31.8), at=1942.88), "torch1": SEA(BLUE, (-11.6, 34.6), (-8.2, 33.8), at=1942.88), "torch2": SEA(BLUE, (-6.5, 35.9), (-2.0, 36.3), (2.8, 36.95), at=1942.88),
    "sta": AR(RED, (43.0, 49.7), (42.0, 48.8), (40.6, 47.7), at=1943.09), "sta2": AR(RED, (39.8, 50.6), (38.8, 50.3), (37.9, 50.0), at=1943.09),
    "conv": SEA(BLUE, (-30.5, 47.5), (-20, 50.0), (-8.5, 51.0), at=1943.37),
    "kur1": AR(BROWN, (36.3, 50.4), (36.4, 50.75), (36.5, 51.2), at=1943.53), "kur2": AR(BROWN, (36.0, 52.75), (36.1, 52.4), (36.2, 52.05), at=1943.53),
    "bomb": AR(BLUE, (0.2, 53.0), (4.5, 54.0), (9.4, 53.65), over=True, at=1943.58),
    "sic": SEA(BLUE, (12.0, 36.5), (13.3, 36.5), (14.6, 36.85), at=1943.78), "sal": SEA(BLUE, (12.7, 38.7), (13.6, 39.7), (14.6, 40.5), at=1943.78),
    "kyv": AR(RED, (33.6, 50.9), (32.0, 50.7), (30.9, 50.5), at=1944.08), "nov": AR(RED, (32.0, 58.6), (31.0, 58.8), (30.0, 59.0), at=1944.08),
    "dday": SEA(BLUE, (-1.1, 50.6), (-0.9, 50.0), (-0.7, 49.45), at=1944.45), "rome": AR(BLUE, (13.7, 41.35), (13.1, 41.6), (12.65, 41.85), at=1944.45),
    "bag1": AR(RED, (30.8, 54.7), (27.5, 54.3), (23.8, 54.0), at=1944.62), "bag2": AR(RED, (29.6, 52.6), (26.0, 52.4), (22.3, 51.9), at=1944.62),
    "fr44": AR(BLUE, (-0.5, 48.9), (2.2, 49.0), (4.2, 50.6), at=1944.69), "drag": AR(BLUE, (6.0, 43.6), (4.9, 45.0), (5.0, 47.0), at=1944.69),
    "ro44": AR(RED, (28.0, 47.0), (26.9, 45.4), (24.5, 44.2), (21.0, 44.7), at=1944.86), "bg44": AR(RED, (28.0, 44.4), (26.2, 43.4), (23.7, 42.8), at=1944.86),
    "bul": AR(BROWN, (6.6, 50.3), (5.9, 50.2), (5.15, 50.18), at=1944.98),
    "od1": AR(RED, (21.0, 52.0), (18.0, 52.4), (14.95, 52.5), at=1945.12), "od2": AR(RED, (21.0, 50.6), (19.0, 50.8), (17.2, 51.0), at=1945.12),
    "rh": AR(BLUE, (6.6, 51.7), (9.0, 52.0), (11.6, 52.1), at=1945.31), "rh2": AR(BLUE, (8.2, 50.0), (10.3, 50.6), (12.6, 51.2), at=1945.31), "bln": AR(RED, (14.6, 52.5), (14.1, 52.55), (13.6, 52.55), at=1945.31),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.03)


def FRONTS():
    # where the fighting was at each moment: a coast with an enemy across the water, or a border no one was fighting on, is no front line
    box, no = tlkit.box, tlkit.box(0, 0, 0, 0)
    africa, east, west, italy = box(8, 25, 33, 37.4), tlkit.union(box(20, 45, 50, 71), box(33, 42, 50, 46)), box(-2, 43, 14, 53.6), box(12.2, 40.8, 15.4, 43.5)
    FIGHT = ((1939, box(20, 48, 26, 55)), (1939.75, no), (1940.4, box(1, 49, 8.3, 51.3)), (1940.45, no), (1941, tlkit.union(box(18, 39, 22, 41.2), africa)), (1941.4, africa), (1941.5, tlkit.union(east, africa)), (1943.35, east), (1943.7, tlkit.union(east, italy)),
             (1944.4, tlkit.union(east, west, box(10.2, 40, 15, 45))), (1944.7, tlkit.union(box(12.8, 40, 32, 62), west)), (1945.2, box(4, 43, 30, 58)), (1945.4, no))
    fight = lambda y: [g for a, g in FIGHT if a <= y][-1]
    t = spans([y for y in MOMENTS if y < 1945.4], 1945.4)
    return war().fronts(t, pairs=("ab",), within=fight, least=0.4) + war().fronts([q for q in t if q[0] > BARB], pairs=("sb",), within=fight, least=0.4)
