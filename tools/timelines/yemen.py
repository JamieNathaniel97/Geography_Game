"""Yemen, 1918–1990 (Timelines.md priority 2, kind C: "North Yemen 1918; Aden and the protectorates; South Yemen 1967;
unification 1990"): a story on the time machine's world map.

The Kingdom of Yemen's independence (1918) and Hodeidah (British 1919, Idrisid 1921, the Imam's 1925); the Saudi–Yemeni
war (1934); Aden a Crown colony (1937); the coup of 1948; the revolution and civil war in the north (1962); the
Federation of South Arabia and the Aden Emergency (1963); South Yemen's independence (1967); the end of the north's war
and the People's Democratic Republic in the south (1970); the South's crisis of 1986; unification (1990).

Shapes: North and South Yemen divide along Cliopatria's line between the Yemen Arab Republic and South Yemen (its
1973–1989 shapes, CC BY 4.0), cut to today's Yemen, for the whole story; Saudi Arabia's border is today's (the app's
world map), so Asir, Jizan and Najran, lost in 1934, are not drawn. The Tihama around Hodeidah is Natural Earth's Al
Hudaydah governorate; the Colony of Aden is its Aden governorate (the colony's islands are left out); the Eastern Aden
Protectorate and the Protectorate of South Arabia are its Hadramawt and Al Mahrah governorates, as an approximation:
the Wahidi sultanates (in the east until 1963) and Upper Yafa (in the west, but outside the federation) are not
drawn apart.

Flags (Wikimedia Commons, all public domain): the Kingdom of Yemen's of 1918–1923 and 1927–1970 (its flag of 1923–1927
is CC BY-SA, so none is shown for those years); Britain's for Aden until 1937 and for the protectorates, the Colony of
Aden's of 1937–1963 and the Federation of South Arabia's; the Yemen Arab Republic's, South Yemen's and the Republic of
Yemen's. The Idrisid emirate's flag on Commons is CC BY-SA: none.

Facts from English Wikipedia (in the scratchpad's wiki/, in my own words): "Mutawakkilite Kingdom of Yemen" (30
October 1918 – 1 December 1970; Imam Yahya entered Sanaa and declared himself ruler three days after the Ottomans
decided to withdraw under the Armistice of Mudros; capital Sanaa 1918–1948 and Taiz 1948–1962; Yahya 1918–1948, Ahmad
1948–1962, Muhammad al-Badr 1962–1970; Hudaydah taken after the Idrisid ruler's death in 1923; the friendship treaty
of 1934 with Britain, the Imam promising not to attack Aden; Jizan, Najran and Asir given up in 1934; an isolationist
policy after the war), "Hodeidah" (occupied by Britain in January 1919, after Ottoman Yemen's collapse; evacuated on 29
January 1921 and taken by the Emirate of Asir; captured by Yemen in April 1925; briefly occupied by Saudi forces in
1934), "Idrisid Emirate of Asir" (Britain's ally in the First World War; its capital Sabya; Hodeidah handed over by
Britain in 1921, its widest extent; the war with the Imam, 1924–1925), "Saudi–Yemeni war (1934)" (20 March – 14 June
1934; Hodeidah occupied in May; the Treaty of Taif: Jizan, Asir and Najran to Saudi Arabia, Hajjah and Hodeidah
handed back; 2,100 killed), "Colony of Aden" (taken in 1839; governed as part of British India until 1 April 1937, then
a Crown colony with the islands of Kamaran, Perim and Kuria Muria), "Aden Protectorate" (the protectorate's states
kept much autonomy and their flags; split into Western and Eastern halves in 1940), "Federation of South Arabia" (six
states on 11 February 1959, nine more, the new name on 4 April 1962, Aden in on 18 January 1963; its capital
Al-Ittihad), "Protectorate of South Arabia" (18 January 1963 – 30 November 1967: Qu'aiti, Kathiri, Mahra and Upper
Yafa, the states outside the federation), "Alwaziri coup" (17 February – March 1948; Imam Yahya killed; the al-Wazirs
in power for several weeks; about 5,000 dead), "North Yemen civil war" (26 September 1962 – 1 December 1970; Abdullah
al-Sallal's officers dethroned Muhammad al-Badr; Egypt's troops for the republic, Saudi Arabia, Jordan and others for
the royalists; Saudi Arabia recognised the republic in 1970; 100,000–200,000 killed), "Flag of Yemen" (the kingdom's
flags of 1918–1923, 1923–1927 and 1927–1970, kept by the royalists in the civil war; the republic's from 1962; South
Yemen's from 30 November 1967; the Republic of Yemen's from 22 May 1990, like the Arab Liberation Flag), "Aden
Emergency" (14 October 1963 – 30 November 1967: begun by Radfan tribesmen attacking British troops; the NLF and FLOSY
against the federation and protectorate), "South Yemen" (the People's Republic of Southern Yemen from 30 November
1967; the NLF's Marxist wing in power from 22 June 1969; the People's Democratic Republic of Yemen 1970–1990, the Arab
world's only communist state, with Perim, Kamaran and Socotra; ill-defined borders), "South Yemen civil war" (13–24
January 1986, between factions of the Yemeni Socialist Party; 4,000–6,000 dead, 60,000 refugees; a weakened South,
on the way to unity) and "Yemeni unification" (22 May 1990; Sanaa the capital; the North's president Ali Abdullah
Saleh and the South's Ali Salem al-Beidh raised the new flag).
"""
import functools

