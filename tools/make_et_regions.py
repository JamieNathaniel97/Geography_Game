"""Ethiopia's 12 regions and 2 chartered cities (2023) as one GeoJSON, for tools/et_facts.py (SHAPES):
tools/downloads/et/regions_2023.geojson. Run from the repo root:  python tools/make_et_regions.py

Natural Earth has the 9 regions and 2 cities from before 2020. The Southern Nations, Nationalities and Peoples' Region
(SNNPR) was split into Sidama (2020), South West Ethiopia Peoples' (2021), and Central and South Ethiopia (2023). Its
Natural Earth shape is split here with geoBoundaries' woredas (ETH ADM3, OpenStreetMap-derived, ODbL): each woreda goes
to a new region by the 2016 zone it sits in (geoBoundaries ETH ADM2):
  Sidama: Sidama zone
  South West Ethiopia Peoples': Keffa, Sheka, Bench Maji (now Bench Sheko and West Omo), Dawro
  Central Ethiopia: Kembata Tembaro (KT), and the zones missing from the 2016 file in the north (Gurage, Hadiya, Silte,
    Halaba, Yem: woredas east of 37.5°E and north of 7.2°N)
  South Ethiopia: Wolayita, Gedeo, South Omo, Segen peoples', and the other missing zones in the south (Gamo, Gofa)
  (missing-zone woredas west of 36.5°E go to South West Ethiopia Peoples', as Bench Maji's)
Each new region is its woredas' union cut to Natural Earth's SNNPR; any part of SNNPR left over goes to the new region it
shares most border with.
"""
import pathlib

import geopandas as gpd
import shapely
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
DL = ROOT / "tools" / "downloads" / "et"
NE = ROOT / "tools" / "downloads" / "ne10" / "ne_10m_admin_1_states_provinces.geojson"

ZONES = {"SI": ["Sidama"], "SW": ["Keffa", "Sheka", "Bench Maji", "Dawro"], "CE": ["KT"],
         "SE": ["Wolayita", "Gedio", "South Omo", "Segen Peoples'"]}


def main():
    a1 = gpd.read_file(NE)
    et = a1[a1["adm0_a3"] == "ETH"]
    old = {r["iso_3166_2"].split("-")[1]: shapely.make_valid(r.geometry) for _, r in et.iterrows()}
    sn = old.pop("SN")
    z = gpd.read_file(DL / "geoboundaries" / "ETH_ADM2.geojson")
    z["geometry"] = shapely.make_valid(z.geometry.values)
    w = gpd.read_file(DL / "geoboundaries" / "ETH_ADM3.geojson")
    w["geometry"] = shapely.make_valid(w.geometry.values)
    w = w[w.geometry.representative_point().within(sn.buffer(0.02))]
    zone_of = {}
    pts = gpd.GeoDataFrame({"i": w.index}, geometry=w.geometry.representative_point().values, crs=w.crs)
    j = gpd.sjoin(pts, z[["shapeName", "geometry"]], how="left")
    for i, name in zip(j["i"], j["shapeName"]):
        zone_of.setdefault(i, name)
    groups = {k: [] for k in ZONES}
    for i, r in w.iterrows():
        name = zone_of.get(i)
        reg = next((k for k, zs in ZONES.items() if name in zs), None)
        if reg is None:
            p = r.geometry.representative_point()
            reg = "CE" if (p.x > 37.5 and p.y > 7.2) else ("SW" if p.x < 36.5 else "SE")
        groups[reg].append(r.geometry)
    new = {k: unary_union(v).intersection(sn) for k, v in groups.items()}
    # Natural Earth's SNNPR left uncovered by the woredas: to the new region it borders most
    left = sn.difference(unary_union(list(new.values())))
    for piece in getattr(left, "geoms", [left]):
        if piece.area < 1e-9:
            continue
        best = max(new, key=lambda k: piece.buffer(0.01).intersection(new[k]).area)
        new[best] = unary_union([new[best], piece])
    # no overlaps between the new regions (woredas from two zones can overlap slightly)
    order = ["SI", "SW", "CE", "SE"]
    for a_i, a in enumerate(order):
        for b in order[a_i + 1:]:
            new[b] = new[b].difference(new[a])
    feats = [{"name": k, "geometry": g} for k, g in list(old.items()) + list(new.items())]
    out = gpd.GeoDataFrame(feats, crs="EPSG:4326")
    out.to_file(DL / "regions_2023.geojson", driver="GeoJSON")
    print(f"wrote {DL / 'regions_2023.geojson'}: {len(out)} parts", sorted(out["name"]))


if __name__ == "__main__":
    main()
