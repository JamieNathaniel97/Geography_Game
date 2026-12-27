"""Islands that changed hands apart from the mainland near them, for the world stories (tools/build_timelines.py; jobs/OVERNIGHT6.md).

The stories' states come from a coarse map that leaves most islands out, and tools/storycoast.py gives each one to whoever holds
the nearest coast of the same present-day country. Round the Aegean, the Ionian Sea, the Adriatic and the Baltic that's often
wrong: Lesbos, Chios and Samos turned Ottoman with the coast of Thrace, a hundred years and more too early; Corfu, which never
was, did too; and Gotland and Saaremaa, Denmark's until 1645, were Sweden's. So here is who held them, by year.

A story asks for them with
    ISLES = {"sets": "aegean ionian", "byz": "byzantium", "ottoman": "ottoman"}      whose holder each name of the table is
             "byz": [("byzantium", None, 1204.35), ("byzantium", 1261.6, 1396)]      (only in those years: when the story draws it)
             "own": {"lesbos": [(-546, -479, "persia")]}                             (its own dates for a group: antiquity)
Each group of islands is then a piece of its own ("isle-lesbos"), with the holder it has at each of the story's moments, and no
other piece has it. A group held by nobody in the story stays grey.
Two towns on Morocco's coast are here as well: Ceuta and Melilla, Portugal's and Spain's for centuries, on land that was never theirs.

Facts: English Wikipedia, in my own words: "Lesbos", "Chios", "Samos", "Lemnos", "Thasos", "Samothrace", "Skyros", "Skopelos",
"Naxos", "Tinos", "Duchy of the Archipelago", "Triarchy of Negroponte", "Euboea", "Kythira", "Corfu", "Lefkada", "Cephalonia",
"Zakynthos", "County palatine of Cephalonia and Zakynthos", "Rhodes", "Axis occupation of Greece", "Gotland", "Saaremaa", "Hiiumaa",
"Rügen", "Usedom", "Krk", "Cres", "Pag (island)", "Dugi Otok", "Ugljan", "Brač", "Hvar", "Vis (island)", "Korčula", "Lastovo", "Mljet", "Governorate of Dalmatia",
"Treaties of Rome (1941)", "History of Malta", "Balearic Islands", "Mallorca", "Menorca", "Earldom of Orkney", "Kingdom of the Isles", "Zanzibar",
"Bissagos Islands", "Bioko", "Sherbro Island", "Ceuta", "Melilla", "Curonian Spit", "Hormuz Island",
"Dahlak Archipelago", "Amami Islands", "Kuril Islands", and those named beside a line. Dates are to the nearest year or so, and a group follows its main island.
"""
import functools

import shapely

import storycoast
import tlkit

