"""Builds Earth mode's stage 2 data (jobs/geoscience.md): the ocean currents and the winds, as lines drawn in the way they
flow, into data/earth/currents.json and data/earth/winds.json.

Drawn by hand from the standard maps of the ocean's surface circulation and the global wind belts (NOAA's and the
usual textbook figures): the shapes are general, not measured. Each current is a list of points [lon, lat] in the
direction it flows (longitudes past 180 allowed while drawing: they're wrapped and the lines cut at the date line);
the build smooths them (a curve through the points, about every 0.7 degrees).

Seasons (js/earth.js shows a month): "months" lists the months a current or wind is there (the monsoons); "rev" the months
a current flows the other way (the Somali Current); "shift" how far a wind belt or jet stream moves north and south with
the seasons (1: with the tropical rain belt, about 5 degrees each way; 0: fixed).

  python tools/build_flows.py
"""
import json
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import geopack  # noqa: E402 (map files with their coordinates packed small)

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "earth"

# id: name, warm or cold, ocean, typical speed, a note, facts, points (downstream)
CURRENTS = [
    ("gulf", "Gulf Stream", "warm", "Atlantic", "up to about 9 km/h (2.5 m/s)",
     "A fast, narrow river of warm water from the Gulf of Mexico up the American coast and out across the Atlantic.",
     [["Carries", "about 30 million m³ of water a second off Florida, 150 million by Newfoundland"]],
     [[-80.6, 24.8], [-80, 27.5], [-79.6, 30.5], [-77.8, 33], [-75.3, 35.3], [-71.5, 37.4], [-66, 39.2], [-59, 40.7], [-51, 42.2]]),
    ("nad", "North Atlantic Drift", "warm", "Atlantic", "about 1 km/h",
     "The Gulf Stream's continuation towards Europe: why Britain, Ireland and Norway are milder than Labrador at the same latitude.",
     [["Also called", "the North Atlantic Current"]],
     [[-48, 43.5], [-40, 46.5], [-31, 49.5], [-22, 52.5], [-14, 55.5], [-7, 58.5], [1, 61.5], [7, 64.5], [13, 68], [18, 71]]),
    ("canary", "Canary Current", "cold", "Atlantic", "about 1 km/h",
     "Flows south past Portugal and north-west Africa, part of the North Atlantic's great clockwise loop.",
     [["Brings", "cool water and fog to the Sahara's Atlantic coast"]],
     [[-14.5, 43], [-13.5, 38.5], [-12.5, 34], [-14.5, 29.5], [-17, 25], [-19, 20.5], [-21, 16]]),
    ("nec-atl", "North Equatorial Current (Atlantic)", "warm", "Atlantic", "about 1 km/h",
     "Carries water west across the tropical Atlantic, pushed by the trade winds, to the Caribbean.",
     [], [[-22, 15], [-31, 14.5], [-40, 14.5], [-49, 14.5], [-56, 15]]),
    ("caribbean", "Caribbean Current", "warm", "Atlantic", "about 1–2 km/h",
     "Flows west through the Caribbean Sea and into the Gulf of Mexico, where it becomes the Loop Current and feeds the Gulf Stream.",
     [], [[-60, 13.5], [-67, 13.8], [-74, 14.5], [-80, 16], [-85, 19.5], [-86.5, 23], [-86, 26], [-84, 25.5], [-82, 24.5]]),
    ("labrador", "Labrador Current", "cold", "Atlantic", "about 1 km/h",
     "Brings Arctic water and icebergs south past Labrador to Newfoundland, where it meets the Gulf Stream in the fog of the Grand Banks.",
     [["Known for", "carrying the iceberg that sank the Titanic (1912)"]],
     [[-63, 66.5], [-59, 62.5], [-56, 58], [-54, 53.5], [-52, 49.5], [-50.5, 45.5]]),
    ("egc", "East Greenland Current", "cold", "Atlantic", "about 1 km/h",
     "Carries sea ice and cold water south out of the Arctic along Greenland's east coast.",
     [], [[-8, 79.5], [-14, 75], [-20, 71], [-26, 67.5], [-33, 64.5], [-40, 61], [-44.5, 59.5]]),
    ("sec-atl", "South Equatorial Current (Atlantic)", "warm", "Atlantic", "about 1–2 km/h",
     "Flows west just south of the Equator, from Africa towards Brazil, where it splits north and south.",
     [], [[8, -1.5], [0, -2.5], [-9, -3.5], [-18, -4.5], [-26, -5.5], [-32, -6.5]]),
    ("brazil", "Brazil Current", "warm", "Atlantic", "about 1 km/h",
     "Flows south along Brazil's coast, the South Atlantic's warm western current, until it meets the cold Falklands Current.",
     [], [[-35, -9], [-37, -14], [-39, -19], [-41.5, -23.5], [-45.5, -26.5], [-49, -30.5], [-52, -35], [-53.5, -38]]),
    ("benguela", "Benguela Current", "cold", "Atlantic", "about 1 km/h",
     "Cold, rich water flowing north along south-west Africa; it keeps the Namib Desert dry and its seas full of fish.",
     [["Known for", "one of the world's richest fishing grounds, from upwelling cold water"]],
     [[17.5, -34.5], [15.5, -30.5], [13.5, -26], [11.5, -21], [9, -15.5], [5, -9.5]]),
    ("falklands", "Falklands Current", "cold", "Atlantic", "about 1–2 km/h",
     "A branch of the Antarctic Circumpolar Current flowing north along Argentina.",
     [["Also called", "the Malvinas Current"]],
     [[-63.5, -55], [-61.5, -50.5], [-59.5, -46.5], [-57.5, -42.5], [-55.5, -38.5]]),
    ("guinea", "Guinea Current", "warm", "Atlantic", "about 1 km/h",
     "Flows east along West Africa's coast into the Gulf of Guinea.",
     [], [[-14, 7.5], [-8, 5], [-2, 4.8], [4, 4.2], [8.5, 3.5]]),
    ("kuroshio", "Kuroshio", "warm", "Pacific", "up to about 7 km/h (2 m/s)",
     "The Pacific's Gulf Stream: a fast warm current flowing north-east past Taiwan and Japan.",
     [["Name", "Japanese for 'black current', from its deep blue water"]],
     [[122.3, 21.5], [122.5, 24.5], [125.5, 27.5], [129.5, 30.5], [134, 32.8], [139, 34.8], [144, 36.5], [148, 37.5]]),
    ("npc", "North Pacific Current", "warm", "Pacific", "about 0.5 km/h",
     "Carries the Kuroshio's water slowly east across the North Pacific to North America.",
     [["Also called", "the North Pacific Drift"]],
     [[150, 38.5], [160, 40], [170, 41], [180, 42], [190, 43], [200, 44], [210, 45], [220, 46], [228, 46.5]]),
    ("california", "California Current", "cold", "Pacific", "about 1 km/h",
     "Flows south along the American west coast, bringing cool water and summer fog to San Francisco.",
     [], [[-127, 48], [-126, 44], [-124.5, 40], [-122, 36], [-119, 32], [-116, 27.5], [-113.5, 23.5]]),
    ("alaska", "Alaska Current", "warm", "Pacific", "about 1 km/h",
     "Turns north and west round the Gulf of Alaska, keeping the coast's ports free of ice.",
     [], [[-133, 48.5], [-136, 53], [-141, 57], [-147, 59.3], [-154, 57.8], [-161, 55.5], [-168, 53]]),
    ("oyashio", "Oyashio", "cold", "Pacific", "about 1 km/h",
     "Cold, rich water flowing south from the Bering Sea past Kamchatka to northern Japan, where it meets the Kuroshio.",
     [["Name", "Japanese for 'parent current', for the fish it feeds"]],
     [[164, 58], [161.5, 55], [158, 51], [153.5, 47], [148.5, 43], [144.5, 40]]),
    ("nec-pac", "North Equatorial Current (Pacific)", "warm", "Pacific", "about 1 km/h",
     "The longest westward current: across the whole Pacific north of the Equator, from Central America to the Philippines.",
     [], [[-108, 13], [-122, 13], [-136, 13], [-150, 13], [-164, 13], [-178, 13], [168, 13], [154, 13.2], [140, 13.6], [128, 14.5]]),
    ("ecc", "Equatorial Counter Current", "warm", "Pacific", "about 1 km/h",
     "Flows east between the two westward equatorial currents, carrying water back across the Pacific.",
     [["Note", "it strengthens in El Niño years, when warm water heads east"]],
     [[130, 6], [144, 6.5], [158, 7], [172, 7], [186, 7], [200, 7], [214, 7], [228, 7], [242, 7], [254, 7.5]]),
    ("sec-pac", "South Equatorial Current (Pacific)", "warm", "Pacific", "about 1–2 km/h",
     "Flows west along and just south of the Equator, from South America towards Australia, pushed by the trade winds.",
     [], [[-82, -2.5], [-96, -3], [-110, -3.2], [-124, -3.8], [-138, -4.8], [-152, -6], [-166, -7.5], [-180, -9], [166, -11], [154, -13.5]]),
    ("eac", "East Australian Current", "warm", "Pacific", "up to about 7 km/h",
     "Flows south down Australia's east coast, carrying tropical water (and fish) towards Sydney and Tasmania.",
     [["Known for", "the current the turtles ride in Finding Nemo"]],
     [[154.5, -14], [154.2, -19], [153.9, -24], [153.6, -28.5], [152.3, -32.5], [151.2, -35.5], [151.8, -38.5]]),
    ("humboldt", "Humboldt Current", "cold", "Pacific", "about 1 km/h",
     "Cold water flowing north along Chile and Peru: the world's biggest fishery, and the reason the Atacama is so dry.",
     [["Also called", "the Peru Current"], ["Known for", "El Niño, when it weakens and the fish leave"]],
     [[-75.5, -45], [-75, -40], [-74, -35], [-72.8, -30], [-72, -25], [-72.5, -20], [-76.5, -14.5], [-79.5, -9], [-81.5, -4], [-83, -1]]),
    ("agulhas", "Agulhas Current", "warm", "Indian", "up to about 7 km/h (2 m/s)",
     "One of the fastest currents: south down Africa's east coast, then sharply back east south of Cape Agulhas.",
     [["Known for", "freak waves where it meets storms from the south"]],
     [[40.5, -11], [40.8, -16], [36, -23], [33, -27], [31, -30], [28.5, -33], [25.5, -35], [21.5, -37], [19, -39], [22, -40.5], [28, -40]]),
    ("sec-ind", "South Equatorial Current (Indian)", "warm", "Indian", "about 1 km/h",
     "Flows west across the Indian Ocean from Australia towards Madagascar.",
     [], [[112, -12], [102, -12], [92, -12.5], [82, -13], [72, -13.5], [62, -14.5], [52, -14]]),
    ("wac", "West Australian Current", "cold", "Indian", "about 1 km/h",
     "A slow, broad current flowing north off Western Australia, closing the Indian Ocean's southern loop.",
     [], [[112, -35], [113.5, -31], [113.5, -26], [112, -21], [108.5, -17]]),
    ("somali", "Somali Current", "warm", "Indian", "up to about 13 km/h in summer",
     "Flows north along the Horn of Africa in the summer monsoon, and turns round to flow south in winter: the only big current that reverses each year.",
     [["Flows", "north from April to October, south from November to March"]],
     [[40, -4], [43, 0], [47, 4], [50.5, 8], [53.5, 11]], {"rev": [11, 12, 1, 2, 3]}),
    ("swmc", "Southwest Monsoon Current", "warm", "Indian", "about 1–2 km/h",
     "In the summer monsoon the winds push the sea east, south of India and Sri Lanka, into the Bay of Bengal.",
     [["When", "June to September"]],
     [[55, 9.5], [62, 9.5], [70, 7.5], [77, 5], [83, 5.5], [88, 8.5]], {"months": [6, 7, 8, 9]}),
    ("nemc", "Northeast Monsoon Current", "warm", "Indian", "about 1–2 km/h",
     "In the winter monsoon the flow turns round: west from the Bay of Bengal, south of Sri Lanka, towards Africa.",
     [["When", "December to March"]],
     [[92, 6.5], [86, 5], [80, 4.5], [74, 4.5], [66, 5], [58, 5.5], [52, 4.5]], {"months": [12, 1, 2, 3]}),
    ("acc", "Antarctic Circumpolar Current", "cold", "Southern", "about 1 km/h, but up to 4 km deep",
     "The only current that flows all the way round the world, east round Antarctica: the biggest of all.",
     [["Carries", "about 130 million m³ of water a second, over 100 times all the world's rivers"]],
     [[-68, -57], [-50, -55.5], [-30, -53], [-10, -50.5], [10, -48.5], [30, -47.5], [50, -47.5], [70, -48.5], [90, -50],
      [110, -51.5], [130, -52.5], [150, -54], [170, -56], [190, -58], [210, -59.5], [230, -60], [250, -60], [270, -59.5], [292, -57]]),
    ("transpolar", "Transpolar Drift", "cold", "Arctic", "about 2 km a day",
     "Carries Arctic sea ice from Siberia across the North Pole and out past Greenland.",
     [["Known for", "carrying Nansen's ship Fram across the Arctic (1893–1896)"]],
     [[150, 77], [125, 81.5], [80, 86], [20, 86], [-2, 82.5], [-5, 79.5]]),
]

