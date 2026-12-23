"""Egypt, 1882–1982 (Timelines.md priority 2, kind C: "British occupation 1882; independence 1922; republic 1953; United
Arab Republic 1958–61; Sinai 1967–82"): a story on the time machine's world map.

Tel el-Kebir and the British occupation (1882); Khartoum's fall and the loss of Egypt's empire on the Nile (1885); the
condominium over Sudan (1899); the Taba crisis and Sinai's border (1906); the protectorate and the Sultanate (1914); the
Ottoman raid on the Suez Canal (1915); independence with British troops (1922); the treaty of 1936 and the Canal Zone;
El Alamein (1942); the armistice of 1949 and the Gaza Strip; the coup of 1952 and the republic (1953); the last British
troops gone and the Canal nationalised, then the Suez war (1956); the United Arab Republic with Syria (1958–1961); the
Six-Day War (1967); the October War (1973); Israel's withdrawals from Sinai in 1974–1975, 1979–1980 and 1982.

Shapes: Egypt, Sinai and the Gaza Strip are the app's world map (its 1:50m coast, for the close views of the Canal: OWN
keeps the time machine's coarser land from showing past it); Sudan (with South Sudan) and Syria are the world map's
1:110m land, as the time machine draws it; Egypt's lands around Harar, Zeila and Berbera and at Massawa (in 1882) and
the Canal Zone of 1936–1956 are Cliopatria's (CC BY 4.0). Drawn by hand: the line of the Suez Canal, which parts Sinai
from the rest; the land behind the Axis line at El Alamein in 1942 (from the coast to the Qattara Depression, about 64
km south, and west along the depression's northern edge to Siwa); Port Said and the Canal south to El Cap (November
1956); the lines of October 1973 (the strip of about 1,200 km² Egypt held east of the Canal, with Israel's gap north of
the Great Bitter Lake, and the 1,600 km² or so Israel held west of it); and Israel's lines in Sinai after the agreement
of September 1975 (east of the Mitla and Gidi passes, and inland of the Gulf of Suez) and the withdrawal of January 1980
(from east of El Arish to Ras Mohammed, with Santa Katrina on Egypt's side, as the peace treaty's Annex I says). The
first pull-back, by the agreement of January 1974 (about 20 km), falls between two moments. Port Fuad, which Egypt kept
in 1967, and Taba, returned in 1989, are too small to draw. Hala'ib is drawn with Egypt throughout, as on the world map.
All approximate.

The Gaza Strip follows the app's dispute rules: pale, hatched and flagless, named for who ran or occupied it, with no
side taken. Sinai under Israel is "occupied", as the other stories have it for any army on another state's land.

Flags (Wikimedia Commons, all public domain): Egypt's red one with three crescents to 1922, the kingdom's green one (the
republic's too until 1958), the flag of the revolution of 1952 beside it (a marker), the United Arab Republic's, and the
Federation of Arab Republics' of 1972–1984; Britain's for the condominium, as in Sudan's story; the Ottoman Empire's;
Israel's. No flags for the Axis army of 1942 or for the landing at Port Said (two countries' each).

Facts from English Wikipedia (in tools/downloads/eg/wiki/en, in my own words): "ʻUrabi revolt" (debt, foreign control of
the finances, and Turco-Circassian officers), "Bombardment of Alexandria" (11–13 July 1882), "Battle of Tell El Kebir"
(13 September 1882), "Khedivate of Egypt" (an autonomous tributary of the Ottoman Empire, 1867–1914; Massawa and Suakin
from 1865; Harar 1875; Zeila to Berbera from 1874 for ten years; Bogos given back in 1884), "Emirate of Harar" and
"Massawa", "British occupation of Egypt" (the "veiled protectorate"; the last British troops gone on 18 June 1956),
"Siege of Khartoum" (13 March 1884 – 26 January 1885; Gordon killed), "Equatoria" (lost as an Egyptian outpost in 1889),
"Anglo-Egyptian Sudan" (the agreement of 19 January 1899), "Taba Crisis" and "Egypt–Israel border" (the Ottoman troops
at Taba; Britain's ultimatum; withdrawn on 13 May 1906; the line from Rafah to the Gulf of Aqaba, 1 October 1906, an
administrative one between two Ottoman lands), "Sultanate of Egypt" (Abbas II deposed for his uncle Hussein Kamel,
sultan on 19 December 1914), "Sinai and Palestine campaign" (Sinai east of the Canal evacuated in November 1914; Ottoman
outposts from El Arish to Nekhl), "Raid on the Suez Canal" (26 January – 4 February 1915), "Battle of Rafa" (9 January
1917), "Egyptian revolution of 1919", "Unilateral Declaration of Egyptian Independence" (28 February 1922; four matters
reserved: Britain's communications, defence, foreigners and minorities, and Sudan), "Kingdom of Egypt", "Jaghbub, Libya"
(given up to Italian Libya by the treaty of 6 December 1925), "Anglo-Egyptian treaty of 1936" (26 August 1936; up to
10,000 troops by the Canal in peacetime; other bases given up by 1947; Egypt's abrogation of October 1951), "First
Battle of El Alamein" (July 1942; 106 km from Alexandria) and "Second Battle of El Alamein" (23 October – 4 November
1942), "Western Desert campaign", "Siwa Oasis" (an Italian division there in 1942), "1948 Arab–Israeli War" and "1949
Armistice Agreements" (24 February 1949), "All-Palestine Government", "Administration of the Gaza Strip by Egypt" (over
200,000 refugees; the Gaza government dissolved in 1959), "1952 Egyptian revolution" (23 July 1952), "Republic of Egypt
(1953–1958)" (18 June 1953), "Flag of Egypt" (the green flag official until 1958), "Nationalization of the Suez Canal"
(26 July 1956) and "Suez Crisis" (29 October 1956; Port Said, 5–6 November; British and French troops gone by 22
December; Israel's in March 1957; UNEF), "United Arab Republic" (22 February 1958 – 28 September 1961; the name kept
until September 1971), "Six-Day War" (5–10 June 1967), "Port Fuad", "Closure of the Suez Canal (1967–1975)" (reopened on
5 June 1975), "Yom Kippur War" (6–25 October 1973; Israel's troops 101 km from Cairo; the areas each side held; the
agreement of 18 January 1974), "Sinai Interim Agreement" (4 September 1975), "Egypt–Israel peace treaty" (26 March
1979), "Egypt–Israel relations" (full diplomatic relations from 26 January 1980), "Assassination of Anwar Sadat" (6
October 1981, by members of the Egyptian Islamic Jihad), "Israeli occupation of the Sinai Peninsula" (ended 25 April
1982) and "Taba, Egypt" (the Egyptian flag raised on 19 March 1989). The withdrawal's stages are in the peace treaty's
Annex I (Yale's Avalon Project).
"""
import functools

