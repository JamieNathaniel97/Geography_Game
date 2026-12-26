"""Pakistan and Bangladesh, 1947–2018 (Timelines.md priority 2, kind C): a story on the time machine's world map.

British India in early 1947; Partition and Pakistan's two wings (1947); the princely states and Junagadh (1947–1948);
the war over Kashmir and its ceasefire line (1947–1949); the Bengali language movement (1952); One Unit (1955–1970) and
the Islamic republic (1956); Gwadar bought from Oman and Ayub Khan's coup (1958); the border deal with China (1963); the
1965 war; the Bhola cyclone and the 1970 election; Bangladesh's war of independence and the surrender at Dhaka (1971);
the Simla Agreement and the Line of Control (1972); recognition and famine (1974); Mujib's killing (1975); Zia's coup
(1977) and the Afghan war (1979); Siachen (1984); Benazir Bhutto (1988, 2007); the 1991 cyclone; the nuclear tests
(1998); Kargil and Musharraf's coup (1999); the 2005 earthquake; Khyber Pakhtunkhwa (2010); the enclave swap with India
(2015); and the tribal areas joining Khyber Pakhtunkhwa (2018).

Shapes: the world map's own countries (Pakistan, India, Bangladesh and the Siachen Glacier, as the app draws them), split
along Natural Earth's provinces (1:10m admin 1, public domain): Pakistan's four provinces, the tribal areas (FATA),
Azad Kashmir and Gilgit-Baltistan, and India's Jammu and Kashmir and Ladakh. Kashmir follows the app's dispute rules:
each side's part is drawn hatched, as "Indian-administered" or "Pakistani-administered" Kashmir, and the captions
take no side. The princely
state of Jammu and Kashmir (to October 1947) is the union of those parts and the Siachen Glacier (Aksai Chin and the
Shaksgam valley are left with China, as the world map has them). Gwadar, Oman's until 1958, is a hand-drawn strip of
coast around the town (approximate). Not drawn: the other princely states (Bahawalpur, Khairpur, Kalat and the
Baluchistan states, Chitral, Dir and Swat; the pieces' names and notes say where they were), Kalat's seven months of
independence (1947–1948), the small changes of the 1971 ceasefire line, the Rann of Kutch award (1968), Islamabad's
capital territory, and the India–Bangladesh enclaves (too small: a label marks them in 2015).

Flags (Wikimedia Commons): the Union Flag (British India), Pakistan's, India's, Bangladesh's and Muscat and Oman's red
flag (all public domain), and Bangladesh's 1971 flag with the map in its disc (CC BY-SA 3.0, credited on its card). No
flag is shown for the princely state of Kashmir (the Commons file for it is doubtful) or on the disputed parts.

Facts from "Partition of India", "Princely state", "Princely states of Pakistan", "Junagadh State", "Indo-Pakistani war
of 1947–1948", "Bengali language movement", "One Unit", "East Pakistan", "Dominion of Pakistan", "Gwadar", "Muscat and
Oman", "1958 Pakistani coup d'état", "Islamabad", "Sino-Pakistan Agreement", "Indo-Pakistani war of 1965", "Tashkent
Declaration", "1970 Bhola cyclone", "1970 Pakistani general election", "1971 Bangladesh genocide", "Pakistani
Instrument of Surrender", "Simla Agreement", "Bangladesh–Pakistan relations", "1974 Bangladesh famine", "Assassination
of Sheikh Mujibur Rahman", "Bangladesh", "Muhammad Zia-ul-Haq", "Soviet–Afghan War", "Siachen conflict", "Benazir
Bhutto", "1991 Bangladesh cyclone", "Chagai-I", "Chagai-II", "Kargil War", "1999 Pakistani coup d'état", "2005 Kashmir
earthquake", "Assassination of Benazir Bhutto", "Pervez Musharraf", "Khyber Pakhtunkhwa", "Gilgit-Baltistan", "2010
Pakistan floods", "India–Bangladesh enclaves", "Federally Administered Tribal Areas" and "Flag of Bangladesh" (English
Wikipedia, read 2026-12-19). Death tolls are given as ranges with their sources: Partition (200,000 to 2 million; "Partition
of India"), the Bhola cyclone (300,000 to 500,000; "1970 Bhola cyclone"), 1971 (300,000 to 3 million; "1971 Bangladesh
genocide", which gives the Pakistani commission's 26,000 as the lowest figure), the 1974 famine (27,000, the
government's figure, to 1.5 million; "1974 Bangladesh famine"), the 1991 cyclone (about 138,000; "1991 Bangladesh
cyclone") and the 2005 earthquake (87,350 officially, 88,714 in the article's summary; "2005 Kashmir earthquake").
"""
import functools