# where they are: boxes (west, south, east, north) round the islands' middles, on Natural Earth's 1:10m coast; and the country they're in today
WHERE = {
    "lesbos": ("Lesbos", "GRC", [(25.7, 38.93, 26.6, 39.42)]),
    "chios": ("Chios", "GRC", [(25.4, 38.1, 26.3, 38.75)]),
    "samos": ("Samos and Ikaria", "GRC", [(25.95, 37.52, 27.1, 37.95)]),
    "limnos": ("Lemnos", "GRC", [(24.8, 39.4, 25.6, 40.1)]),
    "thasos": ("Thasos and Samothrace", "GRC", [(24.4, 40.3, 25.8, 40.9)]),
    "sporades": ("Skyros and the Sporades", "GRC", [(23.3, 38.72, 24.8, 39.45)]),
    "tinos": ("Tinos", "GRC", [(25.0, 37.5, 25.3, 37.7)]),
    "cyclades": ("The Cyclades", "GRC", [(24.15, 36.3, 25.94, 38.05)]),
    "euboea": ("Euboea", "GRC", [(23.6, 38.4, 24.0, 38.71)]),
    "rhodes": ("Rhodes and the Dodecanese", "GRC", [(26.1, 35.2, 28.4, 36.99), (26.4, 36.9, 27.4, 37.519)]),
    "kythira": ("Kythira", "GRC", [(22.8, 35.8, 23.4, 36.4)]),
    "corfu": ("Corfu", "GRC", [(19.3, 39.1, 20.3, 39.95)]),
    "lefkada": ("Lefkada", "GRC", [(20.5, 38.52, 20.9, 38.9)]),
    "cephalonia": ("Cephalonia and Ithaca", "GRC", [(20.3, 38.0, 20.9, 38.51)]),
    "zakynthos": ("Zakynthos", "GRC", [(20.55, 37.6, 21.0, 37.95)]),
    "krk": ("Krk", "HRV", [(14.55, 45.0, 14.75, 45.2)]),
    "cres": ("Cres and Lošinj", "HRV", [(14.2, 44.4, 14.54, 45.1)]),
    "rab": ("Rab", "HRV", [(14.64, 44.7, 14.9, 44.92)]),
    "pag": ("Pag", "HRV", [(14.95, 44.35, 15.3, 44.7)]),
    "zadar": ("The islands off Zadar and Šibenik", "HRV", [(14.5, 43.95, 15.24, 44.42), (15.0, 43.55, 16.0, 44.05)]),
    "hvar": ("Brač and Hvar", "HRV", [(16.4, 43.07, 17.4, 43.42)]),
    "vis": ("Vis, Šolta and Čiovo", "HRV", [(15.7, 42.9, 16.39, 43.52)]),
    "korcula": ("Korčula", "HRV", [(16.6, 42.85, 17.25, 43.06)]),
    "lastovo": ("Lastovo", "HRV", [(16.4, 42.6, 17.1, 42.84)]),
    "mljet": ("Mljet", "HRV", [(17.2, 42.6, 17.7, 42.9), (17.84, 42.5, 18.12, 42.78)]),
    "gotland": ("Gotland", "SWE", [(18.0, 56.8, 19.4, 58.1)]),
    "saaremaa": ("Saaremaa", "EST", [(21.7, 57.8, 23.45, 58.7)]),
    "hiiumaa": ("Hiiumaa", "EST", [(22.0, 58.71, 23.3, 59.15)]),
    "rugen": ("Rügen", "DEU", [(13.0, 54.15, 13.8, 54.75)]),
    "usedom": ("Usedom", "DEU", [(13.6, 53.8, 14.3, 54.149)]),
    "orkney": ("Orkney", "GBR", [(-3.5, 58.7, -2.3, 59.45)]),
    "shetland": ("Shetland", "GBR", [(-2.1, 59.8, -0.6, 60.9)]),
    "hebrides": ("The Hebrides", "GBR", [(-7.9, 55.5, -5.0, 58.6)]),
    "mallorca": ("Mallorca and Menorca", "ESP", [(2.3, 39.0, 4.4, 40.2)]),
    "ibiza": ("Ibiza", "ESP", [(1.1, 38.5, 1.7, 39.2)]),
    "malta": ("Malta", "MLT", [(14.1, 35.7, 14.65, 36.15)]),
    "zanzibar": ("Zanzibar and Pemba", "TZA", [(39.1, -6.6, 39.95, -4.8)]),
    "bijagos": ("The Bijagós Islands", "GNB", [(-16.6, 10.8, -15.4, 11.75)]),
    "bioko": ("Bioko", "GNQ", [(8.3, 3.1, 9.05, 3.85)]),
    "sherbro": ("Sherbro Island", "SLE", [(-13.2, 7.3, -12.4, 7.75)]),
    "neringa": ("The Curonian Spit", "LTU", [(20.9, 55.25, 21.2, 55.72)]),
    "hormuz": ("Hormuz and Qeshm", "IRN", [(55.2, 26.5, 56.6, 27.2)]),
    "dahlak": ("The Dahlak Islands", "ERI", [(39.5, 15.2, 40.8, 16.4)]),
    "amami": ("The Amami Islands", "JPN", [(128.0, 27.0, 130.1, 28.6)]),
    "okinawa": ("Okinawa and the islands to its south-west", "JPN", [(122.8, 24.0, 128.5, 26.95), (127.7, 26.95, 127.999, 27.15)]),
    "kurils": ("The Kuril Islands north of Iturup", "RUS", [(149.3, 45.55, 156.8, 51.0)]),
    "skurils": ("The Kuril Islands from Iturup south", "RUS", [(145.3, 43.3, 149.25, 45.549)]),
    "ceuta": ("Ceuta", "ESP", [(-5.41, 35.85, -5.2, 35.95)]),
    "melilla": ("Melilla", "ESP", [(-3.05, 35.2, -2.85, 35.4)]),
}
TOWNS = {"ceuta", "melilla"}  # (on a mainland: only the town itself is cut out of the land round it)
SETS = {"aegean": "lesbos chios samos limnos thasos sporades tinos cyclades euboea rhodes kythira", "ionian": "corfu lefkada cephalonia zakynthos", "adriatic": "krk cres rab pag zadar",
        "dalmatia": "krk cres rab pag zadar hvar vis korcula lastovo mljet", "baltic": "gotland saaremaa hiiumaa rugen usedom", "northern": "orkney shetland hebrides", "balearics": "mallorca ibiza", "plazas": "ceuta melilla"}  # (a group's own name works as well)

