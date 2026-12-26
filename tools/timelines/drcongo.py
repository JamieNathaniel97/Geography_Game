"""DR Congo, 1885–2019 (Timelines.md priority 3, "DR Congo", kind C, 1885–2015; how its provinces formed is tools/timelines/cd.py): a story on the time machine's world map. Leopold II's own state (1885); Tippu Tip's land in the east and Msiri's kingdom in the south, and how each fell (1891–1894); the rubber terror; the Belgian Congo (1908); the First World
War; Simon Kimbangu (1921); uranium (1945); independence, Katanga, South Kasai and Lumumba's murder (1960–1963); the Simbas (1964); Mobutu's Zaire; the two Congo wars (1996–2003); and the peaceful handover of 2019.

Shapes: today's countries and Natural Earth's provinces. By hand, approximate: the banks of the river where Leopold's men had posts in 1885; what they held at the end of 1891; the lands of Tippu Tip's traders and of Msiri; the Lado Enclave, leased by Britain to Leopold for his lifetime (held 1897–1910); South Kasai (its borders kept changing; it claimed far more than it
held); the land of Lumumba's followers in January 1961 (Orientale, Kivu, the Sankuru, and northern Katanga as far as Manono); what the Simbas held in August 1964 (about half of the country, by the articles' account, and their rising in Kwilu); the 800 by 100 km that Kabila's side held at the end of 1996; and the front line of December 2000 (north of Mbandaka, Ikela, Lusambo, short of Mbuji-Mayi and Kabinda, Pweto), with
the line between the rebels backed by Rwanda and by Uganda. The other colonies come from tools/colonies.py.

Facts from English Wikipedia, in my own words, read 2026-12-26: "Congo Free State" (his own property; he never went there; the war in the east from late 1892 to January 1894; the freed people put in the army or to work), "Berlin Conference" (no African state invited; Zanzibar's request refused), "Tippu Tip" (governor from 24 February 1887), "Stairs Expedition to Katanga" and "Msiri" (killed on 20 December 1891),
"Atrocities in the Congo Free State" (1.2 to 10 million people fewer; disease the main direct cause, made worse by the rest; whether it was genocide is disputed), "Belgian Congo" (from 15 November 1908; Tabora taken on 19 September 1916; 260,000 bearers; no Congolese officer before the end of the 1950s; Shinkolobwe's uranium), "Lado Enclave", "Simon Kimbangu" (sentenced on 3 October 1921; died in prison 12 October 1951), "Kimbanguism" (about 6 million believers),
"Congo Crisis", "State of Katanga", "South Kasai", "Free Republic of the Congo", "Assassination of Patrice Lumumba" (17 January 1961, with Belgian officers there), "Simba rebellion" and "Operation Dragon Rouge" (24 November 1964), "Mobutu Sese Seko" (his wealth put at 50 million to 5 billion dollars), "First Congo War", "Second Congo War" (5.4 million dead by April 2007, says the International Rescue Committee; about 860,000, says the Human Security Report Project),
"Rally for Congolese Democracy", "Movement for the Liberation of the Congo", "Democratic Republic of the Congo" (over 120 armed groups), "Félix Tshisekedi" (24 January 2019) and "Flag of the Democratic Republic of the Congo".
"""
import functools

import shapely

import colonies
import tlkit
from worldstory import cells, route, stop

TITLE = "DR Congo, 1885–2019"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["COD"]
MIN, MAX = 1885, 2020
CREDIT = "Borders: the app's world map, Natural Earth and Cliopatria (CC BY 4.0); approximate. Flags: Wikimedia Commons."
NOTE = "What each side held inside the Congo is approximate."

