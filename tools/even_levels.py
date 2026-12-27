"""Makes the world map's levels of detail hold the same lakes and islands (the user, 2026-12-25: "when zooming in sometimes
coastlines and lakes can appear and disappear"). Each level came from a different source: the far map (1:50m) had 111 lakes,
the next (1:10m, from 18 px a degree) over 1,000, and the closest (GSHHG, from 220) many more, and small islands the same,
so whole groups of them popped in at one step of the zoom, some of them 10 px across.

  today   data/world-hd: the Aral Sea and Lake Chad as they are now, from the 1:10m tiles (GSHHG has them at their size of
          the 1960s, so the old Aral Sea came up as you zoomed in)
  tiles   data/world-10m: the lakes and islands only the closest level had, from SMALL_10 across (under 3 px where the closest
          level takes over), are put in, as a list of their own ("small": k lake or isle, s its size in degrees, whole ones, in every tile they
          touch). The app draws each once it's big enough to see. The tile's own land stays as it is: the Islands game picks
          its islands' pieces by their place in it (tools/build_island_land.py)
  far     data/world-small.json: the lakes and islands of those tiles that the far map leaves out, from SMALL_50 across (2
          pixels where the tiles take over), biggest first: the app draws each once it's that big (js/mapview.js, smallNow).
          Not the wide stretches of rivers GSHHG has as water (the Ganges, the Pechora): cut-off bits of river, that far out

  ids     all three: each piece of land its own country's (2026-12-27: the Lofoten islands were Russia's, zoomed in; see
          build_world_detail.py's top). What was Russia's or Fiji's far from either is given to the nearest land's country, and
          the islets of OWNERS and SPOTS to theirs: ones the 1:10m map leaves out, so they'd gone to a nearer neighbour, and a few
          it has under the wrong flag. An island given back in two parts is made one, without the border that cut it

Run again, it changes nothing more. After tools/build_world_detail.py, run all four, then thin_levels.py and build_island_land.py:
    python tools/even_levels.py today
    python tools/even_levels.py tiles
    python tools/even_levels.py ids
    python tools/even_levels.py far
"""
import json
import math
import pathlib
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import shapely
from shapely.geometry import box, shape

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import geopack  # noqa: E402
import tlkit  # noqa: E402