import shapely

import tlkit

P = functools.partial(tlkit.piece, clip="110")  # (the time machine's 1:110m land)
P50 = functools.partial(tlkit.piece, clip="50")  # (Egypt and Gaza: the 1:50m coast)

TITLE = "Egypt, 1882–1982"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["EGY"]
MIN, MAX = 1882, 1982
OWN = ["EGY"]  # (the pieces cover all of Egypt, at a finer coast than the time machine's: see above)
CREDIT = ("Borders: Cliopatria (CC BY 4.0), Natural Earth and the app's world map; approximate. Flags: Wikimedia "
          "Commons.")
NOTE = "Borders and front lines are approximate."

# ----- the moments: years with fractions for the month -----
OCC82 = 1882.7  # Tel el-Kebir, 13 September 1882
KHART85 = 1885.07  # Khartoum falls, 26 January 1885
CONDO99 = 1899.05  # the condominium over Sudan, 19 January 1899
TABA06 = 1906.75  # Sinai's border agreed, 1 October 1906
PROT14 = 1914.96  # the protectorate and the Sultanate, 18–19 December 1914
RAID15 = 1915.09  # the raid on the Canal, 3 February 1915
RAFA17 = 1917.02  # Sinai retaken, 9 January 1917
INDEP22 = 1922.16  # independence, 28 February 1922
TREATY36 = 1936.65  # the Anglo-Egyptian treaty, 26 August 1936
ALAM42 = 1942.5  # the Axis army at El Alamein, July 1942
ALAM42E = 1942.86  # driven out of Egypt, by 11 November 1942
GAZA49 = 1949.15  # the armistice, 24 February 1949
REP53 = 1953.46  # the republic, 18 June 1953
SDN56 = 1956.0  # Sudan independent, 1 January 1956
LEFT56 = 1956.46  # the last British troops gone, June 1956
NAT56 = 1956.57  # the Canal nationalised, 26 July 1956
SUEZ56 = 1956.85  # the Suez war: the landing at Port Said, 5–6 November 1956
PSAID56 = 1956.97  # Britain and France gone, 22 December 1956
ISR57 = 1957.18  # Israel gone, 7 March 1957
UAR58 = 1958.14  # the union with Syria, 22 February 1958
SYR61 = 1961.74  # Syria leaves, 28 September 1961
SIX67 = 1967.44  # the Six-Day War, 5–10 June 1967
ARE71 = 1971.7  # the Arab Republic of Egypt, September 1971
FAR72 = 1972.0  # the flag of the Federation of Arab Republics, 1 January 1972
OCT73 = 1973.8  # the October War's ceasefire, 24–25 October 1973
SINAI75 = 1975.68  # the second withdrawal agreement, 4 September 1975
LINE80 = 1980.07  # the line from El Arish to Ras Mohammed, January 1980 (the treaty of 26 March 1979)
SINAI82 = 1982.0  # the rest of Sinai, 25 April 1982 (as 1982.0: a story's moments can't pass its MAX)