# who held them: (from, to, who). byz: Byzantium, and its heirs at Nicaea; latin: the Latin Empire and its lords, to 1261; lords: such lords after it
# (the dukes of Naxos, the Orsini and Tocco counts); genoa: Genoa's families and companies; samos: the island's own prince, under the sultan
# 1941–1944: Lesbos, Chios and Lemnos were Germany's, Thasos and Samothrace Bulgaria's, the others Italy's until September 1943 and then Germany's (Rhodes to May 1945)
def _but(dates, *own):
    """These dates, with `own` in their place for as long as each of those lasts (None: nobody's)."""
    for a, b, who in own:
        dates = [d for x, y, w in dates for d in ((x, a if y is None else min(y, a), w), (max(x, b), y, w)) if d[1] is None or d[0] < d[1]] + ([(a, b, who)] if who else [])
    return sorted(dates, key=lambda d: d[0])


DALMATIA = [(535, 1000.5, "byz"), (1000.5, 1069, "venice"), (1069, 1115.6, "croatia"), (1115.6, 1181, "venice"), (1181, 1202.9, "croatia"), (1202.9, 1358.1, "venice"), (1358.1, 1409.5, "croatia"), (1409.5, 1797.45, "venice"),
            (1797.45, 1805.98, "austria"), (1805.98, 1809.8, "italy"), (1809.8, 1813.9, "france"), (1813.9, 1918.85, "austria"), (1918.85, 1920.87, "italy"), (1920.87, 1941.33, "yugoslavia"), (1941.33, 1943.7, "italy"),
            (1943.7, 1945.28, "germany"), (1945.28, 1991.48, "yugoslavia"), (1991.48, None, "croatia")]