D10, DHD = ROOT / "data" / "world-10m", ROOT / "data" / "world-hd"
SMALL_10, SMALL_50, DEG = 0.012, 0.07, 10
SHRUNK = {"the Aral Sea": (59.9, 45.0), "Lake Chad": (14.1, 13.2)}  # (a point in each, as it was)
# islets by the country they'd gone to, then their own: [w, s, e, n] round their middles; each only where Natural Earth's 1:10m map has
# the new owner's land nearest too, unless it says ALL. Checked against the countries' own boundary files (geoBoundaries) and English
# Wikipedia's positions. Places in dispute stay as they were (Ceuta, Imia, Bakassi, the Kinmen side of the strait), and so do those
# whose owner couldn't be checked.
# (2026-12-27: every islet near a border was looked up on Wikidata, and in the CGAZ composite with the US State Department's border lines)
ALL = True
OWNERS = [
    # Natural Earth's own mistakes (tools/storycoast.py puts them right in the stories too)
    (26.9, 37.41, 27.05, 37.5, "792", "300", ALL),  # Agathonisi and its islets: Greece
    (27.05, 37.26, 27.13, 37.32, "792", "300", ALL),  # Farmakonisi: Greece
    (9.28, 0.88, 9.36, 0.96, "266", "226", ALL),  # Corisco: Equatorial Guinea
    (9.49, 0.96, 9.53, 1.01, "266", "226", ALL),  # the Elobeys: Equatorial Guinea
    (9.36, 0.79, 9.42, 0.84, "266", "226", ALL),  # Mbanié: Equatorial Guinea (the World Court, 2025)
    (98.52, 9.925, 98.55, 9.955, "764", "104", ALL),  # Thahtay Kyun: Myanmar
    (97.95, 9.58, 97.99, 9.64, "764", "104", ALL),  # Christie Island: Myanmar
    (41.9, 16.1, 42.4, 16.404, "682", "887", ALL),  # south of the sea border of 2000 (16°24'15" N by the coast): Yemen
    (42.38, 16.4042, 42.7, 16.5, "887", "682", ALL),  # and north of it: Saudi Arabia
    (126.1, 37.65, 126.19, 37.7, "408", "410", ALL),  # Boreumdo and Maldo: South Korea (Ganghwa County)
    (119.9, 26.12, 119.99, 26.185, "156", "158", ALL),  # the Matsu islands, held by Taiwan like Kinmen: Nangan,
    (119.955, 26.19, 120.03, 26.25, "156", "158", ALL),  # Beigan,
    (119.97, 26.26, 120.0, 26.29, "156", "158", ALL),  # Gaodeng,
    (119.9, 25.93, 120.01, 25.99, "156", "158", ALL),  # Juguang,
    (120.2, 26.32, 120.24, 26.36, "156", "158", ALL),  # Liangdao
    (120.46, 26.35, 120.51, 26.4, "156", "158", ALL),  # and Dongyin
    (118.145, 24.37, 118.2, 24.405, "156", "158", ALL),  # Dadan and Erdan, off Kinmen
    (118.393, 24.546, 118.41, 24.56, "158", "156", ALL),  # Jiaoyu: China
    (-87.9, 18.165, -87.835, 18.235, "084", "484", ALL),  # north of Boca Bacalar Chico: Mexico (the treaty of 1893)
    # islets it leaves out
    (103.66, 1.41, 103.845, 1.478, "458", "702", ALL),  # Singapore's own north shore,
    (103.92, 1.4, 104.09, 1.44, "458", "702", ALL),  # Pulau Ubin and Pulau Tekong
    (92.3, 20.58, 92.36, 20.74, "104", "050", ALL),  # St Martin's Island and the end of Shahpuri: Bangladesh
    (-16.53, 15.8, -16.495, 16.05, "478", "686", ALL),  # Saint-Louis and its spit: Senegal
    (104.3, 10.255, 104.36, 10.325, "116", "704", ALL),  # the Pirate Islands (Hải Tặc): Vietnam
    (51.7, 24.56, 51.745, 24.615, "682", "784", ALL),  # Al Qaffay: the Emirates (the treaty of 1974)
    (115.03, 4.88, 115.055, 4.93, "458", "096", ALL),  # Berbunot and its neighbours: Brunei
    (117.28, 7.495, 117.385, 7.59, "458", "608", ALL),  # the Mangsee Islands: the Philippines
    (109.765, 1.91, 109.785, 1.93, "360", "458", ALL),  # Talang-Talang: Malaysia
    (117.66, 4.17, 117.69, 4.18, "360", "458", ALL),
    (100.065, 6.45, 100.085, 6.475, "458", "764", ALL),
    (141.56, -9.53, 141.58, -9.51, "598", "036", ALL),  # Deliverance Island: Australia
    (-71.0, 12.3, -70.8, 12.55, "170", "862", ALL),  # Los Monjes: Venezuela
    (-61.395, 12.527, -61.38, 12.54, "308", "670", ALL),  # Petit Saint Vincent: St Vincent and the Grenadines
    (16.24, 42.38, 16.29, 42.4, "380", "191", ALL),  # Palagruža: Croatia
    (50.725, 25.55, 50.745, 25.57, "048", "634", ALL),  # Janan: Qatar (the World Court, 2001)
    (-123.25, 48.665, -123.2, 48.695, "124", "840", ALL),  # Stuart Island,
    (-122.98, 48.78, -122.94, 48.792, "124", "840", ALL),  # Patos
    (-123.05, 48.728, -123.02, 48.738, "124", "840", ALL),  # and Skipjack: the United States
    (36.62, 45.3, 36.65, 45.32, "804", "643", ALL),  # the end of the Chushka Spit: Russia
    (36.55, 45.245, 36.585, 45.267, "643", "804", ALL),  # the other half of Tuzla: Ukraine's, with Crimea
    (34.05, -9.75, 34.35, -9.45, "454", "834", ALL),  # Lake Nyasa's north-eastern shore,
    (34.66, -11.25, 34.7, -11.21, "454", "834", ALL),  # and the island off Mbamba Bay: Tanzania
    (52.35, 25.6, 52.5, 25.75, "784", "634"),  # Halul: Qatar
    (51.26, 24.642, 51.45, 24.66, "682", "634"),  # Khor al Udaid's islets
    (51.9, 24.1, 52.15, 24.35, "682", "784"),  # Al Yasat: the Emirates
    (48.7, 28.75, 48.85, 28.9, "682", "414"),  # Qaruh: Kuwait
    (47.99, 29.99, 48.05, 30.04, "414", "368"),  # islets on Iraq's shore of the Khawr Abd Allah
    (41.7, 15.45, 41.95, 15.65, "232", "887"),  # Jabal al-Tair: Yemen
    (141.1, 46.1, 141.4, 46.4, "392", "643"),  # Moneron: Russia
    (145.9, 43.3, 146.1, 43.45, "392", "643", ALL),  # Tanfilyev and Anuchin, with the other Habomai islets (in dispute, and Russian in fact)
    (26.8, 59.7, 27.35, 59.95, "233", "643"),  # Bolshoy and Maly Tyuters: Russia
    (26.6, 59.93, 26.75, 60.0, "246", "643"),  # Rodsher: Russia
    (26.6, 60.23, 27.25, 60.45, "643", "246", ALL),  # Haapasaari and the islets round it: Finland
    (27.25, 60.2, 27.45, 60.45, "643", "246"),
    (27.7, 60.5, 27.85, 60.6, "643", "246"),  # Virolahti's
    (29.9, 61.7, 30.15, 61.9, "643", "246"),  # islands in the lakes of North Karelia
    (28.3, 68.8, 28.5, 68.95, "643", "246"),  # and of Lapland
    (25.3, 60.0, 25.45, 60.1, "233", "246"),
    (24.155, 65.73, 24.2, 65.81, "752", "246"),  # Tornio's islands
    (24.17, 65.55, 24.35, 65.73, "752", "246"),  # Bothnian Bay National Park
    (19.2, 60.13, 19.4, 60.3, "752", "T-248"),  # Signilskär: Åland
    (10.9, 58.4, 11.2, 58.93, "578", "752", ALL),  # Koster and the islets round it: Sweden
    (12.6, 55.85, 12.8, 55.95, "208", "752"),  # Ven: Sweden
    (9.55, 54.87, 9.58, 54.9, "276", "208"),
    (6.63, 53.5, 6.95, 53.7, "528", "276"),  # Borkum, and Memmert: Germany
    (9.0, 47.65, 9.15, 47.75, "756", "276"),  # Reichenau: Germany
    (-2.35, 48.9, -1.95, 49.05, "250", "T-832", ALL),  # Les Minquiers: Jersey's
    (9.23, 41.32, 9.28, 41.36, "380", "250"),  # Lavezzi: Corsica's
    (15.4, 43.05, 15.5, 43.12, "380", "191"),  # Jabuka: Croatia
    (26.2, 38.47, 26.35, 38.56, "792", "300", ALL),  # Oinousses: Greece
    (102.8, 9.8, 103.3, 10.3, "704", "116"),  # Poulo Wai: Cambodia
    (103.7, 10.35, 103.86, 10.5, "704", "116"),  # Koh Thmei: Cambodia
    (101.8, 7.2, 102.1, 7.45, "458", "764"),  # Ko Losin: Thailand
    (99.7, 6.52, 100.05, 6.8, "458", "764", ALL),  # islets off Satun
    (100.0, 3.9, 100.2, 4.05, "360", "458"),  # Jarak: Malaysia
    (103.7, 1.15, 103.78, 1.2, "360", "702"),  # Senang and Satumu: Singapore
    (115.03, 4.8, 115.06, 4.83, "458", "096"),
    (92.27, 20.78, 92.34, 20.93, "104", "050"),  # the mouth of the Naf: Bangladesh's side
    (118.3, 24.53, 118.46, 24.6, "158", "156"),  # Dadeng and Xiaodeng: Xiamen's
    (125.6, 37.72, 125.9, 37.85, "410", "408"),  # islets on North Korea's shore, north of the Northern Limit Line
    (34.55, -12.1, 34.7, -11.95, "508", "454"),  # Chizumulu: Malawi
    (28.3, -9.4, 28.6, -9.2, "180", "894"),  # Kilwa Island: Zambia
    (29.1, -1.97, 29.2, -1.88, "180", "646"),  # Iwawa: Rwanda
    (27.4, -17.5, 27.7, -17.1, "716", "894"),  # Lake Kariba's islands on Zambia's side
    (39.2, -4.72, 39.35, -4.6, "834", "404"),
    (9.58, 1.02, 9.68, 1.1, "266", "226"),  # the mouth of the Muni
    (12.9, -5.87, 12.95, -5.83, "024", "180"),  # an island in the lower Congo
    (-169.0, 65.7, -168.85, 65.82, "643", "840"),  # Little Diomede: the United States
    (-83.0, 41.55, -82.74, 41.76, "124", "840"),  # the Bass Islands: the United States
    (-82.74, 41.55, -82.6, 41.65, "124", "840"),  # Kelleys Island
    (-66.99, 44.8, -66.945, 44.835, "124", "840"),  # West Quoddy Head
    (-84.8, 46.6, -84.65, 46.75, "840", "124"),  # Parisienne Island: Canada
    (-83.2, 42.15, -83.05, 42.25, "840", "124"),  # Fighting Island: Canada
    (-75.95, 44.38, -75.8, 44.45, "840", "124"),  # Grenadier Island: Canada
    (-97.3, 25.99, -97.15, 26.08, "484", "840"),  # islets in Texas's South Bay
    (-75.25, 21.98, -75.13, 22.06, "192", "044"),  # Cay Verde: the Bahamas
    (-64.9, 18.4, -64.8, 18.46, "T-850", "T-092"),  # Tobago, Little Thatch and Norman Island: the British Virgin Islands
    (-64.74, 18.37, -64.7, 18.39, "T-850", "T-092"),
    (-64.66, 18.29, -64.56, 18.345, "T-850", "T-092"),
    (-63.22, 18.25, -63.13, 18.3, "T-663", "T-660"),  # Prickly Pear Cays: Anguilla
    (-61.42, 12.56, -61.2, 12.7, "308", "670"),  # islets by Union Island: St Vincent and the Grenadines
    (-61.8, 10.6, -61.6, 10.75, "862", "780"),  # Chacachacare and its neighbours: Trinidad
    (-62.05, 10.04, -61.98, 10.1, "862", "780"),  # Soldado Rock: Trinidad
    (-83.2, 15.05, -82.3, 16.2, "558", "340", ALL),  # the cays north of the 15th parallel (the World Court, 2007): Honduras
    (-84.0, 15.7, -83.2, 16.2, "558", "340"),
    (-88.4, 16.05, -88.15, 16.3, "340", "084", ALL),  # Sapodilla Cayes: Belize holds them
    (-87.82, 13.37, -87.78, 13.42, "222", "340"),
    (-80.5, -3.22, -80.38, -3.12, "604", "218"),  # Santa Clara: Ecuador
    (-78.9, 1.37, -78.83, 1.45, "170", "218"),  # south of the border's end on the coast, 1°28' N
]
# single pieces: a spot in each, the country it had gone to, and its own
SPOTS = [
    (15.4412, -4.2373, "180", "178"),  # Mbamou, in the Malebo Pool: the Republic of the Congo
    (-67.5468, -54.8995, "152", "032"),  # the end of Isla Gable: Argentina
    (27.7929, 60.45, "246", "643"),  # half of Kozliny: Russia
    (27.6082, -17.3039, "716", "894"),  # in Lake Kariba: Zambia
    (11.1007, 59.016, "752", "578"), (11.1083, 59.0405, "752", "578"), (11.2065, 59.0962, "752", "578"), (11.0776, 58.9655, "578", "752"),  # by the Iddefjord
    (24.1544, 65.7958, "752", "246"), (24.1423, 65.79, "752", "246"), (24.1611, 65.8225, "752", "246"),  # the mouth of the Torne
    (-83.9829, 46.0874, "124", "840"), (-76.3101, 44.1907, "124", "840"),  # Hart and Carleton Islands: the United States
    (13.7101, 45.5898, "380", "705"), (13.5675, 45.5174, "191", "705"),  # Slovenia's shore
    (18.4693, 42.4428, "499", "191"), (-7.414, 37.1975, "724", "620"), (-6.2568, 54.0992, "372", "826"), (9.6109, 54.8748, "208", "276"), (14.2805, 53.725, "276", "616"),
    (8.8928, 47.6562, "756", "276"), (9.0741, 47.6749, "276", "756"), (16.721, 47.7068, "040", "348"), (16.7786, 47.6795, "040", "348"),
    (108.022, 21.541, "156", "704"),
    # islands in the Mekong: Laos's (by the convention of 1926 the border keeps to the channel by the Thai bank)
    *((x, y, "764", "418") for x, y in ((105.6372, 15.5787), (103.6865, 18.3562), (104.033, 18.2703), (104.8157, 17.3321), (105.3588, 15.9153), (105.6188, 15.7091), (105.1741, 16.0712), (104.787, 17.4267),
                                        (105.3969, 15.8269), (105.4392, 15.7681), (105.5591, 15.7516), (104.8779, 16.4202), (103.5686, 18.4092), (104.1806, 18.04), (105.3811, 15.9759), (104.7779, 16.7085),
                                        (105.087, 16.1017), (103.2531, 18.3899), (104.8146, 17.2025), (104.2818, 17.8616), (104.255, 17.9125), (104.1125, 18.1112), (104.8171, 17.2713), (104.6562, 17.5547))),
    # and in the Amur and the Ussuri: Russia's
    *((x, y, "156", "643") for x, y in ((133.7044, 48.2215), (133.4841, 48.0873), (133.9864, 48.2849), (133.1574, 48.1174), (132.245, 47.7133), (134.1936, 48.3552))),
]
WAS_A_BAND = ("643", "242")  # (Russia, Fiji)
NE_LAKES = ROOT / "tools" / "downloads" / "ne10" / "ne_10m_lakes.geojson"
polys = lambda g: [g] if g.geom_type == "Polygon" else [p for x in getattr(g, "geoms", []) for p in polys(x)]
size = lambda p: math.sqrt(p.area * math.cos(math.radians(p.centroid.y)))  # (degrees across)


