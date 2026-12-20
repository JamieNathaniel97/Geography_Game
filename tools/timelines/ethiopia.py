"""Ethiopia and Eritrea, 1889–1993 (Timelines.md priority 2, kind C: "Menelik's expansion; Italian occupation 1936–41;
federation 1952; annexation 1962; Eritrea 1993"): a story on the time machine's world map. The regions of 1992–2023 are
the kind A timeline on Ethiopia's own map (tools/timelines/et.py).

The Treaty of Wuchale (1889) and the colony of Eritrea (1890); Adwa and the Treaty of Addis Ababa (1896); Menelik's
conquests and borders (to 1908); Italy's invasion (1935) and Italian East Africa (1936); liberation (1941) and British
Eritrea; the federation (1952); the war of independence (1961) and the annexation (1962); the Derg (1974); the rebels'
victory (1991) and Eritrea's independence (1993).

Shapes: the Ethiopian Empire grows through three of Cliopatria's shapes (CC BY 4.0: those for 1890–1894, 1895–1899 and
1900–1907, cut to today's Ethiopia); its 1769–1889 shape is not used, as it leaves out Addis Ababa, Menelik's capital
since 1886, and Harar, taken in 1887, so the first stops show the 1890 shape. From 1908 Ethiopia and Eritrea are the
world map's own. Italian Somaliland (1935–1941) is today's Somalia without Somaliland (Natural Earth's admin 1 regions).
In 1889 all of Eritrea is shown hatched, as held or claimed by Italy: in fact it held the coast, and took Asmara in
August. Djibouti, British Somaliland and Sudan are left blank.

Flags (Wikimedia Commons; public domain, and Menelik's 1897 tricolour CC0): Menelik's tricolour of 1897 (red, yellow,
green, with his initial) and, from 1914, the imperial flag with the Lion of Judah; Italy's and Britain's; Eritrea's of
1952; Ethiopia's plain tricolour (its civil flag) under the Derg, as the Derg's and the People's Democratic Republic's
state flags with emblems are CC BY-SA; the Transitional Government's plain tricolour; the EPLF's; and Eritrea's of 1993.

Facts from English Wikipedia (in the scratchpad's wiki/, in my own words): "Treaty of Wuchale" (2 May 1889, Menelik II
and Count Pietro Antonelli; Asmara within the Italian border; the Amharic Article 17 made Italy an optional channel, the
Italian compulsory; Italy's protectorate claim of October 1889, which Menelik refused; Italy's invasion of 1895),
"Italian Eritrea" (Assab bought in 1869, under the state from 1882; Massawa occupied 5 February 1885; the highlands and
Asmara taken after Yohannes IV's death in 1889; the colony on 1 January 1890, its capital at Massawa, at Asmara from
1897; Italian East Africa from 1 June 1936; relinquished 10 February 1947), "Menelik II" (King of Shewa 1866–1889,
emperor 1889–1913, crowned 3 November 1889; Addis Ababa his capital from 1886; Harar annexed 6 January 1887; the
conquest of lands of the Oromo, Wolayta and Gurage, funded by ivory, coffee, gold and the slave trade; the empire at its
greatest extent; borders defined by treaties with Britain, France and Italy; died 12 December 1913), "Battle of Adwa"
(1 March 1896; 73,000 to over 100,000 Ethiopians; 3,886–7,000 Ethiopians and about 6,000 of the Italian force killed;
the only African state to owe its independence to a military victory), "Treaty of Addis Ababa" (26 October 1896: Wuchale
abrogated and Ethiopia's independence recognised; the Eritrean border defined in 1900, 1902 and 1908), "Flag of
Ethiopia" (the tricolour of 1897 with Menelik's initial, its colours reversed after his death; the imperial flag
1914–1936 and 1941–1974; the plain tricolour the common civil flag before 1996, the emblem flags seldom seen outside
government), "Second Italo-Ethiopian War" (3 October 1935, from Eritrea without a declaration of war, and a smaller
force from Italian Somalia; 330 tons of mustard gas, against the 1925 Geneva Protocol; Haile Selassie into exile 2 May
1936; Addis Ababa taken 5 May; annexation 9 May; 250,000–270,000 Ethiopian deaths), "Italian East Africa" (1 June 1936;
six governorates; its capital Addis Ababa; the Arbegnoch's resistance; Gondar, November 1941), "Addis Ababa" (Haile
Selassie back on 5 May 1941), "Ethiopian Empire" (Haile Selassie emperor 1930–1974; sovereignty restored 5 May 1941;
deposed by the Derg 12 September 1974; the monarchy abolished 21 March 1975; Eritrea the 14th province in 1962),
"British Military Administration (Eritrea)" (after Keren, 1941; partition, trusteeship and independence all proposed),
"Ethiopian–Eritrean Federation" (UN Resolution 390 A (V), 2 December 1950; Eritrea's constitution, with Tigrinya and
Arabic; ratified 11 September 1952, power handed over 15 September; the constitution in effect dead by 1958; the
Assembly's vote to dissolve the federation, 15 November 1962), "Flag of Eritrea" (the flag of 1952–1962, banned from
public places after 1961; the EPLF's flag of 1977; the flag first raised on 24 May 1993, with the wreath of 1952),
"Eritrean War of Independence" (1 September 1961 – 29 May 1991; Hamid Idris Awate; the ELF defeated by the EPLF;
Ethiopia left landlocked), "Ethiopian Civil War" (12 September 1974 – 28 May 1991; the EPRDF in Addis Ababa on 28 May and
Mengistu's flight to Zimbabwe; about 400,000–579,000 killed and about 1.2 million dead of famine; the TPLF-led
Transitional Government), "History of Eritrea" (the EPLF's provisional government, 1991), "Eritrea" (independent in
fact 24 May 1991, in law 24 May 1993) and "1993 Eritrean independence referendum" (23–25 April 1993, 99.83% in favour).
"""
import functools

