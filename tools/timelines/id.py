"""How Indonesia formed (Timelines.md priority 2, "A + B": "independence; Dutch handover 1949; West New Guinea 1963/1969;
East Timor 1975–99 (dispute rules); province splits up to 38 (2022)"), on Indonesia's own map: the Republic proclaimed
on 17 August 1945 with eight provinces, the war with the Dutch and their handover of sovereignty (27 December 1949),
the unitary republic (17 August 1950), West New Guinea (Dutch until 1962, run by the UN until 1 May 1963, made part of
Indonesia by the Act of Free Choice of 1969), the killings of 1965–1966, East Timor (invaded in 1975, annexed in 1976
without the UN's recognition, given up in 1999), Suharto's fall (1998), and the provinces splitting, eight to 38.

Shapes: Indonesia's own land is the map's 38 provinces, as the parts forming (PARTS: each province within the one it
was split from until it was formed; once formed, a province is drawn whole, and only the parts split from it later
change then). West New Guinea is Dutch (another state's, grey) until 1962 and the UN's until 1963. East Timor, a piece
in the history colour, is the map's own Timor-Leste: annexed, hatched, 1976–1999, by the app's dispute rules (the
engine's "annexed" with its end, "annexed_to"). Drawn with today's borders.

1945–1949 shows the Republic's provinces as it proclaimed them, though the Dutch held much of the land in the war and
set up federal states of their own (not drawn: the federation of 1949–1950 is in the captions). The Special Region of
Surakarta (1945–1946, inside today's Central Java) is not drawn.

Facts from English Wikipedia (in the scratchpad's wiki/, in my own words): "Provinces of Indonesia" (the eight provinces
of 1945; the former provinces, the provinces made from others and the renamings, with their years), "Proclamation of
Indonesian Independence" (17 August 1945), "Indonesian National Revolution" (Operation Kraai in December 1948, taking
Yogyakarta; Indonesian dead 97,421 confirmed, 100,000–150,000 by the highest estimate), "United States of Indonesia"
(27 December 1949; dissolved 17 August 1950), "United Nations Temporary Executive Authority" (1 October 1962 – 1 May
1963), "Act of Free Choice" (14 July – 2 August 1969: 1,025 people selected by the military voted for Indonesian rule),
"Indonesian mass killings of 1965–66" (500,000 to over 1,000,000 dead), "Indonesian occupation of East Timor"
(independence declared 28 November 1975; invaded 7 December 1975; annexed as the 27th province on 17 July 1976; the
CAVR's minimum of 102,800 conflict deaths, Kiernan's 150,000 and estimates of 200,000 or more; Suharto's resignation,
May 1998; independence 20 May 2002), "Indonesian invasion of East Timor" (the UN never recognised the annexation),
"1999 East Timorese independence referendum" (30 August 1999; the annexation repealed on 19 October 1999), and "Flag of
Indonesia".
"""
import shapely

import tlkit

TITLE = "How Indonesia formed"
KIND = "land"
MAP = "id"
GROUP = "country"
SUBJECTS = ["IDN"]
MIN, MAX = 1945, 2024
INTRO = "Drag back through Indonesia's history"
WHO, WHOSE = "Indonesia", "Indonesia's"
NOTE = "Drawn with today's borders."
SPEED = 1000
TWO_LINE = True
CREDIT = "Borders: Natural Earth. Flags: Wikimedia Commons (public domain)."
HOLDERS = {}