def read(d, name):
    return geopack.unpack(json.loads((d / f"{name}.json").read_text(encoding="utf8")))


def merged(geoms):
    """The union (the same as union_all's, 10-40 times faster here: most pieces are islands touching nothing)."""
    return shapely.disjoint_subset_union_all([p for g in geoms for p in polys(g)])


class Near:
    """Land to compare small shapes with, one by one, looking only at the pieces beside each."""
    def __init__(self, geoms, step=0.5):
        self.ps = []
        for p in (q for g in geoms for q in polys(g)):
            w, s, e, n = p.bounds
            if len(p.exterior.coords) < 400:
                self.ps.append(p)
                continue
            for i in range(math.floor(w / step), math.ceil(e / step)):  # (big pieces in squares, so each look is short)
                for j in range(math.floor(s / step), math.ceil(n / step)):
                    self.ps += polys(tlkit.polygonal(shapely.clip_by_rect(p, i * step, j * step, (i + 1) * step, (j + 1) * step)))
        self.tree = shapely.STRtree(self.ps)

    def shared(self, q):  # the area of q on this land
        return sum(shapely.make_valid(self.ps[k]).intersection(q).area for k in self.tree.query(q, predicate="intersects"))

    def beside(self, q, d):
        return len(self.tree.query(q, predicate="dwithin", distance=d)) > 0


