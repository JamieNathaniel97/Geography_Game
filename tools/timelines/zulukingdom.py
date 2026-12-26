"""The Zulu Kingdom, 1816–1897 (Timelines.md, "C. Empire stories", the new ones; jobs/OVERNIGHT6.md T5): a story on the time machine's map.

Shapes: Cliopatria's Zululand (state 1589; its first shape, of 1820, stands from then on, and a smaller part of it for 1816) and Natalia Republic;
for 1879 and 1887 the British and Boer lands of South Africa's own story (tools/colonies.py).

Facts: English Wikipedia, in my own words: "Zulu Kingdom" (Shaka king from about 1816; Blood River, 16 December 1838; annexed in 1887), "Shaka"
(killed on 24 September 1828), "Mfecane" (how many died, and why, is debated), "Battle of Isandlwana" (22 January 1879), "Anglo-Zulu War".
"""
import functools

import shapely

import tlkit
from colonies import held, land
from empirestory import CREDIT as _CREDIT, battle, cells, states, stop

TITLE = "The Zulu Kingdom, 1816–1897"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["zulu"]
MIN, MAX = 1816, 1898
CREDIT = _CREDIT
NOTE = "Borders are approximate."

HOLDERS = {
    "zulu": {"n": "Zulu Kingdom", "short": "Zulu Kingdom", "col": "#5fae8a", "years": "1816–1887", "cap": "kwaBulawayo, uMgungundlovu, Ulundi"},
    "boers": {"n": "Boer republics", "short": "Boers", "col": "#d9b45a", "cap": "Pietermaritzburg, Pretoria",
        "note": "Farmers of Dutch descent, who had left British rule at the Cape."},
    "britain": {"n": "British lands", "short": "Britain", "col": "#c98aa8", "years": "from 1843", "cap": "Pietermaritzburg",
        "note": "Natal; from 1877 to 1881 the Transvaal; from 1887 Zululand."},
}


@functools.cache
def pieces():
    s = lambda y, *nos: states(*[(n, y) for n in nos])
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    near = lambda g: tlkit.polygonal(g.intersection(tlkit.box(15, -36, 36, -21)))
    SMALL = tlkit.polygonal(s(1828, 1589).intersection(shapely.Point(31.3, -28.4).buffer(0.4)))
    return cells([
        (1816, {"zulu": SMALL}),
        (1825, {"zulu": s(1828, 1589)}),
        (1838, {"zulu": s(1842, 1589), "boers": cut(s(1842, 970), s(1842, 1589))}),
        (1879, {"zulu": s(1879, 1589), "britain": cut(near(held("britain", 1879.5)), s(1879, 1589)), "boers": land("sa:ofs+conquered")}),
        (1887, {"britain": near(held("britain", 1887.5)), "boers": land("sa:ofs+conquered+zar+nieuwe")}),
    ], HOLDERS)


V = tlkit.view
V_ALL = V(27, -31.5, 34, -25.5)
STOPS = [
    stop(1816, "In about 1816 Shaka becomes chief of the Zulu, a small clan. He drills his men to fight close, with short spears.", V_ALL,
         [("capital", 31.35, -28.4, "Shaka's home")]),
    stop(1825, "He joins many peoples into one kingdom. These years of war uproot a great many people. How far it was his doing is debated.", V_ALL,
         [("capital", 31.55, -28.75, "kwaBulawayo")]),
    stop(1828, "In 1828 two of his half-brothers kill him. One of them, Dingane, is king.", V_ALL,
         [("star", 31.29, -29.34, "KwaDukuza")]),
    stop(1838, "Boers come with wagons, wanting land. Dingane kills their leaders. They take revenge at Blood River, where some 3,000 Zulu die.", V_ALL,
         [("battle", 30.54, -28.1, "Blood River"), ("capital", 31.27, -28.42, "uMgungundlovu")]),
    stop(1879, "Britain invades in January 1879. At Isandlwana the Zulu kill 1,300 of its soldiers. By July Britain has burnt the capital, Ulundi.", V_ALL,
         [battle("Battle of Isandlwana", "Isandlwana")]),
    stop(1887, "After a civil war Britain annexes the kingdom in 1887. But a Zulu king still sits on the throne, and Zulu is South Africa's biggest first language.", V_ALL,
         [("capital", 31.42, -28.31, "Ulundi")]),
]