AMBER, SAND, ORANGE, RUST, CLAY, GREEN, BLUE, PURPLE, OLIVE, BROWN = (
    "#c9a227", "#dcc476", "#d08a3a", "#c0623a", "#d9a08a", "#4f8a4c", "#4a78b5", "#8e5ea2", "#6b7f3a", "#6e5a4a")
GREY, GREY1, GREY2 = "#8c8676", "#8f9692", "#545b57"  # (Sudan's south; the Gaza Strip under Egypt and under Israel)

GAZA_WHO = "The Strip's own status is part of the Israeli–Palestinian conflict."
HOLDERS = {
    "khed": {"n": "Egypt, occupied by Britain (still Ottoman in name)", "short": "Egypt", "col": AMBER,
             "flags": [(MIN, "eg-1882")], "years": "1882–1914", "cap": "Cairo",
             "note": "A self-governing khedivate that paid the Ottoman sultan tribute. After 1882 its khedives, Tewfik "
                     "and Abbas II, reigned, but British officials, first Lord Cromer, held the power: the 'veiled "
                     "protectorate'."},
    "sult": {"n": "The Sultanate of Egypt (a British protectorate)", "short": "Egypt", "col": ORANGE,
             "flags": [(MIN, "eg-1882")], "years": "1914–1922", "cap": "Cairo",
             "note": "Britain cut Egypt's last ties to the Ottoman Empire in December 1914. The revolution of 1919, "
                     "led by Saad Zaghloul's Wafd, in which about 800 Egyptians were killed, forced it to give way in "
                     "1922."},
    "king": {"n": "The Kingdom of Egypt", "short": "Egypt", "col": GREEN, "flags": [(MIN, "eg-1922")],
             "years": "1922–1953", "cap": "Cairo",
             "note": "Independent under Kings Fuad (to 1936) and Farouk, but with British troops on its soil. By a "
                     "treaty of 1925 it gave up the oasis of Jaghbub to Italian Libya, which fixed its western "
                     "border."},
    "repub": {"n": "The Republic of Egypt", "short": "Egypt", "col": GREEN, "flags": [(MIN, "eg-1922")],
              "years": "1953–1958", "cap": "Cairo",
              "note": "Muhammad Naguib was its first president; Gamal Abdel Nasser took over from him in 1954.",
              "flagNote": "The kingdom's green flag stayed official until 1958, beside the red, white and black flag "
                          "of the revolution of 1952."},
    "uar": {"n": "The United Arab Republic (Egypt and Syria)", "short": "United Arab Republic", "col": GREEN,
            "flags": [(MIN, "uar")], "years": "1958–1961", "cap": "Cairo",
            "note": "Approved by referendums in both countries. Nasser was its president, and Syria its northern "
                    "region, run more and more from Cairo.",
            "flagNote": "One star for each country. Syria took the same flag up again from 1980 to 2024."},
    "uar61": {"n": "Egypt (still named the United Arab Republic)", "short": "Egypt", "col": GREEN,
              "flags": [(MIN, "uar")], "years": "1961–1971", "cap": "Cairo",
              "note": "Nasser kept the union's name after Syria left. He died in 1970, and Anwar Sadat, who followed "
                      "him, renamed it the Arab Republic of Egypt in September 1971."},
    "eg": {"n": "Egypt (the Arab Republic of Egypt)", "short": "Egypt", "col": GREEN,
           "flags": [(MIN, "uar"), (FAR72, "eg-1972")], "years": "since 1971", "cap": "Cairo",
           "note": "Under President Sadat (1970–1981) it fought the October War of 1973, and in 1979 became the first "
                   "Arab state to make peace with Israel.",
           "flagNote": "The flag of the Federation of Arab Republics (Egypt, Libya and Syria), used from 1972 to "
                       "1984."},
    "empire": {"n": "Egypt's empire: Sudan, Harar and Red Sea ports", "short": "Egypt's Sudan", "col": SAND,
               "flags": [(MIN, "eg-1882")], "years": "to 1885",
               "note": "Egypt conquered Sudan from 1821 and pushed on up the Nile. Under Khedive Ismail it took "
                       "Massawa (1865), Harar (1875) and the coast from Zeila to Berbera. It gave them up in "
                       "1884–1885."},
    "mahdi": {"n": "The Mahdist State", "short": "Mahdist", "col": OLIVE, "years": "1885–1898", "cap": "Omdurman",
              "note": "Founded by the followers of Muhammad Ahmad, the Mahdi, who drove out Egyptian rule. After he "
                      "died in June 1885 his deputy, the Khalifa Abdallahi, ruled it."},
    "south85": {"n": "The south of Sudan: lost by Egypt by 1889, and fought over", "short": "The south", "col": GREY,
                "light": True, "hatch": True, "years": "1885–1899",
                "note": "Egypt's last province there, Equatoria, was cut off by the Mahdist revolt and ceased to exist "
                        "in 1889."},
    "condo": {"n": "Anglo-Egyptian Sudan, under joint rule", "short": "Anglo-Egyptian Sudan", "col": CLAY,
              "flags": [(MIN, "uk")], "years": "1899–1956", "cap": "Khartoum",
              "note": "Egypt appointed its governor-general on Britain's recommendation, and British officials "
                      "governed. Egypt's kings claimed it as theirs; Sudan became independent on 1 January 1956.",
              "flagNote": "The condominium had no flag of its own: Britain's and Egypt's flew together, Britain's "
                          "first."},
    "ott": {"n": "Sinai, held by the Ottoman army", "short": "Ottoman", "col": PURPLE, "hatch": True,
            "flags": [(MIN, "ottoman-1844")], "years": "1914–1917",
            "note": "Britain left Sinai in November 1914 to defend the Canal's west bank. The Ottoman army kept "
                    "outposts from El Arish to Nekhl; British, Australian and New Zealand troops drove it out in "
                    "1916 and January 1917."},
    "zone": {"n": "The Suez Canal Zone, with British troops", "short": "Canal Zone", "col": RUST, "hatch": True,
             "flags": [(MIN, "uk")], "years": "1936–1956",
             "note": "Egyptian land, where the treaty of 1936 let Britain keep up to 10,000 troops in peacetime. Egypt "
                     "cancelled the treaty in October 1951; by an agreement of 1954 the troops left by June 1956."},
    "axis": {"n": "Held by the German and Italian army", "short": "Axis", "col": BROWN, "hatch": True, "years": "1942",
             "note": "Rommel's Panzer Army Africa, of German and Italian troops, held western Egypt from late June to "
                     "early November 1942. Italy had also invaded as far as Sidi Barrani in September 1940."},
    "ukfr": {"n": "Port Said, held by Britain and France", "short": "Port Said", "col": RUST, "hatch": True,
             "years": "November–December 1956",
             "note": "Paratroops landed on 5 November and marines on the 6th; a ceasefire stopped them at El Cap, on "
                     "the Canal. UN troops took over by 22 December."},
    "il_sinai": {"n": "Sinai, occupied by Israel", "short": "Sinai", "col": BLUE, "hatch": True, "flags": [(MIN, "il")],
                 "years": "1956–1957, 1967–1982",
                 "note": "Egyptian land, occupied for four months in 1956–1957 and again from June 1967. Israel built "
                         "18 settlements there, and left them under the peace treaty of 1979."},
    "il_west": {"n": "West of the Canal, held by Israel", "short": "Israeli", "col": BLUE, "hatch": True,
                "flags": [(MIN, "il")], "years": "October 1973 – early 1974",
                "note": "Israel's army crossed near Deversoir on the night of 15 October, cut off Egypt's Third Army "
                        "and reached a point 101 km from Cairo. It withdrew under the agreement of 18 January 1974."},
    "gaza_eg": {"n": "The Gaza Strip, run by Egypt", "short": "Gaza Strip", "col": GREY1, "light": True, "hatch": True,
                "years": "1949–1956, 1957–1967",
                "note": "The part of the former Palestine Mandate that Egypt's army held at the armistice of 1949. "
                        "Over 200,000 Palestinian refugees fled there. Egypt never annexed it; an All-Palestine "
                        "Government existed in name until 1959. " + GAZA_WHO},
    "gaza_il": {"n": "The Gaza Strip, occupied by Israel", "short": "Gaza Strip", "col": GREY2, "light": True,
                "hatch": True, "years": "1956–1957, from 1967",
                "note": "Taken from Egypt's control in November 1956, handed back in March 1957, and taken again in "
                        "June 1967. It was no part of the peace treaty's withdrawal. " + GAZA_WHO},
}