def lines(geoms):
    ls = [q for g in geoms for q in getattr(g, "geoms", [g]) if q.geom_type == "LineString" and q.length > 0]
    return [tlkit.rounded(q, 4)["coordinates"] for q in ls]


def today():
    hd = json.loads((DHD / "index.json").read_text(encoding="utf8"))["tiles"]
    for what, (x, y) in SHRUNK.items():
        near = [t for t in hd if t[1] < x + 4 and t[3] > x - 4 and t[2] < y + 4 and t[4] > y - 4]
        T = {t[0]: read(DHD, t[0]) for t in near}
        shapes = {n: {f["id"]: shapely.make_valid(shape(f["geometry"])) for f in t["features"]} for n, t in T.items()}
        U = merged([g for fs in shapes.values() for g in fs.values()])
        old = max((shapely.Polygon(r) for p in polys(U) for r in p.interiors if shapely.Polygon(r).buffer(0.3).contains(shapely.Point(x, y))), key=lambda q: q.area, default=None)
        if old is None:
            print(f"{what}: as it is now already")
            continue
        Z = old.buffer(0.01)
        ten = [read(D10, f"{i}_{j}") for i in range(math.floor(Z.bounds[0] / DEG), math.floor(Z.bounds[2] / DEG) + 1) for j in range(math.floor(Z.bounds[1] / DEG), math.floor(Z.bounds[3] / DEG) + 1)]
        land = {}
        for t in ten:
            for f in t["features"]:
                land.setdefault(f["id"], []).append(shapely.make_valid(shape(f["geometry"])))
        land = {i: tlkit.polygonal(merged(v).intersection(Z)) for i, v in land.items()}
        dry = shapely.union_all(list(land.values()))
        if old.intersection(dry).area < 0.5 * old.area:
            print(f"{what}: as it is now already")
            continue
        n = 0
        for name, w, s, e, no in near:
            cell = box(w, s, e, no)
            if not Z.intersects(cell):
                continue
            t, fs = T[name], shapes[name]
            for i in set(fs) | set(land):
                a, b = fs.get(i, shapely.Polygon()), land.get(i, shapely.Polygon()).intersection(cell)
                g = tlkit.polygonal(shapely.union_all([a.difference(Z), b], grid_size=1e-5))
                fs[i] = g
            t["features"] = [{"type": "Feature", "id": i, "geometry": tlkit.rounded(g, 4)} for i, g in fs.items() if not g.is_empty]
            for k in ("coast", "borders"):
                mine = shape(t[k]).difference(Z)
                theirs = shapely.union_all([shape(q[k]) for q in ten]).intersection(Z).intersection(cell)
                t[k]["coordinates"] = lines([mine, theirs])
            (DHD / f"{name}.json").write_text(geopack.dumps(t, separators=(",", ":")), encoding="utf8")
            n += 1
        print(f"{what}: {old.area:.2f} square degrees of water before, {old.difference(dry).area:.2f} now; {n} tiles")