# the wind belts: id: name, kind, the cell they belong to, a note, facts, how to draw them
WINDS = [
    ("trades-n", "North-east trade winds", "trade", "Hadley",
     "Steady winds blowing from the north-east towards the Equator, bent west by the Earth's spin: the winds that carried sailing ships to the Americas.",
     [["Where", "between about 30°N and the Equator"], ["Blow from", "the north-east"]], ("band", 28, 6, -1)),
    ("trades-s", "South-east trade winds", "trade", "Hadley",
     "Steady winds blowing from the south-east towards the Equator: the southern half of the trade winds.",
     [["Where", "between about 30°S and the Equator"], ["Blow from", "the south-east"]], ("band", -28, -6, -1)),
    ("westerlies-n", "Westerlies (north)", "westerly", "Ferrel",
     "Winds from the south-west that carry the weather from west to east across North America, the Atlantic and Europe.",
     [["Where", "between about 30°N and 60°N"], ["Blow from", "the south-west"]], ("band", 34, 54, 1)),
    ("westerlies-s", "Westerlies (south): the Roaring Forties", "westerly", "Ferrel",
     "Strong winds from the north-west with little land to slow them: the Roaring Forties, Furious Fifties and Screaming Sixties of the sailors.",
     [["Where", "between about 30°S and 60°S"], ["Blow from", "the north-west"]], ("band", -34, -54, 1)),
    ("polar-n", "Polar easterlies (north)", "polar", "Polar",
     "Cold, dry winds flowing out from the Arctic towards the west.",
     [["Where", "north of about 60°N"], ["Blow from", "the north-east"]], ("band", 76, 63, -1)),
    ("polar-s", "Polar easterlies (south)", "polar", "Polar",
     "Cold winds flowing out from Antarctica towards the west.",
     [["Where", "south of about 60°S"], ["Blow from", "the south-east"]], ("band", -76, -63, -1)),
    ("jet-polar-n", "Polar jet stream (north)", "jet", None,
     "A narrow river of fast wind about 10 km up, flowing west to east and meandering between about 40°N and 65°N; its waves steer storms.",
     [["Speed", "often 150–300 km/h"], ["Height", "about 9–12 km"], ["Known for", "speeding up eastbound flights across the Atlantic"]], ("jet", 52, 9, 4, 0.0)),
    ("jet-sub-n", "Subtropical jet stream (north)", "jet", None,
     "A higher, steadier jet stream near 30°N, where the Hadley and Ferrel cells meet.",
     [["Speed", "often 150–250 km/h"], ["Height", "about 12–16 km"]], ("jet", 29, 3, 3, 1.0)),
    ("jet-polar-s", "Polar jet stream (south)", "jet", None,
     "The southern polar jet, flowing west to east round Antarctica between about 45°S and 65°S.",
     [["Speed", "often 150–300 km/h"]], ("jet", -55, 6, 4, 0.5)),
    ("jet-sub-s", "Subtropical jet stream (south)", "jet", None,
     "The southern subtropical jet near 30°S.",
     [["Speed", "often 150–250 km/h"]], ("jet", -29, 2.5, 3, 2.0)),
    ("monsoon-sw", "South-west monsoon", "monsoon", None,
     "In summer the land of South Asia heats up and draws in moist air from the Indian Ocean: the monsoon rains, which most of India's farms depend on.",
     [["When", "June to September"], ["Brings", "about three quarters of India's rain"]],
     ("lines", [[[42, -3], [50, 4], [60, 11], [70, 17], [76, 22]], [[55, -6], [62, 1], [70, 7], [78, 12], [84, 18], [88, 24]],
                [[70, -6], [77, 0], [84, 6], [90, 12], [93, 19], [94, 25]], [[85, -5], [91, 1], [96, 7], [99, 13], [101, 19]]])),
    ("monsoon-ne", "North-east monsoon", "monsoon", None,
     "In winter the flow turns round: cool, dry air blows out from the Asian land towards the sea; dry weather for most of India.",
     [["When", "December to March"], ["Brings", "rain to south-east India and Sri Lanka"]],
     ("lines", [[[78, 28], [74, 21], [70, 14], [64, 8], [57, 3]], [[90, 26], [86, 19], [82, 12], [77, 6], [70, 1]],
                [[102, 22], [97, 15], [91, 9], [85, 3], [78, -2]]])),
]
# months a wind is there, and how far it moves with the seasons (see the docstring)
WIND_SEASON = {"monsoon-sw": {"months": [6, 7, 8, 9], "shift": 0}, "monsoon-ne": {"months": [12, 1, 2, 3], "shift": 0},
               "jet-polar-n": {"shift": 2}}


