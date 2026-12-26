"""Czechoslovakia, 1918–1993 (Timelines.md priority 3, "Czechia and Slovakia", kind C): a story on the time machine's world map: Czechs under
Austria and Slovaks under Hungary; the Legion on the Trans-Siberian Railway (1918); independence; the borders of 1920; Munich and the First
Vienna Award (1938); broken up (March 1939); the Holocaust; Lidice (1942); the Slovak National Uprising (1944); freed in 1945, without
Subcarpathia; the Germans driven out; the Communists' coup (1948); the Prague Spring and the invasion (1968); the Velvet Revolution (1989);
the split (1993).

Shapes: today's Czech Republic, Slovakia and Transcarpathia (the app's world map); Germany and Poland, and the lines of 1938 and 1939 (the Protectorate's
border, the land Poland took near Teschen, the First Vienna Award and the strip of eastern Slovakia), from tools/interwar.py, by hand from the towns on either
side; the lands Germany occupied, and Hungary's gains in Romania and Yugoslavia, from Cliopatria. Not shown: 226 km² of northern Slovakia (Polish from 1938 to 1939), Petržalka and Devín (German from 1938 to 1945), and the three villages south of the Danube that
Slovakia got in 1947.

Facts from English Wikipedia, in my own words: "Origins of Czechoslovakia", "Czechoslovak Legion" (over 100,000 in all; by the start of September 1918 it held
the whole length of the Trans-Siberian Railway, which "impressed Allied statesmen"), "Martin Declaration" (30 October 1918), "First Czechoslovak Republic" (the only
working democracy in central Europe after 1933), "Sudeten Germans" (13.6 million people in 1921, 23.4% of them Germans), "Spa Conference of 1920" (Teschen divided on 28 July
1920), "Munich Agreement" (30 September 1938; 38% of the Czech lands), "Second Czechoslovak Republic" (906 km² to Poland; 11,882 km² to Hungary), "First Vienna Award" (2 November
1938), "Slovak Republic (1939–1945)" (declared on 14 March 1939, after Hitler had told Tiso the alternative), "Protectorate of Bohemia and Moravia", "Hungarian invasion of
Carpatho-Ukraine", "The Holocaust in Bohemia and Moravia" (about 80,000 murdered), "Theresienstadt Ghetto" (about 33,000 died there; more than 88,000 were deported from it), "The Holocaust in Slovakia" (58,000
deported in 1942, of whom a few hundred survived; 69,000 of 89,000 murdered in all), "Carpathian Ruthenia" (its Jews taken to Auschwitz in May and June 1944), "Assassination of Reinhard Heydrich", "Lidice massacre" (10 June 1942: 173 men and boys shot; 82
children gassed), "Slovak National Uprising" (29 August to 28 October 1944), "Prague uprising", "Expulsion of Germans from Czechoslovakia" (over three million; a joint Czech and German commission of historians: 15,000 deaths, up to 30,000 with
those not reported), "1948 Czechoslovak coup d'état", "Prague Spring", "Warsaw Pact invasion of Czechoslovakia" (about 250,000 soldiers at first; 137 killed; Romania and Albania took no part, and East Germany's army was
held back at the border), "Velvet Revolution", "Václav Havel" and "Dissolution of Czechoslovakia", all read 2026-12-26.
"""
import functools

import interwar
import tlkit
from timelines import austriahungary
from timelines.balticstates import USSR
from timelines.coldwar import _of
from worldstory import cells, route, states, stop

TITLE = "Czechoslovakia, 1918–1993"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["CZE", "SVK"]
MIN, MAX = 1918, 1994
CREDIT = "Borders: the app's world map and Cliopatria (CC BY 4.0); approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

