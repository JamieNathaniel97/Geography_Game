"""Tanzania, 1884–1964 (Timelines.md priority 3, "Tanzania", kind C, 1885–1964): a story on the time machine's world map: the Sultan of Zanzibar's coast and Carl Peters's treaties (1884); the German protectorate (1885);
the line that Britain and Germany drew (1886); the coast's revolt (1888–1890); the treaty of 1890; the Hehe (1891–1898); the shortest war (1896); Maji Maji (1905–1907); the First World War (1914–1918); Tanganyika, Ruanda-Urundi
and the Kionga Triangle (1920); the groundnut scheme; independence (1961); Zanzibar's independence and revolution (1963–1964); the union (1964).

Shapes: today's countries and Tanzania's regions (Natural Earth), and tools/colonies.py for the neighbours' colonies. By hand, approximate: the Sultan's strip of coast, 16 km wide, from Cape Delgado to Kipini, and his towns in Somalia (dots); the four
districts of Peters's treaties (Usagara, Nguru, Useguha and Ukami); the Kionga Triangle, between the Rovuma and 10°40' south; and the land each army held in October 1916. German rule spread inland from the coast over years: the land that Germany claimed but didn't yet rule
is hatched, by today's regions (the coast, the caravan road to Tabora, Lake Victoria's south shore and Kilimanjaro by about 1891; the Hehe's land, the south-west and Rwanda by 1898; Burundi by 1903).

Facts from English Wikipedia, in my own words, read 2026-12-26: "German East Africa", "Carl Peters" (treaties in the autumn of 1884, in German), "German East Africa Company", "Abushiri revolt" (August 1888 to 1890; Abushiri executed on 15 December 1889), "Heligoland–Zanzibar Treaty" (1 July 1890),
"Mkwawa" (Lugalo, 17 August 1891; died 19 July 1898), "Anglo-Zanzibar War" (27 August 1896, 38 to 45 minutes), "Maji Maji Rebellion" (75,000 to 300,000 dead, mostly of hunger), "Battle of Tanga", "East African campaign (World War I)" (about 95,000 porters in British service dead by 1917; about 300,000
civilians dead of hunger), "Tabora offensive", "Paul von Lettow-Vorbeck", "Tanganyika Territory" (the mandate from 20 July 1922), "Kionga Triangle", "Tanganyika groundnut scheme" (£36 million, abandoned in 1951), "Julius Nyerere", "1960 Tanganyikan general election" (70 of 71 seats), "Tanganyika
(1961–1964)", "Sultanate of Zanzibar" (the coast of Kenya given up on 8 October 1963), "Zanzibar Revolution" (several hundred to 20,000 dead) and "Tanzania" (named on 29 October 1964).
"""
import functools

import shapely

import colonies
import tlkit
from worldstory import cells, route, stop

TITLE = "Tanzania, 1884–1964"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["TZA"]
MIN, MAX = 1884, 1965
CREDIT = "Borders: the app's world map and Natural Earth; approximate. Flags: Wikimedia Commons."
NOTE = "Borders inland are approximate until about 1900."

