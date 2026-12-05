"""Sri Lanka's 9 provinces (Sri_Lanka_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Sri Lanka's own three: language (main language: Sinhala, Tamil), tea, ancient
(ancient city or temple). The local name is the Sinhala and Tamil names (Wikidata). Written from general knowledge and
the downloaded Wikipedia articles (tools/downloads/lk/wiki/); facts not found are left out. Adam's Bridge is geography
for the card, not a dispute.
Shapes: Natural Earth's 25 districts merged into the 9 provinces (MERGE; the districts' ISO codes start with their
province's number). The 25 districts stay downloaded for a possible second set (wikidata.json, wiki/, census.json).
Populations: the 2024 census (Department of Census and Statistics; via Wikidata); they add up to the national total,
21,763,170. Areas: the provinces' articles. Games 5 and 6 use the provincial flags (official, all 9).
"""

A3, A2 = "LKA", "LK"
CONT = "Asia"
WINDOW = (74.5, 1.5, 87.0, 14.5)      # Sri Lanka, the Palk Strait and the Indian Ocean, with room for a tall phone screen
DETAIL = (79.5, 5.9, 82.0, 9.9)       # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Department of Census and Statistics, 2024 census", "2024", 21763170
MERGE = {str(p): [f"{p}{d}" for d in range(1, n + 1)] for p, n in ((1, 3), (2, 3), (3, 3), (4, 5), (5, 3), (6, 2), (7, 2), (8, 2), (9, 2))}
CAP_LL = {"Colombo": [79.861, 6.927], "Kandy": [80.636, 7.291], "Galle": [80.217, 6.053], "Jaffna": [80.017, 9.668], "Trincomalee": [81.233, 8.587],
          "Kurunegala": [80.365, 7.487], "Anuradhapura": [80.403, 8.335], "Badulla": [81.056, 6.989], "Ratnapura": [80.399, 6.683]}

K = "Province"


def P(short, cap, si, ta, pop, area, *names, capAlt=(), **kw):
    return dict(name=f"{short} Province", names=[short] + list(names),  # (the Sinhala and Tamil names are on the card, as India's)
                capital=cap, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "1": P("Western", "Colombo", "බස්නාහිර පළාත", "மேல் மாகாணம்", 6113698, 3758, capAlt=["Sri Jayawardenepura Kotte", "Kotte"]),
    "2": P("Central", "Kandy", "මධ්‍යම පළාත", "மத்திய மாகாணம்", 2712804, 5674),
    "3": P("Southern", "Galle", "දකුණු පළාත", "தென் மாகாணம்", 2605506, 5544),
    "4": P("Northern", "Jaffna", "උතුරු පළාත", "வட மாகாணம்", 1149240, 8884),
    "5": P("Eastern", "Trincomalee", "නැගෙනහිර පළාත", "கிழக்கு மாகாணம்", 1782050, 9996),
    "6": P("North Western", "Kurunegala", "වයඹ පළාත", "வடமேல் மாகாணம்", 2578894, 7888, "Wayamba", "North-Western"),
    "7": P("North Central", "Anuradhapura", "උතුරු මැද පළාත", "வடமத்திய மாகாணம்", 1406890, 10472, "North-Central"),
    "8": P("Uva", "Badulla", "ඌව පළාත", "ஊவா மாகாணம்", 1399049, 8628),
    "9": P("Sabaragamuwa", "Ratnapura", "සබරගමුව පළාත", "சப்ரகமுவா மாகாணம்", 2015039, 4968),
}
for _c, _p in PARTS.items():  # (North Western and North Central never count for each other, nor Northern for either)
    if _c in ("4", "6", "7"):
        _p["notTypo"] = [PARTS[o]["name"] for o in ("4", "6", "7") if o != _c]