def unwrap(pts):
    """Longitudes made continuous (each within 180 degrees of the one before), so the curve doesn't go the long way round."""
    out = [list(pts[0])]
    for lon, lat in pts[1:]:
        while lon - out[-1][0] > 180: lon -= 360
        while out[-1][0] - lon > 180: lon += 360
        out.append([lon, lat])
    return out


def catmull(pts, step=0.7):
    """A smooth curve through the points (centripetal enough for these gentle shapes), about every `step` degrees."""
    pts = unwrap(pts)
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        n = max(1, int(math.hypot(p2[0] - p1[0], p2[1] - p1[1]) / step))
        for k in range(n):
            t = k / n
            out.append([0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                               + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t * t * t) for j in (0, 1)])
    out.append(pts[-1])
    return out


def wrap_split(line):
    """Longitudes into -180..180, the line cut where it crosses the date line (a point on 180 each side)."""
    pieces, cur = [], []
    for lon, lat in line:
        w = ((lon + 180) % 360) - 180
        if cur and abs(w - cur[-1][0]) > 180:
            plon, plat = cur[-1]
            edge = 180 if plon > 0 else -180
            nlon = w + (360 if edge == 180 else -360)
            u = (edge - plon) / (nlon - plon)
            ylat = plat + (lat - plat) * u
            cur.append([edge, ylat]); pieces.append(cur); cur = [[-edge, ylat]]
        cur.append([w, lat])
    pieces.append(cur)
    r = lambda l: [[round(x, 3), round(y, 3)] for x, y in l]
    return [r(p) for p in pieces if len(p) > 1]


