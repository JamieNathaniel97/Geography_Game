"""Somalia, 1884–2012 (Timelines.md priority 3, "Somalia", kind C, 1960–1991, dispute rules for Somaliland): a story on the time machine's world map. It starts with the lands of the Somali clans divided among Britain, Italy, France and Ethiopia (1884–1897), as the union of 1960 and Somaliland's
borders make no sense without them: the Dervishes (1899–1920); Italy's conquests (1925–1941); one British rule for nearly all Somalis (1941–1948); the United Nations' trust territory (1950); five days of the State of Somaliland and the union (1960); Siad Barre (1969); the Ogaden War (1977–1978); the
killing of Isaaq civilians (1987–1989); the fall of the government and Somaliland's declaration (1991); the famine (1992); and the government of 2012.

Shapes: today's countries, Natural Earth's regions of Somalia, Ethiopia and Kenya, and tools/colonies.py (British Somaliland, Jubaland). By hand, approximate: the Haud, the pastures that Britain gave to Ethiopia in 1897 and held again until 1955 (Ethiopia's Somali region north of 8° N), the Dervishes' land, and the coast that Britain
still held in 1913. The Somali clans' lands are drawn as today's Somalia, Djibouti, Ethiopia's Somali region and north-eastern Kenya. Somaliland is drawn in the borders that it claims, British Somaliland's; its east is also claimed by Puntland, and since 2023 has mostly been outside its control.

Facts from English Wikipedia, in my own words, read 2026-12-26: "British Somaliland" (treaties from 1884; "Aden's butcher's shop"), "Italian Somaliland" (protection treaties of 8 February and 7 April 1889; the ports from 1892–1893; Jubaland 1925; the sultanates annexed by the end of 1927), "Ogaden" (the treaty of 1897; handed over on
23 September 1948) and "Haud" (1955), "Mohammed Abdullah Hassan" (a poet; died 21 December 1920), "Dervish movement (Somali)" (Taleh, from 1913), "Somaliland campaign (1920)", "Somaliland" (nearly a third of its people dead in the Dervish wars; recognised by Israel alone, 26 December 2025), "Trust Territory of Somaliland" (1950–1960), "State of
Somaliland" (26 June to 1 July 1960), "Somali Republic", "1961 Somali constitutional referendum" (60% against in the north), "Flag of Somalia", "Siad Barre" (21 October 1969 to 26 January 1991; the reading campaign), "Ogaden War" (July 1977 to March 1978; over 12,000 Cubans at first), "Isaaq genocide" (50,000 to 200,000
civilians dead; the finding of a United Nations investigation in 2001), "Somali Civil War", "1992 famine in Somalia" (200,000 to 300,000 dead), "Unified Task Force" and "Federal Government of Somalia" (August 2012).
"""
import functools

import shapely

import colonies
import tlkit
from worldstory import cells, route, stop

TITLE = "Somalia, 1884–2012"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["SOM"]
MIN, MAX = 1884, 2013
CREDIT = "Borders: the app's world map, Natural Earth and Cliopatria (CC BY 4.0); approximate. Flags: Wikimedia Commons."
NOTE = "Borders inland are approximate until the 1930s."

