"""Helpers for the timeline modules: the years already in a country map's part facts."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import geopack  # noqa: E402


def parts_info(name):
    """The part list of a country map (data/states.json, data/au-parts.json...)."""
    return geopack.load(ROOT / "data" / name)


def self_years(name):
    """{part id: [(year, "@")]}: each part becomes itself in its info's "year" (the statehood timelines)."""
    return {c["id"]: [(c["info"]["year"], "@")] for c in parts_info(name) if c.get("info", {}).get("year")}