HOLDERS = {
    "cs": {"n": "Czechoslovakia", "short": "Czechoslovakia", "col": "#4c7cc2", "flags": [(1920.25, "cz")], "years": "1918–1939, 1945–1992", "cap": "Prague",
           "note": "A democracy until 1938, and a one-party Communist state from 1948 to 1989."},
    "cz_a": {"n": "The Czech lands, ruled by Austria", "short": "Czech lands", "col": "#4c7cc2", "hatch": True, "inner": True, "note": "Bohemia, Moravia and part of Silesia. The Habsburgs had ruled them since 1526."},
    "sk_h": {"n": "Slovakia and Subcarpathia, ruled by Hungary", "short": "Slovakia", "col": "#5fa04a", "hatch": True, "inner": True, "note": "Hungary had ruled the Slovaks for about a thousand years."},
    "ah": {"n": "The rest of Austria-Hungary", "short": "Austria-Hungary", "col": "#b59a6a", "light": True, "years": "until 1918", "cap": "Vienna and Budapest"},
    "ger": {"n": "Nazi Germany, and in the war the lands it holds", "short": "Germany", "col": "#6b6f78", "flags": [(MIN, "de-1935")], "years": "1933–1945", "cap": "Berlin", "flagNote": "Flag shown for historical accuracy."},
    "sud": {"n": "The Sudetenland, given to Germany at Munich", "short": "Sudetenland", "col": "#8e5ea2", "years": "October 1938 – May 1945",
            "note": "Home to about 2.8 million Germans, and at least half a million Czechs. Czechoslovakia's border forts were here."},
    "prot": {"n": "The Protectorate of Bohemia and Moravia, occupied by Germany", "short": "Held by Germany", "col": "#8e5ea2", "light": True, "hatch": True, "inner": True, "flags": [(MIN, "bohemia-moravia")], "years": "1939–1945",
             "cap": "Prague", "note": "The Nazis murdered about 80,000 Jews from the Czech lands.", "flagNote": "Flag shown for historical accuracy."},
    "svk": {"n": "The Slovak Republic, an ally of Nazi Germany", "short": "Slovak Republic", "col": "#5fa04a", "hatch": True, "inner": True, "flags": [(MIN, "sk-1939")], "years": "1939–1945", "cap": "Bratislava",
            "note": "A one-party state, led by a priest, Jozef Tiso. About 69,000 of its 89,000 Jews were murdered.", "flagNote": "Flag shown for historical accuracy."},
    "award": {"n": "Taken by Hungary", "short": "Taken by Hungary", "col": "#d9883a", "hatch": True, "inner": True, "years": "1938–1945",
              "note": "The south of Slovakia in November 1938, then Subcarpathia and a strip of eastern Slovakia in March 1939. In 1944 their Jews were sent to Auschwitz."},
    "hun": {"n": "Hungary", "short": "Hungary", "col": "#d9883a", "light": True, "cap": "Budapest"},
    "pol": {"n": "Poland", "short": "Poland", "col": "#d4b52e", "light": True, "flags": [(MIN, "pl-1919"), (1928, "pl-1928")], "years": "1918–1939", "cap": "Warsaw",
            "note": "It took the land across the Olza from Teschen in October 1938."},
    "su": {"n": "The Soviet Union", "short": "Soviet Union", "col": "#c0423a", "flags": [(1936.93, "su-1936"), (1955.63, "su")], "years": "1922–1991", "cap": "Moscow"},
    "bloc": {"n": "Other countries in the Soviet bloc", "short": "Soviet bloc", "col": "#d98a80", "light": True},
    "pact": {"n": "Poland, Hungary and Bulgaria, which sent soldiers too", "short": "Also invaded", "col": "#d98a80", "note": "Romania and Albania refused, and Moscow stopped East Germany's army at the border."},
    "cz": {"n": "The Czech Republic", "short": "Czech Republic", "col": "#4c7cc2", "flags": [(MIN, "cz")], "years": "since 1993", "cap": "Prague"},
    "sk": {"n": "Slovakia", "short": "Slovakia", "col": "#5fa04a", "flags": [(MIN, "sk")], "years": "since 1993", "cap": "Bratislava"},
}

@functools.cache
def lands():
    south, ru_s = interwar.award()
    return {"cz": tlkit.country("CZE"), "sk": tlkit.country("SVK"), "ru": interwar.ruthenia(), "prot": interwar.protectorate(), "zao": interwar.teschen(),
            "sud": interwar.sudetenland(), "south": south, "ru_s": ru_s, "east": interwar.strip()}