ORANGE, YELLOW, GREEN, RED, VIOLET = "#c9742e", "#d9b53a", "#3f9f5f", "#c0423a", "#8a5fc0"
HOLDERS = {
    "leo": {"n": "The Congo Free State, King Leopold II's own", "short": "Leopold's Congo", "col": ORANGE, "flags": [(MIN, "cfs")], "years": "1885–1908", "cap": "Boma", "note": "It belonged to the king himself, not to Belgium. He never went there. Britain lent him the Lado Enclave, in the north-east, for his lifetime."},
    "claim": {"n": "Claimed by King Leopold, not held", "short": "Claimed by Leopold", "col": ORANGE, "hatch": True, "inner": True, "years": "until about 1894", "note": "Many different peoples and kings. In places they kept his men out for years more."},
    "swa": {"n": "Ruled by Tippu Tip and other traders from Zanzibar", "short": "Traders from Zanzibar", "col": VIOLET, "years": "until 1894", "cap": "Kasongo", "note": "They bought and seized ivory and people, and led armies of thousands."},
    "yeke": {"n": "Msiri's kingdom, of the Yeke", "short": "Msiri's kingdom", "col": "#4f8fd0", "years": "about 1856–1891", "cap": "Bunkeya", "note": "It traded in copper, ivory and enslaved people."},
    "bel": {"n": "Ruled by Belgium", "short": "Ruled by Belgium", "col": YELLOW, "flags": [(MIN, "be")], "years": "1908–1960", "cap": "Boma, then Léopoldville (Kinshasa)", "note": "Rwanda and Burundi, taken from Germany in 1916, were Belgium's until 1962."},
    "congo": {"n": "The Congo", "short": "The Congo", "col": GREEN, "flags": [(MIN, "cd-1960"), (1963.4, "cd-1963"), (1966.5, "cd-1966"), (1971.82, "zaire"), (1997.38, "cd-1997"), (2006.13, "cd")], "years": "independent since 1960", "cap": "Kinshasa (Léopoldville until 1966)", "note": "Called Zaire from 1971 to 1997. The Democratic Republic of the Congo, or DR Congo, is its name today."},
    "kat": {"n": "The State of Katanga", "short": "Katanga", "col": "#d99a3a", "flags": [(MIN, "katanga")], "years": "1960–1963", "cap": "Élisabethville (Lubumbashi)", "note": "No country recognised it."},
    "kas": {"n": "South Kasai", "short": "South Kasai", "col": VIOLET, "flags": [(MIN, "south-kasai")], "years": "1960–1962", "cap": "Bakwanga (Mbuji-Mayi)", "note": "Its borders kept changing. The army and the UN's soldiers could still cross it."},
    "sta": {"n": "Held by Lumumba's followers", "short": "Lumumba's followers", "col": RED, "years": "from November 1960", "cap": "Stanleyville (Kisangani)", "note": "The Soviet Union, China and others recognised them as the Congo's government."},
    "sim": {"n": "Held by the Simba and Kwilu rebels", "short": "The Simbas", "col": RED, "years": "1964–1965", "cap": "Stanleyville (Kisangani)"},
    "kab": {"n": "Held by Kabila's rebels, Rwanda and Uganda", "short": "Kabila's side", "col": RED, "years": "from October 1996"},
    "rw": {"n": "Held by rebels backed by Rwanda, and Rwanda's army", "short": "Backed by Rwanda", "col": RED, "years": "1998–2003", "cap": "Goma", "note": "The Rally for Congolese Democracy (RCD)."},
    "ug": {"n": "Held by rebels backed by Uganda, and Uganda's army", "short": "Backed by Uganda", "col": VIOLET, "years": "1998–2003", "cap": "Gbadolite", "note": "Mainly the Movement for the Liberation of the Congo (MLC)."},
    "rwa": {"n": "Rwanda", "short": "Rwanda", "col": RED, "light": True},
    "uga": {"n": "Uganda", "short": "Uganda", "col": VIOLET, "light": True},
    "ally": {"n": "Fighting for the Congo's government", "short": "The government's allies", "col": GREEN, "light": True, "years": "1998–2002", "note": "Angola, Namibia and Zimbabwe sent soldiers, and for a while Chad."},
    "of": {"n": "Ruled by France", "short": "Ruled by France", "col": "#4d6fc4", "light": True},
    "ob": {"n": "Ruled by Britain", "short": "Ruled by Britain", "col": "#c8506e", "light": True},
    "op": {"n": "Ruled by Portugal", "short": "Ruled by Portugal", "col": "#2ea58c", "light": True},
    "og": {"n": "Ruled by Germany", "short": "Ruled by Germany", "col": "#6b6f78", "light": True},
}

BOMA, LEO, FALLS, MBANDAKA = (13.05, -5.85), (15.31, -4.32), (25.19, 0.52), (18.27, 0.05)
KASONGO, BUNKEYA, LUBUMBASHI, BAKWANGA = (26.6, -4.45), (26.97, -10.4), (27.48, -11.66), (23.6, -6.15)
GOMA, BUKAVU, MANONO, KIGALI, TABORA = (29.22, -1.68), (28.86, -2.5), (27.42, -7.3), (30.06, -1.94), (32.8, -5.02)