# the Suez Canal, from the sea off Port Said through Ismailia and the Bitter Lakes to Suez, and on down the Gulf of Suez
CANAL = [(32.31, 31.9), (32.312, 31.25), (32.31, 30.96), (32.317, 30.86), (32.306, 30.77), (32.303, 30.57),
         (32.343, 30.43), (32.40, 30.32), (32.52, 30.235), (32.56, 30.09), (32.575, 29.94), (32.55, 29.7),
         (32.65, 29.35), (32.86, 28.95), (33.06, 28.6), (33.36, 28.25), (33.72, 27.9), (34.05, 27.55), (34.3, 27.2)]
# Israel's line after the agreement of September 1975: from the Mediterranean, east of the passes, inland of the gulf
LINE75 = [(33.05, 31.9), (33.05, 30.95), (33.08, 30.5), (33.17, 30.22), (33.12, 29.95), (32.98, 29.62), (33.05, 29.35),
          (33.24, 29.1), (33.42, 28.82), (33.47, 28.6), (33.36, 28.38), (33.1, 28.3)]
# and after January 1980, from east of El Arish to Ras Mohammed
LINE80_AT = [(33.93, 31.9), (33.93, 30.95), (33.86, 30.45), (34.0, 29.95), (34.15, 29.4), (34.2, 28.8), (34.13, 28.3),
             (34.21, 27.9), (34.24, 27.2)]
