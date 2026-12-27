"""Nazi Germany, 1933–1945 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Germany in 1933–1939 from today's borders (tools/interwar.py; the land of March 1939, with Bohemia and Moravia, is kept as Germany's own); then
what it held, its allies' lands and the Soviet Union from tools/wartime.py (everything Germany took later is shown as occupied, also the parts it annexed; Vichy France
is shown with the allies until Germany took its land in November 1942); Germany and Austria from the world map for the end of 1945.

Facts: English Wikipedia, in my own words: "Nazi Germany" (1933–1945), "The Holocaust" (about six million Jews murdered, two thirds of those in
Europe), "German atrocities committed against Soviet prisoners of war" (around three million died), "German-occupied Europe". The Nazis also murdered
hundreds of thousands of Roma and about 275,000 to 300,000 disabled people.
"""
import functools

import interwar
import tlkit
import wartime
from empirestory import CREDIT as _CREDIT, battle, cells, states, stop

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
    "axis": {"n": "Allies of Nazi Germany", "short": "Germany's allies", "col": "#c79a4a", "years": "1939–1945",
        "note": "Italy, Hungary, Romania, Bulgaria, Slovakia, Croatia and Finland, at different times. Vichy France worked with Germany too."},
    "soviet": {"n": "Soviet Union", "short": "Soviet Union", "col": "#c8506e", "years": "1922–1991", "cap": "Moscow"},
    "britain": {"n": "United Kingdom", "short": "Britain", "col": "#5f9fd0", "cap": "London"},
    "allies": {"n": "Occupied by the Allies", "short": "Allied zones", "col": "#8fb7a0", "years": "1945–1949", "cap": "Berlin",
        "note": "By the United States, Britain, France and the Soviet Union."},
}


# islands that changed hands apart from the mainland near them: tools/isles.py
ISLES = {"sets": "aegean ionian dalmatia kurils", "ndh": "axis", "germany": "occupied", "italy": [("axis", 1940.45, 1943.7)], "bulgaria": "axis"}


@functools.cache
def pieces():
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    ci = tlkit.union(tlkit.country("T-831"), tlkit.country("T-832"))  # (Guernsey and Jersey: occupied from the end of June 1940 to 9 May 1945)
    HOME, UK = interwar.germany39(), tlkit.union(cut(states((1499, 1940)), ci), tlkit.country("T-833"))
    vichy = wartime.france_zones()["south"]

    def war(y, *also):
        """The picture at one of tools/wartime.py's moments"""
        return {"nazi": HOME, "occupied": tlkit.union(cut(wartime.nazi(y), HOME), *([ci] if y > 1939 else [])), "axis": tlkit.union(*wartime.friends(y).values(), *also), "soviet": wartime.soviet(y), "britain": UK if y > 1939 else tlkit.union(UK, ci)}
    return cells([
        (1933.1, {"nazi": cut(interwar.germany(), tlkit.admin1("DEU", ["Saarland"]))}),  # (the Saar came back in March 1935)
        (1935.7, {"nazi": interwar.germany()}),
        (1938.85, {"nazi": interwar.germany38()}),
        (1939.75, war(1939)),
        (1940.5, war(1940)),
        (1941.92, war(1941, vichy)),
        (1942.88, war(1942)),
        (1943.1, war(1943)),
        (1944.5, war(1944)),
        (1945.36, {"allies": tlkit.union(tlkit.country("DEU"), tlkit.country("AUT")), "soviet": wartime.soviet(1945), "britain": tlkit.union(UK, ci)}),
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