from shapely.geometry import Polygon

import tlkit

P = functools.partial(tlkit.piece, clip="110")  # (the time machine's 1:110m land)
P50 = functools.partial(tlkit.piece, clip="50")  # (a piece small enough to need the 1:50m coast: Gwadar)

TITLE = "Pakistan and Bangladesh, 1947–2018"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["PAK", "BGD"]
# (the Andaman and Nicobar Islands, too far out for tools/storycoast.py to give them to a coast)
ISLANDS = {(92.0, 6.5, 94.5, 14.5): ["british", "india"]}
MIN, MAX = 1947, 2018
CREDIT = "Borders: Natural Earth and the app's world map; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

# ----- the moments: years with fractions for the month -----
PARTITION = 1947.62  # Pakistan independent, 14 August 1947 (India the next day)
ACCESSION = 1947.82  # Kashmir's maharaja joins India, 26 October 1947 (tribal fighters invaded on 22 October)
KALAT = 1948.24  # Kalat joins Pakistan, 27 March 1948
CEASEFIRE = 1949.0  # the UN ceasefire in Kashmir, 1 January 1949
LANGUAGE = 1952.14  # police fire on students in Dhaka, 21 February 1952
ONE_UNIT = 1955.79  # One Unit: West Pakistan one province, 14 October 1955
REPUBLIC = 1956.22  # the Islamic Republic, and East Bengal renamed East Pakistan, 23 March 1956
GWADAR = 1958.69  # Oman hands Gwadar to Pakistan, 8 September 1958
COUP58 = 1958.82  # Ayub Khan's coup, 27 October 1958
CHINA = 1963.17  # the border agreement with China, 2 March 1963
WAR65 = 1965.73  # the ceasefire, 23 September 1965
ONE_UNIT_END = 1970.5  # West Pakistan split into four provinces, 1 July 1970
ELECTION70 = 1970.94  # the election, 7 December 1970 (the Bhola cyclone, 12 November)
CRACKDOWN = 1971.23  # the army's crackdown, 25 March 1971; independence declared on 26 March
SURRENDER = 1971.96  # the surrender at Dhaka, 16 December 1971
FLAG72 = 1972.04  # Bangladesh's flag without the map, 17 January 1972
SIMLA = 1972.5  # the Simla Agreement, 2 July 1972
RECOGNITION = 1974.14  # Pakistan recognises Bangladesh, February 1974
MUJIB = 1975.62  # Sheikh Mujib killed, 15 August 1975
ZIA = 1977.51  # Zia-ul-Haq's coup, 5 July 1977
AFGHAN = 1980.0  # the Soviet invasion of Afghanistan, December 1979
SIACHEN = 1984.28  # India takes the Siachen Glacier, 13 April 1984
BENAZIR = 1988.92  # Benazir Bhutto prime minister, 2 December 1988 (Zia killed on 17 August)
CYCLONE91 = 1991.33  # the cyclone, 29 April 1991
CHAGAI = 1998.41  # Pakistan's tests, 28 and 30 May 1998
COUP99 = 1999.78  # Musharraf's coup, 12 October 1999 (Kargil, May–July)
QUAKE = 2005.77  # the earthquake, 8 October 2005
BHUTTO_KILLED = 2007.99  # Benazir Bhutto assassinated, 27 December 2007
KP = 2010.29  # the North-West Frontier Province renamed Khyber Pakhtunkhwa, April 2010
ENCLAVES = 2015.58  # the enclave swap, 31 July 2015
FATA_MERGE = 2018.0  # the tribal areas join Khyber Pakhtunkhwa, 31 May 2018 (as 2018.0: a story's moments can't pass its MAX)

