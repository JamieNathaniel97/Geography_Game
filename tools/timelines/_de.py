"""Shapes shared by Germany's timelines (germany.py, the story; de.py, the Länder on Germany's own map).

All approximate (drawn from today's borders and hand-placed lines), and said so on the cards:
    bw_three()     Baden-Württemberg's three Länder of 1945–1952: Württemberg-Baden (the US zone, north of the
                   Karlsruhe–Stuttgart–Ulm motorway), (South) Baden and Württemberg-Hohenzollern (the French zone)
    berlin_two()   West and East Berlin (the line between the Soviet sector and the other three)
    LINES          those borders as lines, for the Länder timeline
"""
import functools

import shapely
from shapely.geometry import LineString, Point
from shapely.ops import split

import tlkit

# The US–French zone line across Baden-Württemberg (west to east): the districts the motorway crossed went to the US
# zone. Karlsruhe, Pforzheim, Stuttgart, Böblingen, Nürtingen, Göppingen and Ulm north of it; Rastatt, Baden-Baden,
# Calw, Tübingen, Reutlingen, Münsingen and Ehingen south.
ZONE_LINE = [(7.6, 48.87), (8.25, 48.88), (8.55, 48.83), (8.72, 48.77), (8.86, 48.64), (9.05, 48.60), (9.25, 48.585),
             (9.42, 48.565), (9.62, 48.55), (9.76, 48.51), (9.81, 48.41), (9.88, 48.32), (10.4, 48.28)]
# The old Baden–Württemberg (and Hohenzollern) border, north to south, between (South) Baden and Württemberg-
# Hohenzollern: Baden-Baden, Wolfach, Villingen, Donaueschingen, Engen, Meßkirch, Pfullendorf and Überlingen west of it;
# Freudenstadt, Schramberg, Rottweil, Tuttlingen, Sigmaringen and Friedrichshafen east.
BADEN_LINE = [(8.42, 49.1), (8.42, 48.85), (8.40, 48.62), (8.30, 48.52), (8.30, 48.40), (8.36, 48.30), (8.40, 48.17),
              (8.50, 48.09), (8.56, 48.02), (8.70, 48.02), (8.75, 47.93), (8.95, 47.98), (9.10, 48.03), (9.20, 47.98),
              (9.30, 47.85), (9.40, 47.70), (9.42, 47.40)]
# The sector border through Berlin (north to south): Reinickendorf, Wedding, Tiergarten, Kreuzberg and Neukölln west of
# it; Pankow, Mitte, Friedrichshain and Treptow east.
BERLIN_LINE = [(13.36, 52.75), (13.37, 52.58), (13.385, 52.545), (13.40, 52.53), (13.39, 52.515), (13.41, 52.505),
               (13.45, 52.49), (13.50, 52.46), (13.53, 52.40), (13.49, 52.30)]


def halves(poly, line, ref):
    """poly cut by the line: (the side ref is on, the other side)."""
    parts = split(poly, LineString(line)).geoms
    a = [p for p in parts if p.distance(Point(ref)) < 1e-9 or p.contains(Point(ref))]
    if not a:
        raise ValueError("the reference point isn't on either side")
    near = tlkit.union(a)
    return near, tlkit.polygonal(poly.difference(near.buffer(1e-9)))


@functools.cache
def bw_three():
    bw = tlkit.admin1("DEU", ["Baden-Württemberg"], grow=0)
    north, south = halves(bw, ZONE_LINE, (9.18, 48.78))  # Stuttgart
    baden, wh = halves(south, BADEN_LINE, (7.85, 47.99))  # Freiburg
    return {"WB": north, "SB": baden, "WH": wh}


@functools.cache
def berlin_two():
    be = tlkit.admin1("DEU", ["Berlin"], grow=0)
    west, east = halves(be, BERLIN_LINE, (13.29, 52.50))  # Charlottenburg
    return {"W": west, "E": east}


def lines():
    """[(from, to, line)]: the borders inside Baden-Württemberg 1945–1952 and inside Berlin 1945–1990."""
    bw = tlkit.admin1("DEU", ["Baden-Württemberg"], grow=0)
    t = bw_three()
    zone = LineString(ZONE_LINE).intersection(bw)
    badn = LineString(BADEN_LINE).intersection(t["SB"].union(t["WH"]).buffer(-0.002))
    be = tlkit.admin1("DEU", ["Berlin"], grow=0)
    ber = LineString(BERLIN_LINE).intersection(be)
    return [(1945, 1952, tlkit.rounded(shapely.line_merge(shapely.union_all([zone, badn])), 3)),
            (1945, 1990, tlkit.rounded(ber, 3))]
