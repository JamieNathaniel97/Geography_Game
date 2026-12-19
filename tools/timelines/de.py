"""Germany's Länder, 1945–1990 (Timelines.md priority 1, kind A: "the Länder 1946–1952 (Baden-Württemberg 1952) and the
five new Länder 1990"), on Germany's own map in Learning mode.

The Allies re-formed or created the Länder in their zones in 1945–1947. Baden-Württemberg's land was three Länder until
1952 (its inner borders are drawn as lines: tools/timelines/_de.py, approximate), Berlin was divided 1945–1990, the Saar
was a French protectorate 1947–1956, and East Germany replaced its five Länder with districts in 1952; they were
re-formed for reunification in 1990.

Facts checked against Wikipedia ("States of Germany", "Allied-occupied Germany", "Saar Protectorate",
"Baden-Württemberg", "Bezirk (East Germany)"), 2026-12-19. Brandenburg and Saxony-Anhalt were Prussian provinces under
Soviet rule in 1945 and became Länder in 1947; Lippe joined North Rhine-Westphalia in 1947 (today's map can't show it).
"""
from timelines import _de

TITLE = "Germany's Länder, 1945–1990"
KIND = "parts"
MAP = "de"
GROUP = "country"
SUBJECTS = ["DEU"]
MIN, MAX = 1945, 1990
EAST = [(1945, "@"), (1952, "~GDR"), (1990, "@")]
PARTS = {
    "DE-BY": [(1945, "@")], "DE-HE": [(1945, "@")], "DE-HH": [(1945, "@")],
    "DE-BW": [(1945, "SW"), (1952, "@")],
    "DE-BE": [(1945, "BER"), (1990, "@")],
    "DE-MV": EAST, "DE-BB": EAST, "DE-SN": EAST, "DE-ST": EAST, "DE-TH": EAST,
    "DE-SH": [(1946, "@")], "DE-NI": [(1946, "@")], "DE-NW": [(1946, "@")], "DE-RP": [(1946, "@")],
    "DE-HB": [(1947, "@")],
    "DE-SL": [(1947, "~SAAR"), (1957, "@")],
}
UNITS = {
    "SW": "Württemberg-Baden, (South) Baden or Württemberg-Hohenzollern: three Länder until 1952",
    "BER": "divided Berlin: West Berlin, and East Berlin (East Germany's capital)",
    "GDR": "East Germany (the GDR), which had 14 districts instead of Länder from 1952",
    "SAAR": "the Saar Protectorate, under France",
}
PAIRS = True
LINES = _de.lines
STOPS = [
    (1945, "Four occupation zones. The Allies set up the first Länder, among them Bavaria, Hesse and the eastern ones."),
    (1946, "Schleswig-Holstein, Lower Saxony, North Rhine-Westphalia and Rhineland-Palatinate are formed."),
    (1947, "Bremen becomes a Land; Prussia is abolished; the Saar is split off under France."),
    (1949, "Two states: West Germany (the Federal Republic) and East Germany (the GDR)."),
    (1952, "Three Länder merge into Baden-Württemberg; East Germany replaces its Länder with districts."),
    (1957, "The Saarland joins West Germany."),
    (1990, "Reunification on 3 October: the five eastern Länder return, and Berlin is one city."),
]
CREDIT = "Approximate: the lines inside Baden-Württemberg and Berlin are drawn by hand."
NOTE = "Approximate: drawn with today's borders."
PREV, NEXT = "Previous change", "Next change"
