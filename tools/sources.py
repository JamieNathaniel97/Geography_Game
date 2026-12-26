"""Every data source Gaia Quest uses or has downloaded, with its licence, its tag and its credit line.

Decided by the user (2026-12-11): plan for BOTH commercial and non-commercial use. Each source is tagged
  "free" - may be used in any build (public domain, CC0, CC BY, OGL, ODbL, GPL, OFL...): credit it;
  "nc"   - non-commercial only (CC BY-NC..., or terms that forbid profit-making use): may go in the normal build only
           if a "free" fallback is also built, and never in a build made with --commercial;
  "ref"  - reference only: terms forbid redistribution (or give none), so nothing from it is ever shipped in the app.
           Used only to check hand-written facts (facts themselves aren't anyone's property; the dataset is).

Builders written from 2026-12-11 on:
  - take `--commercial` (see `commercial_flag()`), and pick their sources with `usable(key, commercial)`;
  - record which sources each data file they write was made from with `record(path, keys)`, into data/sources.json.
A commercial release is built with --commercial everywhere; `python tools/sources.py --check-commercial` then fails
if any data file was made from an "nc" or "ref" source. `python tools/sources.py` (no option) checks the list itself
(every key known, every free/nc source credited) and is run by the tests' file checks.

Older builders (before 2026-12-11) don't record their files yet; their sources are listed here (used_by) so the
credits page and a future commercial check can cover them.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
RECORD = ROOT / "data" / "sources.json"

# key: (name, licence, tag, credit line, link, used_by)
SOURCES = {
    # ---- maps and places
    "naturalearth": ("Natural Earth", "public domain", "free", "Natural Earth (public domain)",
                     "https://www.naturalearthdata.com/about/terms-of-use/", "world map, lakes, rivers, features, many country maps"),
    "hydrosheds": ("HydroSHEDS v1 (HydroBASINS, HydroRIVERS)", "HydroSHEDS licence agreement (WWF): free incl. commercial, required statement", "free",
                   "Basins and detailed rivers: HydroSHEDS v1, © World Wildlife Fund, Inc. (2006-2022), used under licence",
                   "https://www.hydrosheds.org", "Earth mode's drainage basins and detailed rivers (user's OK 2026-12-13)"),
    "ibtracs": ("NOAA IBTrACS v04r01", "public domain (US government work)", "free", "Storm tracks: NOAA IBTrACS (public domain)",
                "https://www.ncei.noaa.gov/products/international-best-track-archive", "Earth mode's Hurricanes layer"),
    "worldcountries": ("mledoze/countries", "ODbL 1.0", "free", "Country facts: mledoze/countries (ODbL)",
                       "https://github.com/mledoze/countries", "countries.json info"),
    "worldbank": ("World Bank Open Data", "CC BY 4.0", "free", "Population, income: World Bank (CC BY 4.0)",
                  "https://datacatalog.worldbank.org/public-licenses", "countries.json info"),
    "geoboundaries": ("geoBoundaries", "CC BY 4.0 / CC BY 3.0 IGO / ODbL (per country)", "free",
                      "Boundaries: geoBoundaries (per-map credit line)", "https://www.geoboundaries.org", "country maps"),
    "linz": ("New Zealand Gazetteer (Toitū Te Whenua Land Information New Zealand)", "CC BY 4.0", "free",
             "Old provincial borders' landmarks: New Zealand Gazetteer, LINZ (CC BY 4.0)", "https://gazetteer.linz.govt.nz", "New Zealand's timeline"),
    "osm": ("OpenStreetMap", "ODbL 1.0", "free", "© OpenStreetMap contributors (ODbL)",
            "https://www.openstreetmap.org/copyright", "several country maps, Ireland's counties"),
    "hcbp": ("Historic County Borders Project", "free with credit", "free",
             "This app made use of data provided by the Historic County Borders Project",
             "https://www.county-borders.co.uk", "UK historic counties"),
    "os_boundaryline": ("OS Boundary-Line", "Open Government Licence", "free",
                        "Contains OS data © Crown copyright and database right", "https://www.ordnancesurvey.co.uk/products/boundary-line",
                        "UK ceremonial counties"),
    "gshhg": ("GSHHG", "LGPL", "free", "Coastlines: GSHHG (Wessel and Smith, LGPL)",
              "https://www.soest.hawaii.edu/pwessel/gshhg/", "country map coastlines"),
    "geonames": ("GeoNames", "CC BY 4.0", "free", "Places: GeoNames (CC BY 4.0)", "https://www.geonames.org", "towns, cities"),
    "nrcan": ("Natural Resources Canada", "OGL - Canada", "free", "Reserves: Natural Resources Canada (OGL - Canada)",
              "https://open.canada.ca/en/open-government-licence-canada", "Canada reserves"),
    "uscensus": ("US Census Bureau", "public domain", "free", "US Census Bureau", "https://www.census.gov", "US reservations"),
    "flagpedia": ("Flagpedia / flagcdn", "public domain (flags)", "free", "Flags: Flagpedia.net", "https://flagpedia.net", "flags"),
    "commons": ("Wikimedia Commons", "per file (PD, CC0, CC BY, CC BY-SA)", "free",
                "Pictures: Wikimedia Commons (credit under each picture)", "https://commons.wikimedia.org", "flags, coats of arms, portraits, landmark photos"),
    "wikidata": ("Wikidata", "CC0", "free", "Wikidata (CC0)", "https://www.wikidata.org/wiki/Wikidata:Licensing",
                 "people, battles, wrecks, landmarks, peaks, wars, states"),
    "ourairports": ("OurAirports", "public domain", "free", "Airports: OurAirports (public domain)", "https://ourairports.com/data/", "airports"),
    "noto": ("Noto fonts", "SIL OFL 1.1", "free", "Noto fonts (OFL)", "https://notofonts.github.io", "fonts"),
    "barlow": ("Barlow", "SIL OFL 1.1", "free", "Barlow (OFL)", "https://github.com/jpt/barlow", "fonts"),
    # ---- Earth mode
    "etopo": ("NOAA ETOPO 2022", "public domain", "free", "Terrain: NOAA ETOPO 2022", "https://www.ncei.noaa.gov/products/etopo-global-relief-model", "terrain"),
    "usgs": ("USGS earthquakes", "public domain", "free", "Earthquakes: USGS", "https://earthquake.usgs.gov", "quakes"),
    "gmba": ("GMBA Mountain Inventory", "CC BY 4.0", "free", "Mountain ranges: GMBA Inventory v2 (CC BY 4.0)", "https://www.gmba.unibe.ch", "ranges"),
    "seton2012": ("Seton et al. 2012 (EarthByte)", "CC BY 4.0", "free", "Plate model: Seton et al. 2012, EarthByte (CC BY 4.0)", "https://www.earthbyte.org", "drift"),
    "hasterok2022": ("Hasterok et al. 2022", "GPL-3.0", "free", "Crust provinces: Hasterok et al. 2022 (GPL-3.0)", "https://github.com/dhasterok/global_tectonics", "seafloor/crust age (approved by the user 2026-11-29)"),
    "nsidc": ("NSIDC Sea Ice Index v4", "free with citation", "free", "Sea ice: NSIDC Sea Ice Index (Fetterer et al.)", "https://nsidc.org/data/g02135", "sea ice (approved by the user)"),
    # ---- history (2026-12-11)
    "cliopatria": ("Cliopatria (Seshat Global History Databank)", "CC BY 4.0", "free",
                   "Historical borders: Cliopatria, Seshat Global History Databank (CC BY 4.0)",
                   "https://github.com/Seshat-Global-History-Databank/cliopatria", "time machine"),
    "basemaps": ("historical-basemaps (A. Ourednik)", "GPL-3.0", "free", "Historical borders: historical-basemaps, A. Ourednik (GPL-3.0)",
                 "https://github.com/aourednik/historical-basemaps", "time machine (fallback, cross-check)"),
    "cshapes": ("CShapes 2.0 (ETH Zurich ICR)", "CC BY-NC-SA 4.0", "nc", "Borders 1886-2019: CShapes 2.0, Schvitz et al. (CC BY-NC-SA 4.0)",
                "https://icr.ethz.ch/data/cshapes/", "time machine 1886-2019 (normal build only)"),
    "ucdp": ("UCDP (Uppsala Conflict Data Program)", "CC BY 4.0", "free", "Conflicts since 1946: UCDP, Uppsala University (CC BY 4.0)",
             "https://ucdp.uu.se/downloads/", "wars"),
    "owid_pop": ("Our World in Data population (HYDE 3.3, Gapminder, UN WPP)", "CC BY 4.0", "free",
                 "Population: HYDE 3.3, Gapminder, UN WPP 2024, via Our World in Data (CC BY 4.0)",
                 "https://ourworldindata.org/population-sources", "what's happening"),
    "own": ("Gaia Quest's own facts (written for the app, checked against Wikipedia, UCDP and other sources)", "own work", "free",
            "Facts: written for Gaia Quest from Wikipedia, UCDP and other sources", "https://github.com/JamieNathaniel97/Geography_Game",
            "wars, empires, lakes and landmark facts"),
    "cow": ("Correlates of War", "no commercial use, no redistribution", "ref", "", "https://correlatesofwar.org/data-sets/",
            "checking hand-written war facts only"),
    "brecke": ("Brecke Conflict Catalog", "none stated", "ref", "", "https://brecke.inta.gatech.edu/research/conflict/",
               "checking hand-written war facts only"),
}

TAGS = ("free", "nc", "ref")


def commercial_flag(argv=None):
    """True if the build was asked for with --commercial (removes the flag from argv)."""
    argv = sys.argv if argv is None else argv
    if "--commercial" in argv:
        argv.remove("--commercial")
        return True
    return False


def usable(key, commercial):
    """May a data file shipped in the app be made from this source?"""
    tag = SOURCES[key][2]
    if tag == "ref":
        return False
    return tag == "free" or not commercial


def record(path, keys, commercial=False):
    """Note which sources a data file (path relative to the repo root, or absolute) was made from."""
    rel = pathlib.Path(path).resolve().relative_to(ROOT).as_posix() if pathlib.Path(path).is_absolute() else str(path)
    for k in keys:
        if k not in SOURCES:
            raise KeyError(f"unknown source {k}: add it to tools/sources.py")
        if not usable(k, commercial):
            raise ValueError(f"{rel}: source {k} ({SOURCES[k][2]}) can't be used in this build")
    rec = json.loads(RECORD.read_text(encoding="utf8")) if RECORD.exists() else {}
    rec[rel] = {"sources": sorted(set(keys)), "commercial": commercial}
    RECORD.write_text(json.dumps(dict(sorted(rec.items())), indent=1, ensure_ascii=False) + "\n", encoding="utf8", newline="\n")


def check(commercial=False):
    """Problems with the list and the record (empty list = fine)."""
    bad = []
    for k, (name, lic, tag, credit, link, used) in SOURCES.items():
        if tag not in TAGS:
            bad.append(f"{k}: unknown tag {tag}")
        if tag in ("free", "nc") and not credit:
            bad.append(f"{k}: no credit line")
        if not link:
            bad.append(f"{k}: no link")
    rec = json.loads(RECORD.read_text(encoding="utf8")) if RECORD.exists() else {}
    for f, r in rec.items():
        if not (ROOT / f).exists():
            bad.append(f"data/sources.json: {f} doesn't exist")
        for k in r["sources"]:
            if k not in SOURCES:
                bad.append(f"{f}: unknown source {k}")
            elif SOURCES[k][2] == "ref":
                bad.append(f"{f}: made from reference-only source {k}")
            elif commercial and SOURCES[k][2] == "nc":
                bad.append(f"{f}: made from non-commercial source {k} (rebuild with --commercial)")
    return bad


def credits(keys=None):
    """The credit lines, for the credits page."""
    return [SOURCES[k][3] for k in (keys or SOURCES) if SOURCES[k][3]]


if __name__ == "__main__":
    probs = check(commercial="--check-commercial" in sys.argv)
    for p in probs:
        print(p)
    print("sources: ok" if not probs else f"sources: {len(probs)} problem(s)")
    sys.exit(1 if probs else 0)
