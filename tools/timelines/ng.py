"""How Nigeria's states formed (Timelines.md priority 2, kind A), 1914–1996, on Nigeria's own map in Learning mode.

Amalgamation (1914: the Northern and Southern Provinces and the Colony of Lagos), the south split in two (1939), the
federation of three regions (1954), independence (1960), the Mid-Western Region (1963), the 12 states of 1967 and the
civil war (Biafra, 1967–1970: in the captions, not drawn), 19 states and the Federal Capital Territory (1976), 21
(1987), 30 (1991, Abuja the capital) and 36 (1996).

Drawn with today's 36 states and the FCT: each is shown in the state that held most of it then (Kogi in Kwara, Ebonyi
in Anambra and then Enugu, the FCT in North-Western State), so the older borders inside today's states aren't drawn.
The Northern Cameroons, which joined in 1961, aren't shown apart.

Facts from "States of Nigeria", "Federal Capital Territory (Nigeria)", "Colony and Protectorate of Nigeria" and
"Eastern Region, Nigeria" (English Wikipedia, 2026-12-19).
"""
TITLE = "How Nigeria's states formed"
KIND = "parts"
MAP = "ng"
GROUP = "country"
SUBJECTS = ["NGA"]
MIN, MAX = 1914, 1996
WHO = "Nigeria"
TWO_LINE = True

N, S = (1914, "NOR"), (1914, "SOU")
W, E = (1939, "WES"), (1939, "EAS")
PARTS = {
    # the north
    "NG-SO": [N, (1967, "NWS"), (1976, "SOK"), (1996, "@")],
    "NG-ZA": [N, (1967, "NWS"), (1976, "SOK"), (1996, "@")],
    "NG-KE": [N, (1967, "NWS"), (1976, "SOK"), (1991, "@")],
    "NG-NI": [N, (1967, "NWS"), (1976, "@")],
    "NG-FC": [N, (1967, "NWS"), (1976, "@")],
    "NG-KD": [N, (1967, "NCS"), (1976, "KAD"), (1987, "@")],
    "NG-KT": [N, (1967, "NCS"), (1976, "KAD"), (1987, "@")],
    "NG-KN": [N, (1967, "KAN"), (1991, "@")],
    "NG-JI": [N, (1967, "KAN"), (1991, "@")],
    "NG-BO": [N, (1967, "NES"), (1976, "BOR"), (1991, "@")],
    "NG-YO": [N, (1967, "NES"), (1976, "BOR"), (1991, "@")],
    "NG-BA": [N, (1967, "NES"), (1976, "BAU"), (1996, "@")],
    "NG-GO": [N, (1967, "NES"), (1976, "BAU"), (1996, "@")],
    "NG-AD": [N, (1967, "NES"), (1976, "GON"), (1991, "@")],
    "NG-TA": [N, (1967, "NES"), (1976, "GON"), (1991, "@")],
    "NG-PL": [N, (1967, "BPS"), (1976, "PLA"), (1996, "@")],
    "NG-NA": [N, (1967, "BPS"), (1976, "PLA"), (1996, "@")],
    "NG-BE": [N, (1967, "BPS"), (1976, "@")],
    "NG-KW": [N, (1967, "KWA"), (1991, "@")],
    "NG-KO": [N, (1967, "KWA"), (1991, "@")],
    # Lagos and the west
    "NG-LA": [(1914, "LAG"), (1967, "@")],
    "NG-OG": [S, W, (1967, "WSS"), (1976, "@")],
    "NG-OY": [S, W, (1967, "WSS"), (1976, "OYO"), (1991, "@")],
    "NG-OS": [S, W, (1967, "WSS"), (1976, "OYO"), (1991, "@")],
    "NG-ON": [S, W, (1967, "WSS"), (1976, "OND"), (1996, "@")],
    "NG-EK": [S, W, (1967, "WSS"), (1976, "OND"), (1996, "@")],
    "NG-ED": [S, W, (1963, "MWE"), (1991, "@")],
    "NG-DE": [S, W, (1963, "MWE"), (1991, "@")],
    # the east
    "NG-AN": [S, E, (1967, "ECS"), (1976, "ANA"), (1991, "@")],
    "NG-EN": [S, E, (1967, "ECS"), (1976, "ANA"), (1991, "ENU"), (1996, "@")],
    "NG-EB": [S, E, (1967, "ECS"), (1976, "ANA"), (1991, "ENU"), (1996, "@")],
    "NG-IM": [S, E, (1967, "ECS"), (1976, "IMO"), (1991, "@")],
    "NG-AB": [S, E, (1967, "ECS"), (1976, "IMO"), (1991, "@")],
    "NG-RI": [S, E, (1967, "RIV"), (1996, "@")],
    "NG-BY": [S, E, (1967, "RIV"), (1996, "@")],
    "NG-CR": [S, E, (1967, "SES"), (1987, "@")],
    "NG-AK": [S, E, (1967, "SES"), (1987, "@")],
}
UNITS = {
    "NOR": "the Northern Provinces (the Northern Region from 1954)",
    "SOU": "the Southern Provinces",
    "LAG": "the Colony of Lagos (a federal territory from 1954)",
    "WES": "the Western Provinces (the Western Region from 1954)",
    "EAS": "the Eastern Provinces (the Eastern Region from 1954)",
    "MWE": "the Mid-Western Region (Mid-Western State from 1967, Bendel State from 1976)",
    "NWS": "North-Western State",
    "NCS": "North-Central State",
    "KAN": "Kano State",
    "NES": "North-Eastern State",
    "BPS": "Benue-Plateau State",
    "KWA": "Kwara State",
    "WSS": "Western State",
    "ECS": "East-Central State",
    "SES": "South-Eastern State (Cross River State from 1976)",
    "RIV": "Rivers State",
    "SOK": "Sokoto State",
    "KAD": "Kaduna State",
    "BOR": "Borno State",
    "BAU": "Bauchi State",
    "GON": "Gongola State",
    "PLA": "Plateau State",
    "OYO": "Oyo State",
    "OND": "Ondo State",
    "ANA": "Anambra State",
    "ENU": "Enugu State",
    "IMO": "Imo State",
}
PAIRS = True  # (the map's file has no border pairs of its own)
STOPS = [
    (1914, "The north, the south and Lagos are joined as the Colony and Protectorate of Nigeria"),
    (1939, "The Southern Provinces are split into Western and Eastern"),
    (1954, "A federation of three regions, with Lagos a federal territory"),
    (1960, "Independence"),
    (1963, "The Mid-Western Region is split from the Western Region; Nigeria becomes a republic"),
    (1967, "12 states replace the regions; the east breaks away as Biafra, and civil war follows"),
    (1970, "The civil war ends, and the east rejoins Nigeria"),
    (1976, "19 states, and a Federal Capital Territory for a new capital, Abuja"),
    (1987, "21 states: Akwa Ibom and Katsina are added"),
    (1991, "30 states; Abuja becomes the capital"),
    (1996, "36 states"),
]
CREDIT = "Dates: Wikipedia (\"States of Nigeria\"). Drawn with today's states."
NOTE = "Approximate: drawn with today's borders."
PREV, NEXT = "Previous change", "Next change"
