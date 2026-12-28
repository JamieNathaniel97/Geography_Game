"""Independence days, 1776–2024 (Timelines.md, "C. World stories", 24): a story on the time machine's map.

Shapes: today's countries (data/story-world.json). Years: the app's own country cards (data/countries.json, "ind"), read when it's built, so the two always agree; the countries whose card starts otherwise
are in EXTRA and NONE below. Estonia, Latvia and Lithuania are blank while the Soviet Union held them (1940–1991). Kosovo and Palestine, which many countries recognise and many don't, have a
colour of their own. Taiwan, Western Sahara and territories are left grey.

Facts: English Wikipedia, in my own words: the national days are from "List of national independence days"; "Year of Africa" (17 countries in 1960); "Haitian Revolution".
"""
import json
import re

import tlkit
from worldstory import WORLD, stop

TITLE = "Independence days, 1776–2024"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1776, 2025
CREDIT = WORLD
NOTE = "Drawn in today's borders. Some countries count another day or year. Some lost their independence for a time."

HOLDERS = {
    "a": {"n": "Independent 1776–1899", "short": "1776–1899", "col": "#d9793a"},
    "b": {"n": "Independent 1900–1944", "short": "1900–1944", "col": "#d9b53a"},
    "c": {"n": "Independent 1945–1959", "short": "1945–1959", "col": "#6fae4a"},
    "d": {"n": "Independent 1960–1979", "short": "1960–1979", "col": "#2f9c8f"},
    "e": {"n": "Independent since 1980", "short": "Since 1980", "col": "#4d7fd0"},
    "old": {"n": "Older countries, or with no independence day", "short": "Older, or no such day", "col": "#8d8aa0", "note": "Such as Japan, Thailand, Ethiopia, France or Britain. Many have another national day."},
    "disputed": {"n": "Declared, but not recognised by all countries", "short": "Not recognised by all", "col": "#b48ac8", "hatch": True},
}

# countries whose card doesn't start with "<year> from ...": their year, or none
EXTRA = {"AUS": 1901, "CAN": 1867, "CZE": 1993, "SVK": 1993, "ISR": 1948, "LBR": 1847, "NOR": 1905, "NZL": 1907, "POL": 1918, "ZAF": 1910, "TLS": 2002, "YEM": 1967, "IRL": 1922}
NONE = ("AND AUT BTN CHN DNK ETH FRA DEU HUN IRN ITA JPN LIE LUX MCO NPL NLD OMN PRT RUS SMR SAU ESP SWE CHE THA TUR GBR VAT").split()
DISPUTED = {"XKX": 2008, "PSE": 1988}
GREY = ["TWN"]


def _years():
    out = dict(EXTRA)
    for c in json.loads((tlkit.ROOT / "data" / "countries.json").read_text(encoding="utf8")):
        k, m = c["iso"], re.match(r"(\d{4}) from ", c["info"]["ind"])
        if k in NONE or k in DISPUTED or k in GREY or k in EXTRA:
            continue
        if not m:
            raise ValueError(f"{k}: no independence year in {c['info']['ind']!r}")
        out[k] = int(m[1])
    return out


def _iso():
    era = lambda y: next(h for h, to in zip("abcde", (1900, 1945, 1960, 1980, 9999)) if y < to)
    out = {k: [(y, None, era(y))] for k, y in _years().items()}
    out.update({k: [(1776, None, "old")] for k in NONE})
    out.update({k: [(y, None, "disputed")] for k, y in DISPUTED.items()})
    for k, again in (("EST", 1991.63), ("LVA", 1991.64), ("LTU", 1990.19)):
        out[k] = [(1918, 1940.6, "b"), (again, None, "b")]
    out["T-248"] = out["FIN"]  # (the Åland Islands)
    return out


ISO = _iso()


def pieces():
    return []


V = tlkit.view
V_ALL = V(-120, -45, 150, 65)
V_AM = V(-120, -50, -36, 50)
V_EU = V(-11, 30, 42, 69)
V_AF = V(-19, -36, 53, 38)
STOPS = [
    stop(1776.6, "On 4 July 1776 the United States declares independence from Britain. Old countries such as Japan and Ethiopia have no such day.", V(-128, 12, -60, 56), [("star", -75.15, 39.95, "Philadelphia")]),
    stop(1804.1, "Haiti's day is 1 January 1804. People who were enslaved have beaten France, and made the first free country of the Caribbean.", V(-92, 5, -56, 32), [("star", -72.69, 19.45, "Gonaïves")]),
    stop(1825.9, "By 1825 most of Latin America is free from Spain and Portugal. Mexico and Chile celebrate the day their struggle began, in September 1810.", V_AM),
    stop(1830.9, "In 1830 Belgium leaves the Netherlands, and Greece's freedom from the Ottoman Empire is recognised. Greece's day is 25 March, when its revolt began in 1821.", V(-6, 34, 30, 56),
         [("capital", 4.35, 50.85, "Brussels"), ("capital", 23.73, 37.98, "Athens")]),
    stop(1867.6, "Canada's day is 1 July. On that day in 1867, three British colonies join to make one country.", V(-140, 40, -52, 70), [("capital", -75.7, 45.42, "Ottawa")]),
    stop(1878.9, "Serbia and Romania are free from the Ottoman Empire by 1878.", V(10, 34, 34, 52), [("capital", 20.46, 44.82, "Belgrade"), ("capital", 26.1, 44.43, "Bucharest")]),
    stop(1922.9, "The First World War breaks up empires. Finland's day is 6 December 1917, and Poland's 11 November 1918. Ireland and Egypt follow in 1922.", V_EU),
    stop(1949.9, "15 August is India's day, from 1947, and Korea's, from 1945. Pakistan's is 14 August and Indonesia's 17 August.", V(60, -11, 146, 46)),
    stop(1960.95, "Ghana's is 6 March 1957. In 1960, the Year of Africa, 17 African countries get a day of their own.", V_AF, [("star", -0.2, 5.6, "Accra")]),
    stop(1975.95, "Portugal's colonies are free after its revolution of 1974: Mozambique on 25 June 1975, Angola on 11 November.", V_AF),
    stop(1991.98, "In 1991 the Soviet Union breaks up into 15 countries. Estonia, Latvia and Lithuania, taken in 1940, are free again.", V(-11, 30, 90, 69)),
    stop(2002.5, "Namibia's day is 21 March 1990, Eritrea's 24 May 1993. East Timor's is 20 May 2002: Indonesia held it from 1975 to 1999.", V(5, -36, 135, 38), [("star", 125.57, -8.56, "Dili")]),
    stop(2011.6, "South Sudan, on 9 July 2011, is the newest member of the United Nations. Kosovo declared independence in 2008; not all countries accept it.", V(5, -10, 45, 47), [("star", 31.6, 4.85, "Juba")]),
    stop(2024.5, "More of these countries were ruled by Britain than by anyone else. Tap a country to see its year.", V_ALL),
]
