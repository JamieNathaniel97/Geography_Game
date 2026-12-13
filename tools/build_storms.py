"""Earth mode's Hurricanes layer (jobs/geoscience.md, improvement idea 1): tropical cyclone tracks from NOAA's IBTrACS
(International Best Track Archive for Climate Stewardship, v04r01; public domain, US government work).

  data/earth/storms.json   every storm since 1980 that reached category 3 (96 knots), its track every 12 hours as
                           [lon, lat, knots] steps, and the month of its peak; plus about 30 famous storms (any year) with
                           their facts (hand-written, rounded figures)

Track wind: the US agencies' (USA_WIND) where given, else the WMO agency's; categories are Saffir-Simpson from the wind.

Run from the repo root:  python tools/build_storms.py [--commercial]
Needs tools/downloads/ibtracs/ibtracs.ALL.list.v04r01.csv (https://www.ncei.noaa.gov/products/international-best-track-archive).
"""
import csv
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sources  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads" / "ibtracs"
if not DL.exists():
    DL = ROOT.parent / "Geography_Game" / "tools" / "downloads" / "ibtracs"
SRC = DL / "ibtracs.ALL.list.v04r01.csv"
OUT = ROOT / "data" / "earth" / "storms.json"
MAJOR = 96      # knots: category 3
SINCE = 1980
BASINS = {"NA": "North Atlantic", "EP": "Eastern Pacific", "WP": "Western Pacific", "NI": "North Indian Ocean",
          "SI": "South Indian Ocean", "SP": "South Pacific", "SA": "South Atlantic"}
KIND = {"NA": "Hurricane", "EP": "Hurricane", "WP": "Typhoon", "NI": "Cyclone", "SI": "Cyclone", "SP": "Cyclone", "SA": "Cyclone"}

# (name in IBTrACS, season, basin): display name, facts. Rounded, from general reference sources; deaths "about".
FAMOUS = {
    ("KATRINA", 2005, "NA"): ("Hurricane Katrina", "Broke the levees of New Orleans in August 2005: about 1,400 people died and most of the city flooded."),
    ("ANDREW", 1992, "NA"): ("Hurricane Andrew", "A category 5 that flattened whole neighbourhoods south of Miami in 1992."),
    ("SANDY", 2012, "NA"): ("Hurricane Sandy", "The widest Atlantic hurricane on record; its storm surge flooded New York's subway in 2012."),
    ("MARIA", 2017, "NA"): ("Hurricane Maria", "Wrecked Puerto Rico's power grid in 2017; about 3,000 deaths were counted in the months after."),
    ("HARVEY", 2017, "NA"): ("Hurricane Harvey", "Stalled over Houston for days in 2017, dropping up to about 1,500 mm of rain."),
    ("IRMA", 2017, "NA"): ("Hurricane Irma", "Kept winds near 295 km/h for over a day, crossing the northern Caribbean islands in 2017."),
    ("IAN", 2022, "NA"): ("Hurricane Ian", "Struck south-west Florida in 2022 with a storm surge of up to about 4 m."),
    ("MITCH", 1998, "NA"): ("Hurricane Mitch", "Its floods and landslides killed about 11,000 people in Honduras and Nicaragua in 1998."),
    ("DORIAN", 2019, "NA"): ("Hurricane Dorian", "Sat over the Bahamas as a category 5 for about a day and a half in 2019."),
    ("WILMA", 2005, "NA"): ("Hurricane Wilma", "The most intense Atlantic hurricane measured: its pressure fell to 882 hPa in 2005."),
    ("CAMILLE", 1969, "NA"): ("Hurricane Camille", "A category 5 that hit the Mississippi coast in 1969 with a surge of about 7 m."),
    ("GILBERT", 1988, "NA"): ("Hurricane Gilbert", "Crossed Jamaica and the Yucatán in 1988; for years the most intense Atlantic hurricane."),
    ("ALLEN", 1980, "NA"): ("Hurricane Allen", "The strongest winds of any Atlantic hurricane, about 305 km/h, in 1980."),
    ("HELENE", 2024, "NA"): ("Hurricane Helene", "Its rains flooded the Appalachian mountains far inland, in North Carolina, in 2024."),
    ("MILTON", 2024, "NA"): ("Hurricane Milton", "Grew from a tropical storm to a category 5 in about a day over the Gulf of Mexico in 2024."),
    ("PATRICIA", 2015, "EP"): ("Hurricane Patricia", "The strongest winds ever measured in a tropical cyclone: about 345 km/h, off Mexico in 2015."),
    ("OTIS", 2023, "EP"): ("Hurricane Otis", "Grew from a tropical storm to a category 5 in a day and struck Acapulco in 2023."),
    ("HAIYAN", 2013, "WP"): ("Typhoon Haiyan", "Its storm surge swept Tacloban in the Philippines in 2013: about 6,300 people died."),
    ("TIP", 1979, "WP"): ("Typhoon Tip", "The largest and most intense tropical cyclone recorded: 870 hPa, and about 2,200 km across, in 1979."),
    ("VERA", 1959, "WP"): ("Typhoon Vera", "The Isewan typhoon: its surge flooded the Nagoya area of Japan in 1959; about 5,000 died."),
    ("MANGKHUT", 2018, "WP"): ("Typhoon Mangkhut", "Hit the northern Philippines and then Hong Kong in 2018."),
    ("HAGIBIS", 2019, "WP"): ("Typhoon Hagibis", "Flooded rivers across central Japan in 2019, during the Rugby World Cup."),
    ("NARGIS", 2008, "NI"): ("Cyclone Nargis", "Its surge swept the Irrawaddy delta in Myanmar in 2008: about 138,000 people died."),
    ("SIDR", 2007, "NI"): ("Cyclone Sidr", "Struck Bangladesh in 2007; warnings and shelters kept the toll far below 1970's."),
    ("AMPHAN", 2020, "NI"): ("Cyclone Amphan", "The strongest cyclone measured in the Bay of Bengal; it hit Kolkata and Bangladesh in 2020."),
    ("IDAI", 2019, "SI"): ("Cyclone Idai", "Flattened Beira in Mozambique in 2019 and flooded the land behind it."),
    ("FREDDY", 2023, "SI"): ("Cyclone Freddy", "The longest-lasting tropical cyclone recorded: about five weeks, right across the Indian Ocean, in 2023."),
    ("TRACY", 1975, "SP"): ("Cyclone Tracy", "Destroyed most of Darwin in Australia on Christmas Day 1974."),
    ("WINSTON", 2016, "SP"): ("Cyclone Winston", "The strongest storm to hit land in the southern hemisphere: Fiji, in 2016."),
    ("PAM", 2015, "SP"): ("Cyclone Pam", "Devastated Vanuatu in 2015."),
}
# unnamed ones: picked by season, basin, month and the strongest that matches
UNNAMED = {("BHOLA", 1970, "NI", 11): ("The Bhola cyclone", "The deadliest tropical cyclone recorded: its surge drowned about 300,000 people in what is now Bangladesh, in November 1970.")}