# ----- the provinces forming (each part's unit from that year: "@" itself, a key of UNITS, "~KEY" another's then) -----
UNITS = {
    "SUM": "Sumatra, one province until 1948",
    "SUMT": "Central Sumatra (1948–1957)",
    "SU": "North Sumatra",
    "SS": "South Sumatra",
    "RI": "Riau",
    "JB": "West Java",
    "JT": "Central Java",
    "NT": "the Lesser Sunda Islands (Nusa Tenggara from 1954), one province until 1958",
    "KAL": "Kalimantan (Indonesian Borneo), one province until 1956",
    "KS": "South Kalimantan",
    "KI": "East Kalimantan",
    "SUL": "Sulawesi, one province until 1960",
    "SUT": "North-Central Sulawesi (1960–1964)",
    "SST": "South-Southeast Sulawesi (1960–1964)",
    "SA": "North Sulawesi",
    "SN": "South Sulawesi",
    "MA": "Maluku",
    "IRB": "West Irian, run by Indonesia until the Act of Free Choice (1969)",
    "PA": "Papua (named West Irian until 1973, then Irian Jaya until 2002)",
    "PB": "West Papua (named West Irian Jaya until 2007)",
    "NNG": "Netherlands New Guinea, a Dutch colony",
    "UNT": "West New Guinea, run by the UN from 1 October 1962 to 1 May 1963",
}
_PAPUA = [(1945, "~NNG"), (1962, "~UNT"), (1963, "IRB")]
PARTS = {
    # Sumatra: one province, then three (1948); Aceh (1956); Central Sumatra split in three (1957); and later splits
    "ID-SU": [(1945, "SUM"), (1948, "@")],
    "ID-AC": [(1945, "SUM"), (1948, "SU"), (1956, "@")],
    "ID-SB": [(1945, "SUM"), (1948, "SUMT"), (1957, "@")],
    "ID-RI": [(1945, "SUM"), (1948, "SUMT"), (1957, "@")],
    "ID-JA": [(1945, "SUM"), (1948, "SUMT"), (1957, "@")],
    "ID-KR": [(1945, "SUM"), (1948, "SUMT"), (1957, "RI"), (2002, "@")],
    "ID-SS": [(1945, "SUM"), (1948, "@")],
    "ID-LA": [(1945, "SUM"), (1948, "SS"), (1964, "@")],
    "ID-BE": [(1945, "SUM"), (1948, "SS"), (1967, "@")],
    "ID-BB": [(1945, "SUM"), (1948, "SS"), (2000, "@")],
    # Java
    "ID-JB": [(1945, "@")],
    "ID-JK": [(1945, "JB"), (1959, "@")],
    "ID-BT": [(1945, "JB"), (2000, "@")],
    "ID-JT": [(1945, "@")],
    "ID-YO": [(1945, "JT"), (1950, "@")],
    "ID-JI": [(1945, "@")],
    # the Lesser Sunda Islands
    "ID-BA": [(1945, "NT"), (1958, "@")],
    "ID-NB": [(1945, "NT"), (1958, "@")],
    "ID-NT": [(1945, "NT"), (1958, "@")],
    # Kalimantan
    "ID-KB": [(1945, "KAL"), (1956, "@")],
    "ID-KS": [(1945, "KAL"), (1956, "@")],
    "ID-KT": [(1945, "KAL"), (1956, "KS"), (1958, "@")],
    "ID-KI": [(1945, "KAL"), (1956, "@")],
    "ID-KU": [(1945, "KAL"), (1956, "KI"), (2012, "@")],
    # Sulawesi: one province, two (1960), four (1964), and later splits
    "ID-SA": [(1945, "SUL"), (1960, "SUT"), (1964, "@")],
    "ID-GO": [(1945, "SUL"), (1960, "SUT"), (1964, "SA"), (2000, "@")],
    "ID-ST": [(1945, "SUL"), (1960, "SUT"), (1964, "@")],
    "ID-SN": [(1945, "SUL"), (1960, "SST"), (1964, "@")],
    "ID-SR": [(1945, "SUL"), (1960, "SST"), (1964, "SN"), (2004, "@")],
    "ID-SG": [(1945, "SUL"), (1960, "SST"), (1964, "@")],
    # Maluku
    "ID-MA": [(1945, "@")],
    "ID-MU": [(1945, "MA"), (1999, "@")],
    # West New Guinea: Dutch, the UN's, run by Indonesia (1963), Indonesia's (1969), then split (2003, 2022)
    "ID-PA": _PAPUA + [(1969, "@")],
    "ID-PE": _PAPUA + [(1969, "PA"), (2022, "@")],
    "ID-PS": _PAPUA + [(1969, "PA"), (2022, "@")],
    "ID-PT": _PAPUA + [(1969, "PA"), (2022, "@")],
    "ID-PB": _PAPUA + [(1969, "PA"), (2003, "@")],
    "ID-PD": _PAPUA + [(1969, "PA"), (2003, "PB"), (2022, "@")],
}
PAIRS = True