@functools.cache
def lands():
    c = tlkit.country
    P = shapely.Polygon
    both = lambda g, h: tlkit.polygonal(g.intersection(h))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    soft = lambda g, r: g.buffer(-r).buffer(2 * r).buffer(-r)  # (rounds a hand-drawn line's corners)
    cd = c("COD")
    # (Natural Earth's provinces are those of before 2015; not the Congo's own map, whose shapes have a share-alike licence)
    at = {k: tlkit.polygonal(g) for k, g in tlkit.split(cd, {n: tlkit.admin1("COD", [n]) for n in tlkit.admin1_names("COD")}, reach=0.15).items() if k}
    prov = lambda *n: tlkit.union(*[at[k] for k in n])
    # until 1894
    river = both(cd, shapely.LineString(tlkit.river10("Congo", 11, -7, 25.3, 3)).buffer(0.32))
    swahili = both(cd, soft(P([(24.35, 0.95), (25.0, 1.55), (26.3, 1.95), (27.6, 1.8), (28.9, 1.2), (29.1, 0.2), (28.6, -1.0), (28.6, -2.0), (28.95, -2.6), (29.6, -3.3), (30.2, -5.0), (30.0, -6.0), (28.7, -6.45), (27.0, -6.55), (26.0, -6.3), (25.6, -5.5), (24.9, -4.7), (24.6, -3.5), (24.9, -2.4), (24.6, -1.2), (24.1, -0.2)]), 0.25))
    yeke = both(cd, soft(P([(25.0, -8.7), (26.6, -8.2), (28.2, -8.4), (29.2, -8.9), (29.2, -11.6), (30.0, -12.2), (30.0, -13.8), (27.5, -13.0), (25.8, -12.3), (24.7, -11.6), (24.3, -10.3)]), 0.25))
    west91 = both(cd, soft(P([(11.5, -6.4), (11.5, -3.9), (15.0, -3.0), (16.0, 1.0), (17.5, 6.0), (26.9, 6.0), (27.2, 3.9), (26.5, 2.4), (24.8, 1.9), (24.1, 0.9), (23.9, -0.5), (24.5, -2.0), (24.2, -3.3), (24.3, -4.6), (24.9, -5.3), (24.2, -6.6), (22.6, -7.2), (20.6, -6.9), (19.2, -6.0), (17.5, -5.7), (16.5, -6.3)]), 0.25))
    nile = tlkit.river10("Mountain Nile", 29, 3.5, 33, 5.5) + tlkit.river10("Albert Nile", 29, 2.3, 33, 3.7)
    lado = both(tlkit.union(c("SSD"), c("UGA")), P([(26.5, 5.5), *nile, (31.3, 2.15), (30.9, 2.0), (26.5, 3.0)]).buffer(0))
    # 1916: as in tools/timelines/tanzania.py
    A = lambda *n: tlkit.polygonal(tlkit.admin1("TZA", list(n)).intersection(c("TZA")))
    kings = tlkit.union(c("RWA"), c("BDI"))
    tz16 = A("Kigoma", "Tabora", "Geita")
    # 1960-1964
    katanga = prov("Katanga")
    kasai = both(cut(cd, katanga), soft(P([(23.0, -5.55), (23.8, -5.5), (24.2, -5.75), (24.3, -6.5), (24.35, -7.3), (23.75, -7.45), (23.1, -7.1), (22.85, -6.3)]), 0.2))
    sankuru = both(prov("Kasaï-Oriental"), soft(P([(21.5, -1.0), (26.5, -1.0), (26.5, -4.9), (25.0, -5.05), (24.0, -5.1), (23.4, -5.2), (22.8, -5.05), (21.5, -5.0)]), 0.2))
    manono = both(katanga, soft(P([(25.2, -4.0), (30.0, -4.0), (30.0, -5.2), (28.75, -5.35), (28.55, -6.4), (28.0, -7.3), (27.4, -7.6), (26.6, -7.35), (26.2, -6.5), (25.6, -5.9)]), 0.2))
    simba = cut(tlkit.union(prov("Orientale", "Maniema", "Nord-Kivu", "Sud-Kivu"), sankuru, both(katanga, soft(P([(25.4, -4), (31, -4), (31, -8.0), (29.6, -7.9), (28.2, -7.0), (26.9, -6.9), (25.8, -6.2)]), 0.2)), both(prov("Équateur"), soft(P([(21.0, 3.4), (25, 3.4), (25, -3), (22.2, -2.9), (21.2, -1.9), (20.4, -0.8), (20.3, 0.3), (20.8, 1.3)]), 0.2))),
                tlkit.union(shapely.Point(BUKAVU).buffer(0.45), shapely.Point(GOMA).buffer(0.45)))
    kwilu = both(cd, soft(P([(19.1, -4.75), (19.7, -4.5), (20.15, -4.9), (20.0, -5.8), (19.4, -6.25), (18.95, -5.8)]), 0.2))
    # 1996-2000
    strip = both(cd, soft(P([(29.6, 2.4), (32, 2.6), (32, -5), (28.0, -4.6), (27.9, -3.3), (27.9, -1.2), (28.6, -0.2), (29.2, 0.9)]), 0.25))
    front = [(17.0, 0.95), (18.0, 0.8), (19.2, 0.45), (20.6, 0.3), (21.9, -0.1), (22.9, -0.75), (23.75, -1.5), (23.0, -2.4), (22.35, -3.3), (22.75, -4.4), (23.5, -5.3), (24.3, -5.55), (24.95, -5.95), (25.35, -6.7), (26.3, -7.3), (27.0, -8.0), (28.0, -8.45), (28.8, -8.75), (29.6, -8.75)]
    rebel = both(cd, soft(P(front + [(32, -8.75), (32, 7), (16, 7), (16, 0.95)]), 0.15))
    uganda = both(rebel, soft(P([(15.5, 0), (22.9, -0.75), (23.9, -0.35), (24.45, 0.35), (24.75, 1.0), (25.7, 1.25), (26.9, 0.75), (27.9, 0.15), (28.8, -0.55), (29.3, -0.75), (30.5, -0.55), (32, 0), (32, 7), (15.5, 7)]), 0.15))
    return {"cd": cd, "river": river, "swa": swahili, "yeke": yeke, "west91": west91, "lado": lado, "kings": kings, "tz16": tz16, "katanga": katanga, "kasai": kasai, "sta": tlkit.union(prov("Orientale", "Maniema", "Nord-Kivu", "Sud-Kivu"), sankuru, manono),
            "sim": tlkit.union(simba, kwilu), "strip": strip, "rw": cut(rebel, uganda), "ug": uganda}