ORANGE, RED, GREEN, GOLD, TEAL = "#e07b39", "#c0423a", "#3e9c5f", "#d4a52e", "#3e8c9c"
PURPLE, PLUM, BROWN, SLATE, SAGE, TAN = "#8e5ea2", "#a65468", "#a8673c", "#7f93b5", "#8fa77a", "#b9925a"

PK = [(MIN, "pk")]
HOLDERS = {
    "british": {"n": "British India", "col": RED, "flags": [(MIN, "uk")], "years": "1858–1947", "cap": "New Delhi",
                "note": "Britain's Indian empire: provinces it ruled directly, and over 560 princely states whose rulers accepted "
                        "British overlordship (not drawn apart here, except Kashmir). Split into India and Pakistan in August 1947.",
                "flagNote": "British India's official flag was the Union Flag."},
    "kashmir": {"n": "Jammu and Kashmir (princely state)", "short": "Kashmir", "col": PURPLE, "light": True, "years": "1846–1947",
                "cap": "Srinagar and Jammu",
                "note": "A princely state with a Muslim majority, ruled by a Hindu maharaja, Hari Singh. He stayed out of both India "
                        "and Pakistan in August 1947; in October, as tribal fighters from Pakistan invaded, he joined India."},
    "pakistan": {"n": "Pakistan", "col": GREEN, "flags": PK, "years": "since 1947", "cap": "Karachi; Islamabad from the 1960s",
                 "note": "Founded on 14 August 1947 as a homeland for British India's Muslims, in two wings 1,600 km apart. A "
                         "dominion under the British Crown until 1956, then an Islamic republic."},
    "eastbengal": {"n": "East Bengal", "col": GREEN, "flags": PK, "years": "1947–1956",
                   "cap": "Dacca (Dhaka)",
                   "note": "Pakistan's eastern wing: the eastern half of Bengal, with most of Sylhet. More of Pakistan's people lived here than in the west."},
    "eastpak": {"n": "East Pakistan", "col": GREEN, "flags": PK, "years": "1956–1971", "cap": "Dacca (Dhaka)",
                "note": "East Bengal, renamed in 1956. Most of Pakistan's people lived here, but power stayed mostly in the west, "
                        "and Bengali anger at this grew through the 1960s."},
    "westpak": {"n": "West Pakistan (One Unit)", "short": "West Pakistan", "col": GREEN, "flags": PK, "years": "1955–1970", "cap": "Lahore",
                "note": "Pakistan's western provinces and princely states, merged into one province to match East Pakistan, which "
                        "had more people. It was unpopular in the smaller provinces and was split up again in 1970."},
    "fata": {"n": "Tribal areas (FATA)", "short": "Tribal areas", "col": GREEN, "light": True, "flags": PK,
             "years": "1947–2018",
             "note": "The Federally Administered Tribal Areas: seven tribal agencies and six frontier regions on the Afghan border, run by the central government under "
                     "the Frontier Crimes Regulations, a law from British rule, until they joined Khyber Pakhtunkhwa in 2018."},
    "war71": {"n": "East Pakistan, at war", "short": "East Pakistan", "col": TEAL, "hatch": True, "flags": [(MIN, "bd-1971")],
              "years": "March–December 1971",
              "note": "Bangladesh declared independence on 26 March 1971. Pakistan's army held most of the land until it "
                      "surrendered on 16 December, fighting Bengali guerrillas, the Mukti Bahini, and, from 3 December, India.",
              "flagNote": "The flag of Bangladesh in 1971, with the country's map in the red disc."},
    "bangladesh": {"n": "Bangladesh", "col": TEAL, "flags": [(MIN, "bd-1971"), (FLAG72, "bd")], "years": "since 1971", "cap": "Dhaka",
                   "note": "Independent since 1971: declared on 26 March, won on 16 December. A parliamentary democracy again "
                           "since 1991, after years of military rule.",
                   "flagNote": "The map in the flag's red disc was dropped in January 1972."},
    "india": {"n": "India", "col": ORANGE, "light": True, "flags": [(MIN, "in")], "years": "since 1947", "cap": "New Delhi",
              "note": "Independent on 15 August 1947; a republic since 1950."},
    "indjk": {"n": "Indian-administered Kashmir", "col": ORANGE, "light": True, "hatch": True,
              "years": "since 1947", "cap": "Srinagar and Jammu",
              "note": "Jammu, the Kashmir valley and Ladakh: the part of the former princely state that India administers, east of "
                      "the Line of Control (since 2019 two union territories, Jammu and Kashmir, and Ladakh). Pakistan disputes it."},
    "pakadm": {"n": "Pakistani-administered Kashmir", "col": GREEN, "light": True, "hatch": True, "years": "since 1947",
               "cap": "Muzaffarabad (Azad Kashmir), Gilgit (Gilgit-Baltistan)",
               "note": "The parts of the former princely state west and north of the Line of Control, administered by Pakistan "
                       "since 1947: Azad Kashmir, with its own government, and Gilgit-Baltistan, home to K2, whose garrison rose "
                       "against the maharaja in November 1947 (called the Northern Areas until 2009). India claims them."},
    "siachen": {"n": "Siachen Glacier, held mostly by India", "short": "Siachen", "col": ORANGE, "light": True, "hatch": True,
                "years": "since 1984",
                "note": "Beyond the end of the 1949 ceasefire line, where no border was marked. India took control of most of the "
                        "glacier in April 1984; Pakistan claims it, and both armies have faced each other there since."},
    "oman": {"n": "Muscat and Oman", "short": "Oman", "col": SLATE, "flags": [(MIN, "muscat")], "cap": "Muscat",
             "note": "Gwadar, on the Makran coast, belonged to the sultans of Muscat from 1783 until Oman handed it to Pakistan "
                     "on 8 September 1958."},
}

