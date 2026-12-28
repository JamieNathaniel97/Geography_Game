"""Decolonisation, 1945–2002 (Timelines.md, "C. World stories", 2): a story on the time machine's map.

Shapes: today's countries (data/story-world.json), each in one colour until its independence day; so a colony later split or joined is drawn as today's
countries (British India as India, Pakistan and Bangladesh). Countries that came out of two empires, or in two steps, are in parts (tools/colonies.py): South Yemen, Morocco with
Spain's zone in the north, Cape Juby and Ifni, India with Goa, Indonesia with western New Guinea, Malaysia with Sarawak and North Borneo, Somalia, Libya with the Fezzan, Cameroon.
Not shown: Korea and Taiwan (Japan's until 1945), and Germany's and Japan's occupation zones. Western Sahara goes grey in 1976: its status is disputed.

Dates: each country's independence day, checked against the app's own country cards. Facts: English Wikipedia, in my own words: "Decolonization", "Indonesian National Revolution", "Year of
Africa", "Algerian War", "Portuguese Colonial War", "Rhodesian Bush War", "United Nations trust territories".
"""
import functools

import tlkit
from colonies import land
from worldstory import WORLD, battle, merge, stop, whole

TITLE = "Decolonisation, 1945–2002"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1945, 2003
CREDIT = WORLD
NOTE = "Most colonies are drawn as today's countries, in the colour of the country that ruled them."

HOLDERS = {
    "free": {"n": "Independent since 1945", "short": "Newly independent", "col": "#4caf6a"},
    "britain": {"n": "Ruled by Britain", "short": "Britain", "col": "#c8506e"},
    "france": {"n": "Ruled by France", "short": "France", "col": "#4d6fc4"},
    "netherlands": {"n": "Ruled by the Netherlands", "short": "Netherlands", "col": "#d9822b"},
    "portugal": {"n": "Ruled by Portugal", "short": "Portugal", "col": "#3d8a7a"},
    "belgium": {"n": "Ruled by Belgium", "short": "Belgium", "col": "#d9b53a"},
    "spain": {"n": "Ruled by Spain", "short": "Spain", "col": "#a8703a"},
    "usa": {"n": "Ruled by the United States", "short": "USA", "col": "#7d5fb2"},
    "others": {"n": "Ruled by another country", "short": "Other rulers", "col": "#8a8f98", "note": "Australia, New Zealand, South Africa, Italy or Denmark. Tangier was run by several countries together."},
}


def _until(holder, **when):
    """Each country (ISO3=year of independence) ruled by `holder` from the start, then free"""
    return {c: [(1945, y, holder), (y, None, "free")] for c, y in when.items()}


ISO = merge(
    _until("britain", JOR=1946.4, PAK=1947.62, BGD=1947.62, MMR=1948.01, LKA=1948.09, ISR=1948.37, SDN=1956.0, SSD=1956.0, GHA=1957.18, CYP=1960.62,
           NGA=1960.75, SLE=1961.32, KWT=1961.46, TZA=1961.94, JAM=1962.6, TTO=1962.66, UGA=1962.77, SGP=1963.71, KEN=1963.95, MWI=1964.51, MLT=1964.72,
           ZMB=1964.81, GMB=1965.13, MDV=1965.57, GUY=1966.4, BWA=1966.75, LSO=1966.76, BRB=1966.92, MUS=1968.19, SWZ=1968.68, TON=1970.42, FJI=1970.77, BHR=1971.62,
           QAT=1971.67, ARE=1971.92, BHS=1973.52, GRD=1974.1, SYC=1976.49, SLB=1978.52, TUV=1978.75, DMA=1978.84, LCA=1979.14, KIR=1979.53, VCT=1979.82, ZWE=1980.29,
           VUT=1980.58, BLZ=1981.72, ATG=1981.83, KNA=1983.72, BRN=1984.0),
    _until("france", SYR=1946.29, LAO=1953.81, KHM=1953.86, VNM=1954.55, TUN=1956.22, GIN=1958.75, TGO=1960.32, MLI=1960.47, SEN=1960.47, MDG=1960.48,
           BEN=1960.58, NER=1960.59, BFA=1960.6, CIV=1960.6, TCD=1960.61, CAF=1960.62, COG=1960.62, GAB=1960.63, MRT=1960.91, DZA=1962.51, COM=1975.51, DJI=1977.49),
    _until("netherlands", SUR=1975.9),
    _until("belgium", COD=1960.5, RWA=1962.5, BDI=1962.5),
    _until("portugal", GNB=1974.69, MOZ=1975.48, CPV=1975.51, STP=1975.53, AGO=1975.86),
    _until("spain", GNQ=1968.78),
    _until("usa", PHL=1946.51, MHL=1986.81, FSM=1986.84, PLW=1994.75),
    _until("others", WSM=1962.0, NRU=1968.08, PNG=1975.71, NAM=1990.22),
    {"ERI": [(1945, 1952.7, "britain")], "PSE": [(1945, 1948.37, "britain")], "TLS": [(1945, 1975.93, "portugal"), (2002.38, None, "free")], "T-446": [(1945, 1999.97, "portugal")], "T-344": [(1945, 1997.5, "britain")]},
    whole("britain", "T-238 T-654 T-060 T-136 T-092 T-796 T-660 T-500 T-612", 1945),
    whole("france", ["T-France overseas", "T-540", "T-258", "T-666", "T-663", "T-652", "T-876"], 1945),
    whole("netherlands", ["T-533", "T-531", "T-534", "T-Caribbean Netherlands"], 1945),
    whole("usa", "T-630 T-316 T-016 T-850 T-580", 1945),
    whole("others", "T-304 T-184 T-570", 1945),
)