HELD = {
    "lesbos": [(395, 1204.35, "byz"), (1204.35, 1225, "latin"), (1225, 1355.5, "byz"), (1355.5, 1462.7, "genoa"), (1462.7, 1912.9, "ottoman"), (1912.9, 1941.34, "greece"), (1941.34, 1944.69, "germany"), (1944.69, None, "greece")],
    "chios": [(395, 1204.35, "byz"), (1204.35, 1225, "latin"), (1225, 1304, "byz"), (1304, 1329, "genoa"), (1329, 1346.7, "byz"), (1346.7, 1566.3, "genoa"),
              (1566.3, 1912.95, "ottoman"), (1912.95, 1941.34, "greece"), (1941.34, 1944.69, "germany"), (1944.69, None, "greece")],
    "samos": [(395, 1204.35, "byz"), (1204.35, 1225, "latin"), (1225, 1304, "byz"), (1304, 1329, "genoa"), (1329, 1346.7, "byz"), (1346.7, 1475.5, "genoa"),
              (1475.5, 1834.4, "ottoman"), (1834.4, 1912.9, "samos"), (1912.9, 1941.35, "greece"), (1941.35, 1943.7, "italy"), (1943.88, 1944.77, "germany"), (1944.77, None, "greece")],
    "limnos": [(395, 1204.35, "byz"), (1204.35, 1261.55, "latin"), (1261.55, 1278, "lords"), (1278, 1453.4, "byz"), (1453.4, 1456.5, "genoa"), (1456.5, 1464, "ottoman"),
               (1464, 1479.1, "venice"), (1479.1, 1912.8, "ottoman"), (1912.8, 1941.32, "greece"), (1941.32, 1944.79, "germany"), (1944.79, None, "greece")],
    "thasos": [(395, 1204.35, "byz"), (1204.35, 1225, "latin"), (1225, 1434, "byz"), (1434, 1455.8, "genoa"), (1455.8, 1912.83, "ottoman"), (1912.83, 1941.34, "greece"),
               (1941.34, 1944.79, "bulgaria"), (1944.79, None, "greece")],
    "sporades": [(395, 1207, "byz"), (1207, 1261.55, "latin"), (1261.55, 1277, "lords"), (1277, 1453.5, "byz"), (1453.5, 1538.5, "venice"), (1538.5, 1830.09, "ottoman"),
                 (1830.09, 1941.35, "greece"), (1941.45, 1943.7, "italy"), (1943.7, 1944.79, "germany"), (1944.79, None, "greece")],
    "tinos": [(395, 1207, "byz"), (1207, 1261.55, "latin"), (1261.55, 1390, "lords"), (1390, 1715.45, "venice"), (1715.45, 1830.09, "ottoman"), (1830.09, 1941.35, "greece"), (1941.35, 1943.7, "italy"),
              (1943.7, 1944.79, "germany"), (1944.79, None, "greece")],
    "cyclades": [(395, 1207, "byz"), (1207, 1261.55, "latin"), (1261.55, 1566.5, "lords"), (1566.5, 1830.09, "ottoman"), (1830.09, 1941.35, "greece"), (1941.35, 1943.7, "italy"),
                 (1943.7, 1944.79, "germany"), (1944.79, None, "greece")],
    "euboea": [(395, 1204.35, "byz"), (1204.35, 1261.55, "latin"), (1261.55, 1390, "lords"), (1390, 1470.53, "venice"), (1470.53, 1830.09, "ottoman"), (1830.09, 1941.33, "greece"),
               (1941.33, 1943.7, "italy"), (1943.7, 1944.79, "germany"), (1944.79, None, "greece")],
    "rhodes": [(395, 1204.35, "byz"), (1249, 1309.6, "byz"), (1309.6, 1522.98, "hospital"), (1522.98, 1912.35, "ottoman"), (1912.35, 1943.7, "italy"), (1943.7, 1945.35, "germany"), (1945.35, 1947.2, "britain"), (1947.2, None, "greece")],
    "kythira": [(395, 1204.35, "byz"), (1207, 1797.5, "venice"), (1797.5, 1798.83, "france"), (1807.6, 1809.8, "france"), (1809.8, 1864.4, "britain"), (1864.4, 1941.35, "greece"), (1941.35, 1943.7, "italy"), (1943.7, 1944.68, "germany"), (1944.68, None, "greece")],
    # (the Ionian Islands: France's 1797–1799; then a republic of their own under Russia and Turkey; France's again from 1807, and Britain's from 1809, Corfu only from 1814)
    # (Normans from Sicily held Corfu in 1081–1084 and 1147–1149; Venice, from 1207; Epirus, from 1214; the kings of Sicily and Naples, from 1259; Venice, from 1386)
    "corfu": [(395, 1204.35, "byz"), (1207, 1214, "venice"), (1214, 1259, "epirus"), (1259, 1386.4, "naples"), (1386.4, 1797.5, "venice"), (1797.5, 1799.17, "france"), (1807.6, 1814.45, "france"), (1814.45, 1864.4, "britain"), (1864.4, 1941.32, "greece"),
              (1941.32, 1943.73, "italy"), (1943.73, 1944.78, "germany"), (1944.78, None, "greece")],
    "lefkada": [(395, 1204.35, "byz"), (1204.35, 1295, "epirus"), (1295, 1479.6, "lords"), (1479.6, 1684.6, "ottoman"), (1684.6, 1797.5, "venice"), (1797.5, 1798.83, "france"), (1807.6, 1810.3, "france"), (1810.3, 1864.4, "britain"), (1864.4, 1941.33, "greece"),
                (1941.33, 1943.72, "italy"), (1943.72, 1944.7, "germany"), (1944.7, None, "greece")],
    "cephalonia": [(395, 1185, "byz"), (1185, 1479.6, "lords"), (1479.6, 1500.98, "ottoman"), (1500.98, 1797.5, "venice"), (1797.5, 1798.83, "france"), (1807.6, 1809.8, "france"), (1809.8, 1864.4, "britain"), (1864.4, 1941.33, "greece"),
                   (1941.33, 1943.72, "italy"), (1943.72, 1944.7, "germany"), (1944.7, None, "greece")],
    "zakynthos": [(395, 1185, "byz"), (1185, 1479.6, "lords"), (1479.6, 1482, "ottoman"), (1482, 1797.5, "venice"), (1797.5, 1798.83, "france"), (1807.6, 1809.8, "france"), (1809.8, 1864.4, "britain"), (1864.4, 1941.33, "greece"),
                  (1941.33, 1943.7, "italy"), (1943.7, 1944.7, "germany"), (1944.7, None, "greece")],
    "krk": [(535, 1000.5, "byz"), (1000.5, 1358.1, "venice"), (1358.1, 1480.1, "croatia"), (1480.1, 1797.45, "venice"), (1797.45, 1805.98, "austria"), (1805.98, 1809.8, "italy"), (1809.8, 1813.8, "france"),
            (1813.8, 1918.87, "austria"), (1918.87, 1920.87, "italy"), (1920.87, 1941.33, "yugoslavia"), (1941.33, 1943.7, "italy"), (1943.7, 1945.3, "germany"), (1945.3, 1991.48, "yugoslavia"), (1991.48, None, "croatia")],
    "cres": [(535, 1000.5, "byz"), (1000.5, 1358.1, "venice"), (1358.1, 1409.5, "croatia"), (1409.5, 1797.45, "venice"), (1797.45, 1805.98, "austria"), (1805.98, 1809.8, "italy"), (1809.8, 1813.8, "france"),
             (1813.8, 1918.87, "austria"), (1918.87, 1943.7, "italy"), (1943.7, 1945.3, "germany"), (1945.3, 1991.48, "yugoslavia"), (1991.48, None, "croatia")],
    # (Dalmatia's other islands: Byzantium's towns' first; then Venice's and the kings of Croatia's, Hungary's from 1102, by turns. In 1941 Italy took them all but Pag, Brač and Hvar,
    # which went to the new Croatian state; when Italy gave up in September 1943 Germany landed on most of them, but Vis and Lastovo stayed the Partisans')
    "rab": DALMATIA,
    "pag": _but(DALMATIA, (1941.33, 1945.28, "ndh")),
    "zadar": _but(DALMATIA, (1944.83, 1945.28, "yugoslavia")),
    "hvar": _but(DALMATIA, (1115.6, 1278, "croatia"), (1358.1, 1420.5, "croatia"), (1941.33, 1943.7, "ndh"), (1944.75, 1945.28, "yugoslavia")),
    "vis": _but(DALMATIA, (1115.6, 1278, "croatia"), (1358.1, 1420.5, "croatia"), (1811.2, 1815.5, "britain"), (1943.7, 1945.28, "yugoslavia")),
    "korcula": _but(DALMATIA, (1069, 1255, "croatia"), (1358.1, 1420.3, "croatia"), (1813.1, 1815.55, "britain"), (1943.7, 1943.95, "yugoslavia"), (1944.7, 1945.28, "yugoslavia")),
    "lastovo": _but(DALMATIA, (1000.5, 1252, None), (1252, 1808.1, "ragusa"), (1808.1, 1813.05, "france"), (1813.05, 1815.5, "britain"), (1918.85, 1943.69, "italy"), (1943.69, 1945.28, "yugoslavia")),
    "mljet": _but(DALMATIA, (1000.5, 1345, None), (1345, 1808.1, "ragusa"), (1808.1, 1813.9, "france"), (1944.75, 1945.28, "yugoslavia")),
    "gotland": [(1000, 1361.57, "sweden"), (1361.57, 1398.3, "denmark"), (1398.3, 1408.7, "order"), (1408.7, 1645.62, "denmark"), (1645.62, None, "sweden")],
    "saaremaa": [(1227.1, 1559.7, "order"), (1559.7, 1645.62, "denmark"), (1645.62, 1710.7, "sweden"), (1710.7, 1917.8, "russia"), (1917.8, 1918.87, "germany"), (1918.87, 1940.5, "estonia"),
                 (1940.5, 1941.76, "ussr"), (1941.76, 1944.9, "germany"), (1944.9, 1991.63, "ussr"), (1991.63, None, "estonia")],
    "hiiumaa": [(1227.1, 1563, "order"), (1563, 1710.7, "sweden"), (1710.7, 1917.8, "russia"), (1917.8, 1918.87, "germany"), (1918.87, 1940.5, "estonia"),
                (1940.5, 1941.8, "ussr"), (1941.8, 1944.76, "germany"), (1944.76, 1991.63, "ussr"), (1991.63, None, "estonia")],
    "rugen": [(700, 1168.45, "rani"), (1168.45, 1325.9, "denmark"), (1325.9, 1648.8, "pomerania"), (1648.8, 1815.8, "sweden"), (1815.8, None, "prussia")],
    "usedom": [(1121, 1648.8, "pomerania"), (1648.8, 1720.1, "sweden"), (1720.1, None, "prussia")],
    "orkney": [(875, 1472, "norway"), (1472, 1707.33, "scotland"), (1707.33, None, "britain")],
    "shetland": [(875, 1472, "norway"), (1472, 1707.33, "scotland"), (1707.33, None, "britain")],
    "hebrides": [(1098, 1266.5, "norway"), (1266.5, 1707.33, "scotland"), (1707.33, None, "britain")],  # (kings of their own before, as often after 1098 as well)
    # (Mallorca: "Taifa of Majorca", "Banu Ghaniya"; Menorca stayed Muslim, paying Aragon, until 1287)
    "mallorca": [(534.5, 707, "byz"), (902.9, 1016, "cordoba"), (1016, 1116.2, "taifa"), (1116.2, 1203.8, "almoravid"), (1203.8, 1229.99, "almohad"), (1229.99, None, "aragon")],
    "ibiza": [(534.5, 707, "byz"), (902.9, 1016, "cordoba"), (1016, 1116.2, "taifa"), (1116.2, 1187.5, "almoravid"), (1187.5, 1235.6, "almohad"), (1235.6, None, "aragon")],
    # (Malta: Rome's western half's from 395, though Vandals and Goths may have had it about 454-535; from 870 the Muslim rulers' of Sicily, the Normans' from 1091, then with Sicily's crown; the Knights')
    "malta": [(395, 476.7, "west"), (535.5, 870.6, "byz"), (870.6, 1091.5, "muslims"), (1091.5, 1530.2, "sicily"), (1530.2, 1798.45, "hospital"), (1798.45, 1800.68, "france"), (1800.68, 1964.72, "britain"), (1964.72, None, "free")],
    "zanzibar": [(1698, 1890.84, "zanzibar"), (1890.84, 1963.94, "britain"), (1963.94, None, "tanzania")],
    "bijagos": [(1886.36, 1974.7, "portugal"), (1974.7, None, "free")],
    "bioko": [(1474, 1778.2, "portugal"), (1778.2, 1968.78, "spain"), (1968.78, None, "free")],  # (Spain only came to stay in 1858; Britain had a base there from 1827)
    "sherbro": [(1861.9, 1961.32, "britain"), (1961.32, None, "free")],
    # (the northern half, Lithuania's today; the Teutonic Order's, its dukes' from 1525, kings in Prussia from 1701; the Allies' with Memel in 1920-1923)
    "neringa": [(1252, 1525.3, "order"), (1525.3, 1701.05, "dprussia"), (1701.05, 1920.03, "prussia"), (1920.03, 1923.05, "allies"), (1923.05, 1939.23, "lithuania"), (1939.23, 1945.08, "germany"),
                (1945.08, 1990.2, "ussr"), (1990.2, None, "lithuania")],
    "hormuz": [(1515.25, 1580.6, "portugal"), (1580.6, 1622.35, "union"), (1622.35, None, "persia")],  # (a kingdom of its own before; Portugal's fort was begun in 1507)
    "dahlak": [(100, 702.5, "aksum"), (1890.0, 1941.3, "italy"), (1941.3, 1952.7, "britain"), (1952.7, None, "ethiopia")],  # (Muslim rulers from 702, sultans of its own later)
    "amami": [(1609.4, 1945.7, "japan"), (1945.7, 1953.98, "usa"), (1953.98, None, "japan")],  # (the kingdom of Ryukyu's before)
    "okinawa": [(1879.25, 1945.47, "japan"), (1945.47, 1972.37, "usa"), (1972.37, None, "japan")],  # (the kingdom's own until then, though it paid Satsuma from 1609)
    "kurils": [(1730, 1875.35, "russia"), (1875.35, 1945.66, "japan"), (1945.66, 1991.98, "ussr"), (1991.98, None, "russia")],
    "skurils": [(1855.1, 1945.66, "japan"), (1945.66, 1991.98, "ussr"), (1991.98, None, "russia")],  # (Japan claims them still)
    # (Ceuta: Byzantium's from about 533, and by the 700s its count's, more or less alone; the caliphs' about 709–740, then small lords' till the caliph
    # of Córdoba took it in 931; the Hammudids of Málaga's and then its own lord's to 1083; the Almohads' to about 1242, the Hafsids' to 1249; then mostly its own
    # lords' to 1387, and the Marinids'. Portugal's from 21 August 1415, under Spain's kings 1580–1640, when it alone stayed with them. British troops guarded it in 1810–1815)
    "ceuta": [(533.8, 709, "byz"), (709, 740.7, "caliphate"), (931.2, 1016, "cordoba"), (1016, 1083.7, "taifa"), (1083.7, 1147.6, "almoravid"), (1147.6, 1242, "almohad"), (1242, 1249.9, "hafsid"),
              (1415.64, 1580.6, "portugal"), (1580.6, 1640.95, "union"), (1640.95, None, "spain")],
    "melilla": [(709, 740.7, "caliphate"), (927.5, 1016, "cordoba"), (1080, 1147.6, "almoravid"), (1147.6, 1240, "almohad"), (1497.71, None, "spain")],
}


