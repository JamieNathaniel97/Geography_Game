"""How DR Congo's provinces formed (Timelines.md priority 3, "DR Congo", kind A: "provinces 2015 (26)"), 1919–2015, on the Congo's own map in Learning mode. The story of 1885–2019 is tools/timelines/drcongo.py.

The Belgian Congo's four provinces (set up from 1914, complete in 1919) became six in 1933, named after their main cities until 1947. Independent Congo split them in 1962 and 1963 into 21 small provinces and the capital; Mobutu joined these into 12 in April 1966 and eight in December. Kivu was split into three in 1988. The constitution of 2006
promised 26 provinces, which began in 2015.

Drawn with today's provinces, as the table "Approximate correspondence between historical and current provinces" in "Provinces of the Democratic Republic of the Congo" matches them; the older borders ran a little differently in places. Kinshasa (Léopoldville) was a city run by the government from 1963, and a province from 1975. The reform of 1932 or 1933 is given
both years by different articles: 1933 here, as in "Districts of the Belgian Congo", "Orientale Province" and "Équateur (former province)".

Facts from English Wikipedia, in my own words, read 2026-12-26: those articles, "Katanga Province", "Kasaï-Occidental", "Kasaï-Oriental (former province)", "Bandundu Province", "Kivu", "Kongo Central" and "Congo Crisis".
"""
TITLE = "How DR Congo's provinces formed"
KIND = "parts"
MAP = "cd"
GROUP = "country"
SUBJECTS = ["COD"]
MIN, MAX = 1919, 2015
WHO = "DR Congo"
TWO_LINE = True

# today's province: its unit in 1919, 1933, 1963 (the 21 small provinces), 1966 and 1988 ("@" = itself)
_ROWS = {
    "KN": ("CK", "LV", "@", "@", "@"),
    "BC": ("CK", "LV", "@", "@", "@"),
    "KG": ("CK", "LV", "@", "BAN", "BAN"),
    "KL": ("CK", "LV", "@", "BAN", "BAN"),
    "MN": ("EQU", "LV", "@", "BAN", "BAN"),
    "EQ": ("EQU", "EQU", "CUV", "EQU", "EQU"),
    "TU": ("EQU", "EQU", "CUV", "EQU", "EQU"),
    "MO": ("EQU", "EQU", "MCO", "EQU", "EQU"),
    "NU": ("EQU", "EQU", "UBA", "EQU", "EQU"),
    "SU": ("EQU", "EQU", "UBA", "EQU", "EQU"),
    "BU": ("ORI", "ORI", "UEL", "ORI", "ORI"),
    "HU": ("ORI", "ORI", "UEL", "ORI", "ORI"),
    "IT": ("ORI", "ORI", "KIT", "ORI", "ORI"),
    "TO": ("ORI", "ORI", "HCO", "ORI", "ORI"),
    "MA": ("ORI", "KIV", "@", "KIV", "@"),
    "NK": ("ORI", "KIV", "@", "KIV", "@"),
    "SK": ("ORI", "KIV", "KVC", "KIV", "@"),
    "TA": ("KAT", "KAT", "NKA", "KAT", "KAT"),
    "HL": ("KAT", "KAT", "NKA", "KAT", "KAT"),
    "LU": ("KAT", "KAT", "@", "KAT", "KAT"),
    "HK": ("KAT", "KAT", "KTO", "KAT", "KAT"),
    "LO": ("KAT", "KAS", "@", "KOR", "KOR"),
    "SA": ("CK", "KAS", "@", "KOR", "KOR"),
    "KE": ("CK", "KAS", "SKA", "KOR", "KOR"),
    "KC": ("CK", "KAS", "LUL", "KOC", "KOC"),
    "KS": ("CK", "KAS", "UKA", "KOC", "KOC"),
}


def _spans(row):
    out = []
    for y, u in [*zip((1919, 1933, 1963, 1966, 1988), row), (2015, "@")]:
        if not out or out[-1][1] != u:
            out.append((y, u))
    return out


PARTS = {f"CD-{k}": _spans(r) for k, r in _ROWS.items()}
UNITS = {
    "CK": "Congo-Kasaï Province, 1919–1933",
    "EQU": "Équateur Province, the larger one of before 2015 (Coquilhatville Province, 1933–1947)",
    "ORI": "Orientale Province (Stanleyville Province, 1933–1947; Haut-Zaïre, 1971–1997)",
    "KAT": "Katanga Province (Élisabethville Province, 1933–1947; Shaba, 1971–1997)",
    "LV": "Léopoldville Province, 1933–1963",
    "KIV": "Kivu Province (Costermansville Province, 1933–1947)",
    "KAS": "Kasaï Province, the larger one of before 1963 (Lusambo Province, 1933–1947)",
    "CUV": "Cuvette Centrale Province, 1963–1966",
    "MCO": "Moyen-Congo Province, 1963–1966",
    "UBA": "Ubangi Province, 1963–1966",
    "UEL": "Uélé Province, 1963–1966",
    "KIT": "Kibali-Ituri Province, 1963–1966",
    "HCO": "Haut-Congo Province, 1963–1966",
    "KVC": "Kivu Central Province, 1963–1966",
    "NKA": "Nord-Katanga Province, 1963–1966",
    "KTO": "Katanga-Oriental Province, 1963–1966",
    "SKA": "Sud-Kasaï Province, 1963–1966",
    "LUL": "Luluabourg Province, 1963–1966",
    "UKA": "Unité Kasaïenne Province, 1963–1966",
    "BAN": "Bandundu Province, 1966–2015",
    "KOR": "Kasaï-Oriental Province, the larger one of 1966–2015",
    "KOC": "Kasaï-Occidental Province, 1966–2015",
}
PAIRS = True  # (the map's file has no border pairs of its own)
STOPS = [
    (1919, "The Belgian Congo has four large provinces"),
    (1933, "Six provinces, each named after its main city until 1947"),
    (1960, "Independence. Katanga breaks away within two weeks, until 1963"),
    (1963, "The six are split into 21 small provinces, and the capital stands alone"),
    (1966, "President Mobutu joins them up again: eight provinces and the capital"),
    (1971, "Mobutu renames the country Zaire, and Katanga becomes Shaba"),
    (1988, "Kivu is split into three: North Kivu, South Kivu and Maniema"),
    (1997, "Mobutu is overthrown. The country and Katanga get their old names back"),
    (2006, "A new constitution promises 26 provinces, within three years"),
    (2015, "At last the 11 provinces become 26"),
]
CREDIT = "Dates: Wikipedia (\"Provinces of the Democratic Republic of the Congo\"). Drawn with today's provinces."
NOTE = "Approximate: drawn with today's borders."
PREV, NEXT = "Previous change", "Next change"