import tlkit

P = functools.partial(tlkit.piece, clip="110")  # (the time machine's 1:110m land)

TITLE = "Yemen, 1918–1990"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["YEM"]
# islands whose holder wasn't the nearest coast's (tools/storycoast.py)
ISLANDS = {(54.0, 12.5): ["prot", "east", "south", "yemen"],  # Socotra: the Mahra sultanate's, in the protectorate
           (43.42, 12.66): ["aden", "south", "yemen"],  # Perim: part of Aden colony
           (42.6, 15.4): "yemen",  # Kamaran: British-run 1915-1967, South Yemen's to 1972, then North Yemen's
           (42.8, 14.0): "yemen"}  # Zuqar and Hanish: left undecided in 1923, awarded to Yemen in 1998
MIN, MAX = 1918, 1990
CREDIT = "Borders: Cliopatria (CC BY 4.0), Natural Earth and the app's world map; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

# ----- the moments: years with fractions for the month -----
INDEP18 = 1918.83  # Imam Yahya declares Yemen independent, after the Armistice of Mudros (30 October 1918)
HOD19 = 1919.04  # Britain occupies Hodeidah, January 1919
IDR21 = 1921.08  # Britain leaves Hodeidah to the Idrisids, 29 January 1921
FLAG23 = 1923.0  # the kingdom's flag of 1923–1927 (not shown)
HOD25 = 1925.29  # the Imam takes Hodeidah, April 1925
FLAG27 = 1927.0  # the kingdom's flag of 1927
SAU34 = 1934.37  # Saudi forces take Hodeidah, May 1934
TAIF34 = 1934.45  # the Treaty of Taif, 14 June 1934
ADEN37 = 1937.25  # Aden a Crown colony, 1 April 1937
PROT40 = 1940.0  # the protectorate split in two, 1940
COUP48 = 1948.13  # Imam Yahya assassinated, 17 February 1948
FSA62 = 1962.26  # the Federation of South Arabia, so named on 4 April 1962 (six states from 1959, nine more since)
YAR62 = 1962.74  # the Yemen Arab Republic, 26 September 1962
FSA63 = 1963.05  # Aden joins the federation; the Protectorate of South Arabia, 18 January 1963
REVOLT63 = 1963.79  # the Aden Emergency begins, 14 October 1963
INDEP67 = 1967.92  # the People's Republic of Southern Yemen, 30 November 1967
END70 = 1970.92  # the north's war ends (1 December 1970); the People's Democratic Republic in the south (1970)
CRISIS86 = 1986.04  # the South's crisis, 13 January 1986
CALM86 = 1986.07  # its end, 24 January 1986
UNITY90 = 1990.0  # unification, 22 May 1990 (as 1990.0: a story's moments can't pass its MAX)

GREEN, RUST, AMBER, BROWN, ORANGE, RED, CRIMSON, TEAL = (
    "#4f8a4c", "#c0623a", "#c9a227", "#8a6a3a", "#d08a3a", "#b0413e", "#a8343a", "#3e9c9c")