@functools.cache
def pieces():
    L = lands()
    U, c = tlkit.union, tlkit.country
    box = tlkit.box(4, -23, 41, 13)
    both = lambda g, h: tlkit.polygonal(g.intersection(h))
    cut = lambda g, *q: tlkit.polygonal(g.difference(U(*q)))
    cd = L["cd"]

    def around(y, *own):
        mine = U(cd, *own)
        o = {k: both(cut(colonies.held(who, y).buffer(0), mine), box) for k, who in (("of", "france"), ("ob", "britain"), ("op", "portugal"), ("og", "germany"))}
        return {k: g for k, g in o.items() if not g.is_empty}

    war = {"rwa": c("RWA"), "uga": c("UGA")}
    return cells([
        (1885.0, {"leo": L["river"], "swa": L["swa"], "yeke": L["yeke"], "claim": cd, **around(1885.6)}),
        (1886.6, {"swa": L["swa"], "leo": L["river"], "yeke": L["yeke"], "claim": cd, **around(1887.2)}),
        (1891.96, {"swa": L["swa"], "leo": U(L["river"], L["west91"], L["yeke"]), "claim": cd, **around(1892.0)}),
        (1894.05, {"leo": cd, **around(1894.1)}),
        (1897.13, {"leo": U(cd, L["lado"]), **around(1899.0, L["lado"])}),
        (1908.87, {"bel": U(cd, L["lado"]), **around(1909.0, L["lado"])}),
        (1910.45, {"bel": cd, **around(1911.9)}),
        (1916.4, {"bel": U(cd, L["kings"], L["tz16"]), **around(1916.72, L["kings"], L["tz16"])}),
        (1920.0, {"bel": U(cd, L["kings"]), **around(1921.8, L["kings"])}),
        (1945.0, {"bel": U(cd, L["kings"]), **around(1945.6, L["kings"])}),
        (1960.495, {"congo": cd, "bel": L["kings"], **around(1960.5, L["kings"])}),
        (1960.53, {"kas": L["kasai"], "kat": L["katanga"], "congo": cd, "bel": L["kings"], **around(1960.62, L["kings"])}),
        (1960.9, {"kas": L["kasai"], "sta": L["sta"], "kat": L["katanga"], "congo": cd, "bel": L["kings"], **around(1961.05, L["kings"])}),
        (1963.04, {"congo": cd, **around(1963.05)}),
        (1964.5, {"sim": L["sim"], "congo": cd, **around(1964.62)}),
        (1965.6, {"congo": cd, **around(1971.85)}),
        (1975.9, {"congo": cd}),
        (1996.8, {"kab": L["strip"], "congo": cd, **war}),
        (1997.38, {"congo": cd, **war}),
        (1998.6, {"rw": L["rw"], "ug": L["ug"], "congo": cd, "ally": U(c("AGO"), c("ZWE"), c("NAM")), **war}),
        (2003.46, {"congo": cd}),
    ], HOLDERS, tol=0.03, tiny=0.01, clip="50")