EAST = [(36.5, 27.2), (36.5, 31.9)]  # (far to the east: closes the shapes)
# the Axis front of July–November 1942: El Alamein to the Qattara Depression, its northern edge, Siwa, Libya's border
AXIS = [(28.93, 31.6), (28.93, 30.75), (28.8, 30.2), (28.2, 30.1), (27.4, 30.22), (26.7, 29.75), (26.2, 29.3),
        (25.6, 29.05), (24.4, 29.0), (24.4, 31.9)]
# Israel's land west of the Canal at the ceasefire of October 1973, from Deversoir to the gulf south of Suez
WEST73 = [(32.32, 30.52), (32.22, 30.5), (32.18, 30.3), (32.26, 30.02), (32.34, 29.88), (32.44, 29.82), (32.6, 29.75),
          (32.7, 30.0), (32.7, 30.52)]


@functools.cache
def lands():
    egy = tlkit.country("EGY")
    U = tlkit.union
    poly = shapely.Polygon
    cut = lambda a, b: tlkit.polygonal(a.intersection(b))
    less = lambda a, b: tlkit.polygonal(a.difference(b))
    sinai = cut(egy, poly(CANAL + EAST))
    west = less(egy, sinai)
    # Sinai, from west to east: the bank Egypt won in 1973, the rest given back by 1975, by 1980, and in 1982
    bank = cut(sinai, less(shapely.LineString(CANAL[1:11]).buffer(0.095, cap_style="flat"),
                           tlkit.box(32.3, 30.38, 32.7, 30.49)))  # (Israel's gap north of the Great Bitter Lake)
    by75 = less(sinai, U(poly(LINE75 + [(36.5, 28.3)] + [(36.5, 31.9)]), poly([(33.1, 28.3), (36.5, 28.3), (36.5, 27.0),
                                                                             (33.1, 27.0)])))
    east80 = cut(sinai, poly(LINE80_AT + EAST))
    by75 = less(by75, bank)
    by80 = less(less(less(sinai, east80), by75), bank)
    axis = cut(egy, poly(AXIS))
    zone = cut(egy, cut(tlkit.polity(139, 1950), tlkit.box(31.9, 29.5, 33.0, 31.5)))
    psaid = cut(egy, tlkit.box(32.2, 30.93, 32.39, 31.4))
    w73 = cut(west, poly(WEST73))
    gaza = cut(tlkit.country("PSE"), tlkit.box(34.0, 31.1, 34.7, 31.7))
    sdn, ssd = tlkit.country("SDN", "110m"), tlkit.country("SSD", "110m")
    # Egypt's lands of 1882 on the Horn of Africa and the Red Sea, beyond today's Sudan
    horn = cut(tlkit.polity(673, 1882), tlkit.box(40.0, 7.0, 46.0, 12.0))
    mass = cut(tlkit.polity(673, 1882), tlkit.box(38.8, 14.8, 40.2, 16.4))
    return {"egy": egy, "sinai": sinai, "west": west, "bank": bank, "by75": by75, "by80": by80, "east80": east80,
            "axis": axis, "zone": zone, "psaid": psaid, "w73": w73, "gaza": gaza, "sdn": sdn, "ssd": ssd,
            "sudan": U(sdn, ssd), "horn": horn, "mass": mass, "syr": tlkit.country("SYR", "110m")}


# the cards' "This land", in words: most pieces are cut for one moment, and their own years are only that moment's
EG_LAND = ("Egypt: occupied by Britain 1882–1914, its protectorate 1914–1922, a kingdom 1922–1953, and a republic "
           "since (with Syria in the United Arab Republic 1958–1961)")
SINAI_LAND = "Part of Egypt. Held by the Ottoman army 1915–1917, and by Israel 1956–1957 and "


