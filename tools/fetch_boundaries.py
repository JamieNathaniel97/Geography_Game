"""Downloads geoBoundaries (gbOpen, CC BY 4.0 or similar: the licence is saved with each file) for country maps whose
Natural Earth divisions are out of date (jobs/overnight_v5..v8.md), into tools/downloads/<code>/geoboundaries/:

  <ISO3>_<ADM>.geojson     the boundaries (the simplified file when the full one is very large)
  <ISO3>_<ADM>.json        geoBoundaries' metadata: source, year represented, licence, number of units

  python tools/fetch_boundaries.py            (all in SETS)
  python tools/fetch_boundaries.py KEN ETH    (just those)
Re-running skips what's already there.
"""
import json
import pathlib
import sys
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads"
UA = {"User-Agent": "map-data-fetcher/1.0"}  # (a plain name: nothing about who runs it)

# ISO3: (our code, [levels]); ADM1 is the first level, ADM2 the second (the Philippines' provinces)
SETS = {
    "FIN": ("fi", ["ADM1"]), "LVA": ("lv", ["ADM1", "ADM2"]), "UKR": ("ua", ["ADM1", "ADM2"]), "VNM": ("vn", ["ADM1"]),
    "PHL": ("ph", ["ADM1", "ADM2"]), "IDN": ("id", ["ADM1", "ADM2"]), "MAR": ("ma", ["ADM1"]), "KEN": ("ke", ["ADM1"]),
    "ETH": ("et", ["ADM1", "ADM2", "ADM3"]), "NOR": ("no", ["ADM1", "ADM2"]), "HUN": ("hu", ["ADM1"]), "PAK": ("pk", ["ADM1", "ADM2"]), "TUR": ("tr", ["ADM1"]),
    # overnight_v9..v12 (2026-11-28): cross-checks and the out-of-date Natural Earth lists
    "SVN": ("si", ["ADM1", "ADM2"]), "SRB": ("rs", ["ADM1", "ADM2"]), "CUB": ("cu", ["ADM1"]), "VEN": ("ve", ["ADM1"]),
    "BGD": ("bd", ["ADM1", "ADM2"]), "LKA": ("lk", ["ADM1", "ADM2"]), "NPL": ("np", ["ADM1"]), "KAZ": ("kz", ["ADM1", "ADM2"]),
    "UZB": ("uz", ["ADM1"]), "DZA": ("dz", ["ADM1", "ADM2"]), "GHA": ("gh", ["ADM1", "ADM2"]), "TZA": ("tz", ["ADM1"]), "COD": ("cd", ["ADM1"]),
    # overnight_v13..v16 (2026-12-02): current first levels where Natural Earth may be old, and the second levels for later
    "BIH": ("ba", ["ADM1", "ADM2", "ADM3"]), "MKD": ("mk", ["ADM1", "ADM2"]), "ALB": ("al", ["ADM1"]), "MDA": ("md", ["ADM1"]), "BLR": ("by", ["ADM1"]),
    "GEO": ("ge", ["ADM1"]), "ARM": ("am", ["ADM1"]), "AZE": ("az", ["ADM1", "ADM2"]), "IRQ": ("iq", ["ADM1"]), "JOR": ("jo", ["ADM1"]),
    "ARE": ("ae", ["ADM1"]), "OMN": ("om", ["ADM1"]),
    "GTM": ("gt", ["ADM1"]), "HND": ("hn", ["ADM1"]), "CRI": ("cr", ["ADM1"]), "PAN": ("pa", ["ADM1"]), "DOM": ("do", ["ADM1"]),
    "UGA": ("ug", ["ADM1", "ADM2"]), "MOZ": ("mz", ["ADM1"]), "CIV": ("ci", ["ADM1", "ADM2"]), "MMR": ("mm", ["ADM1", "ADM3"]), "MNG": ("mn", ["ADM1"]),
    # overnight_v17..v20 (2026-12-04)
    "AGO": ("ao", ["ADM1"]), "MDG": ("mg", ["ADM1", "ADM2"]), "ZMB": ("zm", ["ADM1"]), "CMR": ("cm", ["ADM1"]), "SEN": ("sn", ["ADM1", "ADM2"]),
    "AFG": ("af", ["ADM1", "ADM2"]), "KHM": ("kh", ["ADM1", "ADM2"]), "LAO": ("la", ["ADM1"]), "TWN": ("tw", ["ADM1", "ADM2"]), "KGZ": ("kg", ["ADM1"]),
    "PRY": ("py", ["ADM1"]), "NIC": ("ni", ["ADM1"]), "SLV": ("sv", ["ADM1", "ADM2"]), "HTI": ("ht", ["ADM1", "ADM2"]), "PNG": ("pg", ["ADM1"]),
    "ZWE": ("zw", ["ADM1", "ADM2"]), "SDN": ("sd", ["ADM1"]), "MLI": ("ml", ["ADM1"]), "RWA": ("rw", ["ADM1", "ADM2"]), "NAM": ("na", ["ADM1"]),
    # overnight_v21..v33 (2026-12-05): both levels for every country (a level geoBoundaries doesn't have is skipped)
    "LBY": ("ly", ["ADM1", "ADM2"]), "TCD": ("td", ["ADM1", "ADM2"]), "NER": ("ne", ["ADM1", "ADM2"]), "BFA": ("bf", ["ADM1", "ADM2"]), "MRT": ("mr", ["ADM1", "ADM2"]),
    "GIN": ("gn", ["ADM1", "ADM2"]), "SLE": ("sl", ["ADM1", "ADM2", "ADM3"]), "LBR": ("lr", ["ADM1", "ADM2"]), "BEN": ("bj", ["ADM1", "ADM2"]), "TGO": ("tg", ["ADM1", "ADM2"]),
    "GMB": ("gm", ["ADM1", "ADM2"]), "GNB": ("gw", ["ADM1", "ADM2"]), "CAF": ("cf", ["ADM1", "ADM2"]), "COG": ("cg", ["ADM1", "ADM2"]), "GAB": ("ga", ["ADM1", "ADM2"]),
    "GNQ": ("gq", ["ADM1", "ADM2"]), "BDI": ("bi", ["ADM1", "ADM2"]), "SSD": ("ss", ["ADM1", "ADM2"]), "SOM": ("so", ["ADM1", "ADM2"]), "ERI": ("er", ["ADM1", "ADM2"]),
    "DJI": ("dj", ["ADM1", "ADM2"]), "MWI": ("mw", ["ADM1", "ADM2"]), "BWA": ("bw", ["ADM1", "ADM2"]), "LSO": ("ls", ["ADM1", "ADM2"]), "SWZ": ("sz", ["ADM1", "ADM2"]),
    "CPV": ("cv", ["ADM1", "ADM2"]), "STP": ("st", ["ADM1", "ADM2"]), "COM": ("km", ["ADM1", "ADM2"]), "MUS": ("mu", ["ADM1", "ADM2"]), "SYC": ("sc", ["ADM1", "ADM2"]),
    "SYR": ("sy", ["ADM1", "ADM2"]), "LBN": ("lb", ["ADM1", "ADM2"]), "ISR": ("il", ["ADM1", "ADM2"]), "PSE": ("ps", ["ADM1", "ADM2"]), "YEM": ("ye", ["ADM1", "ADM2"]),
    "KWT": ("kw", ["ADM1", "ADM2"]), "TKM": ("tm", ["ADM1", "ADM2"]), "TJK": ("tj", ["ADM1", "ADM2"]), "PRK": ("kp", ["ADM1", "ADM2"]), "BTN": ("bt", ["ADM1", "ADM2"]),
    "TLS": ("tl", ["ADM1", "ADM2"]), "MNE": ("me", ["ADM1", "ADM2"]), "XKX": ("xk", ["ADM1", "ADM2"]), "CYP": ("cy", ["ADM1", "ADM2"]), "LUX": ("lu", ["ADM1", "ADM2"]),
    "MLT": ("mt", ["ADM1", "ADM2"]), "AND": ("ad", ["ADM1", "ADM2"]), "LIE": ("li", ["ADM1", "ADM2"]), "SMR": ("sm", ["ADM1", "ADM2"]), "MCO": ("mc", ["ADM1", "ADM2"]),
    "VAT": ("va", ["ADM1", "ADM2"]), "QAT": ("qa", ["ADM1", "ADM2"]), "BHR": ("bh", ["ADM1", "ADM2"]), "SGP": ("sg", ["ADM1", "ADM2"]), "BRN": ("bn", ["ADM1", "ADM2"]),
    "MDV": ("mv", ["ADM1", "ADM2"]), "JAM": ("jm", ["ADM1", "ADM2"]), "BHS": ("bs", ["ADM1", "ADM2"]), "TTO": ("tt", ["ADM1", "ADM2"]), "BLZ": ("bz", ["ADM1", "ADM2"]),
    "GUY": ("gy", ["ADM1", "ADM2"]), "SUR": ("sr", ["ADM1", "ADM2"]), "ATG": ("ag", ["ADM1", "ADM2"]), "BRB": ("bb", ["ADM1", "ADM2"]), "DMA": ("dm", ["ADM1", "ADM2"]),
    "GRD": ("gd", ["ADM1", "ADM2"]), "KNA": ("kn", ["ADM1", "ADM2"]), "LCA": ("lc", ["ADM1", "ADM2"]), "VCT": ("vc", ["ADM1", "ADM2"]), "FJI": ("fj", ["ADM1", "ADM2"]),
    "SLB": ("sb", ["ADM1", "ADM2"]), "VUT": ("vu", ["ADM1", "ADM2"]), "WSM": ("ws", ["ADM1", "ADM2"]), "TON": ("to", ["ADM1", "ADM2"]), "KIR": ("ki", ["ADM1", "ADM2"]),
    "MHL": ("mh", ["ADM1", "ADM2"]), "FSM": ("fm", ["ADM1", "ADM2"]), "NRU": ("nr", ["ADM1", "ADM2"]), "PLW": ("pw", ["ADM1", "ADM2"]), "TUV": ("tv", ["ADM1", "ADM2"]),
    # the priority 3 country timelines (jobs/OVERNIGHT6.md T6): old provinces cut along today's municipalities and districts
    "SWE": ("se", ["ADM2"]), "DNK": ("dk", ["ADM2"]), "BGR": ("bg", ["ADM2"]), "ROU": ("ro", ["ADM2"]),
    "CZE": ("cz", ["ADM2"]), "BEL": ("be", ["ADM3", "ADM4"]), "BRA": ("br", ["ADM2"]),
    "FRA": ("fr", ["ADM5"]),  # (its communes; ADM4 is OpenStreetMap's, ODbL)
}
BIG = 40_000_000  # (larger than this: the simplified file)