# Gwadar: a strip of coast around the town (approximate; the old enclave was roughly the size of today's Gwadar tehsil)
GWADAR_POLY = [(61.95, 25.0), (62.75, 25.0), (62.75, 25.36), (61.95, 25.36)]


def _split(whole, parts):
    """{name: shape} of `whole`, cut along `parts` (shapes that roughly cover it): each slice is whole ∩ part, and the
    slivers between them go to the slice each touches most."""
    out = {k: whole.intersection(g) for k, g in parts.items()}
    left = whole.difference(tlkit.union(*out.values()))
    for bit in getattr(left, "geoms", [left]):
        if bit.area < 1e-7:
            continue
        k = max(out, key=lambda k: out[k].intersection(bit.buffer(0.02)).area)
        out[k] = out[k].union(bit)
    return {k: tlkit.polygonal(g) for k, g in out.items()}


@functools.cache
def lands():
    """{name: shape} of the story's base units: none overlaps another."""
    pak, ind = tlkit.country("PAK"), tlkit.country("IND")
    a1 = lambda *n: tlkit.admin1("PAK", list(n))
    L = _split(pak, {"punjab": a1("Punjab", "F.C.T."), "sindh": a1("Sind"), "nwfp": a1("K.P."), "baloch": a1("Baluchistan"),
                     "fata": a1("F.A.T.A."), "ajk": a1("Azad Kashmir"), "gb": a1("Northern Areas")})
    k = _split(ind, {"jk": tlkit.admin1("IND", ["Jammu and Kashmir", "Ladakh"]), "india": tlkit.admin1("IND", [n for n in tlkit.admin1_names("IND") if n not in ("Jammu and Kashmir", "Ladakh")])})
    L.update(k)
    L["goa"] = tlkit.polygonal(tlkit.admin1("IND", ["Goa"]).intersection(L["india"]))  # (Portugal's until December 1961)
    L["india"] = tlkit.polygonal(L["india"].difference(L["goa"]))
    L["gwadar"] = Polygon(GWADAR_POLY).intersection(L["baloch"])
    L["baloch47"] = L["baloch"].difference(L["gwadar"].buffer(0.003))
    L["siachen"] = tlkit.country("T-Siachen Glacier")
    L["bgd"] = tlkit.country("BGD")
    L["kashmirstate"] = tlkit.union(L["jk"], L["ajk"], L["gb"], L["siachen"])
    L["west"] = tlkit.union(L["punjab"], L["sindh"], L["nwfp"], L["baloch"])
    L["west55"] = L["west"].difference(L["gwadar"].buffer(0.003))
    L["kp18"] = tlkit.union(L["nwfp"], L["fata"])
    L["british"] = tlkit.union(L["india"], L["west55"], L["fata"], L["bgd"])
    return L