def pieces():
    L = lands()
    less = lambda a, *b: tlkit.polygonal(a.difference(tlkit.union(*b)))
    fine = dict(tol=0.005, nd=3)
    return [
        # Egypt whole, and in the parts each moment needs
        P50("egypt", "Egypt", L["egy"], [
            (MIN, PROT14, "khed"), (PROT14, RAID15, "sult"), (RAFA17, INDEP22, "sult"), (INDEP22, TREATY36, "king"),
            (LEFT56, SUEZ56, "repub"), (ISR57, UAR58, "repub"), (UAR58, SYR61, "uar"), (SYR61, SIX67, "uar61")],
            tol=0.01, land=EG_LAND),
        P50("west", "Egypt west of the Suez Canal", L["west"], [
            (RAID15, RAFA17, "sult"), (PSAID56, ISR57, "repub"), (SIX67, ARE71, "uar61"), (ARE71, OCT73, "eg")],
            tol=0.01, land=EG_LAND),
        P50("sinai", "Sinai", L["sinai"], [(RAID15, RAFA17, "ott"), (SUEZ56, ISR57, "il_sinai"),
                                         (SIX67, OCT73, "il_sinai")], tol=0.01,
            land=SINAI_LAND + "1967–1982 (given back in stages from 1974)"),
        # 1936–1956: the Canal Zone, and in 1942 the Axis army
        P50("canalzone", "The Suez Canal Zone", L["zone"], [(TREATY36, LEFT56, "zone")], tol=0.005, nd=3,
            land="Part of Egypt, with British troops until June 1956"),
        P50("outside", "Egypt outside the Canal Zone", less(L["egy"], L["zone"]), [
            (TREATY36, ALAM42, "king"), (ALAM42E, REP53, "king"), (REP53, LEFT56, "repub")], tol=0.01, land=EG_LAND),
        P50("behind", "Egypt behind the front at El Alamein", less(L["egy"], L["zone"], L["axis"]),
            [(ALAM42, ALAM42E, "king")], tol=0.01, land=EG_LAND),
        P50("alamein", "Egypt west of El Alamein", L["axis"], [(ALAM42, ALAM42E, "axis")], tol=0.01,
            land="Part of Egypt. Held by the Axis army from late June to early November 1942"),
        # November–December 1956
        P50("west56", "Egypt west of the Suez Canal", less(L["west"], L["psaid"]), [(SUEZ56, PSAID56, "repub")],
            tol=0.01, land=EG_LAND),
        P50("portsaid", "Port Said", L["psaid"], [(SUEZ56, PSAID56, "ukfr")], **fine,
            land="Part of Egypt. Held by Britain and France from 5 November to 22 December 1956"),
        # 1973–1982: each part given back stays its own piece for the moment that tells of it, so it is outlined then
        P50("west73", "Egypt west of the Suez Canal", less(L["west"], L["w73"]), [(OCT73, SINAI75, "eg")], tol=0.005,
            land=EG_LAND),
        P50("bridge73", "West of the Canal, from Deversoir to Suez", L["w73"], [(OCT73, SINAI75, "il_west")], **fine,
            land="Part of Egypt. Held by Israel from October 1973 to early 1974"),
        P50("bank73", "The Canal's east bank", L["bank"], [(OCT73, SINAI75, "eg")], **fine,
            land=SINAI_LAND + "from 1967 until Egypt took it back in October 1973"),
        P50("sinai73", "Sinai east of the front", less(L["sinai"], L["bank"]), [(OCT73, SINAI75, "il_sinai")],
            tol=0.005, land=SINAI_LAND + "1967–1982 (given back in stages from 1974)"),
        P50("west75", "Egypt with the Canal's east bank", less(L["egy"], L["by75"], L["by80"], L["east80"]),
            [(SINAI75, LINE80, "eg")], tol=0.005, land=EG_LAND),
        P50("passes", "Western Sinai, with the passes", L["by75"], [(SINAI75, LINE80, "eg")], tol=0.005,
            land=SINAI_LAND + "from 1967 to 1974–1975"),
        P50("sinai75", "Sinai east of the line of 1975", tlkit.union(L["by80"], L["east80"]),
            [(SINAI75, LINE80, "il_sinai")], tol=0.005,
            land=SINAI_LAND + "1967–1982 (part of it given back in 1979–1980)"),
        P50("west80", "Egypt with western Sinai", less(L["egy"], L["by80"], L["east80"]), [(LINE80, SINAI82, "eg")],
            tol=0.005, land=EG_LAND),
        P50("mid80", "Central Sinai, with El Arish", L["by80"], [(LINE80, SINAI82, "eg")], tol=0.005,
            land=SINAI_LAND + "from 1967 to 1979–1980"),
        P50("east80", "Eastern Sinai", L["east80"], [(LINE80, SINAI82, "il_sinai"), (SINAI82, None, "eg")], tol=0.005,
            land=SINAI_LAND + "from 1967 to April 1982"),
        P50("west82", "Egypt with the rest of Sinai", less(L["egy"], L["east80"]), [(SINAI82, None, "eg")], tol=0.005,
            land=EG_LAND),
        P50("gaza", "The Gaza Strip", L["gaza"], [
            (GAZA49, SUEZ56, "gaza_eg"), (SUEZ56, ISR57, "gaza_il"), (ISR57, SIX67, "gaza_eg"),
            (SIX67, None, "gaza_il")], tol=0.003, nd=3,
            land="Run by Egypt 1949–1956 and 1957–1967; occupied by Israel 1956–1957 and from 1967 (its troops and "
                 "settlers left in 2005)"),
        # Egypt's empire on the Nile and the Red Sea, the Mahdist State, and the condominium; Syria in the union
        P("sudan", "Sudan (with today's South Sudan)", L["sudan"],
          [(MIN, KHART85, "empire"), (CONDO99, SDN56, "condo")], tol=0.03),
        P("sudannorth", "Northern Sudan", L["sdn"], [(KHART85, CONDO99, "mahdi")], tol=0.03),
        P("sudansouth", "Southern Sudan (today's South Sudan)", L["ssd"], [(KHART85, CONDO99, "south85")], tol=0.03),
        P("harar", "Harar and the coast from Zeila to Berbera", L["horn"], [(MIN, KHART85, "empire")], tol=0.02),
        P("massawa", "Massawa", L["mass"], [(MIN, KHART85, "empire")], tol=0.01),
        P("syria", "Syria", L["syr"], [(UAR58, SYR61, "uar")], tol=0.02),
    ]