def get(url, tries=4):
    for a in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300).read()
        except Exception as e:
            print("   retry", str(e)[:80])
            time.sleep(10 * (a + 1))
    raise SystemExit("gave up: " + url)


def size(url):
    """a file's size in bytes, by its header (0: it doesn't say)"""
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA, method="HEAD"), timeout=60) as r:
            return int(r.headers.get("Content-Length") or 0)
    except Exception:
        return 0


def main(isos):
    for iso in isos:
        code, levels = SETS[iso]
        out = DL / code / "geoboundaries"
        out.mkdir(parents=True, exist_ok=True)
        for adm in levels:
            gj, mj = out / f"{iso}_{adm}.geojson", out / f"{iso}_{adm}.json"
            if gj.exists() and mj.exists():
                continue
            try:
                meta = json.loads(get(f"https://www.geoboundaries.org/api/current/gbOpen/{iso}/{adm}/", 2))
            except SystemExit:
                print(f"{iso} {adm}: not on geoBoundaries"); continue
            mj.write_text(json.dumps(meta, indent=1), encoding="utf8")
            plain = meta.get("simplifiedGeometryGeoJSON")
            data = b"" if plain and size(meta["gjDownloadURL"]) > BIG else get(meta["gjDownloadURL"])
            if plain and (not data or len(data) > BIG):
                data = get(plain)
            gj.write_bytes(data)
            n = len(json.loads(data)["features"])
            print(f"{iso} {adm}: {n} units, {len(data) // 1024} KB, year {meta.get('boundaryYearRepresented')}, "
                  f"source {str(meta.get('boundarySource'))[:60]}, licence {meta.get('boundaryLicense')}")
            time.sleep(2)


if __name__ == "__main__":
    main(sys.argv[1:] or list(SETS))