import tlkit

P = functools.partial(tlkit.piece, clip="110")  # (the time machine's 1:110m land)

TITLE = "Ethiopia and Eritrea, 1889–1993"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["ETH", "ERI"]
MIN, MAX = 1889, 1993
CREDIT = "Borders: Cliopatria (CC BY 4.0), Natural Earth and the app's world map; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

# ----- the moments: years with fractions for the month -----
WUCHALE = 1889.33  # the Treaty of Wuchale, 2 May 1889
COLONY = 1890.0  # the colony of Eritrea, 1 January 1890
GROW95 = 1895.0  # (Cliopatria's next shape of the empire)
ADWA = 1896.17  # the Battle of Adwa, 1 March 1896
ADDIS96 = 1896.82  # the Treaty of Addis Ababa, 26 October 1896
FLAG97 = 1897.78  # Menelik's tricolour, October 1897
GROW00 = 1900.0  # (Cliopatria's next shape)
SOUTH = 1900.5  # (the stop on Menelik's conquests)
BORDERS = 1908.0  # the last of the agreements on the Eritrean border, 1908
FLAG14 = 1914.0  # the imperial flag, after Menelik's death (12 December 1913)
INVADE = 1935.76  # Italy invades, 3 October 1935
IEA36 = 1936.42  # Italian East Africa, 1 June 1936 (Addis Ababa taken 5 May, Ethiopia annexed 9 May)
BMA41 = 1941.25  # British rule in Eritrea, from spring 1941
FREE41 = 1941.34  # Haile Selassie back in Addis Ababa, 5 May 1941
FED52 = 1952.71  # the federation, 15 September 1952
WAR61 = 1961.67  # the war of independence begins, 1 September 1961
ANNEX62 = 1962.87  # the Eritrean Assembly ends the federation, 15 November 1962
DERG74 = 1974.7  # the Derg deposes Haile Selassie, 12 September 1974
FALL91 = 1991.4  # the EPLF takes Eritrea (24 May 1991); the EPRDF Addis Ababa (28 May)
INDEP93 = 1993.0  # independence, 24 May 1993 (as 1993.0: a story's moments can't pass its MAX)

GREEN, BLUE, BLUE2, RUST, TEAL, CRIMSON, AMBER = "#4f8a4c", "#3e6fb0", "#2f5a96", "#c0623a", "#3e9c9c", "#a8343a", "#c9a227"