GER = "#6b6f78"
RED = "#c8506e"
HOLDERS = {
    "zan": {"n": "The Sultanate of Zanzibar", "short": "Zanzibar", "col": "#d9b13a", "flags": [(MIN, "zanzibar")], "years": "1856–1964", "cap": "Zanzibar", "note": "Its sultans came from Oman. They ruled the islands and the coast, and their traders went far inland."},
    "kings": {"n": "The kingdoms of Rwanda and Burundi", "short": "Rwanda and Burundi", "col": "#b0603a", "note": "Two old kingdoms, each under its own mwami, or king."},
    "deal": {"n": "Land in Carl Peters's treaties, a German protectorate from 1885", "short": "Germany", "col": GER, "flags": [(MIN, None), (1885.16, "de-bwr")], "years": "from 1885"},
    "claim": {"n": "Claimed by Germany, not yet ruled by it", "short": "Claimed by Germany", "col": GER, "hatch": True, "inner": True, "years": "from 1886", "note": "Britain agreed to the claim. The people who lived there weren't asked."},
    "revolt": {"n": "The coast, in revolt against a German company", "short": "The coast in revolt", "col": "#c9622f", "hatch": True, "inner": True, "years": "1888–1890"},
    "gea": {"n": "German East Africa", "short": "German East Africa", "col": GER, "flags": [(MIN, "de-bwr")], "years": "1885–1919", "cap": "Bagamoyo, then Dar es Salaam", "note": "Germany's largest colony, about twice the size of Germany itself."},
    "zanb": {"n": "Zanzibar, a British protectorate", "short": "Zanzibar", "col": "#d9b13a", "hatch": True, "inner": True, "flags": [(MIN, "zanzibar")], "years": "1890–1963", "cap": "Zanzibar", "note": "It kept its sultan, but Britain ran it."},
    "kstrip": {"n": "The Sultan of Zanzibar's strip of coast in Kenya", "short": "The Sultan's coast", "col": "#d9b13a", "hatch": True, "inner": True, "flags": [(MIN, "zanzibar")], "years": "until 1963", "note": "His in name, but rented and run by Britain. He gave it up two months before Kenya's independence."},
    "tang": {"n": "Tanganyika, run by Britain", "short": "Tanganyika", "col": RED, "flags": [(MIN, "uk")], "years": "1920–1961", "cap": "Dar es Salaam", "note": "Britain ran it for the League of Nations, and from 1946 for the United Nations. It was never a British colony by law."},
    "brit": {"n": "Held by British Empire troops", "short": "Held by Britain", "col": RED, "flags": [(MIN, "uk")], "years": "1916–1920"},
    "belg": {"n": "Held by Belgian troops from the Congo", "short": "Held by Belgium", "col": "#d9b53a", "flags": [(MIN, "be")], "years": "from 1916"},
    "urundi": {"n": "Ruanda-Urundi, run by Belgium", "short": "Ruanda-Urundi", "col": "#d9b53a", "flags": [(MIN, "be")], "years": "until 1962", "note": "Now Rwanda and Burundi."},
    "tan": {"n": "Tanganyika, independent", "short": "Tanganyika", "col": "#3f9f5f", "flags": [(MIN, "tanganyika")], "years": "1961–1964", "cap": "Dar es Salaam"},
    "zanf": {"n": "Zanzibar, independent under its sultan", "short": "Zanzibar", "col": "#d9b13a", "flags": [(MIN, "zanzibar-1963")], "years": "10 December 1963 – 12 January 1964", "cap": "Zanzibar"},
    "zanp": {"n": "The People's Republic of Zanzibar", "short": "Zanzibar", "col": "#d9b13a", "flags": [(MIN, None), (1964.078, "zanzibar-1964")], "years": "January – April 1964", "cap": "Zanzibar"},
    "tz": {"n": "Tanzania", "short": "Tanzania", "col": "#3f9f5f", "flags": [(MIN, "tanganyika"), (1964.5, "tz")], "years": "since 1964", "cap": "Dar es Salaam (now Dodoma)", "note": "Called the United Republic of Tanganyika and Zanzibar until October 1964."},
    "ob": {"n": "Ruled by Britain", "short": "Ruled by Britain", "col": RED, "light": True},
    "ot": {"n": "Ruled by Portugal", "short": "Ruled by Portugal", "col": "#2ea58c", "light": True},
    "oc": {"n": "The Congo, King Leopold II's until 1908, then Belgium's", "short": "The Congo", "col": "#d9b53a", "light": True, "years": "1885–1960"},
}