def geom(lines):
    lines = [l for line in lines for l in wrap_split(line)]
    return {"type": "LineString", "coordinates": lines[0]} if len(lines) == 1 else {"type": "MultiLineString", "coordinates": lines}


def band(lat0, lat1, way):
    """A wind belt as short curved streamlines all round the world, from lat0 towards lat1, turning west (way -1) or east
    (+1) as they go (the Coriolis effect), one every 30 degrees of longitude."""
    lines = []
    for lon in range(-180, 180, 30):
        pts = []
        for k in range(9):
            t = k / 8
            lat = lat0 + (lat1 - lat0) * t
            dlon = way * 26 * (0.35 * t + 0.65 * t * t)  # (steeper at first, then bending along the belt)
            pts.append([lon + 8 + dlon, lat])
        lines.append(catmull(pts, 0.8))
    return lines


def jet(lat, amp, waves, phase):
    """A jet stream: west to east all round the world, meandering; both of its waves a whole number of times round, so the
    line meets itself again at the date line (a clean loop)."""
    w2 = round(2.3 * waves)
    pts = [[lon, lat + amp * math.sin(waves * math.radians(lon) + phase) + 0.35 * amp * math.sin(w2 * math.radians(lon) + phase * 2)]
           for lon in range(-180, 181, 3)]
    return [pts]