# the cameras: tlkit.view fits a box (w, s, e, n) above the caption
V = tlkit.view
low = tlkit.view_low  # (for a caption with a legend of three or more holders)


V_NILE = low(21.5, 3.5, 45.5, 31.7, 1.05)  # Egypt, Sudan and the Horn
V_EGYPT = low(24.6, 22.0, 36.9, 31.8)  # Egypt
V_SINAI = low(31.4, 27.6, 35.6, 31.7)  # Sinai, the Canal and Gaza
V_GAZA = low(33.0, 30.1, 35.5, 32.1)  # north-eastern Sinai, the Gaza Strip and Israel
V_CANAL = low(31.2, 29.5, 34.0, 31.45, 1.1)  # the Canal, from Port Said to Suez
V_WEST = low(24.6, 27.5, 34.0, 31.9)  # the coast from Libya to the Canal
V_UAR = V(24.6, 21.9, 42.5, 37.4)  # Egypt and Syria
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
CAIRO, ALEX, KHARTOUM, SUEZ, PORTSAID, ISMAILIA = (31.24, 30.04), (29.92, 31.2), (32.5, 15.6), (32.55, 29.97), (
    32.3, 31.25), (32.27, 30.6)
RAFAH, TABA, ARISH, RASMOH = (34.24, 31.28), (34.89, 29.49), (33.8, 31.13), (34.25, 27.73)
GAZA, DAMASCUS = (34.46, 31.5), (36.3, 33.51)
STOPS = [
    S(OCC82, "Colonel Urabi leads a revolt against the khedive and foreign control. British ships bombard Alexandria "
             "(July 1882), troops beat Urabi at Tel el-Kebir (13 September), and Britain occupies Egypt.",
      V_NILE, [("battle", 31.78, 30.56, "Tel el-Kebir"), ("capital", *KHARTOUM, "Khartoum")]),
    S(KHART85, "Followers of the Mahdi, in revolt since 1881, take Khartoum (26 January 1885) and kill its governor, "
               "General Gordon. Egypt loses Sudan, and gives up Harar and the Red Sea ports.",
      V_NILE, [("battle", *KHARTOUM, "Khartoum"), ("capital", *CAIRO, "Cairo")]),
    S(CONDO99, "An Anglo-Egyptian army under Kitchener retakes Sudan (1896–1898). From 19 January 1899 Britain and "
               "Egypt share it on paper; in fact, British officials govern it.",
      V_NILE, [("battle", 32.52, 15.75, "Omdurman"), ("capital", *CAIRO, "Cairo")]),
    S(TABA06, "Ottoman troops occupy Taba (1906), claiming part of Sinai. A British ultimatum makes them leave in May, "
              "and on 1 October Sinai's border is fixed, from Rafah to the Gulf of Aqaba.",
      V_SINAI, [("treaty", *RAFAH, "Rafah"), ("city", *TABA, "Taba"), ("city", *SUEZ, "Suez")]),
    S(PROT14, "At war with the Ottoman Empire, Britain makes Egypt a protectorate (18 December 1914). It deposes "
              "Khedive Abbas II, who favours its enemies, for his uncle Hussein Kamel, now sultan.",
      V_EGYPT, [("crown", *CAIRO, "Cairo")]),
    S(RAID15, "An Ottoman army crosses Sinai, which Britain has left undefended, and attacks the Suez Canal (3 "
              "February 1915). It fails, and by January 1917 it is driven out of Sinai.",
      V_SINAI, [("battle", *ISMAILIA, "Ismailia"), ("battle", *RAFAH, "Rafah")]),
    S(INDEP22, "After a revolution in 1919, Britain declares Egypt independent (28 February 1922), but keeps its "
               "troops there and control of defence and of Sudan. Sultan Fuad takes the title of king.",
      V_EGYPT, [("crown", *CAIRO, "Cairo")]),
    S(TREATY36, "By the treaty of 26 August 1936 British troops are to leave Egypt's cities, and stay only in the Suez "
                "Canal Zone: no more than 10,000 in peacetime.",
      V_CANAL, [("city", *PORTSAID, "Port Said"), ("city", *SUEZ, "Suez"), ("capital", *CAIRO, "Cairo")]),
    S(ALAM42, "Rommel's German and Italian army drives into Egypt to El Alamein, 106 km from Alexandria (July 1942). "
              "Defeated there by Montgomery (23 October – 4 November), it leaves Egypt.",
      V_WEST, [("battle", 28.95, 30.83, "El Alamein"), ("city", 30.05, 31.22, "Alexandria")]),
    S(GAZA49, "Egypt and other Arab states go to war with the new State of Israel (May 1948). The armistice of 24 "
              "February 1949 leaves Egypt running the Gaza Strip, where over 200,000 refugees have fled.",
      V_GAZA, [("city", *GAZA, "Gaza"), ("city", *ARISH, "El Arish")]),
    S(REP53, "Army officers led by Naguib and Nasser overthrow King Farouk (23 July 1952), and Egypt becomes a "
             "republic (18 June 1953). Their red, white and black flag joins the green one.",
      V_EGYPT, [("capital", *CAIRO, "Cairo"), ("flag", 28.6, 27.6, "eg-1952")]),
    S(NAT56, "Britain's last troops leave the Canal Zone in June 1956. On 26 July President Nasser nationalises the "
             "Suez Canal, ending British and French control of it, to pay for a dam at Aswan.",
      V_EGYPT, [("ship", 32.45, 30.5, "Suez Canal"), ("city", 32.88, 24.05, "Aswan")]),
    S(SUEZ56, "Israel invades Sinai and Gaza (29 October 1956), and British and French troops land at Port Said (5–6 "
              "November). Under US, Soviet and UN pressure they leave by December, Israel by March.",
      V_SINAI, [("battle", *PORTSAID, "Port Said"), ("battle", 32.9, 30.02, "Mitla Pass"), ("city", *GAZA, "Gaza")]),
    S(UAR58, "Egypt and Syria unite as the United Arab Republic (22 February 1958), with Nasser as president and one "
             "star on its flag for each country.",
      V_UAR, [("capital", *CAIRO, "Cairo"), ("capital", *DAMASCUS, "Damascus")]),
    S(SYR61, "Syrian officers, resenting rule from Cairo, seize power in Damascus and take Syria out of the union (28 "
             "September 1961). Egypt keeps the name United Arab Republic until 1971.",
      V_UAR, [("capital", *CAIRO, "Cairo"), ("star", *DAMASCUS, "Damascus")]),
    S(SIX67, "In the Six-Day War (5–10 June 1967) Israel takes Sinai and the Gaza Strip from Egypt, and land from "
             "Jordan and Syria. The Suez Canal, now the front line, is shut for eight years.",
      V_SINAI, [("city", *SUEZ, "Suez"), ("city", *GAZA, "Gaza"), ("city", 34.3, 27.92, "Sharm el-Sheikh")]),
    S(OCT73, "Egypt attacks across the Canal (6 October 1973), as Syria attacks in the Golan Heights. Israel strikes "
             "back across it: at the ceasefire each army holds land on the other's bank.",
      V_CANAL, [("battle", *ISMAILIA, "Ismailia"), ("city", *SUEZ, "Suez"), ("city", *PORTSAID, "Port Said")]),
    S(SINAI75, "Israel pulls back from the Canal by an agreement of January 1974, and behind the Mitla and Gidi passes "
               "by one of September 1975. President Sadat reopens the Canal on 5 June 1975.",
      V_SINAI, [("ship", *ISMAILIA, "Ismailia"), ("label", 32.98, 30.1, "the passes")]),
    S(LINE80, "Sadat and Israel's prime minister, Begin, sign the first peace treaty between Israel and an Arab state "
              "(26 March 1979). By January 1980 Israel is behind a line from El Arish to Ras Mohammed.",
      V_SINAI, [("city", *ARISH, "El Arish"), ("city", *RASMOH, "Ras Mohammed"), ("city", *SUEZ, "Suez")]),
    S(SINAI82, "Israel leaves the rest of Sinai on 25 April 1982 (Taba follows in 1989). Sadat has not lived to see "
               "it: members of Egyptian Islamic Jihad shot him in October 1981. Israel stays in Gaza.",
      V_SINAI, [("flag", 34.25, 28.35, "eg-1972"), ("city", *TABA, "Taba"), ("city", *GAZA, "Gaza")]),
]