@functools.cache
def lands():
    c = tlkit.country
    A = lambda *n: tlkit.polygonal(tlkit.admin1("TZA", list(n)).intersection(c("TZA")))
    both = lambda g, h: tlkit.polygonal(g.intersection(h))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    tz, ke = c("TZA"), c("KEN")
    zan = A("Kaskazini-Unguja", "Zanzibar South and Central", "Zanzibar West", "Kaskazini-Pemba", "Kusini-Pemba")
    main = cut(tz, zan)
    sea = tlkit.box(38.2, -10.75, 41.6, -2.45).difference(tlkit.union(tz, ke, c("MOZ")))
    near = max(getattr(tlkit.polygonal(sea), "geoms", [sea]), key=lambda p: p.area).buffer(0.15)
    strip = both(main, near)
    ke_strip = both(ke, near)
    dots = both(c("SOM"), tlkit.union(*[shapely.Point(p).buffer(0.17) for p in ((42.54, -0.36), (44.03, 1.11), (44.77, 1.71), (45.34, 2.04))]))
    kionga = both(c("MOZ"), shapely.Polygon([(39.6, -10.667), (41, -10.667), (41, -10.2), (39.6, -10.2)]))
    four = cut(both(A("Morogoro", "Tanga", "Pwani", "Dar-Es-Salaam"), shapely.Polygon([(35, -5.75), (37.5, -5.35), (38.4, -5.15), (39.5, -5.45), (39.5, -7.0), (38.4, -7.35), (37.4, -7.75), (35, -7.75)])), strip)
    first = cut(A("Tanga", "Pwani", "Dar-Es-Salaam", "Morogoro", "Dodoma", "Singida", "Tabora", "Shinyanga", "Simiyu", "Mwanza", "Geita", "Kagera", "Kilimanjaro", "Lindi", "Mtwara"), zan)
    south = cut(both(A("Morogoro", "Lindi", "Pwani", "Mtwara"), shapely.Polygon([(35, -8.35), (36.6, -7.95), (37.6, -7.8), (39.0, -7.85), (39.15, -8.4), (38.95, -9.4), (39.1, -10.3), (38.6, -11.6), (35, -11.6)])), strip)
    west = cut(A("Kigoma", "Tabora", "Geita"), south)
    ports = tlkit.union(*[both(strip.buffer(0.02), shapely.Point(p).buffer(0.2)) for p in ((39.27, -6.82), (38.9, -6.44))])
    return {"zan": zan, "main": main, "strip": strip, "ke_strip": ke_strip, "dots": dots, "kionga": kionga, "four": four, "first": first, "south": south, "west": west, "ports": ports,
            "kings": tlkit.union(c("RWA"), c("BDI")), "rwa": c("RWA"), "bdi": c("BDI")}


@functools.cache
def pieces():
    L = lands()
    U, cut = tlkit.union, lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))

    def around(y, *own):
        """The neighbours' colonies then"""
        o = {k: tlkit.near(cut(colonies.held(who, y).buffer(0), L["main"], L["zan"], L["ke_strip"], *own), 25.5, -17, 41, 4) for k, who in (("ob", "britain"), ("ot", "portugal"), ("oc", "belgium"))}
        return {k: g for k, g in o.items() if not g.is_empty}

    kings, kio, gone = L["kings"], L["kionga"], U(L["kings"], L["kionga"])
    islands = {"zanb": L["zan"], "kstrip": L["ke_strip"]}
    all_ = U(L["main"], kings, kio)
    return cells([
        (1884.0, {"zan": U(L["zan"], L["strip"], L["ke_strip"], L["dots"], kio), "kings": kings}),
        (1884.93, {"zan": U(L["zan"], L["strip"], L["ke_strip"], L["dots"], kio), "deal": L["four"], "kings": kings}),
        (1886.83, {"zan": U(L["zan"], L["strip"], L["ke_strip"], L["dots"], kio), "deal": L["four"], "claim": cut(L["main"], L["strip"], L["four"]), "kings": kings, **around(1886.83, gone)}),
        (1888.32, {"zan": U(L["zan"], L["dots"], kio), "kstrip": L["ke_strip"], "gea": U(L["strip"], L["four"]), "claim": L["main"], "kings": kings, **around(1888.32, gone)}),
        (1888.68, {"zan": U(L["zan"], L["dots"], kio), "kstrip": L["ke_strip"], "gea": U(L["ports"], L["four"]), "revolt": L["strip"], "claim": L["main"], "kings": kings, **around(1888.75, gone)}),
        (1890.38, {"zan": U(L["zan"], L["dots"], kio), "kstrip": L["ke_strip"], "gea": U(L["strip"], L["first"]), "claim": U(L["main"], kings), **around(1890.4, gone)}),
        (1890.85, {**islands, "gea": U(L["strip"], L["first"]), "claim": U(L["main"], kings), **around(1892.0, kings)}),
        (1896.0, {**islands, "gea": U(L["strip"], L["first"], kio), "claim": U(L["main"], kings), **around(1896.5, gone)}),
        (1898.55, {**islands, "gea": U(L["main"], L["rwa"], kio), "claim": L["bdi"], **around(1899.0, gone)}),
        (1903.5, {**islands, "gea": all_, **around(1904.0, gone)}),
        (1910.44, {**islands, "gea": all_, **around(1914.85, gone)}),  # (the Congo's Lado Enclave went to Sudan)
        (1916.72, {**islands, "gea": L["south"], "belg": U(kings, L["west"]), "brit": L["main"], **around(1916.75, kings)}),
        (1917.9, {**islands, "belg": kings, "brit": L["main"], **around(1917.95, kings)}),
        (1920.03, {**islands, "urundi": kings, "tang": L["main"], **around(1920.1, kings)}),
        (1961.94, {**islands, "tan": L["main"], "urundi": kings, **around(1961.95, kings)}),
        (1962.8, {**islands, "tan": L["main"], **around(1962.9, kings)}),
        (1963.945, {"zanf": L["zan"], "tan": L["main"], **around(1963.96)}),
        (1964.03, {"zanp": L["zan"], "tan": L["main"], **around(1964.1)}),
        (1964.32, {"tz": U(L["zan"], L["main"]), **around(1964.33)}),
        (1964.82, {"tz": U(L["zan"], L["main"]), **around(1964.85)}),
    ], HOLDERS, tol=0.02, tiny=0.004, clip="50")