GOLD, RED, ITALY, GREEN = "#d9a62e", "#c8506e", "#58b8d8", "#4f9a55"
HOLDERS = {
    "som": {"n": "Somali clans and sultanates", "short": "Somali clans", "col": GOLD, "light": True, "years": "until they were conquered", "note": "Herders of camels, sheep and goats, who speak one language and share one religion, Islam. Drawn as the lands where most people are Somali today."},
    "zan": {"n": "Ports of the Sultan of Zanzibar", "short": "Zanzibar's ports", "col": "#b060b0", "flags": [(MIN, "zanzibar")]},
    "br": {"n": "British Somaliland", "short": "British Somaliland", "col": RED, "flags": [(MIN, "uk")], "years": "1884–1960", "cap": "Berbera, then Hargeisa"},
    "fr": {"n": "French Somaliland (now Djibouti)", "short": "French Somaliland", "col": "#4d6fc4", "flags": [(MIN, "fr")], "years": "until 1977", "cap": "Djibouti"},
    "itp": {"n": "Two Somali sultanates under Italy's protection", "short": "Italy's protection", "col": ITALY, "hatch": True, "inner": True, "flags": [(MIN, "it-1861")], "years": "1889–1927", "note": "The sultans of the Majeerteen and of Hobyo still ruled them."},
    "it": {"n": "Italian Somaliland", "short": "Italian Somaliland", "col": ITALY, "flags": [(MIN, "it-1861")], "years": "until 1941", "cap": "Mogadishu"},
    "iea": {"n": "Italian East Africa", "short": "Italian East Africa", "col": ITALY, "flags": [(MIN, "it-1861")], "years": "1936–1941", "cap": "Addis Ababa"},
    "eth": {"n": "Ethiopia", "short": "Ethiopia", "col": GREEN, "light": True, "flags": [(MIN, "et-1897"), (1914, None), (1941.35, "et-1914"), (1975, "et-1975"), (1991, None)], "cap": "Addis Ababa"},
    "oga": {"n": "The Ogaden, Ethiopia's by treaty", "short": "The Ogaden", "col": GREEN, "hatch": True, "inner": True, "years": "1897–1936", "note": "Few of the Somalis who lived there knew it. Ethiopia rarely had any control there."},
    "der": {"n": "Held by the Dervishes", "short": "The Dervishes", "col": "#b0582e", "years": "1899–1920", "note": "Their land moved and changed. At times they had thousands of horsemen."},
    "ob": {"n": "British East Africa, Kenya from 1920", "short": "Kenya (British)", "col": RED, "light": True, "years": "1895–1963"},
    "bma": {"n": "Run by the British army", "short": "Run by Britain's army", "col": RED, "hatch": True, "inner": True, "flags": [(MIN, "uk")], "years": "from 1941"},
    "haud": {"n": "The Haud, run by Britain", "short": "The Haud", "col": RED, "hatch": True, "inner": True, "years": "1948–1955", "note": "Britain agreed that it was Ethiopia's, but herders from British Somaliland needed its grass."},
    "trust": {"n": "The Trust Territory of Somaliland, run by Italy", "short": "Run by Italy", "col": ITALY, "hatch": True, "inner": True, "flags": [(MIN, "it")], "years": "1950–1960", "cap": "Mogadishu", "note": "Run for the United Nations."},
    "five": {"n": "The State of Somaliland", "short": "Somaliland", "col": "#c9742e", "flags": [(MIN, "so")], "years": "26 June – 1 July 1960", "cap": "Hargeisa"},
    "so": {"n": "Somalia", "short": "Somalia", "col": GOLD, "flags": [(MIN, "so")], "years": "since 1 July 1960", "cap": "Mogadishu", "note": "The Somali Republic until 1969, then the Somali Democratic Republic."},
    "ken": {"n": "Kenya", "short": "Kenya", "col": "#8a8f98", "light": True, "years": "since 1963", "cap": "Nairobi"},
    "dj": {"n": "Djibouti", "short": "Djibouti", "col": "#4d6fc4", "light": True, "years": "since 27 June 1977", "cap": "Djibouti"},
    "held": {"n": "The Ogaden, held by Somalia", "short": "Held by Somalia", "col": GOLD, "hatch": True, "inner": True, "years": "1977–1978"},
    "war": {"n": "Somalia, with no government", "short": "Somalia", "col": GOLD, "light": True, "flags": [(MIN, "so")], "years": "from 1991", "note": "Armies of rival clans held different parts of it. Several governments were formed, but none could rule the country until 2012."},
    "sld": {"n": "Somaliland: it says it's independent; most countries count it as part of Somalia", "short": "Somaliland", "col": "#c9742e", "hatch": True, "inner": True, "years": "since May 1991", "cap": "Hargeisa", "note": "It has its own government, army and money. Its eastern part is disputed too."},
}