HOLDERS = {
    "emp": {"n": "The Ethiopian Empire", "short": "Ethiopia", "col": GREEN, "flags": [(FLAG97, "et-1897"), (FLAG14, "et-1914")],
            "years": "until 1974", "cap": "Addis Ababa",
            "note": "Menelik II, King of Shewa from 1866, made Addis Ababa his capital in 1886, became emperor in 1889 and "
                    "expanded the empire to its greatest extent. Haile Selassie, emperor from 1930, was the last.",
            "flagNote": "Menelik's tricolour of 1897 bore the first letter of his name. After his death (1913) the colours "
                        "were reversed, and the imperial flag carried the Lion of Judah."},
    "it_claim": {"n": "Held or claimed by Italy (the colony of Eritrea from 1890)", "short": "Italian", "col": BLUE,
                 "light": True, "hatch": True, "flags": [(MIN, "it-1861")], "years": "1885–1889",
                 "note": "Italy had Assab (bought in 1869, under the Italian state from 1882) and occupied Massawa in 1885. "
                         "After Emperor Yohannes IV died in 1889 its troops took the highlands, including Asmara."},
    "it_eri": {"n": "Eritrea, an Italian colony", "short": "Eritrea (Italian)", "col": BLUE, "flags": [(MIN, "it-1861")],
               "years": "1890–1936", "cap": "Asmara",
               "note": "Made a colony on 1 January 1890, with its capital at Massawa; Asmara became the capital in 1897. Its "
                       "border with Ethiopia was fixed in agreements of 1900, 1902 and 1908."},
    "it_som": {"n": "Italian Somaliland", "short": "Italian Somaliland", "col": BLUE, "light": True,
               "flags": [(MIN, "it-1861")], "years": "to 1936",
               "note": "An Italian protectorate, later a colony. In October 1935 a smaller Italian army invaded Ethiopia from "
                       "here, while the main one came from Eritrea."},
    "iea": {"n": "Italian East Africa", "short": "Italian East Africa", "col": BLUE2, "flags": [(MIN, "it-1861")],
            "years": "1936–1941", "cap": "Addis Ababa",
            "note": "Italy's colony of 1936–1941: Ethiopia, Eritrea and Italian Somaliland under one government, in six "
                    "governorates. Ethiopian resistance fighters, the Arbegnoch, fought on throughout."},
    "bma": {"n": "Eritrea, under British administration", "short": "British", "col": RUST, "flags": [(MIN, "uk")],
            "years": "1941–1952", "cap": "Asmara",
            "note": "Britain ran Eritrea after defeating Italy at Keren in 1941, while its future was argued over: "
                    "partition, a trusteeship, independence, or union with Ethiopia. Italy gave up its claim in 1947."},
    "fed": {"n": "Eritrea, federated with Ethiopia", "short": "Eritrea (federated)", "col": TEAL, "flags": [(MIN, "er-1952")],
            "years": "1952–1962", "cap": "Asmara",
            "note": "Set up by UN Resolution 390 A (V) of 2 December 1950: Eritrea had its own constitution, assembly and "
                    "flag, with Tigrinya and Arabic official, under the Ethiopian crown. By 1958 its constitution had in "
                    "effect stopped working.",
            "flagNote": "Haile Selassie banned it from public places after the war began in 1961."},
    "eri_emp": {"n": "Eritrea, annexed by Ethiopia", "short": "Eritrea (annexed)", "col": GREEN, "hatch": True,
                "flags": [(MIN, "et-1914")], "years": "1962–1974", "cap": "Asmara",
                "note": "Ethiopia's 14th province from November 1962, after the Eritrean Assembly voted to end the "
                        "federation. The war for independence, begun in 1961, went on."},
    "derg": {"n": "Ethiopia under the Derg (a military junta; from 1987 the People's Democratic Republic)", "short": "Ethiopia",
             "col": CRIMSON, "flags": [(MIN, "et-1975")], "years": "1974–1991", "cap": "Addis Ababa",
             "note": "The Derg, the 'Provisional Military Administrative Council', deposed Haile Selassie on 12 September "
                     "1974 and abolished the monarchy in March 1975. Its leader, Mengistu Haile Mariam, fled to Zimbabwe in "
                     "May 1991.",
             "flagNote": "The plain tricolour, Ethiopia's civil flag. The Derg's state flag (1975–1987) and the People's "
                         "Democratic Republic's (1987–1991) added emblems, but were seldom flown outside government."},
    "eri_derg": {"n": "Eritrea, held by Ethiopia's Derg", "short": "Eritrea (held by Ethiopia)", "col": CRIMSON, "hatch": True,
                 "flags": [(MIN, "et-1975")], "years": "1974–1991", "cap": "Asmara",
                 "note": "Under the Derg the war in Eritrea grew. The Eritrean People's Liberation Front (EPLF), which "
                         "defeated its rival, the Eritrean Liberation Front, won it in May 1991."},
    "tge": {"n": "Ethiopia (the Transitional Government)", "short": "Ethiopia", "col": GREEN, "flags": [(MIN, "et-1991")],
            "years": "from 1991", "cap": "Addis Ababa",
            "note": "Led by the TPLF, which headed the rebel coalition (the EPRDF) that took Addis Ababa on 28 May 1991. In "
                    "1992 it divided Ethiopia into new regions: see Ethiopia's own map."},
    "eplf": {"n": "Eritrea, run by the EPLF (independent in all but name)", "short": "Eritrea", "col": AMBER,
             "flags": [(MIN, "eplf")], "years": "1991–1993", "cap": "Asmara",
             "note": "The Eritrean People's Liberation Front took control of Eritrea in May 1991 and formed a provisional "
                     "government. Formal independence waited two years, for a referendum."},
    "eri": {"n": "Eritrea", "short": "Eritrea", "col": AMBER, "flags": [(MIN, "er-1993")], "years": "since 1993", "cap": "Asmara",
            "note": "Independent since 24 May 1993, after 99.8% voted for independence in April.",
            "flagNote": "It joins the EPLF's colours with the olive wreath of Eritrea's flag of 1952."},
}