def one_tile(job):
    name, near = job
    ix, iy = map(int, name.split("_"))
    cell = box(ix * DEG, iy * DEG, (ix + 1) * DEG, (iy + 1) * DEG)
    t = read(D10, name)
    L10 = Near([shapely.make_valid(shape(f["geometry"])) for f in t["features"]])
    H = {}
    for n in near:
        for f in read(DHD, n)["features"]:
            H.setdefault(f["id"], []).append(shapely.make_valid(shape(f["geometry"])))
    ps = polys(merged([g for v in H.values() for g in v]))
    H = {i: Near(v) for i, v in H.items()}
    inner = [p for p in ps if SMALL_10 <= size(p) < 1]  # (islands, in the lakes too)
    tree = shapely.STRtree(inner)
    edge = shapely.box(*cell.buffer(0.9).bounds).exterior
    inside = lambda g: shapely.clip_by_rect(g, *cell.bounds)
    cut = lambda g: tlkit.rounded(tlkit.polygonal(shapely.simplify(g, 0.002)), 4)
    out, count = [], [0, 0]
    for p in ps:
        for r in p.interiors:
            q = shapely.Polygon(r)
            if size(q) < SMALL_10:
                continue
            a = inside(q)
            if a.area > 2e-6 and L10.shared(a) > 0.8 * a.area:
                held = [inner[k] for k in tree.query(q, predicate="contains")]
                out.append((size(q), {"k": "lake"}, None, cut(q.difference(shapely.union_all(held)) if held else q)))
                count[0] += 1
    for p in inner:
        if inside(p).area > 2e-6 and not L10.beside(p, 5e-4) and not shapely.dwithin(p, edge, 1e-3):
            out.append((size(p), {"k": "isle"}, max(H, key=lambda i: H[i].shared(p)), cut(shapely.Polygon(p.exterior))))
            count[1] += 1
    t.pop("small", None)
    if out:
        out.sort(key=lambda o: -o[0])
        t["small"] = {"type": "FeatureCollection", "features": [{"type": "Feature", **({"id": i} if i else {}), "properties": {**k, "s": round(s, 3)}, "geometry": g} for s, k, i, g in out if g["coordinates"]]}
    (D10 / f"{name}.json").write_text(geopack.dumps(t, separators=(",", ":")), encoding="utf8")
    return name, *count


