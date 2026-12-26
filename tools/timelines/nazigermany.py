"""Nazi Germany, 1933–1945 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Germany in 1933–1939 from today's borders (tools/interwar.py; the land of March 1939, with Bohemia and Moravia, is kept as Germany's own); then
Cliopatria's Nazi Germany (state 975: everything it took later is shown as occupied, also the parts it annexed), Italy, Croatia, Romania, Bulgaria, Hungary, Finland and Vichy France as
its allies, the Soviet Union and the United Kingdom; Germany and Austria from the world map for the end of 1945.

Facts: English Wikipedia, in my own words: "Nazi Germany" (1933–1945), "The Holocaust" (about six million Jews murdered, two thirds of those in
Europe), "German atrocities committed against Soviet prisoners of war" (around three million died), "German-occupied Europe". The Nazis also murdered
hundreds of thousands of Roma and about 275,000 to 300,000 disabled people.
"""
import functools

import interwar
import tlkit
from empirestory import CREDIT as _CREDIT, battle, cells, states, stop
from timelines.ussr import CAUCASUS42, LENINGRAD, SEVASTOPOL

TITLE = "Nazi Germany, 1933–1945"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["nazi-germany"]
MIN, MAX = 1933, 1946
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "nazi": {"n": "Nazi Germany", "short": "Nazi Germany", "col": "#7d6bb0", "years": "1933–1945", "cap": "Berlin",
        "flags": [(1933, "de-1933"), (1935.7, "de-1935")],
        "flagNote": "Flags shown for historical accuracy. 1933–1935: black, white and red, flown beside the Nazi Party's swastika flag; from September 1935 the swastika flag alone."},
    "occupied": {"n": "Occupied by Nazi Germany", "short": "Occupied", "col": "#7d6bb0", "light": True, "hatch": True, "years": "1938–1945",
        "note": "Some parts, such as western Poland and Alsace, were made part of Germany itself."},
    "axis": {"n": "Allies of Nazi Germany", "short": "Germany's allies", "col": "#c79a4a", "years": "1940–1945",
        "note": "Italy, Hungary, Romania, Bulgaria, Croatia and Finland, at different times. Vichy France worked with Germany too."},
    "soviet": {"n": "Soviet Union", "short": "Soviet Union", "col": "#c8506e", "years": "1922–1991", "cap": "Moscow"},
    "britain": {"n": "United Kingdom", "short": "Britain", "col": "#5f9fd0", "cap": "London"},
    "allies": {"n": "Occupied by the Allies", "short": "Allied zones", "col": "#8fb7a0", "years": "1945–1949", "cap": "Berlin",
        "note": "By the United States, Britain, France and the Soviet Union."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    within = lambda g, *b: tlkit.polygonal(g.intersection(tlkit.box(*b)))
    EUR = (19, 36, 60, 85)
    ASIA = cut(s(1940, 1494), tlkit.box(*EUR), tlkit.country("IRN"))  # (the rest of the Soviet Union, the same all through)
    eur = lambda y, no: tlkit.union(cut(within(s(y, no), *EUR), tlkit.country("IRN")), ASIA)  # (without the north of Iran, which its army held from 1941 to 1946)
    frame = lambda g: within(g, -9, 34, 60, 71.5)
    HOME = interwar.germany39()
    thin = lambda g: tlkit.polygonal(g.buffer(-0.04).buffer(0.04).intersection(g))  # (without the slivers where the two sources' borders differ)
    # (the source's rows show how things stood early in the year: 1941's is from before the invasion of the Soviet Union. So for December 1941 its row of 1942, and for November 1942 its row of
    # 1943 with the Caucasus and the Don bend, as in the Soviet Union's story)
    HELD = {1941: cut(s(1942, 975), LENINGRAD, SEVASTOPOL), 1942: cut(tlkit.union(s(1943, 975), tlkit.polygonal(CAUCASUS42.intersection(tlkit.union(tlkit.country("RUS"), tlkit.country("UKR"))))), LENINGRAD)}
    held = lambda y: HELD.get(y) or s(y, 975)
    occ = lambda y: thin(cut(frame(held(y)), HOME))
    FRIENDS = (746, 799, 741, 702, 581, 1194, 1518)
    ax = lambda y, *nos: frame(tlkit.union(*[s(y, n) for n in nos if not tlkit.polity(n, y).is_empty]))
    POL = thin(cut(within(s(1940, 975), 14.5, 48.5, 25, 55), HOME))
    UK = s(1940, 1499)
    SU39 = tlkit.union(eur(1939, 1494), tlkit.polygonal(eur(1940, 1494).intersection(interwar.poland())))  # (with the east of Poland, but not yet the Baltic states)
    END = tlkit.union(tlkit.country("DEU"), tlkit.country("AUT"))
    return cells([
        (1933.1, {"nazi": cut(interwar.germany(), tlkit.admin1("DEU", ["Saarland"]))}),  # (the Saar came back in March 1935)
        (1935.7, {"nazi": interwar.germany()}),
        (1938.85, {"nazi": interwar.germany38()}),
        (1939.75, {"nazi": HOME, "occupied": POL, "soviet": SU39, "britain": UK}),
        (1940.5, {"nazi": HOME, "occupied": occ(1940), "axis": cut(ax(1940, 746), s(1940, 975)), "soviet": cut(eur(1940, 1494), s(1940, 975)), "britain": UK}),
        (1941.92, {"nazi": HOME, "occupied": occ(1941), "axis": cut(ax(1942, *FRIENDS), held(1941)), "soviet": cut(eur(1941, 1494), held(1941), ax(1942, *FRIENDS)), "britain": UK}),
        (1942.88, {"nazi": HOME, "occupied": occ(1942), "axis": cut(ax(1942, *FRIENDS), held(1942)), "soviet": cut(eur(1941, 1494), held(1942), ax(1942, *FRIENDS)), "britain": UK}),
        (1943.1, {"nazi": HOME, "occupied": occ(1943), "axis": cut(ax(1943, 746, 799, 741, 702, 581, 1194), s(1943, 975)), "soviet": cut(eur(1943, 1494), s(1943, 975)), "britain": UK}),
        (1944.5, {"nazi": HOME, "occupied": occ(1944), "axis": cut(ax(1944, 799, 741, 702, 581, 1194), s(1944, 975)), "soviet": cut(eur(1944, 1494), s(1944, 975)), "britain": UK}),
        # (its borders of 1945, from 1953's shape: the source counts Poland, held by its army, as its own until then)
        (1945.36, {"allies": END, "soviet": cut(eur(1953, 1494), END), "britain": UK}),
    ], HOLDERS)


V = tlkit.view
V_G = V(3, 45, 26, 57)
V_ALL = V(-10, 36, 46, 66)
STOPS = [
    stop(1933.1, "Adolf Hitler becomes head of Germany's government on 30 January 1933. Within six months every other party is banned, and there are prison camps.", V_G,
         [("capital", 13.4, 52.52, "Berlin"), ("city", 11.43, 48.26, "Dachau")]),
    stop(1935.7, "The Nazis hate Jewish people, and blame them for everything. In 1935 a law takes away their rights as citizens.", V_G,
         [("city", 11.08, 49.45, "Nuremberg")]),
    stop(1938.85, "In 1938 Hitler takes Austria and part of Czechoslovakia. That November Nazis burn synagogues, and send 30,000 Jewish men to camps.", V_G,
         [("city", 16.37, 48.21, "Vienna")]),
    stop(1939.75, "On 1 September 1939 Germany invades Poland. Britain and France declare war. Hitler and Stalin have agreed in secret to share Poland.", V_ALL,
         [("battle", 21.01, 52.23, "Warsaw")]),
    stop(1940.5, "In the spring of 1940 it conquers Denmark, Norway, the Netherlands, Belgium and France. Britain fights on.", V_ALL,
         [("battle", 2.35, 48.86, "Paris"), battle("Battle of Dunkirk", "Dunkirk")]),
    stop(1941.92, "In June 1941 it invades the Soviet Union. Squads shoot more than a million Jews. Around three million captured Soviet soldiers die.", V_ALL,
         [("city", 30.45, 50.47, "Babi Yar"), ("battle", 37.62, 55.75, "Moscow")]),
    stop(1942.88, "At its largest, it sends people by train to camps built for murder. By 1945 six million Jews are dead: the Holocaust. Roma and others are killed too.", V_ALL,
         [("city", 19.18, 50.03, "Auschwitz"), ("city", 22.05, 52.63, "Treblinka")]),
    stop(1943.1, "At Stalingrad, in February 1943, a whole German army gives up. From now on it retreats.", V_ALL,
         [battle("Battle of Stalingrad", "Stalingrad")]),
    stop(1944.5, "On 6 June 1944 the Allies land in Normandy. The Soviet army comes from the east.", V_ALL,
         [("battle", -0.8, 49.35, "Normandy")]),
    stop(1945.36, "Hitler kills himself, and Germany surrenders on 8 May 1945. Soldiers free the last camps. At Nuremberg the leaders are put on trial.", V_G,
         [("battle", 13.4, 52.52, "Berlin"), ("star", 11.08, 49.45, "Nuremberg")]),
]