# (Ceuta and Melilla, Spain's own, aren't in the story: tools/isles.py. Kamaran, off North Yemen, was Aden's until 1967)
ISLES = {"sets": "plazas"}
ISLANDS = {(42.4, 15.2, 42.8, 15.5): "southyemen", (53.2, 12.3, 54.6, 12.8): "southyemen"}


@functools.cache
def pieces():
    P = lambda pid, name, spec, *spans, tol=0.03: tlkit.piece(pid, name, land(spec), [(1945 if n == 0 else spans[n - 1][1], y, who) for n, (who, y) in enumerate(spans)], clip="50", tol=tol)
    until = lambda who, y: ((who, y), ("free", None))
    return [
        P("southyemen", "South Yemen", "@south_yemen", *until("britain", 1967.92)),
        P("morocco", "Morocco, under French protection", "@french_morocco", *until("france", 1956.17)),
        P("rif", "Northern Morocco, under Spanish protection", "@spanish_north", *until("spain", 1956.27)),
        P("tangier", "Tangier, run by several countries together", "@tangier", *until("others", 1956.82)),
        P("juby", "Cape Juby", "@cape_juby", *until("spain", 1958.3)), P("ifni", "Ifni", "@ifni", *until("spain", 1969.5)),
        P("sahara", "Spanish Sahara", "@sahara", ("spain", 1976.15), tol=0.008),  # (finely: Nouadhibou, on the other side of Cape Blanc, was France's)
        P("india", "India", "IND -@goa", *until("britain", 1947.62)), P("goa", "Goa", "@goa", *until("portugal", 1961.97)),
        P("indonesia", "Indonesia", "IDN -IDN:Papua+Papua_Barat", *until("netherlands", 1949.99)), P("papua", "Western New Guinea", "IDN:Papua+Papua_Barat", *until("netherlands", 1962.75)),
        P("malaya", "Malaya", "MYS -MYS:Sarawak+Sabah+Labuan", *until("britain", 1957.66)), P("borneo", "Sarawak and North Borneo", "MYS:Sarawak+Sabah+Labuan", *until("britain", 1963.71)),
        P("somaliland", "British Somaliland", "@somaliland", *until("britain", 1960.49)), P("somalia", "Italian Somaliland", "@somalia", ("britain", 1950.25), ("others", 1960.5), ("free", None)),
        P("libya", "Libya", "LBY -@fezzan", *until("britain", 1951.98)), P("fezzan", "The Fezzan", "@fezzan", *until("france", 1951.98)),
        P("cameroon", "French Cameroon", "CMR -CMR:Nord-Ouest+Sud-Ouest", *until("france", 1960.0)), P("cameroons", "British Cameroon", "CMR:Nord-Ouest+Sud-Ouest", *until("britain", 1961.75)),
    ]