HOLDERS = {
    "imam": {"n": "The Kingdom of Yemen (the Mutawakkilite Kingdom)", "short": "Kingdom of Yemen", "col": GREEN,
             "flags": [(MIN, "ye-1918"), (FLAG23, None), (FLAG27, "yemen-1927")], "years": "1918–1962",
             "cap": "Sanaa; Taiz from 1948",
             "note": "Imam Yahya declared Yemen independent as the Ottomans withdrew in 1918. After losing the war of "
                     "1934 the kingdom closed itself off; Yahya's son Ahmad (1948–1962) ruled from Taiz.",
             "flagNote": "The kingdom's flags of 1918–1923 and 1927–1970 are shown; its flag of 1923–1927 is not."},
    "uk_hod": {"n": "Hodeidah, occupied by Britain", "short": "British", "col": RUST, "hatch": True,
               "flags": [(MIN, "uk")], "years": "1919–1921",
               "note": "Britain occupied the port in January 1919, after Ottoman Yemen collapsed, and left on 29 January "
                       "1921."},
    "idrisi": {"n": "Hodeidah, held by the Idrisid Emirate of Asir", "short": "Idrisid", "col": AMBER,
               "years": "1921–1925", "cap": "Sabya",
               "note": "A Sufi-led emirate on the Red Sea coast, Britain's ally in the First World War. Britain left it "
                       "Hodeidah in 1921, and it was at its widest."},
    "sau_occ": {"n": "Hodeidah, occupied by Saudi Arabia", "short": "Saudi", "col": BROWN, "hatch": True,
                "years": "1934",
                "note": "Taken by Saudi forces in May 1934, in the Saudi–Yemeni war, and handed back under the Treaty of "
                        "Taif."},
    "aden_in": {"n": "Aden, ruled as part of British India", "short": "Aden", "col": RUST, "flags": [(MIN, "uk")],
                "years": "1839–1937", "cap": "Aden",
                "note": "Taken by British India's Bombay Presidency in 1839, Aden became a coaling station for ships "
                        "between Europe and India, more so after the Suez Canal opened in 1869."},
    "aden_col": {"n": "The Colony of Aden", "short": "Aden", "col": RUST, "flags": [(MIN, "aden")], "years": "1937–1963",
                 "cap": "Aden",
                 "note": "A Crown colony from 1 April 1937, separated from British India: the port city, with the islands "
                         "of Perim, Kamaran and Kuria Muria."},
    "prot": {"n": "The Aden Protectorate (states under British protection)", "short": "Aden Protectorate", "col": RUST,
             "light": True, "flags": [(MIN, "uk")], "years": "to 1940",
             "note": "Sultanates, emirates and sheikhdoms bound to Britain by treaties of protection. Their rulers kept "
                     "much of their autonomy, and their own flags."},
    "wap": {"n": "The Western Aden Protectorate", "short": "Western Protectorate", "col": RUST, "light": True,
            "flags": [(MIN, "uk")], "years": "1940–1962",
            "note": "In 1940 Britain split the Aden Protectorate in two, west and east, to run it."},
    "eap": {"n": "The Eastern Aden Protectorate (the Hadhramaut)", "short": "Eastern Protectorate", "col": RUST,
            "light": True, "flags": [(MIN, "uk")], "years": "1940–1963",
            "note": "The Qu'aiti, Kathiri and Mahra sultanates, with the Wahidi sultanates, under British protection."},
    "fsa": {"n": "The Federation of South Arabia (under British protection)", "short": "South Arabia", "col": ORANGE,
            "flags": [(MIN, "fsa")], "years": "1959–1967", "cap": "Al-Ittihad",
            "note": "Six states formed it on 11 February 1959. Nine more joined, it took this name on 4 April 1962, and "
                    "Aden joined on 18 January 1963."},
    "psa": {"n": "The Protectorate of South Arabia (the states outside the federation)", "short": "Protectorate",
            "col": RUST, "light": True, "flags": [(MIN, "uk")], "years": "1963–1967",
            "note": "The Qu'aiti, Kathiri and Mahra sultanates and Upper Yafa, which stayed out of the federation."},
    "yar_war": {"n": "North Yemen, at war: the Yemen Arab Republic against the royalists", "short": "North Yemen",
                "col": TEAL, "hatch": True, "flags": [(MIN, "yar")], "years": "1962–1970", "cap": "Sanaa",
                "note": "Republicans, with Egypt's army, against the deposed imam's royalists, backed by Saudi Arabia, "
                        "Jordan and others. 100,000 to 200,000 were killed.",
                "flagNote": "The republic's flag; the royalists kept the kingdom's."},
    "yar": {"n": "The Yemen Arab Republic (North Yemen)", "short": "North Yemen", "col": TEAL, "flags": [(MIN, "yar")],
            "years": "1962–1990", "cap": "Sanaa",
            "note": "Proclaimed on 26 September 1962; Saudi Arabia recognised it in 1970, ending the civil war."},
    "prsy": {"n": "The People's Republic of Southern Yemen", "short": "South Yemen", "col": RED, "flags": [(MIN, "ye-s")],
             "years": "1967–1970", "cap": "Aden",
             "note": "Independent on 30 November 1967 under the NLF. In June 1969 the NLF's Marxist wing took over."},
    "pdry": {"n": "The People's Democratic Republic of Yemen (South Yemen)", "short": "South Yemen", "col": RED,
             "flags": [(MIN, "ye-s")], "years": "1970–1990", "cap": "Aden",
             "note": "The Arab world's only communist state, with Socotra, Perim and Kamaran. Its borders with North "
                     "Yemen, Saudi Arabia and Oman were ill-defined."},
    "pdry_war": {"n": "South Yemen, at war: rival factions of its ruling party", "short": "South Yemen", "col": RED,
                 "hatch": True, "flags": [(MIN, "ye-s")], "years": "1986", "cap": "Aden",
                 "note": "Eleven days of fighting from 13 January 1986 between factions of the Yemeni Socialist Party. "
                         "4,000 to 6,000 died, and 60,000 fled."},
    "yemen": {"n": "The Republic of Yemen", "short": "Yemen", "col": CRIMSON, "flags": [(MIN, "ye")], "years": "since 1990",
              "cap": "Sanaa", "note": "North and South united on 22 May 1990, with Sanaa as the capital.",
              "flagNote": "Its red, white and black follow the Arab Liberation Flag, as both Yemens' flags had."},
}