@functools.cache
def lands():
    c = tlkit.country
    A = lambda iso, *n: tlkit.polygonal(tlkit.admin1(iso, list(n)).intersection(c(iso)))
    both = lambda g, h: tlkit.polygonal(g.intersection(h))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    P = shapely.Polygon
    som, eth, ken = c("SOM"), c("ETH"), c("KEN")
    north = colonies.somaliland()
    south = cut(som, north)
    juba = colonies.jubaland()
    east = both(A("SOM", "Bari", "Nugaal", "Mudug", "Galguduud"), south)
    oga = A("ETH", "Somali")
    haud = both(oga, P([(42.9, 8.6), (43.4, 9.9), (45, 9.9), (48.2, 8.3), (48.2, 7.7), (45.2, 7.7), (43.6, 8.2)]))
    sea = tlkit.box(42.5, 9.8, 51, 12.5).difference(tlkit.union(som, eth, c("DJI")))
    coast = both(north, max(getattr(tlkit.polygonal(sea), "geoms", [sea]), key=lambda p: p.area).buffer(0.4))
    ports = both(south, tlkit.union(*[shapely.Point(p).buffer(0.2) for p in ((44.03, 1.11), (44.77, 1.71), (45.34, 2.04), (45.79, 2.31), (46.3, 2.8))]))
    kismayo = both(south, shapely.Point(42.54, -0.36).buffer(0.17))
    der1 = both(tlkit.union(som, eth), P([(45.6, 8.0), (46.3, 8.9), (47.4, 9.4), (48.6, 9.0), (49.0, 8.2), (48.0, 7.5), (46.6, 7.3)]))
    der2 = both(tlkit.union(som, eth), P([(46.2, 7.7), (46.3, 8.8), (47.0, 9.7), (47.8, 10.3), (48.6, 10.1), (49.0, 9.2), (49.7, 8.5), (49.95, 7.9), (49.2, 7.5), (48.3, 7.0), (47.2, 6.6), (46.4, 6.9)]))
    from timelines import ethiopia
    early = both(ethiopia.lands()["e1889"], cut(eth, oga))
    return {"som": som, "north": north, "south": south, "juba": juba, "east": east, "west": cut(south, east, juba), "oga": oga, "haud": haud, "coast": coast, "ports": ports, "kismayo": kismayo, "der1": der1, "der2": der2,
            "early": early, "eth": cut(eth, oga), "alleth": eth, "ken": ken, "nfd": A("KEN", "North-Eastern"), "dji": c("DJI"), "eri": c("ERI")}


@functools.cache
def pieces():
    L = lands()
    U = tlkit.union
    clans = U(L["som"], L["oga"], L["nfd"], L["dji"])
    kenya = U(L["ken"], L["juba"])
    return cells([
        (1884.0, {"zan": U(L["ports"], L["kismayo"]), "eth": L["early"], "som": clans}),
        (1888.05, {"zan": U(L["ports"], L["kismayo"]), "br": U(L["north"], L["haud"]), "fr": L["dji"], "eth": L["early"], "som": clans}),
        (1889.15, {"zan": U(L["ports"], L["kismayo"]), "br": U(L["north"], L["haud"]), "fr": L["dji"], "itp": L["east"], "eth": L["early"], "som": clans}),
        (1893.2, {"it": L["ports"], "ob": L["kismayo"], "br": U(L["north"], L["haud"]), "fr": L["dji"], "itp": L["east"], "eth": L["early"], "som": clans}),
        (1895.5, {"it": L["ports"], "ob": kenya, "br": U(L["north"], L["haud"]), "fr": L["dji"], "itp": L["east"], "eth": L["early"], "som": clans}),
        (1897.4, {"it": L["ports"], "ob": kenya, "br": L["north"], "fr": L["dji"], "itp": L["east"], "eth": L["eth"], "oga": L["oga"], "som": clans}),
        (1899.65, {"der": L["der1"], "it": L["ports"], "ob": kenya, "br": L["north"], "fr": L["dji"], "itp": L["east"], "eth": L["eth"], "oga": L["oga"], "som": clans}),
        (1908.3, {"der": L["der1"], "it": L["west"], "ob": kenya, "br": L["north"], "fr": L["dji"], "itp": L["east"], "eth": L["eth"], "oga": L["oga"], "som": clans}),
        (1910.2, {"der": L["der2"], "it": L["west"], "ob": kenya, "br": L["coast"], "fr": L["dji"], "itp": L["east"], "eth": L["eth"], "oga": L["oga"], "som": clans}),
        (1920.13, {"it": L["west"], "ob": kenya, "br": L["north"], "fr": L["dji"], "itp": L["east"], "eth": L["eth"], "oga": L["oga"]}),
        (1925.5, {"it": U(L["west"], L["juba"]), "ob": L["ken"], "br": L["north"], "fr": L["dji"], "itp": L["east"], "eth": L["eth"], "oga": L["oga"]}),
        (1927.85, {"it": L["south"], "ob": L["ken"], "br": L["north"], "fr": L["dji"], "eth": L["eth"], "oga": L["oga"]}),
        (1936.35, {"iea": U(L["south"], L["alleth"], L["eri"]), "ob": L["ken"], "br": L["north"], "fr": L["dji"]}),
        (1940.63, {"iea": U(L["som"], L["alleth"], L["eri"]), "ob": L["ken"], "fr": L["dji"]}),
        (1941.35, {"bma": U(L["south"], L["oga"], L["eri"]), "ob": L["ken"], "br": L["north"], "fr": L["dji"], "eth": L["eth"]}),
        (1948.73, {"haud": L["haud"], "bma": U(L["south"], L["eri"]), "ob": L["ken"], "br": L["north"], "fr": L["dji"], "eth": L["alleth"]}),
        (1950.25, {"haud": L["haud"], "trust": L["south"], "ob": L["ken"], "br": L["north"], "fr": L["dji"], "eth": L["alleth"]}),
        (1955.16, {"trust": L["south"], "ob": L["ken"], "br": L["north"], "fr": L["dji"], "eth": L["alleth"]}),
        (1960.484, {"trust": L["south"], "five": L["north"], "ob": L["ken"], "fr": L["dji"], "eth": L["alleth"]}),
        (1960.498, {"so": L["som"], "ob": L["ken"], "fr": L["dji"], "eth": L["alleth"]}),
        (1963.95, {"so": L["som"], "ken": L["ken"], "fr": L["dji"], "eth": L["alleth"]}),
        (1977.487, {"so": L["som"], "ken": L["ken"], "dj": L["dji"], "eth": L["alleth"]}),
        (1977.62, {"so": L["som"], "held": L["oga"], "ken": L["ken"], "dj": L["dji"], "eth": L["eth"]}),
        (1978.2, {"so": L["som"], "ken": L["ken"], "dj": L["dji"], "eth": L["alleth"]}),
        (1991.07, {"war": L["som"], "ken": L["ken"], "dj": L["dji"], "eth": L["alleth"]}),
        (1991.38, {"sld": L["north"], "war": L["south"], "ken": L["ken"], "dj": L["dji"], "eth": L["alleth"]}),
        (2012.64, {"sld": L["north"], "so": L["south"], "ken": L["ken"], "dj": L["dji"], "eth": L["alleth"]}),
    ], HOLDERS, tol=0.02, tiny=0.004, clip="50")