SOMALIA = ["Bakool", "Banaadir", "Bari", "Bay", "Galguduud", "Gedo", "Hiiraan", "Jubbada Dhexe", "Jubbada Hoose", "Mudug",
           "Nugaal", "Shabeellaha Dhexe", "Shabeellaha Hoose"]  # (Natural Earth's Somalia, without Somaliland)


@functools.cache
def lands():
    eth, eri = tlkit.country("ETH"), tlkit.country("ERI")
    clio = lambda year: tlkit.polygonal(tlkit.polity(402, year).intersection(eth))  # the Ethiopian Empire, cut to Ethiopia
    return {"e1889": clio(1890), "e1895": clio(1896), "e1900": clio(1902), "eth": eth, "eri": eri,
            "som": tlkit.polygonal(tlkit.admin1("SOM", SOMALIA).intersection(tlkit.country("SOM")))}


def pieces():
    L = lands()
    return [
        # the empire grows (Cliopatria's shapes), then today's Ethiopia
        P("e1889", "The Ethiopian Empire, about 1890", L["e1889"], [(MIN, GROW95, "emp")], tol=0.03),
        P("e1895", "The Ethiopian Empire, about 1896", L["e1895"], [(GROW95, GROW00, "emp")], tol=0.03),
        P("e1900", "The Ethiopian Empire, about 1902", L["e1900"], [(GROW00, BORDERS, "emp")], tol=0.03),
        P("eth", "Ethiopia", L["eth"], [(BORDERS, IEA36, "emp"), (IEA36, FREE41, "iea"), (FREE41, DERG74, "emp"),
                                        (DERG74, FALL91, "derg"), (FALL91, None, "tge")], tol=0.02),
        P("eri", "Eritrea", L["eri"], [(MIN, COLONY, "it_claim"), (COLONY, IEA36, "it_eri"), (IEA36, BMA41, "iea"),
                                       (BMA41, FED52, "bma"), (FED52, ANNEX62, "fed"), (ANNEX62, DERG74, "eri_emp"),
                                       (DERG74, FALL91, "eri_derg"), (FALL91, INDEP93, "eplf"), (INDEP93, None, "eri")],
          tol=0.02),
        P("som", "Italian Somaliland", L["som"], [(INVADE, IEA36, "it_som"), (IEA36, FREE41, "iea")], tol=0.03),
    ]