@functools.cache
def pieces():
    L = lands()
    cz, sk, ru = L["cz"], L["sk"], L["ru"]
    whole = tlkit.union(cz, sk, ru)
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    s = lambda y, *nos: cut(states(*[(n, y) for n in nos]), whole)
    pol = cut(interwar.poland(), whole)
    hun = cut(tlkit.country("HUN"), whole)
    ger38 = cut(interwar.germany38(), whole)
    # (Cliopatria's Germany has stray bits in it, as the Baltic story says)
    GER = 975
    stray = [tlkit.box(29.5, 59.5, 36.6, 63.6), tlkit.box(18.2, 58.8, 19.4, 59.8)]
    clean = lambda g: tlkit.union(*[p for p in g.geoms if not any(b.contains(p) for b in stray)])
    gains = austriahungary.lands()["gains"]
    hun41 = cut(tlkit.union(hun, gains[40], gains[41]), whole)
    ger42, ger44 = (cut(tlkit.union(clean(s(y, GER)), cut(interwar.germany39(), whole)), hun41) for y in (1942, 1944))
    ussr = tlkit.union(*[tlkit.country(k) for k in USSR], *[tlkit.country(k) for k in ("EST", "LVA", "LTU")])
    su = tlkit.polygonal(ussr.difference(tlkit.union(cz, sk)))
    first = {"cz_a": cz, "sk_h": tlkit.union(sk, ru), "ah": cut(tlkit.polity(89, 1912).intersection(tlkit.box(5, 40, 30, 52)), whole)}
    lost = tlkit.union(L["south"], L["ru_s"])
    third = tlkit.union(lost, L["east"], ru)
    slovak = cut(sk, third)
    pol38 = tlkit.union(pol, L["zao"])
    gdr = _of("germany", {"z-su", "eberlin"})
    yug = tlkit.union(*[tlkit.country(k) for k in "SRB HRV SVN BIH MKD MNE XKX ALB".split()])
    three = tlkit.union(*[tlkit.country(k) for k in ("POL", "HUN", "BGR")])
    rou = tlkit.country("ROU")
    war = lambda ger, h: {"prot": L["prot"], "svk": slovak, "award": third, "ger": tlkit.union(ger, L["zao"]), "sud": L["sud"], "hun": h}
    return cells([
        (1918.0, first),
        (1918.82, {"cs": tlkit.union(cz, sk)}),
        (1920.57, {"cs": whole, "pol": cut(interwar.poland(1920), whole), "hun": hun}),
        (1938.2, {"cs": whole, "ger": ger38, "pol": pol, "hun": hun}),
        (1938.76, {"sud": L["sud"], "pol": pol38, "cs": whole, "ger": ger38, "hun": hun}),
        (1938.84, {"sud": L["sud"], "award": lost, "pol": pol38, "cs": whole, "ger": ger38, "hun": hun}),
        (1939.2, {"prot": L["prot"], "svk": slovak, "award": third, "sud": L["sud"], "pol": pol38, "ger": ger38, "hun": hun}),
        (1941.9, war(ger42, hun41)),
        (1944.6, war(ger44, hun41)),
        (1945.37, {"cs": tlkit.union(cz, sk), "su": su}),
        (1948.14, {"cs": tlkit.union(cz, sk), "su": su, "bloc": tlkit.union(three, rou, gdr, yug)}),
        (1948.6, {"cs": tlkit.union(cz, sk), "su": su, "bloc": tlkit.union(three, rou, gdr, tlkit.country("ALB"))}),
        (1968.62, {"cs": tlkit.union(cz, sk), "su": su, "pact": three}),
        (1989.85, {"cs": tlkit.union(cz, sk)}),
        (1993.0, {"cz": cz, "sk": sk}),
    ], HOLDERS, tol=0.02, tiny=0.05)