@functools.cache
def _found():
    """{group: [its islands on the 1:10m coast]}"""
    import geopandas as gpd
    a3 = gpd.read_file(tlkit.NE10 / "ne_10m_admin_0_countries.geojson").ADM0_A3.values
    P10, C10 = storycoast.ne10()
    mid = shapely.get_coordinates(shapely.centroid(P10))
    out, taken = {}, set()
    for k, (_, iso, boxes) in WHERE.items():
        mine = [n for n, (x, y) in enumerate(mid) if n not in taken and a3[C10[n]] == iso and P10[n].area < 1 and any(w <= x <= e and s <= y <= h for w, s, e, h in boxes)]
        assert mine, f"isles: nothing in {k}'s box"
        taken |= set(mine)  # (an island in two boxes is the first one's: Tinos)
        out[k] = [P10[n] for n in mine]
    return out


def names(sets):
    """The groups in these sets: "aegean krk" -> ["lesbos", ..., "krk"]"""
    return [k for g in sets.split() for k in SETS.get(g, g).split()]


def all_of(sets, *spans):
    """The same dates for each group of these sets, for a story's "own": all_of("aegean", (-146, None, "rome"))"""
    return {k: list(spans) for k in names(sets)}


def shape(*groups):
    """The islands of these groups (or sets of them), as one shape."""
    return tlkit.union(*[tlkit.polygonal(shapely.union_all(_found()[k])) for k in names(" ".join(groups))])