# the cameras: tlkit.view fits a box (w, s, e, n) above the caption
V = tlkit.view
V_HORN = V(32.8, 3.0, 48.2, 18.4)  # Ethiopia and Eritrea
V_OLD = V(33.6, 6.4, 45.6, 17.6)  # the empire of 1889–1896, and Eritrea
V_IEA = V(32.8, -2.0, 51.6, 18.4)  # with Italian Somaliland
V_ERI = V(35.6, 11.4, 44.0, 18.4)  # Eritrea
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
ADDIS, ASMARA, MASSAWA = (38.75, 9.04), (38.94, 15.34), (39.45, 15.61)
STOPS = [
    S(WUCHALE, "Menelik II, the new emperor, signs the Treaty of Wuchale with Italy (2 May 1889), leaving Asmara and the coast "
               "to Italy. Its Amharic and Italian texts differ.",
      V_OLD, [("treaty", 39.6, 11.5, "Wuchale"), ("capital", *ADDIS, "Addis Ababa"), ("city", *MASSAWA, "Massawa")]),
    S(COLONY, "Italy makes the coast and highlands its colony of Eritrea (1 January 1890) and, by its text of the treaty, "
              "claims Ethiopia as a protectorate. Menelik refuses it.",
      V_OLD, [("capital", *MASSAWA, "Massawa"), ("capital", *ADDIS, "Addis Ababa")]),
    S(ADWA, "Italy invades (1895), and Menelik's army defeats it at Adwa (1 March 1896): about 6,000 on the Italian side are "
            "killed, and 3,886 to 7,000 Ethiopians.",
      V_OLD, [("battle", 38.97, 14.02, "Adwa")]),
    S(ADDIS96, "In the Treaty of Addis Ababa (26 October 1896) Italy cancels Wuchale and recognises Ethiopia's independence, "
               "but keeps Eritrea. Ethiopia stays one of Africa's few independent states.",
      V_OLD, [("treaty", *ADDIS, "Addis Ababa"), ("city", *ASMARA, "Asmara")]),
    S(SOUTH, "Menelik's armies conquer lands south, west and east of the old empire, home to the Oromo, Wolayta, Gurage and "
             "others. Ivory, coffee, gold and slaves pay for their guns.",
      V_HORN, [("capital", *ADDIS, "Addis Ababa")]),
    S(BORDERS, "Menelik's treaties with Britain, France and Italy set Ethiopia's borders; the line with Eritrea is fixed in "
               "1900, 1902 and 1908. Menelik dies in 1913.",
      V_HORN, [("capital", *ADDIS, "Addis Ababa"), ("capital", *ASMARA, "Asmara")]),
    S(INVADE, "Italy invades without declaring war (3 October 1935): its main army from Eritrea, a smaller one from Italian "
              "Somaliland. It uses mustard gas, against the 1925 Geneva Protocol.",
      V_IEA, [("battle", 38.9, 14.17, "Adwa"), ("capital", *ADDIS, "Addis Ababa")]),
    S(IEA36, "Emperor Haile Selassie flees; Italy takes Addis Ababa (5 May 1936) and forms Italian East Africa. The war "
             "killed 250,000 to 270,000 Ethiopians.",
      V_IEA, [("capital", *ADDIS, "Addis Ababa")]),
    S(FREE41, "British forces and Ethiopian fighters defeat Italy: Haile Selassie returns to Addis Ababa (5 May 1941), and "
              "Britain takes over Eritrea after its victory at Keren.",
      V_HORN, [("capital", *ADDIS, "Addis Ababa"), ("battle", 38.45, 15.78, "Keren")]),
    S(FED52, "Under a UN resolution (1950), Eritrea is federated with Ethiopia (15 September 1952): self-governing, with its "
             "own assembly and flag, under Haile Selassie's crown.",
      V_ERI, [("capital", *ASMARA, "Asmara")]),
    S(WAR61, "Hamid Idris Awate, of the Eritrean Liberation Front, starts an armed struggle for independence (1 September "
             "1961). Haile Selassie bans Eritrea's flag.",
      V_ERI, [("city", *ASMARA, "Asmara")]),
    S(ANNEX62, "With its autonomy hollowed out, the Eritrean Assembly votes to end the federation (15 November 1962), and "
               "Eritrea becomes Ethiopia's 14th province.",
      V_HORN, [("city", *ASMARA, "Asmara"), ("capital", *ADDIS, "Addis Ababa")]),
    S(DERG74, "Army officers, the Derg, depose Haile Selassie (12 September 1974) and abolish the monarchy (1975). Civil war "
              "spreads, and the war in Eritrea grows.",
      V_HORN, [("capital", *ADDIS, "Addis Ababa"), ("city", *ASMARA, "Asmara")]),
    S(FALL91, "The rebels win: the EPLF takes Eritrea (24 May 1991) and the EPRDF enters Addis Ababa (28 May). The civil war "
              "killed 400,000 to 579,000, and famine 1.2 million.",
      V_HORN, [("city", *ASMARA, "Asmara"), ("capital", *ADDIS, "Addis Ababa")]),
    S(INDEP93, "Eritreans vote 99.8% for independence (April 1993), and Eritrea becomes independent on 24 May 1993. Ethiopia "
               "is left without a coast.",
      V_HORN, [("capital", *ASMARA, "Asmara"), ("capital", *ADDIS, "Addis Ababa")]),
]