def _map():
    return tlkit.map_parts("id")


def pieces():
    m = _map()
    return [
        tlkit.piece("tl", "East Timor", m["T-TLS"], [(1976, 1999)], tol=0.004, nd=3,
                    **{"annexed": 1976, "annexed_to": 1999, "as": "Held by Indonesia",
                       "from": "Portugal's colony of Portuguese Timor, which declared independence on 28 November "
                               "1975; Indonesia invaded on 7 December 1975"}),
    ]


def today():
    """Today's border of Indonesia (the map's own outline, its larger islands), drawn dashed to compare with."""
    m = _map()
    g = tlkit.union(*(v for k, v in m.items() if k.startswith("ID-"))).simplify(0.02)
    lines = [list(p.exterior.coords) for p in getattr(g, "geoms", [g]) if p.area > 0.05]
    return tlkit.rounded(shapely.MultiLineString(lines), 2)


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1945, "Sukarno and Hatta declare independence (17 August); the Dutch fight it", F(("id", "Indonesia"))),
    (1948, "Sumatra is split in three. In December the Dutch take the capital, Yogyakarta"),
    (1949, "After a war killing 97,000 to 150,000 Indonesians, the Dutch hand over sovereignty"),
    (1950, "The federal states merge into one republic; Yogyakarta becomes a special region"),
    (1956, "Aceh is split from North Sumatra, and Kalimantan into three provinces"),
    (1957, "Central Sumatra is split into West Sumatra, Riau and Jambi"),
    (1958, "Bali and West and East Nusa Tenggara become provinces; so does Central Kalimantan"),
    (1959, "Jakarta is split from West Java, as a province of its own"),
    (1960, "Sulawesi is split in two: North-Central and South-Southeast"),
    (1962, "Under the New York Agreement, the Dutch hand West New Guinea to the UN (1 October)"),
    (1963, "The UN hands West New Guinea to Indonesia (1 May 1963), as West Irian"),
    (1964, "Sulawesi is split into four provinces, and Lampung from South Sumatra"),
    (1965, "After a failed coup, 500,000 to over a million people are killed as suspected communists"),
    (1967, "Bengkulu is split from South Sumatra"),
    (1969, "In the \"Act of Free Choice\", 1,025 Papuans chosen by the army vote for Indonesian rule"),
    (1975, "East Timor declares independence (28 November); Indonesia invades on 7 December"),
    (1976, "Indonesia annexes East Timor, unrecognised by the UN; 100,000 to 200,000 die by 1999"),
    (1998, "Suharto resigns (May 1998) after 30 years in power, amid an economic crisis"),
    (1999, "East Timor votes to leave (30 August), and Indonesia gives it up; North Maluku formed"),
    (2000, "Banten, Bangka Belitung and Gorontalo become provinces"),
    (2002, "East Timor becomes independent (20 May); the Riau Islands become a province",
     F(("tl", "East Timor"))),
    (2003, "West Irian Jaya (West Papua from 2007) is split from Papua"),
    (2004, "West Sulawesi is split from South Sulawesi"),
    (2012, "North Kalimantan is split from East Kalimantan"),
    (2022, "Papua and West Papua are split into six provinces: Indonesia now has 38"),
]
