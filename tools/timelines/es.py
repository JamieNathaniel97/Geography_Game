"""Spain's autonomous communities (Timelines.md priority 2, the "A" part of Spain's C + A), 1978–1995, on Spain's own
map of its communities in Learning mode.

The 1978 constitution let Spain's regions seek self-government; each community was made by its Statute of Autonomy:
the Basque Country and Catalonia (1979), Galicia (1981), Andalusia, Asturias and Cantabria (1981), seven in 1982, the
last four in 1983 (the deadline the 1981 "autonomic pacts" set), and the autonomous cities of Ceuta and Melilla (1995).

Facts from "Statute of Autonomy" (its table of the statutes and their dates) and "Autonomous communities of Spain"
(English Wikipedia, 2026-12-19). The story of how Spain came together, 711–1512, is `spain`.
"""
TITLE = "Spain's autonomous communities"
KIND = "parts"
MAP = "es"
GROUP = "country"
SUBJECTS = ["ESP"]
MIN, MAX = 1978, 1995
WHO = "Spain"
TWO_LINE = True

PARTS = {
    "ES-PV": [(1979, "@")], "ES-CT": [(1979, "@")],                       # 18 December 1979
    "ES-GA": [(1981, "@")],                                               # 6 April 1981
    "ES-AN": [(1981, "@")], "ES-AS": [(1981, "@")], "ES-CB": [(1981, "@")],  # 30 December 1981
    "ES-RI": [(1982, "@")], "ES-MC": [(1982, "@")],                       # 9 June 1982
    "ES-VC": [(1982, "@")],                                               # 1 July 1982
    "ES-AR": [(1982, "@")], "ES-CM": [(1982, "@")], "ES-CN": [(1982, "@")], "ES-NC": [(1982, "@")],  # 10 August 1982
    "ES-EX": [(1983, "@")], "ES-IB": [(1983, "@")], "ES-MD": [(1983, "@")], "ES-CL": [(1983, "@")],  # 25 February 1983
    "ES-CE": [(1995, "@")], "ES-ML": [(1995, "@")],                       # 13 March 1995
}
UNITS = {}
PAIRS = True  # (the map's file has no border pairs of its own)
STOPS = [
    (1978, "A new constitution lets Spain's regions seek self-government"),
    (1979, "The Basque Country and Catalonia are the first autonomous communities"),
    (1981, "Galicia, Andalusia, Asturias and Cantabria follow"),
    (1982, "Seven more, among them Valencia, Aragon, Navarre and the Canary Islands"),
    (1983, "The last four: Extremadura, the Balearics, Madrid, and Castile and León"),
    (1995, "Ceuta and Melilla become autonomous cities"),
]