def tiles():
    t0 = time.time()
    hd = json.loads((DHD / "index.json").read_text(encoding="utf8"))["tiles"]
    jobs = []
    for name, w, s, e, n in json.loads((D10 / "index.json").read_text(encoding="utf8"))["tiles"]:
        near = [t[0] for t in hd if t[1] < e + 1 and t[3] > w - 1 and t[2] < n + 1 and t[4] > s - 1]
        if near:
            jobs.append((name, near))
    jobs.sort(key=lambda x: -sum((DHD / f"{n}.json").stat().st_size for n in x[1]))
    with ProcessPoolExecutor(5) as pool:
        done = list(pool.map(one_tile, jobs))
    print(f"world-10m: {sum(d[1] for d in done)} lakes and {sum(d[2] for d in done)} islands put in; {sum(p.stat().st_size for p in D10.glob('*.json')) // 1024} KB ({time.time() - t0:.0f} s)")


def ids():
    import geopandas as gpd
    import build_world_detail as W
    t0 = time.time()
    ne = gpd.read_file(W.NE10 / "ne_10m_admin_0_countries.geojson")
    ne["geometry"] = shapely.make_valid(ne.geometry.values)
    named = W.assign_ids(ne, W.world50())
    tree = shapely.STRtree([p for _, p in named])
    real = {i: shapely.STRtree([p for j, p in named if j == i]) for i in WAS_A_BAND}
    # (Point Roberts, the bit of Washington State south of Canada's 49th parallel, was one shape with Canada: cut off along it)
    ROBERTS, LINE = shapely.Point(-123.06, 48.985), 49.0021
    south, losers = box(-123.25, 48.9, -122.95, LINE), {o[4] for o in OWNERS} | {o[2] for o in SPOTS}

    def own(i, ring):
        if i not in real and i not in losers:
            return i
        c = shapely.make_valid(shapely.Polygon(ring)).representative_point()
        if i in real:
            d = c.distance(real[i].geometries[real[i].nearest(c)])
            if d > 0.45:
                return named[tree.nearest(c)][0]
        for w, s, e, n, a, b, *whole in OWNERS:
            if i == a and w < c.x < e and s < c.y < n and (whole or named[tree.nearest(c)][0] == b):
                return b
        for x, y, a, b in SPOTS:
            if i == a and abs(c.x - x) < 0.3 and abs(c.y - y) < 0.3 and shapely.make_valid(shapely.Polygon(ring)).covers(shapely.Point(x, y)):
                return b
        return i

    def give(fs, j, qs):
        f = next((f for f in fs if f["id"] == j), None)
        if f is None:
            fs.append({"type": "Feature", "id": j, "geometry": {"type": "MultiPolygon", "coordinates": qs}})
        else:
            g = f["geometry"]
            f["geometry"] = {"type": "MultiPolygon", "coordinates": (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]) + qs}

    def put_right(t):
        n, fs = {}, t["features"]
        for f in list(fs):
            g = f["geometry"]
            keep, gone = [], {}
            for q in g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]:
                j = own(f["id"], q[0])
                (keep if j == f["id"] else gone.setdefault(j, [])).append(q)
                if f["id"] == "124" and j == "124" and "borders" in t and shapely.Polygon(q[0]).covers(ROBERTS):
                    p = shapely.Polygon(q[0], q[1:])
                    rest, cut = [tlkit.rounded(tlkit.polygonal(x), 4) for x in (p.difference(south), p.intersection(south))]
                    assert rest["type"] == cut["type"] == "Polygon", (rest["type"], cut["type"])
                    keep[-1], cut = rest["coordinates"], cut["coordinates"]
                    gone.setdefault("840", []).append(cut)
                    xs = sorted(x for x, y in cut[0] if abs(y - LINE) < 1e-3)
                    t["borders"]["coordinates"].append([[xs[0], round(LINE, 4)], [xs[-1], round(LINE, 4)]])
            if gone:
                f["geometry"] = {"type": "MultiPolygon", "coordinates": keep}
                if not keep:
                    fs.remove(f)
                for j, qs in gone.items():
                    give(fs, j, qs)
                    n[f["id"], j] = n.get((f["id"], j), 0) + len(qs)
        for f in t.get("small", {"features": []})["features"]:
            if f.get("id"):
                g = f["geometry"]
                j = own(f["id"], g["coordinates"][0] if g["type"] == "Polygon" else g["coordinates"][0][0])
                if j != f["id"]:
                    n[f["id"], j] = n.get((f["id"], j), 0) + 1
                    f["id"] = j
        return n

    def joined(t):
        """Pieces of one country that share an edge made one, and the border along it taken out: an island given back in two parts (Agathonisi, Corisco) kept a border across it"""
        gone = set()
        for f in t["features"]:
            g = f["geometry"]
            if g["type"] != "MultiPolygon" or len(g["coordinates"]) < 2:
                continue
            qs, at, with_ = g["coordinates"], {}, {}
            for k, q in enumerate(qs):
                for r in q:
                    for a, b in zip(map(tuple, r), map(tuple, r[1:])):
                        at.setdefault((a, b) if a < b else (b, a), set()).add(k)
            for e, ks in at.items():
                if len(ks) > 1:
                    gone.add(e)
                    group = set().union(*(with_.get(k, {k}) for k in ks))
                    with_.update({k: group for k in group})
            done = {id(x): x for x in with_.values()}.values()
            new = [tlkit.polygonal(shapely.union_all([shapely.make_valid(shapely.Polygon(qs[k][0], qs[k][1:])) for k in x])) for x in done]
            if new:
                g["coordinates"] = [q for k, q in enumerate(qs) if k not in with_] + [[[list(p) for p in r.coords] for r in (p.exterior, *p.interiors)] for x in new for p in polys(x)]
        if gone:
            out = []
            for ln in t["borders"]["coordinates"]:
                run = [ln[0]]
                for a, b in zip(ln, ln[1:]):
                    if ((tuple(a), tuple(b)) if tuple(a) < tuple(b) else (tuple(b), tuple(a))) in gone:
                        out.append(run)
                        run = [b]
                    else:
                        run.append(b)
                out.append(run)
            t["borders"]["coordinates"] = [r for r in out if len(r) > 1]
        return len(gone)

    files = [d / f"{t[0]}.json" for d in (D10, DHD) for t in json.loads((d / "index.json").read_text(encoding="utf8"))["tiles"]]
    for what, ps in (("world-10m", files[:sum(p.parent == D10 for p in files)]), ("world-hd", files[sum(p.parent == D10 for p in files):]), ("world-small.json", [ROOT / "data" / "world-small.json"])):
        total, k, cut = {}, 0, 0
        for p in ps:
            t = geopack.unpack(json.loads(p.read_text(encoding="utf8")))
            if what == "world-small.json":
                n, c = put_right({"features": [], "small": t}), 0
            else:
                n, c = put_right(t), joined(t) if "borders" in t else 0
            cut += c
            if n or c:
                k += 1
                p.write_text(geopack.dumps(t, separators=(",", ":")), encoding="utf8")
            for key, v in n.items():
                total[key] = total.get(key, 0) + v
        print(f"{what}: {sum(total.values())} pieces in {k} files: " + ", ".join(f"{a} -> {b} {v}" for (a, b), v in sorted(total.items(), key=lambda x: -x[1])) + f"; {cut} edges between pieces of one country taken out ({time.time() - t0:.0f} s)", flush=True)


