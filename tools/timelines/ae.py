"""How the UAE formed (Timelines.md priority 2, kind A: "six emirates 2 Dec 1971; Ras Al Khaimah 1972"), on the
UAE's own map in Learning mode, from the Trucial States to the seventh emirate.

The plan's span is 1971–1972, two stops; this one starts in 1853 (a judgement call, in the review's Decisions), so that
the map shows how the seven sheikhdoms came to be: the Perpetual Maritime Truce of 1853, which gave the coast the name
"Trucial States"; Ras Al Khaimah independent of Sharjah in 1869, joined to it again from 1900 to 1921; Fujairah, which
broke away from Sharjah in 1901 and was recognised by Britain only in 1952; the Exclusive Agreement of 1892; Kalba,
a Trucial State from 1936 (on Sharjah's east coast: not drawn, as the map has no part for it); oil; the union talks of
1968; the six emirates of 2 December 1971; and Ras Al Khaimah, the seventh, on 10 February 1972.

Before 1971 the sheikhdoms, the Trucial States, are drawn in the map's colour as the UAE's forerunner (as Switzerland's
Helvetic Republic is on its timeline), with borders between them as they were ruled, and each change lit up; a tap says
which sheikhdom a place was in. In 1971 the six light up as the UAE, and Ras Al Khaimah, outside it until February
1972, turns grey. Each is drawn with today's borders, which were only fixed later. Dubai, a dependency of Abu Dhabi until 1833, is its own sheikhdom by 1853. The east coast was Muscat's until
Sharjah's Al Qasimi took it in 1850, so the timeline starts after that.

Facts from English Wikipedia (tools/downloads/ae/wiki/, read 2026-12-22, in my own words): "Trucial States" (the
sheikhdoms and their years; the Exclusive Agreement of 6–8 March 1892; Fujairah recognised on 21 March 1952; the
council of 1952; Wilson's announcement of 16 January 1968 and the Zayed–Rashid accord of 18 February 1968; the six on
18 July and 2 December 1971; Ras Al Khaimah on 10 February 1972, after Iran's seizure of the Tunbs on 30 November 1971),
"Perpetual Maritime Truce" (4 May 1853; its signatories: Umm Al Quwain, Ajman, Dubai, Abu Dhabi and Sultan bin Saqr,
"Chief of the Joasmees", ruler of Sharjah and Ras Al Khaimah), "Emirate of Ras Al Khaimah" (fully independent of
Sharjah in 1869; re-incorporated from September 1900 to 7 July 1921), "Emirate of Fujairah" and "Hamad bin Abdullah Al
Sharqi" (the east coast Muscat's until 1850; independence declared in 1901, accepted by all but the British), "Kalba"
(recognised on 8 December 1936; back in Sharjah in 1951 or 1952: the articles differ, so the caption says only that it
is back by 1952), "History of Dubai" (a dependency of Abu Dhabi until 1833; oil found in 1966), "Zayed bin Sultan Al
Nahyan" (ruler from 6 August 1966; oil found in 1958, exported from 1962), "Seizure of Abu Musa and the Greater and
Lesser Tunbs" and "Flag of the United Arab Emirates" (adopted 2 December 1971; the Trucial States Council's flag of
1968–1971).
"""
TITLE = "How the UAE formed"
KIND = "parts"
MAP = "ae"
GROUP = "country"
SUBJECTS = ["ARE"]
MIN, MAX = 1853, 1972
WHO = "the UAE"
TWO_LINE = True
CREDIT = ("Dates: \"Trucial States\" and the emirates' articles (Wikipedia). Borders: today's emirates. "
          "Flags: Wikimedia Commons.")
NOTE = "Approximate: drawn with today's borders, which were only fixed later."

# each emirate's unit from that year: a key of UNITS, its sheikhdom among the Trucial States (the UAE's forerunner, drawn
# in the map's colour as Switzerland's Helvetic Republic is); "~RKI" Ras Al Khaimah outside the UAE (December 1971 to
# February 1972); "@" an emirate of the UAE
PARTS = {
    "AE-AZ": [(1853, "AZ"), (1971, "@")],
    "AE-DU": [(1853, "DU"), (1971, "@")],
    "AE-SH": [(1853, "SH"), (1971, "@")],
    "AE-AJ": [(1853, "AJ"), (1971, "@")],
    "AE-UQ": [(1853, "UQ"), (1971, "@")],
    "AE-RK": [(1853, "SH"), (1869, "RK"), (1900, "SH"), (1921, "RK"), (1971, "~RKI"), (1972, "@")],
    "AE-FU": [(1853, "SH"), (1901, "FU"), (1971, "@")],
}
UNITS = {
    "AZ": "the sheikhdom of Abu Dhabi, one of the Trucial States",
    "DU": "the sheikhdom of Dubai, one of the Trucial States",
    "SH": "the sheikhdom of Sharjah, one of the Trucial States",
    "AJ": "the sheikhdom of Ajman, one of the Trucial States",
    "UQ": "the sheikhdom of Umm Al Quwain, one of the Trucial States",
    "RK": "the sheikhdom of Ras Al Khaimah, one of the Trucial States",
    "FU": "the sheikhdom of Fujairah, free of Sharjah from 1901 (a Trucial State only from 1952)",
    "RKI": "Ras Al Khaimah, on its own until it joined on 10 February 1972",
}
PAIRS = True  # (the map's file has no border pairs of its own)

F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1853, "The sheikhs agree a lasting truce at sea with Britain: the Trucial States"),
    (1869, "Ras Al Khaimah becomes fully independent of Sharjah"),
    (1892, "Britain will protect the sheikhdoms, which may deal with no other power",
     F(("uk", "the United Kingdom"))),
    (1900, "Ras Al Khaimah is joined to Sharjah again, until 1921"),
    (1901, "Fujairah breaks away from Sharjah; all but Britain accept it"),
    (1921, "Ras Al Khaimah's governor makes it a separate sheikhdom again"),
    (1936, "Britain recognises Kalba, on the east coast, for an emergency airstrip"),
    (1952, "Britain recognises Fujairah; Kalba is back in Sharjah; the rulers' council meets"),
    (1962, "Abu Dhabi exports its first oil, found at sea in 1958"),
    (1966, "Sheikh Zayed becomes ruler of Abu Dhabi; oil is found off Dubai"),
    (1968, "Britain says it will leave; Abu Dhabi and Dubai agree to unite",
     F(("trucial", "the Trucial States Council, 1968–1971"))),
    (1971, "British protection ends; on 2 December six emirates form the UAE",
     F(("ae", "the United Arab Emirates"))),
    (1972, "Ras Al Khaimah joins, after Iran took control of the Tunbs"),
]
PREV, NEXT = "Previous change", "Next change"