def held_by(spec, group, y):
    """The story's holder of a group at y; a moment on a whole year stands for that year's end."""
    y = y + 0.99 if y == int(y) else y
    if group in spec.get("own", {}):
        return next((h for a, b, h in spec["own"][group] if a <= y and (b is None or y < b)), None)
    who = next((w for a, b, w in HELD[group] if a <= y and (b is None or y < b)), None)
    to = spec.get(who)
    for h, a, b in [(to, None, None)] if isinstance(to, str) else to or []:
        if (a is None or a <= y) and (b is None or y < b):
            return h
    return None


def split(pieces, spec, stops, holders):
    """The story's pieces without its groups of islands, with a piece for each group that somebody holds; and ISLANDS for storycoast.reach."""
    from empirestory import year_text
    groups = names(spec["sets"])
    known = {w for v in HELD.values() for _, _, w in v} | {"sets", "own"}
    assert not set(spec) - known, f"ISLES: {set(spec) - known} aren't in the table"
    assert not set(spec.get("own", {})) - set(groups), "ISLES: own dates for islands that aren't in its sets"
    out, islands = [], {}
    away = tlkit.union(*[shapely.buffer(shape(k), 0.004 if k in TOWNS else 0.07, quad_segs=2) for k in groups])
    for f in pieces:
        g = tlkit.polygonal(shapely.geometry.shape(f["geometry"]))
        if g.intersects(away):
            g = tlkit.polygonal(g.difference(away))
            if g.is_empty:
                continue
            f = {**f, "geometry": tlkit.rounded(g, 2)}
        out.append(f)
    for k in groups:
        held, words = [], []
        for n, y in enumerate(stops):
            h = held_by(spec, k, y)
            if h == (held[-1][2] if held and held[-1][1] is None else None):
                continue
            if held and held[-1][1] is None:
                held[-1][1] = y
                if not h:
                    words.append(f"lost by {year_text(y)}")
            if h:
                held.append([y, None, h])
                words.append(f"{holders[h].get('short') or holders[h]['n']}, {'from' if n == 0 else 'by'} {year_text(y)}")
        pid = f"isle-{k}" if held else None
        for p in _found()[k]:
            c = p.representative_point()
            islands[(round(c.x, 4), round(c.y, 4))] = pid
        if held:
            out.append(tlkit.piece(pid, WHERE[k][0], shape(k), [tuple(h) for h in held], clip=False, tol=0.005, land="; ".join(words)))
    return out, islands