V = tlkit.view
V_ALL = V(-30, -40, 150, 55)
V_ASIA = V(60, -12, 142, 40)
V_GULF = V(36, 10, 64, 34)
V_AFR = V(-19, -36, 53, 38)
STOPS = [
    stop(1945.7, "At the end of the Second World War, a few European countries still rule nearly all of Africa and much of Asia.", V_AFR),
    stop(1947.62, "On 14 and 15 August 1947, Pakistan and India become independent from Britain. India's partition costs hundreds of thousands of lives.", V_ASIA,
         [("star", 77.2, 28.6, "Delhi"), ("star", 67.0, 24.9, "Karachi")]),
    stop(1949.99, "Indonesia declared independence in 1945. After four years of war the Netherlands gives way. Burma, Ceylon and the Philippines are free too.", V_ASIA,
         [("star", 106.83, -6.2, "Jakarta"), ("star", 121.0, 14.6, "Manila"), ("star", 96.15, 16.8, "Rangoon")]),
    stop(1954.6, "Vietnam, Laos and Cambodia win independence from France. Next year 29 countries of Asia and Africa meet at Bandung to speak up together.", V_ASIA,
         [battle("Battle of Dien Bien Phu", "Dien Bien Phu"), ("city", 107.6, -6.9, "Bandung")]),
    stop(1957.2, "Sudan, Morocco and Tunisia are free in 1956. In 1957 Kwame Nkrumah leads Ghana to independence.", V_AFR, [("star", -0.2, 5.56, "Accra")]),
    stop(1960.92, "1960 is the 'Year of Africa': 17 countries become independent, 14 of them from France.", V_AFR,
         [("star", 3.4, 6.45, "Lagos"), ("star", 15.3, -4.33, "Léopoldville"), ("star", -17.45, 14.69, "Dakar")]),
    stop(1962.6, "Algeria wins independence in July 1962, after more than seven years of war against France. Hundreds of thousands have died.", V_AFR, [("star", 3.06, 36.75, "Algiers")]),
    stop(1968.8, "Nearly all of Britain's colonies in Africa are free by 1968. White settlers hold on to power in Rhodesia, and in South Africa.", V_AFR,
         [("star", 36.82, -1.29, "Nairobi, 1963"), ("label", 29.5, -19.0, "Rhodesia")]),
    stop(1970.8, "Many islands become independent in these years too. In the Pacific, Samoa is free in 1962, and Tonga and Fiji in 1970.", V(166, -28, 194, -6),
         [("star", 178.44, -18.14, "Suva"), ("star", -175.2, -21.13, "Nukuʻalofa"), ("star", -171.77, -13.83, "Apia")]),
    stop(1971.95, "Britain leaves the Persian Gulf in 1971. Bahrain, Qatar and the United Arab Emirates are independent.", V_GULF, [("star", 54.37, 24.45, "Abu Dhabi")]),
    stop(1974.2, "In the Caribbean, Jamaica and Trinidad and Tobago are free in 1962, Barbados in 1966, the Bahamas in 1973 and Grenada in 1974.", V(-82, 8, -57, 28),
         [("star", -77.34, 25.06, "Nassau"), ("star", -76.79, 18.0, "Kingston"), ("star", -61.75, 12.05, "St George's")]),
    stop(1975.91, "Portugal's dictatorship falls in 1974, and its African colonies are free after long wars.", V_AFR,
         [("star", 13.23, -8.84, "Luanda"), ("star", 32.58, -25.97, "Maputo")]),
    stop(1975.95, "East Timor declares its independence from Portugal in November 1975. Nine days later Indonesia invades.", V(106, -14, 142, 6),
         [("battle", 125.58, -8.56, "Dili")]),
    stop(1980.3, "After a long war, Zimbabwe (once Rhodesia) is independent, with elections in which everyone can vote, in 1980.", V_AFR, [("star", 31.05, -17.83, "Harare")]),
    stop(1990.25, "Namibia wins its independence from South Africa in March 1990.", V_AFR, [("star", 17.08, -22.57, "Windhoek")]),
    stop(2002.5, "Hong Kong goes back to China in 1997, Macau in 1999. East Timor is free in 2002. The UN still lists 17 territories that don't govern themselves.", V_ALL,
         [("city", 114.17, 22.3, "Hong Kong"), ("city", -13.2, 27.1, "Western Sahara")]),
]