def main():
    feats = []
    for cid, name, kind, ocean, spd, note, facts, pts, *extra in CURRENTS:
        feats.append({"type": "Feature", "id": cid, "properties": {"id": cid, "name": name, "kind": kind, "ocean": ocean, "speed": spd,
                      "note": note, "facts": facts, **(extra[0] if extra else {})}, "geometry": geom([catmull(pts)])})
    (OUT / "currents.json").write_text(geopack.dumps({"type": "FeatureCollection", "features": feats}), encoding="utf8")
    wfeats = []
    for wid, name, kind, cell, note, facts, how in WINDS:
        lines = band(*how[1:]) if how[0] == "band" else jet(*how[1:]) if how[0] == "jet" else [catmull(l, 0.8) for l in how[1]]
        wfeats.append({"type": "Feature", "id": wid, "properties": {"id": wid, "name": name, "kind": kind, "cell": cell, "note": note,
                       "facts": facts, "shift": 1, **WIND_SEASON.get(wid, {})}, "geometry": geom(lines)})
    (OUT / "winds.json").write_text(geopack.dumps({"type": "FeatureCollection", "features": wfeats}), encoding="utf8")
    print(f"currents.json: {len(feats)} currents; winds.json: {len(wfeats)} wind belts, jet streams and monsoons")


if __name__ == "__main__":
    main()
