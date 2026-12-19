"""Australia's timeline (Australia_plan.md; on the data-driven engine 2026-12-19): the colonies splitting from New South
Wales, Federation and the territories. The years are the part cards' (data/au-parts.json)."""
from timelines._info import self_years

TITLE = "How Australia's states formed"
KIND = "parts"
MAP = "au"
GROUP = "country"
SUBJECTS = ["AUS"]
MIN, MAX = 1788, 1915
PARTS = self_years("au-parts.json")
STOPS = [
    (1788, "New South Wales, the first colony (the First Fleet)"),
    (1825, "Van Diemen's Land (Tasmania) splits from New South Wales"),
    (1829, "The Swan River Colony (Western Australia), a free settlement"),
    (1836, "South Australia, a free colony with no convicts"),
    (1851, "Victoria splits from New South Wales"),
    (1859, "Queensland splits from New South Wales"),
    (1901, "Federation: the six colonies become the states of Australia"),
    (1911, "The Northern Territory (from South Australia) and the ACT (from New South Wales)"),
    (1915, "Jervis Bay Territory: a seaport for Canberra"),
]
CREDIT = ""
PREV, NEXT = "Previous state to join", "Next state to join"
