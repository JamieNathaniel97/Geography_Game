"""Builds Earth mode's stage 4 data (jobs/geoscience.md, jobs/STAGE4_OVERNIGHT.md) into data/earth/:

  climate.png   the Köppen-Geiger climate zones, 1991-2020 (Beck et al. 2023, Scientific Data 10, 724; CC BY 4.0), at
                0.1 degrees, 3600 x 1800, north at the top, from 180°W: each pixel's grey level is the zone's number
                (1-30, as in the dataset's legend.txt: 1 Af ... 30 EF), 0 for the sea. The app colours and names them.

Downloads go to tools/downloads/earth4/ (git-ignored), fetched if missing. Needs rasterio (pip install rasterio).
  python tools/build_earth4.py [climate ...]
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "downloads" / "earth4"
OUT = ROOT / "data" / "earth"
KOPPEN = "https://ndownloader.figshare.com/files/61012822"  # koppen_geiger_tif.zip (figshare 21789074, CC BY 4.0)


def fetch(url, path):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        print("   fetching", path.name)
        subprocess.run(["curl", "-sSL", "--fail", "-o", str(path), url], check=True)
    return path


def climate():
    import numpy as np
    import rasterio
    from PIL import Image
    tif = SRC / "koppen" / "1991_2020" / "koppen_geiger_0p1.tif"
    if not tif.exists():
        z = fetch(KOPPEN, SRC / "koppen" / "koppen_geiger_tif.zip")
        subprocess.run(["unzip", "-o", "-q", str(z), "-d", str(SRC / "koppen")], check=True)
    with rasterio.open(tif) as r:
        a = r.read(1)
        assert (r.width, r.height) == (3600, 1800) and abs(r.bounds.left + 180) < 1e-6 and abs(r.bounds.top - 90) < 1e-6
    a = np.where((a >= 1) & (a <= 30), a, 0).astype("uint8")
    out = OUT / "climate.png"
    Image.fromarray(a, "L").save(out, optimize=True)
    print(f"   climate.png: {out.stat().st_size // 1024} KB; land with a zone {(a > 0).mean():.0%} of the grid")


if __name__ == "__main__":
    for w in sys.argv[1:] or ["climate"]:
        globals()[w]()