def pieces():
    L = lands()
    pk47 = [(PARTITION, ONE_UNIT, "pakistan")]
    pk70 = [(ONE_UNIT_END, None, "pakistan")]
    state = "Part of the princely state of Jammu and Kashmir."
    return [
        P("british", "British India", L["british"], [(1858.0, PARTITION, "british")], tol=0.03,
          from_="Britain's rule in India grew from the 1750s; the Crown took over from the East India Company in 1858."),
        P("kashmirstate", "Jammu and Kashmir (the princely state)", L["kashmirstate"], [(1846.2, ACCESSION, "kashmir")], tol=0.02),
        P("india", "India", L["india"], [(PARTITION, None, "india")], tol=0.02,
          from_="British India, and most of its princely states, which joined India in 1947–1949."),
        P("goa", "Goa", L["goa"], [(1961.97, None, "india")], tol=0.02, from_="Portugal's from 1510, taken by India in December 1961."),
        # Pakistan's west wing: its provinces with the princely states inside them, then One Unit, then the provinces again
        P("punjab47", "West Punjab, and the princely state of Bahawalpur", L["punjab"], pk47, tol=0.02,
          from_="The western part of British India's Punjab province, split in 1947, and Bahawalpur, which joined Pakistan in October 1947."),
        P("sindh47", "Sindh, with Karachi and the princely state of Khairpur", L["sindh"], pk47, tol=0.02,
          from_="A province of British India from 1936, and Khairpur, which joined Pakistan in October 1947."),
        P("nwfp47", "The North-West Frontier Province, and the princely states of Chitral, Dir and Swat", L["nwfp"], pk47, tol=0.02,
          from_="A province of British India from 1901; Chitral, Dir and Swat stayed princely states until 1969."),
        P("baloch47", "Baluchistan, and the princely states of Kalat, Kharan, Las Bela and Makran", L["baloch47"], pk47, tol=0.02,
          from_="British Baluchistan and its princely states. Kalat stayed independent from August 1947 until it joined Pakistan in March 1948."),
        P50("gwadar", "Gwadar", L["gwadar"], [(1783.0, GWADAR, "oman")], tol=0.005),
        P("west55", "West Pakistan", L["west55"], [(ONE_UNIT, GWADAR, "westpak")], tol=0.02),
        P("west58", "West Pakistan", L["west"], [(GWADAR, ONE_UNIT_END, "westpak")], tol=0.02),
        P("punjab70", "Punjab", L["punjab"], pk70, tol=0.02, from_="Part of West Pakistan, 1955–1970."),
        P("sindh70", "Sindh", L["sindh"], pk70, tol=0.02, from_="Part of West Pakistan, 1955–1970."),
        P("baloch70", "Balochistan", L["baloch"], pk70, tol=0.02, from_="Part of West Pakistan, 1955–1970, with Gwadar from 1958."),
        P("nwfp70", "The North-West Frontier Province", L["nwfp"], [(ONE_UNIT_END, KP, "pakistan")], tol=0.02,
          from_="Part of West Pakistan, 1955–1970."),
        P("kp10", "Khyber Pakhtunkhwa", L["nwfp"], [(KP, FATA_MERGE, "pakistan")], tol=0.02,
          from_="The North-West Frontier Province, renamed in 2010."),
        P("kp18", "Khyber Pakhtunkhwa", L["kp18"], [(FATA_MERGE, None, "pakistan")], tol=0.02,
          from_="Khyber Pakhtunkhwa, and from 2018 the tribal areas."),
        P("fata", "The tribal areas (FATA)", L["fata"], [(PARTITION, FATA_MERGE, "fata")], tol=0.02,
          from_="The tribal agencies of British India's north-west frontier."),
        # the east wing
        P("east", "East Bengal (East Pakistan, Bangladesh)", L["bgd"],
          [(PARTITION, REPUBLIC, "eastbengal"), (REPUBLIC, CRACKDOWN, "eastpak"), (CRACKDOWN, SURRENDER, "war71"), (SURRENDER, None, "bangladesh")],
          tol=0.02, from_="Part of British India: the east of Bengal province, and most of Sylhet, which voted in July 1947 to leave Assam and join Pakistan."),
        # Kashmir, divided by the ceasefire line of 1949 (the Line of Control from 1972)
        P("ajk", "Azad Kashmir", L["ajk"], [(ACCESSION, None, "pakadm")], tol=0.02, from_=state),
        P("gb", "Gilgit-Baltistan (the Northern Areas until 2009)", L["gb"], [(ACCESSION, None, "pakadm")], tol=0.02, from_=state),
        P("jk", "Jammu, the Kashmir valley and Ladakh", L["jk"], [(ACCESSION, None, "indjk")], tol=0.02, from_=state),
        P("siachen", "The Siachen Glacier", L["siachen"], [(SIACHEN, None, "siachen")], tol=0.01,
          from_="Part of the princely state of Jammu and Kashmir; beyond the end of the 1949 ceasefire line, where no border was marked."),
    ]


