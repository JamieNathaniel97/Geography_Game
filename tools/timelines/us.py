"""The US statehood timeline (built 2026-11-16; on the data-driven engine 2026-12-19): 1787 to 1959. States not yet in
the Union are the sand colour; the ones joining in a year are highlighted. The years come from the state cards
(data/states.json, tools/build_us.py)."""
from timelines._info import self_years

TITLE = "How the United States grew"
KIND = "parts"
MAP = "us"
GROUP = "country"
SUBJECTS = ["USA"]
MIN, MAX = 1787, 1959
PARTS = self_years("states.json")
COUNT = ("state", "states", "All 50 states")
STOPS = []
CREDIT = ""
PREV, NEXT = "Previous state to join", "Next state to join"
