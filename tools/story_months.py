"""The month beside the year, for a story's steps that share a year (the user, 2026-12-30): "August 1914", "September 1914".

A step's month is the latest one that its caption gives for that year, up to the date of the step's map. Where the caption gives none, or another suits the
map better, HAND says which (0: the year alone, for a step about a long stretch of time). Years before Christ keep the year alone: the months aren't known.
A story's build puts it in the file (mo, 1 to 12). A new story with steps in one year and no month in a caption is refused until HAND has it.

Run: python tools/story_months.py      (every built story again, without building it)
"""
import json
import math
import pathlib
import re

MONTHS = "January February March April May June July August September October November December".split()
SAID = re.compile(r"\b(" + "|".join(MONTHS) + r")\b(?: (\d{4}))?")
HAND = {
    "decolonisation": {1975.91: 11, 1975.95: 12}, "europe1919": {1919.5: 6, 1919.75: 9, 1920.5: 6, 1920.65: 8, 1923.6: 7, 1923.95: 0},
    "napoleon": {1812.3: 0, 1812.95: 12, 1815.9: 11}, "blackdeath": {1348.5: 6, 1348.97: 12, 1353.6: 0, 1353.95: 0}, "crusades": {1148.25: 4},
    "scramble": {1908.2: 0, 1908.9: 11}, "endofussr": {1989.3: 0}, "partitionofindia": {1947.8: 9}, "britishempire": {1931.95: 12, 1931.96: 12, 1931.97: 12},
    "frenchempire": {1763.1: 2, 1763.2: 2}, "spanishempire": {1898.6: 8}, "algeriatunisia": {1830.3: 0, 1830.75: 7, 1962.9: 0},
    "belgiumluxembourg": {1830.4: 0}, "czechoslovakia": {1918.1: 0, 1918.67: 9, 1938.3: 4, 1942.2: 3, 1942.45: 6, 1968.3: 4},
    "balticstates": {1920.62: 8, 1941.75: 10}, "france": {1793.8: 10, 1871.18: 3, 1871.4: 5}, "germany": {1942: 0},
    "israelpalestine": {1982.4: 4, 2026.5: 0, 2026.92: 12, 2026.99: 12}, "italy": {1860.2: 3, 1860.85: 11}, "japan": {1945.47: 6}, "korea": {1910: 0},
    "libya": {1911.6: 0, 1911.85: 11}, "mongolia": {1911.45: 0}, "pakistan": {1947: 0}, "tanzania": {1890.86: 7, 1890.87: 7, 1964.09: 1}, "ussr": {1944.15: 2},
    "turkey": {1915.3: 4, 1915.5: 0, 1922.69: 9, 1922.84: 11, 1923.56: 7, 1923.83: 10, 1938.67: 9, 1938.86: 11},
    "ukraine": {2014.14: 2, 2014.72: 0, 2022.9: 11}, "yugoslavia": {1918: 0, 1941.55: 7},
    # the war stories (their maps are drawn for the date of the step)
    "uscivilwar": {1865.5: 6}, "americanrevolution": {1775.2: 3, 1775.99: 12, 1776.72: 9, 1776.985: 12}, "zuluwar": {1879.066: 1, 1879.8: 9},
    "boerwar": {1899.9: 11, 1901.3: 4, 1901.8: 10}, "chinesecivilwar": {1950.0: 1, 1950.45: 6}, "falklandswar": {1982.6: 0},
    "ww1": {1915.73: 9, 1916.7: 9, 1918.95: 12}, "gulfwar": {1990.9: 11, 1991.159: 2, 1991.85: 11}, "hundredyearswar": {1429.35: 5, 1429.55: 7, 1453.95: 0},
    "imjinwar": {1592.2: 3, 1592.45: 6, 1593.57: 7, 1597.7: 9}, "iraniraqwar": {1980.6: 8, 1980.85: 11}, "koreanwar": {1950.4: 5, 1950.96: 12},
    "opiumwars": {1860.95: 11}, "paraguayanwar": {1865.0: 1}, "russiancivilwar": {1919.1: 2, 1919.3: 4, 1919.65: 8},
    "russojapanesewar": {1904.0: 1, 1905.7: 9}, "ww2pacific": {1943.1: 2, 1944.62: 8, 1944.94: 12}, "ww2europe": {1940.74: 9, 1941.1: 2, 1942.3: 0, 1944.62: 8, 1944.86: 10, 1945.5: 0},
    "sevenyearswar": {1757.94: 12, 1762.4: 5}, "spanishcivilwar": {1936.66: 8, 1936.76: 10}, "taipingrebellion": {1853.85: 11, 1864.9: 0},
    "threekingdoms": {280.35: 5, 280.95: 0}, "vietnamwar": {1975.95: 0}, "germanunificationwars": {1870.95: 12, 1871.9: 0},
    "italianunificationwars": {1859.1: 2, 1860.25: 4}, "yugoslavwars": {1991.88: 11, 1993.2: 0}, "aztecwar": {1519.73: 9, 1520.8: 10}, "incawar": {1533.6: 7},
}


def put(tid, stops):
    """Sets each stop's mo, or takes it away; the stops are changed in place."""
    years = [math.floor(s["y"]) for s in stops]
    hand, missing, last = HAND.get(tid, {}), [], (None, 0)
    if set(hand) - {s["y"] for s in stops}:
        raise SystemExit(f"{tid}: tools/story_months.py names steps it doesn't have: {sorted(set(hand) - {s['y'] for s in stops})}")
    for s, y in zip(stops, years, strict=True):
        s.pop("mo", None)
        if y < 0 or years.count(y) < 2:
            continue
        of = min(12, int((s["y"] - y) * 12 + 1e-6) + 1)  # (the month of the step's map)
        said = [MONTHS.index(m) + 1 for m, n in SAID.findall(s["t"]) if not n or int(n) == y]
        said = [m for m in said if m <= of]
        mo = hand[s["y"]] if s["y"] in hand else max(said) if said else None
        if mo is None:
            missing.append(s["y"])
        elif mo:
            if last[0] == y and mo < last[1]:
                raise SystemExit(f"{tid}: {MONTHS[mo - 1]} {y} comes after {MONTHS[last[1] - 1]} (tools/story_months.py)")
            s["mo"], last = mo, (y, mo)
    if missing:
        raise SystemExit(f"{tid}: no month for {missing}: give each one in HAND (tools/story_months.py), 0 for the year alone")


if __name__ == "__main__":
    n = f = 0
    for p in sorted((pathlib.Path(__file__).resolve().parent.parent / "data" / "timelines").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        if not isinstance(d, dict) or d.get("kind") != "story":
            continue
        put(d["id"], d["stops"])
        text = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
        n += sum("mo" in s for s in d["stops"])
        if text != p.read_text(encoding="utf-8").rstrip("\n"):
            p.write_text(text + ("\n" if p.read_text(encoding="utf-8").endswith("\n") else ""), encoding="utf-8", newline="\n")
            f += 1
    print(f"{n} steps with a month; {f} stories written")