FACTS = {
    "1": dict(local="බස්නාහිර පළාත · மேல் மாகாணம்", dish="Kottu roti and hoppers",
              river="Kelani", landmark="Gangaramaya Temple and the Lotus Tower", known="Colombo, the commercial capital, and Sri Jayawardenepura Kotte, the official one",
              company="John Keells and Dialog", city="Colombo (the capital is Sri Jayawardenepura Kotte, in the same province)",
              language="Sinhala", tea="Low-grown tea round Kalutara", ancient="Kelaniya Raja Maha Vihara"),
    "2": dict(local="මධ්‍යම පළාත · மத்திய மாகாணம்", festival="Esala Perahera, Kandy's procession with elephants", high="Pidurutalagala (2,524 m), Sri Lanka's highest point",
              wonder="Horton Plains and the Central Highlands", unesco="The Sacred City of Kandy, Sigiriya, Dambulla and the Central Highlands",
              landmark="Sigiriya rock fortress and the Temple of the Tooth", historic="The Kingdom of Kandy, independent until 1815",
              known="Kandy, tea estates round Nuwara Eliya and Sigiriya", language="Sinhala, and Tamil on the tea estates",
              tea="Nuwara Eliya's high-grown tea, 'Ceylon tea' at its finest", ancient="Sigiriya and the Dambulla cave temple"),
    "3": dict(local="දකුණු පළාත · தென் மாகாணம்", landmark="Galle Fort", unesco="The Old Town of Galle and its fortifications", wonder="Yala National Park, with leopards",
              known="Galle Fort, beaches, stilt fishermen and Yala's leopards", language="Sinhala", tea="Low-grown tea round Galle and Matara",
              ancient="Kataragama, a shrine for Buddhists, Hindus and Muslims"),
    "4": dict(local="උතුරු පළාත · வட மாகாணம்", dish="Jaffna crab curry", landmark="Nallur Kandaswamy Temple, Jaffna", wonder="Adam's Bridge, a chain of shoals towards India",
              historic="The Jaffna Kingdom (13th–17th century)", known="Jaffna's Tamil culture, palmyra palms and the end of the civil war (2009)",
              language="Tamil", ancient="Nallur Kandaswamy Temple and Nagadeepa"),
    "5": dict(local="නැගෙනහිර පළාත · கிழக்கு மாகாணம்", wonder="Trincomalee's natural harbour and Pigeon Island", landmark="Koneswaram Temple, Trincomalee",
              known="Trincomalee's harbour, Arugam Bay's surf and Batticaloa's lagoon", language="Tamil, Sinhala and Muslim Tamil speakers in near-equal shares",
              ancient="Koneswaram, a Hindu temple on a cliff"),
    "6": dict(local="වයඹ පළාත · வடமேல் மாகாணம்", wonder="Wilpattu National Park, the largest", known="Coconuts, the 'coconut triangle', and Kalpitiya's dolphins",
              language="Sinhala", ancient="Yapahuwa rock fortress, a medieval capital"),
    "7": dict(local="උතුරු මැද පළාත · வடமத்திய மாகாணம்", unesco="The Sacred City of Anuradhapura and the Ancient City of Polonnaruwa",
              landmark="The Sri Maha Bodhi, grown from the Buddha's tree, and Ruwanweli stupa", historic="Anuradhapura (from 4th century BC) and Polonnaruwa, the ancient capitals",
              known="The ancient capitals, great reservoirs (tanks) and Minneriya's elephant gathering", wonder="The Minneriya elephant gathering",
              language="Sinhala", ancient="Anuradhapura and Polonnaruwa"),
    "8": dict(local="ඌව පළාත · ஊவா மாகாணம்", wonder="Ella's Nine Arches Bridge and Little Adam's Peak", landmark="The Nine Arches Bridge, Ella",
              known="Ella, Haputale's tea and the Ella–Kandy train", language="Sinhala, and Tamil on the tea estates", tea="Uva tea, from the eastern highlands"),
    "9": dict(local="සබරගමුව පළාත · சப்ரகமுவா மாகாணம்", wonder="Sinharaja Forest Reserve, a rainforest", unesco="Sinharaja Forest Reserve",
              known="Ratnapura, 'city of gems', sapphires and Pinnawala's elephants", company="Ratnapura's gem mines", language="Sinhala",
              tea="Low-grown tea round Ratnapura", ancient="Adam's Peak (Sri Pada), a sacred mountain for four religions (on its border)"),
}