# the cameras: tlkit.view fits a box (w, s, e, n) above the caption
V = tlkit.view
V_SUB = V(61.0, 6.5, 97.5, 37.0)  # the whole subcontinent
V_WINGS = V(60.5, 19.5, 93.5, 37.2)  # both wings of Pakistan, and northern India
V_WEST = V(61.0, 23.2, 81.0, 38.4)  # West Pakistan and Kashmir (Kashmir kept clear of the map's buttons, top right)
V_EAST = V(86.8, 20.4, 93.4, 26.8)  # East Pakistan, Bangladesh
V_KASHMIR = V(71.2, 31.6, 80.8, 37.2)  # Kashmir
V_KASHMIR_S = V(71.2, 29.4, 80.8, 37.2)  # with Simla
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
KARACHI, LAHORE, DHAKA, DELHI = (67.01, 24.86), (74.35, 31.55), (90.41, 23.81), (77.21, 28.61)
ISLAMABAD, SRINAGAR, MUZAFFARABAD, GILGIT = (73.05, 33.69), (74.80, 34.08), (73.47, 34.37), (74.31, 35.92)
STOPS = [
    S(MIN, "In early 1947 Britain rules India: its provinces directly, and over 560 princely states through their rulers. The Muslim League demands Pakistan, a separate homeland for India's Muslims.",
      V_SUB, [("capital", *DELHI, "New Delhi")]),
    S(PARTITION, "Britain divides India. Pakistan becomes independent on 14 August 1947, in two wings 1,600 km apart, and India the next day. Partition uproots 12 to 20 million people; 200,000 to 2 million die.",
      V_WINGS, [("capital", *KARACHI, "Karachi"), ("city", *LAHORE, "Lahore"), ("city", *DHAKA, "Dhaka"), ("capital", *DELHI, "New Delhi")]),
    S(KALAT, "Princely states join Pakistan: Bahawalpur and Khairpur in October 1947, Kalat in March 1948 after seven months of independence. Junagadh's ruler chose Pakistan, but India took it over.",
      V_WEST, [("crown", 71.68, 29.40, "Bahawalpur"), ("crown", 68.76, 27.53, "Khairpur"), ("crown", 66.59, 29.03, "Kalat")]),
    S(CEASEFIRE, "Tribal fighters from Pakistan invaded Kashmir in October 1947; its maharaja joined India, and war followed. A UN ceasefire on 1 January 1949 leaves Kashmir divided along the front line.",
      V_KASHMIR, [("city", *SRINAGAR, "Srinagar"), ("city", *MUZAFFARABAD, "Muzaffarabad"), ("city", *GILGIT, "Gilgit")]),
    S(LANGUAGE, "In Dhaka, police fire on students demanding that Bengali be a state language beside Urdu, killing several (21 February 1952). Bengali becomes one in 1956.",
      V_EAST, [("city", *DHAKA, "Dhaka")]),
    S(REPUBLIC, "One Unit: in October 1955 West Pakistan's provinces and states were merged into one province. In March 1956 Pakistan becomes an Islamic republic, and East Bengal becomes East Pakistan.",
      V_WINGS, [("capital", *KARACHI, "Karachi")]),
    S(COUP58, "Pakistan buys Gwadar from Oman (September 1958). In October General Ayub Khan takes power in the country's first military coup; a new capital, Islamabad, is built in the 1960s.",
      V_WEST, [("city", 62.32, 25.13, "Gwadar"), ("capital", *KARACHI, "Karachi"), ("city", *ISLAMABAD, "Islamabad")]),
    S(CHINA, "Pakistan and China agree their border in the Karakoram (March 1963). India, which claims the land, rejects the deal; it leaves the Shaksgam valley on China's side.",
      V_KASHMIR, [("treaty", 75.42, 36.85, ""), ("label", 76.6, 36.2, "Shaksgam valley")]),
    S(WAR65, "War with India over Kashmir (August–September 1965) ends in a UN ceasefire, with neither side winning. At Tashkent in 1966 both agree to go back to their old lines.",
      V_KASHMIR, [("battle", 74.73, 32.37, "Chawinda"), ("battle", 74.62, 32.92, "Akhnoor"), ("capital", *ISLAMABAD, "Islamabad")]),
    S(ONE_UNIT_END, "One Unit ends on 1 July 1970: West Pakistan is split again into four provinces, Punjab, Sindh, Baluchistan and the North-West Frontier Province.",
      V_WEST, [("capital", *ISLAMABAD, "Islamabad")]),
    S(ELECTION70, "A cyclone kills 300,000 to 500,000 people in East Pakistan (November 1970). In December's election, Sheikh Mujibur Rahman's Awami League wins 160 of the east's 162 seats: a national majority.",
      V_EAST, [("city", 90.65, 22.68, "Bhola"), ("city", *DHAKA, "Dhaka")]),
    S(CRACKDOWN, "On 25 March 1971 the army cracks down in East Pakistan, and Bangladesh declares independence. In the war, estimates of the dead run from 300,000 to 3 million; 10 million flee to India.",
      V_EAST, [("battle", *DHAKA, "Dhaka")]),
    S(SURRENDER, "India enters the war on 3 December. On 16 December Pakistan's forces in the east surrender at Dhaka, and Bangladesh is independent; about 93,000 Pakistanis become prisoners.",
      V_EAST, [("whiteflag", *DHAKA, "Dhaka")]),
    S(SIMLA, "At Simla (2 July 1972) India and Pakistan make the 1971 ceasefire line in Kashmir the Line of Control, and agree that neither side will try to change it on its own.",
      V_KASHMIR_S, [("treaty", 77.17, 31.10, "Simla")]),
    S(RECOGNITION, "Pakistan recognises Bangladesh (February 1974). Floods and food shortages bring famine to Bangladesh: estimates of the dead run from 27,000 (the government's) to 1.5 million.",
      V_EAST, [("capital", *DHAKA, "Dhaka")]),
    S(MUJIB, "Soldiers kill Sheikh Mujib, Bangladesh's founding leader, and most of his family in a coup (15 August 1975). Military rulers govern Bangladesh for most of the next 15 years.",
      V_EAST, [("capital", *DHAKA, "Dhaka")]),
    S(ZIA, "General Zia-ul-Haq overthrows Prime Minister Zulfikar Ali Bhutto (July 1977), who is hanged in 1979. Zia rules under martial law and brings in Islamic laws.",
      V_WEST, [("capital", *ISLAMABAD, "Islamabad")]),
    S(AFGHAN, "After the Soviet invasion of Afghanistan (December 1979), millions of Afghan refugees flee to Pakistan, which backs the mujahideen fighting the Soviet army.",
      V_WEST, [("city", 71.58, 34.01, "Peshawar"), ("city", 67.0, 30.18, "Quetta")]),
    S(SIACHEN, "Indian troops take control of most of the Siachen Glacier (April 1984), beyond the end of the ceasefire line, where no border was marked. Both armies have faced each other there since.",
      V_KASHMIR, [("label", 77.1, 35.75, "Siachen Glacier")]),
    S(BENAZIR, "Zia dies in a plane crash (August 1988). Benazir Bhutto, Zulfikar's daughter, becomes prime minister: the first woman elected to lead a Muslim-majority country.",
      V_WEST, [("capital", *ISLAMABAD, "Islamabad")]),
    S(CYCLONE91, "Protests ended military rule in Bangladesh in 1990, and Khaleda Zia becomes prime minister. In April 1991 a cyclone kills about 138,000 people on its coast.",
      V_EAST, [("capital", *DHAKA, "Dhaka"), ("city", 91.83, 22.36, "Chittagong")]),
    S(CHAGAI, "India tests nuclear weapons in May 1998; Pakistan answers with tests of its own in the Chagai Hills on 28 and 30 May.",
      V_WEST, [("star", 65.2, 28.8, "Chagai Hills"), ("star", 71.92, 27.08, "Pokhran")]),
    S(COUP99, "Fighting at Kargil (May–July 1999) after Pakistani troops and militants cross the Line of Control; they pull back in July. In October General Pervez Musharraf takes power in a coup.",
      V_KASHMIR, [("battle", 76.13, 34.56, "Kargil"), ("capital", *ISLAMABAD, "Islamabad")]),
    S(QUAKE, "An earthquake near Muzaffarabad kills some 87,000 to 89,000 people, most of them in Azad Kashmir and the North-West Frontier Province (8 October 2005).",
      V_KASHMIR, [("city", *MUZAFFARABAD, "Muzaffarabad")]),
    S(BHUTTO_KILLED, "Benazir Bhutto, back from exile to stand in elections, is assassinated at a rally in Rawalpindi (27 December 2007). Musharraf resigns as president in 2008.",
      V_WEST, [("city", 73.07, 33.60, "Rawalpindi")]),
    S(KP, "The North-West Frontier Province is renamed Khyber Pakhtunkhwa (April 2010); the Northern Areas became Gilgit-Baltistan in 2009. That summer, floods cover a fifth of Pakistan.",
      V_WEST, [("city", 71.58, 34.01, "Peshawar"), ("city", *GILGIT, "Gilgit")]),
    S(ENCLAVES, "India and Bangladesh swap enclaves (31 July 2015): 111 Indian enclaves inside Bangladesh become Bangladeshi, and 51 Bangladeshi ones inside India become Indian.",
      V_EAST, [("label", 89.1, 26.15, "Cooch Behar enclaves"), ("capital", *DHAKA, "Dhaka")]),
    S(FATA_MERGE, "In May 2018 the tribal areas (FATA) join Khyber Pakhtunkhwa, ending the Frontier Crimes Regulations there, a law left from British rule.",
      V_WEST, [("city", 71.58, 34.01, "Peshawar")]),
]
