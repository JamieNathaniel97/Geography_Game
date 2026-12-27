"""The Empire of Japan, 1868–1947 (Timelines.md, "C. Empire stories"): a story on the time machine's map, for the empire's own card.

Shapes, flags and sources: those of Japan's story (tools/timelines/japan.py), whose moments to 1945 this one shortens and re-tells.

Facts: as in Japan's story, and English Wikipedia's "Empire of Japan" and "Pacific War", in my own words.
"""
import tlkit
from empirestory import battle, stop
from timelines import japan

TITLE = "The Empire of Japan, 1868–1947"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "empire", ["japan"]
MIN, MAX = 1868, 1948
CREDIT = japan.CREDIT
ISLANDS = japan.ISLANDS
NOTE = "Borders are approximate; in China Japan held mainly the cities and railways."

HOLDERS = {k: v for k, v in japan.HOLDERS.items() if k != "japan2"}


def pieces():
    out = []
    for p in japan.pieces():
        h = [x for x in p["properties"]["held"] if x[0] < MAX]
        if h:
            p["properties"]["held"] = h
            out.append(p)
    return out


V = tlkit.view
V_JP = V(129.5, 31.0, 145.8, 45.5)
V_EAST = V(115.0, 22.0, 150.0, 53.5)
V_WAR = (136.0, 14.0, 95)
TOKYO = (139.69, 35.69)
STOPS = [
    stop(1868, "Rebels end 700 years of rule by shōguns in 1868. The young emperor Meiji moves to Tokyo, and Japan starts to modernise fast.", V_JP,
         [("capital", *TOKYO, "Tokyo")]),
    stop(1879.25, "Japan takes over the Ainu's land, now Hokkaidō (1869), and the kingdom of Ryukyu, now Okinawa (1879).", V(123, 24, 147, 46),
         [("city", 127.72, 26.22, "Shuri"), ("label", 142.9, 43.5, "Hokkaidō")]),
    stop(1895.3, "Japan's new army and navy beat China in 1895. Japan gets Taiwan.", V(118.0, 21.5, 141.0, 41.0),
         [("battle", 122.12, 37.50, "Weihaiwei"), ("treaty", 130.94, 33.96, "Shimonoseki")]),
    stop(1905.88, "It beats Russia too, in 1905: the first modern Asian victory over a great European power.", V(120.0, 32.0, 146.0, 50.5),
         [battle("Battle of Tsushima", "Tsushima"), battle("Battle of Mukden", "Mukden")]),
    stop(1910.66, "Japan annexes Korea in 1910. Later it tries to replace the Korean language, and even people's names.", V(123.5, 33.0, 146.0, 46.0),
         [("capital", 126.98, 37.57, "Seoul"), ("capital", *TOKYO, "Tokyo")]),
    stop(1932.17, "Officers seize Manchuria in 1931 without orders from Tokyo. Japan sets up a puppet state there, Manchukuo.", V_EAST,
         [("capital", 125.32, 43.88, "Hsinking"), ("capital", *TOKYO, "Tokyo")]),
    stop(1937.95, "In 1937 Japan invades the rest of China. In Nanjing its troops murder civilians and prisoners: at least tens of thousands, perhaps over 200,000.",
         V(108.0, 24.0, 142.0, 46.0), [battle("Battle of Shanghai", "Shanghai"), ("label", 118.80, 32.06, "Nanjing")]),
    stop(1942.45, "After Pearl Harbor (1941) Japan's empire reaches from Burma to the Pacific. In June 1942 it loses four aircraft carriers at Midway.", V_WAR,
         [battle("Battle of Singapore", "Singapore"), battle("Battle of Midway", "Midway")]),
    stop(1943.5, "Millions die under its rule, of hunger, violence and forced labour. Women from Korea and other lands are forced into army brothels.", V_WAR,
         [("label", 99.0, 14.0, "Burma Railway"), ("city", 121.0, 14.6, "Manila")]),
    stop(1945.6, "In August 1945 US atomic bombs destroy Hiroshima and Nagasaki, killing 150,000 to 246,000 people. The Soviet Union attacks.", V(119.0, 28.0, 146.0, 50.0),
         [("radiation", 132.46, 34.39, "Hiroshima, 6 Aug"), ("radiation", 129.87, 32.75, "Nagasaki, 9 Aug")]),
    stop(1945.67, "Japan surrenders on 2 September 1945, and loses everything beyond its home islands.", V(119.0, 21.0, 157.0, 52.0),
         [("whiteflag", 139.75, 35.35, "2 Sep 1945")]),
    stop(1947.34, "A new constitution in 1947 ends the empire. The emperor stays as a symbol, and Japan gives up war.", V_JP, [("capital", *TOKYO, "Tokyo")]),
]