V = tlkit.view
V_TZ = V(28.6, -12.0, 41.6, 0.4)
V_COAST = V(35.6, -9.4, 41.4, -2.6)
V_ZAN = V(37.6, -7.6, 40.8, -4.4)
V_WAR = V(28.5, -18.6, 41.6, -1.0)
V_HEHE = V(32.4, -11.4, 40.4, -4.4)
ZANZIBAR, DAR, BAGAMOYO, TABORA = (39.19, -6.16), (39.28, -6.82), (38.9, -6.44), (32.81, -5.02)
ORANGE = "#ff8a3c"
ROUTES = {
    "peters": route([(39.17, -6.16), (38.7, -6.1), (38.0, -6.2), (37.4, -6.2), (36.99, -6.83), (37.65, -6.82), (38.9, -6.44)], [(1884.85, 1), (1884.92, 7)], ORANGE, "Carl Peters, late 1884", kind="arrow", slim=True, dot=True, sea=False),
    "lettow": route([(37.34, -3.35), (36.5, -5.0), (37.66, -6.9), (38.2, -8.0), (39.1, -10.3), (38.5, -11.4), (37.5, -13.3), (37.0, -17.5), (36.8, -15.2), (35.9, -11.6), (35.65, -10.68), (33.0, -9.3), (31.18, -10.21), (31.37, -8.9)],
                    [(1916.2, 1), (1916.7, 4), (1917.8, 5), (1917.9, 6), (1918.5, 8), (1918.74, 11), (1918.88, 14)], ORANGE, "The German army's march, 1916–1918", kind="arrow", slim=True, dot=True, sea=False),
}
STOPS = [
    stop(1884.93, "The Sultan of Zanzibar rules the coast, rich from ivory, cloves and slaves. In late 1884 a German, Carl Peters, gets chiefs inland to sign papers in German, which they can't read.", V_COAST,
         [("capital", *ZANZIBAR, "Zanzibar")]),
    stop(1885.6, "The papers say they give up their land. In 1885 Germany declares it a protectorate. The Sultan protests, so five German warships aim their guns at his palace.", V_ZAN,
         [("capital", *ZANZIBAR, "Zanzibar"), ("ship", 39.02, -5.98, "German warships")]),
    stop(1886.84, "In 1886 Britain and Germany draw a line on the map, from the sea to Lake Victoria, and share out the land. The Sultan keeps his islands and a strip of coast 16 km wide.", V_TZ,
         [("capital", *ZANZIBAR, "Zanzibar"), ("label", 37.35, -3.07, "Kilimanjaro")]),
    stop(1888.75, "In 1888 a German company rents the coast from the Sultan, and its towns rise up. It keeps only Dar es Salaam and Bagamoyo, until troops from Germany crush the revolt.", V_COAST,
         [("city", *DAR, "Dar es Salaam"), ("city", *BAGAMOYO, "Bagamoyo"), ("battle", 38.97, -5.43, "Pangani"), ("battle", 39.51, -8.75, "Kilwa")]),
    stop(1890.86, "In 1890 Britain and Germany make a deal. Germany buys the coast from the Sultan, and Britain takes charge of Zanzibar.", V_TZ,
         [("treaty", *ZANZIBAR, "Zanzibar"), ("city", *DAR, "Dar es Salaam")]),
    stop(1890.87, "As part of the deal, Britain also gives Germany Heligoland, a small island in the North Sea.", V(-4, 50, 16, 59), [("star", 7.89, 54.18, "Heligoland")]),
    stop(1891.64, "Much of the inland is German only on paper. In 1891 the Hehe, led by Mkwawa, wipe out a German column. He fights on until 1898, and shoots himself to avoid capture.", V_HEHE,
         [("battle", 35.75, -7.75, "Lugalo"), ("city", *DAR, "Dar es Salaam")]),
    stop(1896.66, "In August 1896 a new sultan moves into the palace without Britain's leave. British warships shell it. He flees, and the war is over in about 40 minutes: the shortest known.", V_ZAN,
         [("battle", *ZANZIBAR, "Zanzibar")]),
    stop(1905.8, "Germany makes villages grow cotton. In 1905 the south rises: a healer says his holy water, maji, stops bullets. The Germans burn crops, and 75,000 to 300,000 people die.", V_HEHE,
         [("battle", 38.75, -8.55, "Matumbi hills"), ("battle", 36.68, -8.68, "Mahenge"), ("battle", 35.65, -10.68, "Songea")]),
    stop(1914.85, "In the First World War British and Indian troops land at Tanga, in November 1914. A far smaller German force beats them, helped by swarms of angry bees.", V_COAST,
         [("battle", 39.1, -5.07, "Tanga"), ("city", *DAR, "Dar es Salaam")]),
    stop(1916.78, "In 1916 Britain's armies and Belgium's drive the Germans into the south-east. All sides force Africans to carry their loads. About 95,000 of Britain's porters die.", V_TZ,
         [("battle", *TABORA, "Tabora"), ("city", *DAR, "Dar es Salaam")]),
    stop(1918.9, "The Germans, whose soldiers are mostly African, slip away into Mozambique in 1917. They give up two weeks after the war ends. Famine kills some 300,000 people here.", V_WAR,
         [("whiteflag", 31.37, -8.84, "Abercorn (Mbala)")]),
    stop(1920.04, "In 1920 Germany's colony is shared out. Britain gets most of it, and names it Tanganyika. Belgium gets Ruanda and Urundi, and Portugal a small triangle in the south.", V_TZ,
         [("capital", *DAR, "Dar es Salaam"), ("label", 40.3, -10.95, "Kionga")]),
    stop(1948.0, "After the Second World War Britain spends £36 million on growing peanuts here, for cooking oil. Old tanks clear the bush, but drought ruins the crop. In 1951 it gives up.", V_TZ,
         [("star", 36.42, -6.2, "Kongwa"), ("capital", *DAR, "Dar es Salaam")]),
    stop(1960.66, "In 1954 a teacher, Julius Nyerere, helps to found a party that wants independence without violence. In the election of 1960 it wins 70 of the 71 seats.", V_TZ,
         [("star", *DAR, "Dar es Salaam"), ("city", 34.07, -1.77, "Butiama")]),
    stop(1961.95, "On 9 December 1961 Tanganyika becomes independent. Nyerere is its first prime minister. A year later it's a republic, and he is president until 1985.", V_TZ,
         [("capital", *DAR, "Dar es Salaam")]),
    stop(1963.95, "On 10 December 1963 Zanzibar too becomes independent, under its sultan. Its Arab minority keeps most of the power, though most of its people are African.", V_ZAN,
         [("crown", *ZANZIBAR, "Zanzibar")]),
    stop(1964.09, "A month later African rebels overthrow the sultan. Many Arabs and South Asians are killed: hundreds, or up to 20,000, as nobody knows. Thousands more flee.", V_ZAN,
         [("battle", *ZANZIBAR, "Zanzibar")]),
    stop(1964.85, "On 26 April 1964 Tanganyika and Zanzibar unite. In October the new country gets a name made from both: Tanzania. Zanzibar still has its own president.", V_TZ,
         [("capital", *DAR, "Dar es Salaam"), ("star", *ZANZIBAR, "Zanzibar")]),
]