V = tlkit.view
V_CS = V(11.3, 47.2, 25.0, 51.4)
V_MID = V(8.0, 45.0, 27.0, 54.0)
V_CZ = V(11.8, 48.2, 19.3, 51.3)
V_SK = V(16.0, 46.9, 24.6, 50.6)
PRAGUE, BRATISLAVA = (14.42, 50.09), (17.11, 48.15)
RED = "#ff6a5c"
ROUTES = {
    "legion": route([(45.0, 53.2), (50.15, 53.2), (61.4, 55.16), (73.37, 54.99), (82.9, 55.03), (92.87, 56.01), (104.28, 52.29), (113.5, 52.03), (126.6, 45.75), (131.89, 43.12)], [(1918.4, 1), (1918.55, 10)],
                    "#ffe066", "The Trans-Siberian Railway", kind="line", to=1918.8, sea=False),
    "north": route([(13.75, 51.6), (14.3, 50.35)], [(1968.6, 1), (1968.66, 2)], RED, "The armies of August 1968", kind="arrow", to=1970, sea=False),
    "poland": route([(17.6, 51.0), (16.9, 49.5)], [(1968.6, 1), (1968.66, 2)], RED, kind="arrow", to=1970, sea=False),
    "ussr": route([(23.6, 48.5), (20.6, 48.95)], [(1968.6, 1), (1968.66, 2)], RED, kind="arrow", to=1970, sea=False),
    "hungary": route([(18.4, 47.2), (17.5, 48.4)], [(1968.6, 1), (1968.66, 2)], RED, kind="arrow", to=1970, sea=False),
}
STOPS = [
    stop(1918.1, "In 1918 the Czechs live under Austria and the Slovaks under Hungary. In exile, Tomáš Masaryk asks the Allies for one country for both.", V_MID,
         [("capital", 16.37, 48.21, "Vienna"), ("capital", 19.04, 47.5, "Budapest"), ("city", *PRAGUE, "Prague")]),
    stop(1918.67, "Czech and Slovak volunteers, the Legion, fight for the Allies. In Russia they seize the whole Trans-Siberian Railway. The Allies are impressed.", V(12, 38, 138, 64),
         [("battle", 61.4, 55.16, "Chelyabinsk"), ("city", 131.89, 43.12, "Vladivostok"), ("city", *PRAGUE, "Prague")]),
    stop(1918.84, "On 28 October 1918, as Austria-Hungary falls apart, Czechoslovakia is proclaimed in Prague. Slovak leaders join it two days later.", V_CS,
         [("star", *PRAGUE, "Prague"), ("star", 18.92, 49.06, "Martin")]),
    stop(1920.6, "By 1920 its borders are settled, and Masaryk is president. It has 13.6 million people: Czechs, Slovaks, and over 3 million Germans.", V_MID, [("capital", *PRAGUE, "Prague")]),
    stop(1938.3, "By 1938 it's the last democracy in central Europe. Hitler has just taken Austria. Now he demands the Sudetenland, where most people are German.", V_MID,
         [("capital", *PRAGUE, "Prague"), ("capital", 13.4, 52.52, "Berlin")]),
    stop(1938.77, "At Munich, on 30 September 1938, Britain, France and Italy agree to give it to him. Czechoslovakia has no say. Poland takes land near Teschen.", V(10.8, 46.6, 23.4, 51.9),
         [("treaty", 11.58, 48.14, "Munich"), ("capital", *PRAGUE, "Prague"), ("label", 18.65, 49.7, "Teschen")]),
    stop(1938.85, "In November Germany and Italy award southern Slovakia to Hungary. In five weeks Czechoslovakia has lost almost a third of its land.", V_CS,
         [("treaty", 16.37, 48.21, "Vienna"), ("capital", *PRAGUE, "Prague"), ("city", 21.26, 48.72, "Košice")]),
    stop(1939.22, "In March 1939 Hitler presses Slovakia to break away, as his ally. German troops march into Prague, and Hungary takes Subcarpathia.", V_CS,
         [("battle", *PRAGUE, "Prague"), ("capital", *BRATISLAVA, "Bratislava"), ("battle", 23.3, 48.18, "Khust")]),
    stop(1942.2, "The Nazis murder about 80,000 Czech Jews, sending most to the Terezín ghetto first. Slovakia deports 58,000 Jews in 1942. Only a few hundred survive.", V_MID,
         [("city", 14.15, 50.51, "Terezín"), ("city", 19.18, 50.03, "Auschwitz")]),
    stop(1942.45, "Agents sent from Britain kill Heydrich, the Nazi ruler in Prague. In revenge the Nazis wipe out a village, Lidice: its men, and most of its children.", V_CZ,
         [("city", 14.19, 50.14, "Lidice")]),
    stop(1944.7, "In August 1944 Slovak soldiers and partisans rise against Germany, from Banská Bystrica. German troops crush the rising in two months.", V_SK,
         [("battle", 19.15, 48.74, "Banská Bystrica"), ("capital", *BRATISLAVA, "Bratislava")]),
    stop(1945.4, "In May 1945 Prague rises too, and the Red Army arrives. The country is whole again, but gives Subcarpathia to the Soviet Union.", V_CS,
         [("capital", *PRAGUE, "Prague"), ("label", 23.2, 48.45, "Subcarpathia")]),
    stop(1946.5, "By the end of 1946 it drives out most of its 3 million Germans. Czech and German historians together put the deaths at 15,000 to 30,000.", V_CS, [("capital", *PRAGUE, "Prague")]),
    stop(1948.16, "In February 1948 the Communists take all power, backed by Stalin. Czechoslovakia becomes a one-party state in the Soviet bloc.", V_MID, [("capital", *PRAGUE, "Prague")]),
    stop(1968.3, "In 1968 a new leader, Alexander Dubček, lets people speak, write and travel more freely: \"socialism with a human face\", the Prague Spring.", V_MID, [("capital", *PRAGUE, "Prague")]),
    stop(1968.66, "Moscow won't allow it. On the night of 20 August 250,000 Soviet, Polish, Hungarian and Bulgarian troops invade. 137 people are killed.", V_MID, [("battle", *PRAGUE, "Prague")]),
    stop(1989.93, "In November 1989 up to 500,000 people protest in Prague, and the Communists give up power. Václav Havel, a writer they'd jailed, is president by New Year.", V_CS,
         [("star", *PRAGUE, "Prague"), ("star", *BRATISLAVA, "Bratislava")]),
    stop(1993.05, "On 1 January 1993 the country splits in two, in peace: the Czech Republic and Slovakia. Both join the European Union in 2004.", V_CS,
         [("capital", *PRAGUE, "Prague"), ("capital", *BRATISLAVA, "Bratislava")]),
]