@functools.cache
def lands():
    yem = tlkit.country("YEM")
    north = tlkit.polygonal(tlkit.polity(1563, 1980).intersection(yem))  # (Cliopatria's Yemen Arab Republic)
    south = tlkit.polygonal(yem.difference(north))
    hod = tlkit.polygonal(tlkit.admin1("YEM", ["Al Hudaydah"]).intersection(north))
    aden = tlkit.polygonal(tlkit.admin1("YEM", ["`Adan"]).intersection(tlkit.union(south, tlkit.box(44.7, 12.7, 45.09, 12.88))))  # (with the two peninsulas the town is on, which the simpler coast leaves out)
    east = tlkit.polygonal(tlkit.admin1("YEM", ["Hadramawt", "Al Mahrah"]).intersection(south))
    return {"yem": yem, "north": north, "south": south, "hod": hod, "north_rest": tlkit.polygonal(north.difference(hod)),
            "aden": aden, "prot": tlkit.polygonal(south.difference(aden)), "east": east,
            "west": tlkit.polygonal(south.difference(aden).difference(east))}


def pieces():
    L = lands()
    return [
        # the north: the Tihama around Hodeidah apart until 1937 (British, Idrisid, the Imam's, Saudi, the Imam's)
        P("north1", "North Yemen", L["north_rest"], [(INDEP18, ADEN37, "imam")], tol=0.02),
        P("hod", "The Tihama around Hodeidah", L["hod"], [(HOD19, IDR21, "uk_hod"), (IDR21, HOD25, "idrisi"),
                                                          (HOD25, SAU34, "imam"), (SAU34, TAIF34, "sau_occ"),
                                                          (TAIF34, ADEN37, "imam")], tol=0.02),
        P("north", "North Yemen", L["north"], [(ADEN37, YAR62, "imam"), (YAR62, END70, "yar_war"), (END70, UNITY90, "yar")],
          tol=0.02),
        # the south: Aden, the protectorate (two halves from 1940), the federation; then one state
        P("aden", "Aden", L["aden"], [(MIN, ADEN37, "aden_in"), (ADEN37, FSA63, "aden_col"), (FSA63, INDEP67, "fsa")],
          tol=0.01, nd=3),
        P("prot", "The Aden Protectorate", L["prot"], [(MIN, PROT40, "prot")], tol=0.02),
        P("west", "The western protectorate states", L["west"], [(PROT40, FSA62, "wap"), (FSA62, INDEP67, "fsa")], tol=0.02),
        P("east", "The Hadhramaut and Mahra", L["east"], [(PROT40, FSA63, "eap"), (FSA63, INDEP67, "psa")], tol=0.02),
        P("south", "South Yemen", L["south"], [(INDEP67, END70, "prsy"), (END70, CRISIS86, "pdry"),
                                               (CRISIS86, CALM86, "pdry_war"), (CALM86, UNITY90, "pdry")], tol=0.02),
        P("yemen", "Yemen", L["yem"], [(UNITY90, None, "yemen")], tol=0.02),
    ]


