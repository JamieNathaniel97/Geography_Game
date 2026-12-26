"""How Kenya's counties formed (Timelines.md priority 3, "Kenya", kind A: "provinces; the 47 counties 2013"), 1963–2013, on Kenya's own map in Learning mode.

Independent Kenya began with seven regions, each with its own assembly, and Nairobi (the "majimbo" constitution of 1963). They soon lost their powers and became provinces run from Nairobi. The constitution of 2010
replaced them with 47 counties, which are the 46 districts of 1992 and Nairobi. They took over after the elections of 4 March 2013.

Drawn with today's counties, which follow the districts of 1992; the older provinces' outlines may have differed by a village or two. Districts aren't drawn: 40 in 1963, 46 in 1992 and 265 by 2010, all but the first 46 declared unlawful in 2009.

Facts from English Wikipedia, in my own words, read 2026-12-26: "Provinces of Kenya", "Counties of Kenya", "Districts of Kenya", "Majimboism" (a unitary state again by 1970), "History of Kenya" (independence on 12 December 1963, a republic on 12 December 1964; the first open
elections for president in a quarter of a century, December 1992), "Shifta War" (1963 to 23 October 1967), "2007–2008 Kenyan crisis" and "2010 Kenyan constitutional referendum" (4 August 2010, 68.6% for; in force 27 August).
"""
TITLE = "How Kenya's counties formed"
KIND = "parts"
MAP = "ke"
GROUP = "country"
SUBJECTS = ["KEN"]
MIN, MAX = 1963, 2013
WHO = "Kenya"
TWO_LINE = True

_PROVINCES = {"CO": range(1, 7), "NE": range(7, 10), "EA": range(10, 18), "CE": range(18, 23), "RV": range(23, 37), "WE": range(37, 41), "NY": range(41, 47)}  # (the counties' official numbers run province by province)
PARTS = {f"KE-{n:02d}": [(1963, u), (2013, "@")] for u, ns in _PROVINCES.items() for n in ns}
PARTS["KE-47"] = [(1963, "@")]  # (Nairobi, on its own all through)
_R = "Province (one of the seven regions of 1963)"
UNITS = {
    "CO": f"Coast {_R}",
    "NE": f"North Eastern {_R}",
    "EA": f"Eastern {_R}",
    "CE": f"Central {_R}",
    "RV": f"Rift Valley {_R}",
    "WE": f"Western {_R}",
    "NY": f"Nyanza {_R}",
}
PAIRS = True  # (the map's file has no border pairs of its own)
STOPS = [
    (1963, "Independence, with seven regions, each with its own assembly, and Nairobi"),
    (1964, "A republic. The regions soon lose their powers, and become provinces"),
    (1967, "In the north-east a war ends: rebels there wanted to join Somalia"),
    (1992, "The first open election for president in a quarter of a century"),
    (2008, "A disputed election leads to killings; rivals agree to share power, and reform"),
    (2010, "Two-thirds vote for a new constitution, with elected county governments"),
    (2013, "The provinces end: 47 counties elect their own governors and assemblies"),
]
CREDIT = "Dates: Wikipedia (\"Counties of Kenya\", \"Provinces of Kenya\"). Drawn with today's counties."
NOTE = "Approximate: drawn with today's borders."
PREV, NEXT = "Previous change", "Next change"