def far():
    t0 = time.time()
    ix = json.loads((D10 / "index.json").read_text(encoding="utf8"))
    by, small = {}, {}
    for t in ix["tiles"]:
        d = read(D10, t[0])
        for f in d["features"]:
            by.setdefault(f["id"], []).append(shapely.make_valid(shape(f["geometry"])))
        for f in d.get("small", {"features": []})["features"]:  # (whole, and in each tile they touch: once here)
            if f["properties"]["s"] >= SMALL_50:
                g = shapely.make_valid(shape(f["geometry"]))
                small[tuple(round(v, 3) for v in g.bounds)] = (f["properties"]["k"], f.get("id"), g)
    by = {i: merged(v) for i, v in by.items()}
    U = merged(by.values())
    land = tlkit.land()
    big = json.loads((ROOT / "data" / "lakes.json").read_text(encoding="utf8"))
    L = shapely.union_all([shapely.make_valid(shape(f["geometry"])) for f in geopack.unpack(big)["features"]])
    dry = Near([land.difference(L)], 5)
    land = Near([land], 5)
    cut = lambda p: tlkit.rounded(tlkit.polygonal(shapely.simplify(p, 0.012)), 3)
    known = Near([shapely.make_valid(shape(f["geometry"])) for f in json.loads(NE_LAKES.read_text(encoding="utf8"))["features"]])
    river = lambda q: 4 * math.pi * q.area / q.length ** 2 < 0.12 and known.shared(q) < 0.6 * q.area
    lakes, isles, rivers = [], [], 0
    for q in [shapely.Polygon(r) for p in polys(U) for r in p.interiors] + [g for k, _, g in small.values() if k == "lake"]:
        if size(q) >= SMALL_50 and dry.shared(q) > 0.6 * q.area:
            if river(q):
                rivers += 1
                part = shapely.union_all([shapely.make_valid(known.ps[k]).intersection(q) for k in known.tree.query(q, predicate="intersects")])
                lakes += [(size(g), g) for g in polys(part) if size(g) >= SMALL_50 and dry.shared(g) > 0.6 * g.area]  # (Poyang Lake, joined to the Yangtze)
            else:
                lakes.append((size(q), q))
    for k, i, g in small.values():
        if k == "isle" and i != "T-010" and not land.beside(g, 0):
            isles.append((size(g), i, g))
    for i, g in by.items():
        if i == "T-010":  # (Antarctica: its ice shelves and islands under them, not its coast)
            continue
        for p in polys(g):
            if SMALL_50 <= size(p) < 1.5 and not land.beside(p, 0):
                isles.append((size(p), i, p))
    lakes.sort(key=lambda x: -x[0]); isles.sort(key=lambda x: -x[0])
    out = {"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {"k": "lake", "s": round(s, 3)}, "geometry": cut(q)} for s, q in lakes]
           + [{"type": "Feature", "id": i, "properties": {"k": "isle", "s": round(s, 3)}, "geometry": cut(p)} for s, i, p in isles]}
    p = ROOT / "data" / "world-small.json"
    p.write_text(geopack.dumps(out, separators=(",", ":")), encoding="utf8")
    print(f"world-small.json: {len(lakes)} lakes ({rivers} bits of river left out), {len(isles)} islands, {p.stat().st_size // 1024} KB ({time.time() - t0:.0f} s); biggest: {[(round(s, 2), [round(v, 1) for v in q.centroid.coords[0]]) for s, q in lakes[:5]]}, {[(round(s, 2), i, [round(v, 1) for v in p.centroid.coords[0]]) for s, i, p in isles[:8]]}")


if __name__ == "__main__":
    {"today": today, "tiles": tiles, "ids": ids, "far": far}[sys.argv[1]]()
