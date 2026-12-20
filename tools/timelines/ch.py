"""How Switzerland grew (Timelines.md priority 2, kind A: "the three founding cantons 1291; 8 by 1353; 13 by 1513; the
Helvetic Republic; 1815 cantons (Geneva, Valais, Neuchâtel); Jura 1979"): the cantons joining, on Switzerland's own
map in Learning mode.

The three founding cantons (1291: Uri, Schwyz and Unterwalden, whose halves, Obwalden and Nidwalden, never formed one
jurisdiction); Lucerne (1332), Zürich (1351), Glarus and Zug (1352) and Bern (1353): the eight cantons; Fribourg and
Solothurn (1481), Basel and Schaffhausen (1501) and Appenzell (1513): the thirteen, until 1798 (Appenzell split in
two in 1597). The French invasion made one state of them, the Helvetic Republic (1798–1803), which Graubünden joined
in 1799 and the Valais left in 1802; France annexed Geneva (1798) and the Valais (1810), and had held the Jura since
1793. Napoleon's Act of Mediation (1803) restored the cantons, 19 with six new ones; Geneva, the Valais and Neuchâtel
joined in 1815, when Bern was given the Jura; Basel split in 1833; and the Jura became a canton of its own in 1979.

Each canton is drawn with today's borders (the old cantons and their subject lands had others). Before a canton
joined, its land is "not yet a canton": the confederates' subject lands (the Aargau, the Thurgau, the Ticino, the
Vaud), their allies (the Three Leagues, St. Gallen, the Valais, Geneva, Neuchâtel) and the lands beyond.

Facts from English Wikipedia (in the scratchpad's wiki/, in my own words): "Cantons of Switzerland" (each canton's
year), "Federal Charter of 1291", "Unterwalden", "Stanser Verkommnis", "Appenzell", "Old Swiss Confederacy" (1648),
"Helvetic Republic" (proclaimed 12 April 1798; the Valais split off 27 February 1802), "Three Leagues" (annexed to
the Helvetic Republic 21 April 1799), "Rhodanic Republic", "Simplon (department)" (12 November 1810), "Act of
Mediation" (19 February 1803), "Restoration and Regeneration in Switzerland" (the three cantons raised to full members
on 12 September 1814; the Federal Treaty of 7 August 1815; neutrality recognised on 20 November 1815),
"Basel-Landschaft" (26 August 1833), "Sonderbund War" (3–29 November 1847), "Swiss Federal Constitution" (12 September
1848), "Flag of Switzerland" (the federal troops' flag from 1841) and "Canton of Jura" (1979).
"""
TITLE = "How Switzerland grew"
KIND = "parts"
MAP = "ch"
GROUP = "country"
SUBJECTS = ["CHE"]
MIN, MAX = 1291, 1979
WHO = "Switzerland"
TWO_LINE = True
UNFORMED = "Not yet a canton"
CREDIT = "Borders: Natural Earth (today's cantons). Flags: Wikimedia Commons (public domain)."

# each canton's unit from that year: "@" itself, a key of UNITS, "~KEY" another state's, None not yet a canton
HR = [(1798, "HR"), (1803, "@")]  # (the Helvetic Republic, one state, then the Act of Mediation's cantons)
PARTS = {
    "CH-UR": [(1291, "@")] + HR, "CH-SZ": [(1291, "@")] + HR,
    "CH-OW": [(1291, "@")] + HR, "CH-NW": [(1291, "@")] + HR,
    "CH-LU": [(1332, "@")] + HR,
    "CH-ZH": [(1351, "@")] + HR,
    "CH-GL": [(1352, "@")] + HR, "CH-ZG": [(1352, "@")] + HR,
    "CH-BE": [(1353, "@")] + HR + [(1815, "BEJ")],
    "CH-FR": [(1481, "@")] + HR, "CH-SO": [(1481, "@")] + HR,
    "CH-BS": [(1501, "BAS"), (1798, "HR"), (1803, "BAS"), (1833, "@")],
    "CH-BL": [(1501, "BAS"), (1798, "HR"), (1803, "BAS"), (1833, "@")],
    "CH-SH": [(1501, "@")] + HR,
    "CH-AR": [(1513, "APP"), (1597, "@")] + HR, "CH-AI": [(1513, "APP"), (1597, "@")] + HR,
    "CH-SG": HR, "CH-AG": HR, "CH-TG": HR, "CH-TI": HR, "CH-VD": HR,
    "CH-GR": [(1799, "HR"), (1803, "@")],
    "CH-VS": [(1798, "HR"), (1802, "~VAL"), (1810, "~FRA"), (1815, "@")],
    "CH-GE": [(1798, "~FRA"), (1815, "@")],
    "CH-NE": [(1815, "@")],
    "CH-JU": [(1798, "~FRA"), (1815, "BEJ"), (1979, "@")],
}
UNITS = {
    "HR": "the Helvetic Republic, one state in place of the cantons",
    "BAS": "Basel, one canton until 1833",
    "APP": "Appenzell, one canton until 1597",
    "BEJ": "Bern, which held the Jura from 1815 to 1979",
    "VAL": "the Republic of the Valais, split off from the Helvetic Republic",
    "FRA": "France, which annexed the Jura (1793), Geneva (1798) and the Valais (1810)",
}
PAIRS = True

F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1291, "Uri, Schwyz and Unterwalden swear an alliance, in early August 1291"),
    (1332, "Lucerne joins the alliance"),
    (1351, "Zürich joins"),
    (1352, "Glarus and Zug join"),
    (1353, "Bern joins: the eight cantons"),
    (1481, "Fribourg and Solothurn join, after the cantons' victory in the Burgundian Wars"),
    (1501, "Basel and Schaffhausen join"),
    (1513, "Appenzell joins: 13 cantons, with subject lands and allies around them, until 1798"),
    (1597, "Appenzell splits in two over religion: Catholic Innerrhoden, Protestant Ausserrhoden"),
    (1648, "The Peace of Westphalia frees the confederacy from the Holy Roman Empire"),
    (1798, "France invades and sets up one state, the Helvetic Republic, and annexes Geneva",
     F(("helvetic", "the Helvetic Republic"))),
    (1799, "Graubünden, the Three Leagues, is joined to the Helvetic Republic"),
    (1802, "The Valais is split off as a separate republic"),
    (1803, "Napoleon's Act of Mediation restores the cantons: 19, six of them new"),
    (1810, "France annexes the Valais, as its department of the Simplon"),
    (1815, "Geneva, the Valais and Neuchâtel join; Bern gets the Jura; neutrality is recognised"),
    (1833, "Basel splits, after fighting between the city and the countryside"),
    (1848, "After a civil war of 26 days (1847), a constitution makes Switzerland a federal state",
     F(("ch", "Switzerland"))),
    (1979, "Jura, French-speaking and largely Catholic, splits from Bern: the newest canton"),
]