def num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def main():
    commercial = sources.commercial_flag()
    storms = {}
    with open(SRC, newline="", encoding="utf8") as fh:
        rd = csv.reader(fh)
        head = next(rd)
        next(rd)  # (the units row)
        ix = {k: i for i, k in enumerate(head)}
        for r in rd:
            season = int(r[ix["SEASON"]])
            sid = r[ix["SID"]]
            s = storms.get(sid)
            if s is None:
                s = storms[sid] = {"sid": sid, "name": r[ix["NAME"]], "season": season, "basin": r[ix["BASIN"]], "pts": [], "pres": None}
            t = r[ix["ISO_TIME"]]  # 1980-08-03 12:00:00
            w = num(r[ix["USA_WIND"]]) or num(r[ix["WMO_WIND"]])
            p = num(r[ix["USA_PRES"]]) or num(r[ix["WMO_PRES"]])
            if p and (s["pres"] is None or p < s["pres"]): s["pres"] = p
            lat, lon = num(r[ix["LAT"]]), num(r[ix["LON"]])
            if lat is None or lon is None:
                continue
            if lon > 180: lon -= 360
            s["pts"].append((t, lon, lat, w or 0))
    print(f"{len(storms)} storms read")

    def track(s):
        # every 12 hours (00 and 12 UTC), and the peak and the last point always
        pk = max(range(len(s["pts"])), key=lambda i: s["pts"][i][3])
        keep = [p for i, p in enumerate(s["pts"]) if p[0][11:13] in ("00", "12") or i in (pk, len(s["pts"]) - 1)]
        out = []
        for t, lon, lat, w in keep:
            out += [round(lon, 1), round(lat, 1), int(w)]
        return out, s["pts"][pk]

    def row(s, name=None, fact=None):
        t, pk = track(s)
        o = {"n": name or s["name"].title(), "y": s["season"], "b": s["basin"], "m": int(pk[0][5:7]), "w": int(pk[3]),
             "p": int(s["pres"]) if s["pres"] else None, "d": s["pts"][0][0][:10], "t": t}
        if fact: o.update({"f": fact, "famous": 1})
        return o

    out, famous_ids = [], set()
    for (nm, season, basin), (disp, fact) in FAMOUS.items():
        c = [s for s in storms.values() if s["name"] == nm and s["season"] == season and s["basin"] == basin]
        if not c:
            print("  ! not found:", nm, season, basin); continue
        s = max(c, key=lambda s: max(p[3] for p in s["pts"]))
        out.append(row(s, disp, fact)); famous_ids.add(s["sid"])
    for (nm, season, basin, month), (disp, fact) in UNNAMED.items():
        c = [s for s in storms.values() if s["season"] == season and s["basin"] == basin and s["pts"] and int(s["pts"][0][0][5:7]) == month]
        if not c:
            print("  ! not found:", nm); continue
        s = max(c, key=lambda s: max(p[3] for p in s["pts"]))
        out.append(row(s, disp, fact)); famous_ids.add(s["sid"])
    n_major = 0
    for s in storms.values():
        if s["sid"] in famous_ids or s["season"] < SINCE or not s["pts"] or max(p[3] for p in s["pts"]) < MAJOR:
            continue
        name = s["name"] if s["name"] not in ("NOT_NAMED", "UNNAMED") else ""
        out.append(row(s, name.title() if name else "")); n_major += 1
    doc = {"basins": BASINS, "kinds": KIND, "storms": out,
           "credit": "Storm tracks: NOAA IBTrACS v04r01 (public domain)."}
    OUT.write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")), encoding="utf8", newline="\n")
    sources.record(OUT, ["ibtracs"], commercial)
    print(f"{len(famous_ids)} famous + {n_major} major storms -> {OUT.name} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