# the cameras: tlkit.view fits a box (w, s, e, n) above the caption
V = tlkit.view


def lifted(w, s, e, n, down):
    """tlkit.view, with the camera `down` degrees further south (the map higher), for close views whose captions carry
    legends of four holders."""
    lon, lat, span, *box = V(w, s, e, n)
    return (lon, round(lat - down, 2), span, *box)


V_ALL = V(42.0, 11.8, 55.0, 19.2)  # all Yemen
V_WEST = lifted(42.2, 12.3, 47.8, 17.6, 1.1)  # the north and Aden
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
SANAA, ADEN, TAIZ, HODEIDAH = (44.21, 15.35), (45.03, 12.8), (44.02, 13.58), (42.95, 14.8)
STOPS = [
    S(HOD19, "Imam Yahya declares Yemen independent as the Ottomans leave (1918). Britain holds Aden and protects the "
             "states around it, and in January 1919 occupies the port of Hodeidah.",
      V_WEST, [("capital", *SANAA, "Sanaa"), ("city", *HODEIDAH, "Hodeidah"), ("city", *ADEN, "Aden")]),
    S(HOD25, "Britain left Hodeidah to its wartime allies, the Idrisids of Asir, in 1921. In April 1925 the Imam takes it "
             "from them, amid a fight over their throne.",
      V_WEST, [("city", *HODEIDAH, "Hodeidah"), ("capital", *SANAA, "Sanaa")]),
    S(SAU34, "Saudi Arabia defeats Yemen in a short war and occupies Hodeidah (May 1934). By the Treaty of Taif Yemen gives "
             "up Asir, Jizan and Najran, and the Saudis leave.",
      V_WEST, [("city", *HODEIDAH, "Hodeidah"), ("capital", *SANAA, "Sanaa")]),
    S(ADEN37, "Aden becomes a Crown colony (1 April 1937), no longer ruled from British India. In a treaty of 1934 the "
              "Imam had promised Britain not to attack it.",
      V_ALL, [("capital", *ADEN, "Aden"), ("capital", *SANAA, "Sanaa")]),
    S(COUP48, "Imam Yahya is killed (17 February 1948) and Abdullah al-Wazir takes the throne, but within weeks Yahya's "
              "son Ahmad is imam; about 5,000 die. (In 1940 Britain split its protectorate in two.)",
      V_ALL, [("capital", *TAIZ, "Taiz"), ("city", *SANAA, "Sanaa")]),
    S(YAR62, "Army officers under Abdullah al-Sallal depose the new imam, Muhammad al-Badr, and proclaim the Yemen Arab "
             "Republic (26 September 1962). Civil war follows.",
      V_ALL, [("capital", *SANAA, "Sanaa"), ("city", *ADEN, "Aden")]),
    S(REVOLT63, "Aden joins Britain's Federation of South Arabia (January 1963). In October tribesmen of Radfan attack "
                "British troops, starting a revolt led by the NLF and FLOSY.",
      V_ALL, [("battle", 45.08, 13.33, "Radfan")]),
    S(INDEP67, "Britain leaves on 30 November 1967 and the NLF takes power: the federation and the protectorate become "
               "the People's Republic of Southern Yemen.",
      V_ALL, [("capital", *ADEN, "Aden"), ("capital", *SANAA, "Sanaa")]),
    S(END70, "The north's civil war ends in 1970, as Saudi Arabia recognises the republic; it killed 100,000 to 200,000. "
             "The Marxist South becomes the People's Democratic Republic.",
      V_ALL, [("capital", *SANAA, "Sanaa"), ("capital", *ADEN, "Aden")]),
    S(CRISIS86, "Rival factions of the South's ruling Yemeni Socialist Party fight for eleven days in Aden (January 1986): "
                "4,000 to 6,000 die, and the South is left weakened.",
      V_ALL, [("battle", *ADEN, "Aden"), ("capital", *SANAA, "Sanaa")]),
    S(UNITY90, "North and South unite as the Republic of Yemen on 22 May 1990, with Sanaa as its capital. The North's "
               "Ali Abdullah Saleh and the South's Ali Salem al-Beidh raise its flag.",
      V_ALL, [("capital", *SANAA, "Sanaa"), ("city", *ADEN, "Aden")]),
]