V = tlkit.view
V_ALL = V(11.2, -13.9, 31.8, 6.0)
V_EAST = V(20.5, -9.5, 32.5, 4.0)
V_SOUTH = V(19.5, -14.2, 32.5, -2.0)
V_16 = V(14.0, -13.5, 37.0, 5.0)
V_WAR = V(10.5, -19.5, 35.0, 6.0)
ROUTES = {
    "tabora": route([(29.1, -1.55), (30.06, -1.94), (30.7, -3.1), (31.6, -4.3), (32.6, -4.95)], [(1916.28, 1), (1916.35, 2), (1916.7, 5)], "#ff8a3c", "The Congo's army, 1916", kind="arrow", to=1917.5, sea=False),
    "kabila": route([(29.0, -2.2), (27.6, -2.5), (25.92, -2.95), (24.9, -5.0), (23.7, -6.05), (22.4, -5.9), (18.8, -5.05), (17.0, -4.8), (15.5, -4.35)], [(1996.85, 1), (1997.17, 3), (1997.26, 5), (1997.28, 6), (1997.33, 7), (1997.375, 9)], "#ff8a3c", "Kabila's rebels, 1996–1997", kind="arrow", to=1998.4, sea=False),
    "south": route([(29.1, -3.6), (29.15, -5.9), (28.7, -8.2), (28.6, -9.6), (27.6, -11.5)], [(1996.9, 1), (1997.1, 2), (1997.24, 4), (1997.27, 5)], "#ff8a3c", "", kind="arrow", to=1998.4, sea=False),
}
STOPS = [
    stop(1885.6, "In 1885 the powers of Europe let King Leopold II of Belgium have the Congo, as his own. No African ruler is asked. So far his men have only a few posts along the river.", V_ALL,
         [("capital", *BOMA, "Boma"), ("city", *LEO, "Léopoldville"), ("city", *MBANDAKA, "Équateur"), ("city", *FALLS, "Stanley Falls")]),
    stop(1887.2, "In the east Tippu Tip rules, a trader from Zanzibar who deals in ivory and enslaved people. In 1887 Leopold makes him his governor, to keep the peace.", V_EAST,
         [("crown", *KASONGO, "Kasongo"), ("city", *FALLS, "Stanley Falls"), ("city", 29.68, -4.92, "Ujiji")]),
    stop(1891.97, "In the south Msiri is king of the Yeke, rich in copper. He won't sign his land away. In December 1891 Leopold's men shoot him dead, and put his head on a pole.", V_SOUTH,
         [("battle", *BUNKEYA, "Bunkeya"), ("city", 23.44, -4.97, "Lusambo")]),
    stop(1894.1, "In 1892 Leopold's army attacks the eastern traders, and by 1894 it has won. He says it's to end slavery, but many of those it frees must fight or work for him.", V_ALL,
         [("battle", *KASONGO, "Kasongo"), ("battle", *FALLS, "Stanley Falls")]),
    stop(1899.0, "Bicycles and cars need rubber. Leopold's soldiers hold wives hostage until the men bring enough. They cut a hand off each person they kill, to account for the bullets.", V_ALL,
         [("city", *MBANDAKA, "Coquilhatville"), ("capital", *BOMA, "Boma")]),
    stop(1904.2, "Missionaries' photographs and a British report shock the world. Disease, hunger and killing have cut the number of people, by between 1.2 and 10 million.", V_ALL,
         [("city", *MBANDAKA, "Coquilhatville"), ("capital", *BOMA, "Boma")]),
    stop(1908.9, "In November 1908 Belgium takes the Congo from its king. The terror over rubber ends, but people still have to work: carrying loads, building roads, growing cotton.", V_ALL,
         [("capital", *BOMA, "Boma"), ("city", *LEO, "Léopoldville")]),
    stop(1916.75, "In the First World War the Congo's soldiers take Rwanda, Burundi and Tabora from Germany. Some 260,000 people carry their loads. Belgium keeps Rwanda and Burundi.", V_16,
         [("battle", *TABORA, "Tabora"), ("city", *KIGALI, "Kigali")]),
    stop(1921.8, "In 1921 crowds come to Simon Kimbangu, who people say can heal the sick. The Belgians fear a revolt, and lock him up until he dies, 30 years later. His church lives on.", V_ALL,
         [("star", 14.97, -4.98, "Nkamba"), ("city", *LUBUMBASHI, "Élisabethville")]),
    stop(1945.6, "Katanga's copper makes Belgian companies rich, and its uranium is in the atomic bombs of 1945. No Congolese may be an army officer, or run an office.", V_ALL,
         [("radiation", 26.55, -11.05, "Shinkolobwe"), ("capital", *LEO, "Léopoldville")]),
    stop(1960.5, "On 30 June 1960 the Congo is independent, with Patrice Lumumba as prime minister. Belgium has trained hardly anyone to run it. Within days the army mutinies.", V_ALL,
         [("capital", *LEO, "Léopoldville")]),
    stop(1960.65, "In July Katanga breaks away, with most of the copper, and in August South Kasai, with its diamonds. Belgium helps them both. The United Nations sends soldiers.", V_ALL,
         [("star", *LUBUMBASHI, "Élisabethville"), ("star", *BAKWANGA, "Bakwanga"), ("capital", *LEO, "Léopoldville")]),
    stop(1961.05, "Lumumba asks the Soviet Union for help, and army chief Mobutu has him arrested. In January 1961 he's shot in Katanga, with Belgians there. His followers hold the north-east.", V_ALL,
         [("star", *FALLS, "Stanleyville"), ("city", *LUBUMBASHI, "Élisabethville"), ("capital", *LEO, "Léopoldville")]),
    stop(1963.05, "In 1961 the UN's head, Dag Hammarskjöld, dies in a plane crash on his way to talks with Katanga. In January 1963 the UN's soldiers end its breakaway.", V_ALL,
         [("flag", *LUBUMBASHI, "Élisabethville"), ("capital", *LEO, "Léopoldville")]),
    stop(1964.62, "In 1964 rebels called Simbas, \"lions\", take half the country. In November Belgian soldiers drop from American planes to free their hostages. Tens of thousands of people die.", V_ALL,
         [("battle", *FALLS, "Stanleyville"), ("capital", *LEO, "Léopoldville"), ("battle", *BUKAVU, "Bukavu")]),
    stop(1971.85, "General Mobutu takes power in 1965, and in 1971 renames the country Zaire. He makes people drop their European names. He grows very rich, and they stay poor.", V_ALL,
         [("capital", *LEO, "Kinshasa"), ("city", 21.0, 4.28, "Gbadolite")]),
    stop(1996.95, "Over a million people fled here from Rwanda in 1994, among them killers from its genocide. In 1996 Rwanda's army comes after them, with Uganda's and with Congolese rebels.", V_EAST,
         [("battle", *GOMA, "Goma"), ("battle", *BUKAVU, "Bukavu")]),
    stop(1997.4, "In May 1997 the rebels' leader, Laurent Kabila, takes Kinshasa. Mobutu flees, and Zaire is the DR Congo again. On the way tens of thousands of refugees have been killed.", V_ALL,
         [("flag", *LEO, "Kinshasa"), ("city", *FALLS, "Kisangani"), ("city", *LUBUMBASHI, "Lubumbashi")]),
    stop(2000.95, "In 1998 Kabila tells Rwanda's and Uganda's armies to leave. They turn on him, and back new rebels. Angola, Namibia and Zimbabwe save him. The country is split in three.", V_WAR,
         [("capital", *LEO, "Kinshasa"), ("city", *GOMA, "Goma"), ("city", 21.0, 4.28, "Gbadolite"), ("battle", *FALLS, "Kisangani")]),
    stop(2003.5, "By June 2003 the foreign armies have left, and the rebels join the government. The war and what followed cost 860,000 to 5.4 million lives, most by disease and hunger.", V_ALL,
         [("capital", *LEO, "Kinshasa"), ("city", *GOMA, "Goma")]),
    stop(2019.07, "In 2006 the Congo has its first free election since 1960, and in 2019 its first peaceful change of president. In the east, over 100 armed groups still fight.", V_ALL,
         [("capital", *LEO, "Kinshasa"), ("city", *GOMA, "Goma"), ("city", *LUBUMBASHI, "Lubumbashi")]),
]