V = tlkit.view
V_HORN = V(39.2, -2.2, 52.0, 13.2)
V_N = V(41.0, 6.4, 51.6, 13.2)
V_FAR = V(35.0, -3.0, 52.0, 15.5)
MOGADISHU, HARGEISA, BERBERA, TALEH, ADDIS, DJIBOUTI = (45.34, 2.04), (44.06, 9.56), (45.01, 10.44), (48.42, 9.15), (38.75, 9.02), (43.15, 11.59)
ORANGE = "#ff8a3c"
ROUTES = {
    "in": route([(45.6, 6.6), (43.6, 8.2), (42.79, 9.35)], [(1977.62, 1), (1977.7, 3)], ORANGE, "Somalia's army, 1977", kind="arrow", to=1977.95, sea=False),
    "back": route([(41.9, 9.4), (42.9, 9.35), (44.0, 8.2), (45.9, 7.4)], [(1978.05, 1), (1978.21, 4)], GREEN, "Ethiopia and the Cubans, 1978", kind="arrow", to=1978.8, sea=False),
}
STOPS = [
    stop(1888.1, "Somali clans herd camels across the Horn of Africa. From 1884 Britain signs treaties with those in the north, mostly to buy meat for its army base at Aden.", V_HORN,
         [("city", *BERBERA, "Berbera"), ("city", 45.03, 12.8, "Aden"), ("city", *DJIBOUTI, "Djibouti")]),
    stop(1893.3, "In 1889 two eastern sultans accept Italy's protection, each hoping it will help him against the other. Italy then takes over Mogadishu and the ports near it.", V(38.6, -2.2, 53.4, 14.8),
         [("crown", 48.53, 5.35, "Hobyo"), ("crown", 51.08, 11.28, "Bargal"), ("city", *MOGADISHU, "Mogadishu")]),
    stop(1897.45, "In 1897 Britain gives the inland pastures of its protectorate to Ethiopia's emperor. The Somalis who graze their animals there aren't asked. Many learn of it only in 1934.", V_HORN,
         [("treaty", 42.12, 9.31, "Harar"), ("label", 45.6, 8.35, "The Haud")]),
    stop(1899.7, "In 1899 Mohammed Abdullah Hassan, a preacher and a famous poet, calls on Somalis to drive out the foreigners. His Dervishes will fight them for 20 years.", V_N,
         [("battle", 45.53, 9.52, "Burao"), ("city", *BERBERA, "Berbera")]),
    stop(1913.65, "By 1913 Britain holds only the coast, and the Dervishes build stone forts at Taleh. In 20 years of war and hunger, about a third of the people of the British north die.", V_N,
         [("crown", *TALEH, "Taleh"), ("battle", 45.95, 9.15, "Dul Madoba"), ("city", *BERBERA, "Berbera")]),
    stop(1920.14, "In 1920 Britain sends planes to bomb the forts. Most Dervishes have never seen one, and they scatter. Hassan escapes to the Ogaden, and dies there of flu.", V_N,
         [("battle", *TALEH, "Taleh")]),
    stop(1927.9, "In 1925 Britain hands Jubaland to Italy, for its help in the First World War. Then Italy's Fascist rulers send troops against the two eastern sultans, and depose them.", V_HORN,
         [("city", 42.54, -0.36, "Kismayo"), ("battle", 48.53, 5.35, "Hobyo"), ("capital", *MOGADISHU, "Mogadishu")]),
    stop(1940.65, "In 1936 Italy conquers Ethiopia, and joins the Ogaden to its Somali colony. In August 1940 it takes British Somaliland too.", V_FAR,
         [("battle", 44.55, 10.0, "Tug Argan"), ("capital", *ADDIS, "Addis Ababa"), ("capital", *MOGADISHU, "Mogadishu")]),
    stop(1946.4, "In 1941 Britain throws Italy out. For seven years it runs nearly all the Somali lands, and suggests one Somali country. In 1948 it gives the Ogaden back to Ethiopia.", V_HORN,
         [("capital", *MOGADISHU, "Mogadishu"), ("city", *HARGEISA, "Hargeisa")]),
    stop(1950.3, "In 1950 the United Nations gives the south back to Italy, against most Somalis' wishes, but with a deadline: it must be independent in ten years.", V_HORN,
         [("capital", *MOGADISHU, "Mogadishu"), ("city", *HARGEISA, "Hargeisa")]),
    stop(1960.49, "On 26 June 1960 British Somaliland becomes independent, as the State of Somaliland. It lasts for five days.", V_HORN,
         [("star", *HARGEISA, "Hargeisa"), ("capital", *MOGADISHU, "Mogadishu")]),
    stop(1960.51, "On 1 July the south becomes independent too, and the two unite. The five points of the flag's star stand for five Somali lands. The other three are still outside.", V_HORN,
         [("capital", *MOGADISHU, "Mogadishu"), ("label", 43.6, 6.6, "Ogaden"), ("label", 40.2, 1.6, "Northern Kenya")]),
    stop(1961.5, "The two halves have different laws, and even different written languages: English and Italian. In 1961 the new constitution passes, but most voters in the north say no.", V_HORN,
         [("capital", *MOGADISHU, "Mogadishu"), ("city", *HARGEISA, "Hargeisa")]),
    stop(1969.82, "In October 1969 a general, Siad Barre, seizes power. He sends students out to teach the country to read, and jails his critics. The Soviet Union arms him.", V_HORN,
         [("star", *MOGADISHU, "Mogadishu")]),
    stop(1977.72, "In July 1977 Barre invades Ethiopia, to win the Ogaden. By September his army holds nearly all of it. But the Soviet Union changes sides, and arms Ethiopia.", V_HORN,
         [("battle", 42.79, 9.35, "Jijiga"), ("capital", *MOGADISHU, "Mogadishu")]),
    stop(1978.22, "Soviet weapons and over 12,000 Cuban soldiers turn the war. By March 1978 Somalia has lost, and huge numbers of refugees cross into it from the Ogaden.", V_HORN,
         [("battle", 42.79, 9.35, "Jijiga"), ("city", 42.12, 9.31, "Harar")]),
    stop(1988.5, "From 1987 to 1989 Barre's army kills 50,000 to 200,000 civilians of one northern clan, the Isaaq, and bombs their city to ruins. A UN inquiry later calls it genocide.", V_N,
         [("city", *HARGEISA, "Hargeisa"), ("city", 45.53, 9.52, "Burao")]),
    stop(1991.4, "In January 1991 rebels drive Barre out, and the government collapses. In May the north declares itself independent, as Somaliland, in the old British borders.", V_HORN,
         [("battle", *MOGADISHU, "Mogadishu"), ("star", *HARGEISA, "Hargeisa")]),
    stop(1992.95, "Rival warlords fight over the south, and 200,000 to 300,000 people die of hunger. In December 1992 American troops land to guard food. By 1995 all have left.", V_HORN,
         [("ship", 46.9, 0.9, ""), ("battle", *MOGADISHU, "Mogadishu"), ("city", 43.65, 3.12, "Baidoa")]),
    stop(2012.7, "Since 2012 Somalia has had a working government, still at war with a group called al-Shabaab. It counts Somaliland as its own, as nearly all countries do.", V_HORN,
         [("capital", *MOGADISHU, "Mogadishu"), ("city", *HARGEISA, "Hargeisa")]),
]
