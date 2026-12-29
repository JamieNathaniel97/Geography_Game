"""The Anglo-Zulu War, 1879 (Empires_and_wars.md, "Featured war stories"; jobs/OVERNIGHT6.md T7): a story on the time machine's world map, with front lines.

Shapes: the South Africa story's, for 1878. The land the British columns held inside the Zulu kingdom is by hand, approximate.

Facts: English Wikipedia, in my own words, read 2026-12-29: "Anglo-Zulu War", "Battle of Isandlwana" (22 January 1879; some 20,000 Zulus against 1,800 soldiers; over 1,300 of these and 1,000 to 3,000 Zulus killed), "Battle of Rorke's Drift" (just over 150 against 3,000 to 4,000), "Siege of Eshowe", "Battle of Kambula" (29 March),
"Battle of Ulundi" (4 July), "Cetshwayo", "Zulu Kingdom" (split among 13 chiefs; annexed 1887).
"""
import functools

import tlkit
from warstory import War, arrow, both, c, spans, spot, stop, told, zone

TITLE = "The Anglo-Zulu War, 1879"
KIND, MAP, GROUP, SUBJECTS, WAR = "story", "world", "war", [], "zulu"
MIN, MAX = 1878, 1880
CREDIT = "Borders: the app's world map (Natural Earth), Cliopatria (CC BY 4.0) and by hand; front lines by hand, approximate. Flags: Wikimedia Commons."
NOTE = "Borders and front lines are approximate."
OFF_FRONT = set()

W = War(a={"n": "The British Empire", "by": "the British", "short": "British Empire", "col": "#c0564c", "note": "Its colonies of Natal, the Cape and the Transvaal. About half of its army here were Africans, most of them from Natal."},
        b={"n": "The Zulu Kingdom", "by": "the Zulu", "short": "Zulu Kingdom", "col": "#4f9a6a", "note": "Under King Cetshwayo. Its army of perhaps 40,000 men was made up of regiments of men of the same age."},
        others={"o": {"n": "Orange Free State", "col": "#d19a4a", "note": "A republic of the Boers, farmers whose forebears came mostly from the Netherlands. It stayed out of the war."},
                "s": {"n": "Swazi kingdom", "col": "#8a7fb8"},
                "z": {"n": "Zululand, split among 13 chiefs", "short": "Zululand, split up", "col": "#8fbf9f", "hatch": True, "note": "Each chief was named by the British, and they were soon at war with each other. Britain annexed the land in 1887."}})
HOLDERS = W.HOLDERS


@functools.cache
def war():
    Y = 1878.5
    zu = told("southafrica", Y, "zulu")
    W.home("a", told("southafrica", Y, "britain"))
    W.home("b", zu, None, 1879.67)
    W.other("z", zu, 1879.67)
    W.other("o", told("southafrica", Y, "ofs"))
    W.other("s", told("southafrica", Y, "swazi"))
    esh = zone([(31.05, -29.05), (31.3, -28.92), (31.5, -28.82), (31.72, -28.95), (31.85, -29.2)], (31.6, -29.7), (30.9, -29.4))
    kam = spot(30.65, -27.72, 0.33, 0.9)
    W.take("a", both(zu, tlkit.union(esh, kam)), 1879.1, 1879.45)
    west = zone([(30.6, -27.3), (31.0, -27.8), (31.25, -28.15), (31.5, -28.27), (31.75, -28.5), (32.0, -28.75), (32.3, -28.8)], (32.3, -29.8), (30.0, -29.8), (30.0, -27.3))
    W.take("a", both(zu, west), 1879.45, 1879.67)
    return W


V = tlkit.view
V_ALL, V_ZU = V(27.6, -32.0, 33.4, -25.4), V(29.6, -29.8, 32.8, -26.6)
B = "battle"
ULU, DUR = ("capital", 31.42, -28.3, "Ulundi"), ("city", 31.03, -29.86, "Durban")
STOPS = [
    stop(1878.95, "The Zulu Kingdom is the strongest African state in the south. Britain's governor there, Bartle Frere, wants it gone. In December 1878 he orders King Cetshwayo to give up his army.", V_ALL,
         [ULU, DUR]),
    stop(1879.058, "In January 1879 the British cross the border. On the 22nd, at Isandlwana, 20,000 Zulus, most of them with spears, take their camp, and kill over 1,300 of its 1,800 soldiers.", V_ZU,
         [(B, 30.65, -28.36, "Isandlwana"), ULU]),
    stop(1879.066, "That night 3,000 to 4,000 Zulus attack the mission at Rorke's Drift, just over the river. Some 150 men hold it until morning, behind walls of sacks and biscuit boxes.", V_ZU,
         [(B, 30.53, -28.36, "Rorke's Drift"), ULU]),
    stop(1879.25, "One British force is shut in at Eshowe for ten weeks. But at Kambula, on 29 March, the Zulus run at cannon and rifles for hours, and lose about 1,000 men. The war has turned.", V_ZU,
         [(B, 30.67, -27.69, "Kambula"), ("city", 31.47, -28.9, "Eshowe"), ULU]),
    stop(1879.51, "Britain sends thousands of fresh troops. On 4 July 1879 they beat the Zulu army on the plain at Ulundi, and burn the king's town.", V_ZU,
         [(B, 31.42, -28.3, "Ulundi"), ("city", 31.47, -28.9, "Eshowe")]),
    stop(1879.8, "Cetshwayo is caught, and sent to Cape Town. Britain splits his kingdom among 13 chiefs, who are soon at war with each other. In 1887 it takes the land itself.", V_ALL,
         [("city", 31.42, -28.3, "Ulundi"), DUR]),
]
BRIEFS = """
Britain picks a war
Isandlwana
Rorke's Drift
Kambula
Ulundi burns
The kingdom is broken up
"""
MOMENTS = [s["y"] for s in STOPS]
RED, GREEN = "#ffc4b8", "#c4f2d2"
ROUTES = {
    "c1": arrow(RED, (31.3, -29.35), (31.45, -29.15), (31.5, -28.97), at=1879.058), "c3": arrow(RED, (30.2, -28.45), (30.4, -28.42), (30.58, -28.37), at=1879.058), "c4": arrow(RED, (30.2, -27.75), (30.4, -27.72), (30.62, -27.7), at=1879.058),
    "z1": arrow(GREEN, (31.35, -28.25), (31.0, -28.2), (30.71, -28.32), at=1879.058), "z2": arrow(GREEN, (30.63, -28.42), (30.58, -28.44), (30.54, -28.39), at=1879.066),
    "z3": arrow(GREEN, (31.3, -28.2), (31.0, -27.9), (30.73, -27.73), at=1879.25), "u1": arrow(RED, (30.7, -28.1), (31.0, -28.35), (31.33, -28.33), at=1879.51),
}


@functools.cache
def pieces():
    return war().pieces(MOMENTS, tol=0.008, tiny=0.01)


def FRONTS():
    return war().fronts(spans([y for y in MOMENTS if 1879 < y < 1879.67], 1879.67), least=0.2, tol=0.01, slim=0.01, within=tlkit.box(29.9, -29.6, 32.6, -26.9))
