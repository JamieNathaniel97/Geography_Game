"""The Italian colonial empire, 1882–1960 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Italy from Cliopatria (state 746) to 1943, and from the world map after 1947 (without Trieste until 1954); its colonies are today's countries and provinces, in the
years when it held them (tools/colonies.py); Ethiopia is Cliopatria's (402) until 1935. Eritrea was under Britain in 1941–1952, then joined to Ethiopia.
What the source gets wrong is put right in tools/wartime.py.

Facts: English Wikipedia, in my own words: "Italian colonial empire" (Assab, 1882; Libya, 1911; 1947; Somalia to 1960), "Battle of Adwa" (1 March
1896), "Italian Libya" and "Libyan genocide (1929–1934)" (a quarter of Cyrenaica's 225,000 people died), "Second Italo-Ethiopian War" (mustard gas),
"Yekatit 12" (1937: from 1,400 to 30,000 killed, by different counts).
"""
import functools

import tlkit
import wartime
from colonies import held
from empirestory import CREDIT as _CREDIT, battle, cells, colour, states, stop

TITLE = "The Italian colonial empire, 1882–1960"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["italy-empire"]
MIN, MAX = 1882, 1961
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "italy": {"n": "Italy and its colonies", "short": "Italy", "col": colour(746), "years": "1882–1960", "cap": "Rome"},
    "ethiopia": {"n": "Ethiopia", "short": "Ethiopia", "col": colour(402), "cap": "Addis Ababa"},
}


@functools.cache
def pieces():
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    home = wartime.italy  # (its own borders: Cliopatria gives it Nice in 1940, and never Rijeka)
    ITA, ETH, ERI = tlkit.country("ITA"), tlkit.country("ETH"), tlkit.country("ERI")

    def at(y, *g):
        it = tlkit.union(home(y), held("italy", y))
        return {"italy": it, **({"ethiopia": cut(states((402, int(y))), it)} if y < 1936 else {})}
    return cells([
        (1882, {"italy": tlkit.union(home(1886), held("italy", 1883))}), (1890, at(1890.9)), (1896, at(1896.2)), (1911.8, at(1911.8)), (1912.8, at(1913.5)), (1925.5, at(1925.6)), (1931, at(1931.5)),
        (1936, {"italy": tlkit.union(home(1937), held("italy", 1936.4))}), (1939.3, {"italy": tlkit.union(home(1940), held("italy", 1939.3))}), (1940.6, {"italy": tlkit.union(home(1940), held("italy", 1940.65))}),
        (1943, {"italy": tlkit.union(home(1943), held("italy", 1943.2)), "ethiopia": ETH}),
        (1950, {"italy": tlkit.union(cut(ITA, tlkit.admin1("ITA", ["Trieste"])), held("italy", 1950.5)), "ethiopia": ETH}),
        (1954.8, {"italy": tlkit.union(ITA, held("italy", 1955)), "ethiopia": tlkit.union(ETH, ERI)}),
        (1960, {"italy": ITA, "ethiopia": tlkit.union(ETH, ERI)}),
    ], HOLDERS, clip="110+")


V = tlkit.view
V_ALL = V(4, -4, 54, 48)
V_HORN = V(32, -3, 53, 19)
V_LIB = V(5, 18, 30, 47)
STOPS = [
    stop(1882, "Italy has been one country only since 1861, and it wants colonies too. In 1882 it buys a small port on the Red Sea, Assab.", V_ALL,
         [("capital", 12.5, 41.9, "Rome"), ("city", 42.74, 13.01, "Assab")]),
    stop(1890, "By 1890 it holds Eritrea and part of Somalia. It says that a treaty makes Ethiopia its protectorate too. Ethiopia says no.", V_HORN,
         [("city", 39.47, 15.61, "Massawa"), ("city", 45.34, 2.04, "Mogadishu")]),
    stop(1896, "On 1 March 1896 Emperor Menelik's army beats the Italians at Adwa. Ethiopia stays free.", V_HORN,
         [battle("Battle of Adwa", "Adwa"), ("capital", 38.75, 9.02, "Addis Ababa")]),
    stop(1911.8, "In 1911 it attacks Libya, which is Ottoman. Its airmen drop the first bombs ever thrown from planes.", V_LIB,
         [("battle", 13.19, 32.89, "Tripoli")]),
    stop(1930, "Libyans fight on for 20 years. Mussolini's army puts whole tribes in camps. About a quarter of the people of Cyrenaica die.", V_LIB,
         [("battle", 21.9, 32.6, "Cyrenaica")]),
    stop(1936, "Mussolini conquers Ethiopia in 1936, with bombs and poison gas. After an attack on its governor, in 1937, Italians kill thousands of people in Addis Ababa.", V_HORN,
         [("battle", 38.75, 9.02, "Addis Ababa")]),
    stop(1940, "It takes Albania in 1939. In June 1940 it joins the war on Germany's side, with its empire at its largest.", V_ALL,
         [("battle", 19.82, 41.33, "Tirana"), ("capital", 12.5, 41.9, "Rome")]),
    stop(1943, "Britain and its allies, with Ethiopian fighters, free Ethiopia in 1941. By 1943 Libya is lost, and Mussolini falls.", V_ALL,
         [("star", 38.75, 9.02, "Addis Ababa"), ("battle", 13.19, 32.89, "Tripoli")]),
    stop(1950, "Italy gives up its colonies in 1947. But the United Nations lets it run Somalia for ten more years, from 1950.", V_ALL,
         [("city", 45.34, 2.04, "Mogadishu")]),
    stop(1960, "Somalia is independent on 1 July 1960. In 2008 Italy said sorry to Libya, and promised it five billion dollars.", V_ALL,
         [("star", 45.34, 2.04, "Mogadishu")]),
]
