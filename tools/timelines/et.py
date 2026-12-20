"""How Ethiopia's regions formed (Timelines.md priority 2, kind A: "regions 1995; Sidama 2020; South West 2021; 2023
splits"), 1992–2023, on Ethiopia's own map in Learning mode. The story of 1889–1993 is tools/timelines/ethiopia.py.

The Transitional Government's regions (1992), five of them in the south merged into the Southern Nations,
Nationalities, and Peoples' Region (SNNPR) after the elections of 21 June 1992; Dire Dawa, claimed by the Oromia and
Somali regions, put under the federal government (1993); the constitution's nine ethnically based regions (in force 21
August 1995); Dire Dawa a chartered city (2004); and the SNNPR split up: Sidama (June 2020, after a referendum in
November 2019), South West Ethiopia (23 November 2021) and South Ethiopia and Central Ethiopia (19 August 2023).

Drawn with today's regions: the SNNPR is today's Sidama, South West, South Ethiopia and Central Ethiopia together, and
Oromia includes Dire Dawa until 1993. Addis Ababa is shown on its own throughout (its charter, Proclamation 87/1997, is
not a stop). The borders that changed inside the SNNPR when it split are not drawn, and Western Tigray (a disputed
zone, run by officials of the Amhara Region since November 2020) is shown within Tigray, as on the map.

Facts from "Regions of Ethiopia", "Southern Nations, Nationalities, and Peoples' Region", "Dire Dawa", "Constitution of
Ethiopia", "Addis Ababa", "Sidama Region" (formed 18 June 2020; the referendum of 20 November 2019) and "Western Tigray"
(English Wikipedia, 2026-12-20).
"""
TITLE = "How Ethiopia's regions formed"
KIND = "parts"
MAP = "et"
GROUP = "country"
SUBJECTS = ["ETH"]
MIN, MAX = 1992, 2023
WHO = "Ethiopia"
TWO_LINE = True

SNN = (1992, "SNN")
PARTS = {
    "ET-TI": [(1992, "@")], "ET-AF": [(1992, "@")], "ET-AM": [(1992, "@")], "ET-BE": [(1992, "@")],
    "ET-GA": [(1992, "@")], "ET-HA": [(1992, "@")], "ET-SO": [(1992, "@")], "ET-AA": [(1992, "@")],
    "ET-OR": [(1992, "ORD"), (1993, "@")],
    "ET-DD": [(1992, "ORD"), (1993, "FED"), (2004, "@")],
    "ET-SI": [SNN, (2020, "@")],
    "ET-SW": [SNN, (2021, "@")],
    "ET-CE": [SNN, (2023, "@")],
    "ET-SE": [SNN, (2023, "@")],
}
UNITS = {
    "ORD": "Oromia, which included Dire Dawa until 1993",
    "FED": "Dire Dawa, run by the federal government (a chartered city from 2004)",
    "SNN": "the Southern Nations, Nationalities, and Peoples' Region (SNNPR), 1992–2023",
}
PAIRS = True  # (the map's file has no border pairs of its own)
STOPS = [
    (1992, "The Transitional Government sets up regions; five in the south soon merge as the SNNPR"),
    (1993, "Dire Dawa, claimed by the Oromia and Somali regions, is put under the federal government"),
    (1995, "The new constitution makes Ethiopia a federation of nine regions, based on ethnicity"),
    (2004, "Dire Dawa becomes a chartered city, like the capital, Addis Ababa"),
    (2020, "Sidama becomes a region, after a referendum in November 2019"),
    (2021, "South West Ethiopia splits from the SNNPR, after a referendum"),
    (2023, "The rest of the SNNPR splits in two: South Ethiopia and Central Ethiopia"),
]
CREDIT = "Dates: Wikipedia (\"Regions of Ethiopia\"). Drawn with today's regions."
NOTE = "Approximate: drawn with today's borders."
PREV, NEXT = "Previous change", "Next change"
