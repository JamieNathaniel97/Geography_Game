"""Saint Kitts and Nevis' 14 parishes (Saint_Kitts_and_Nevis_plan.md): the config for tools/build_country.py and the Learning
card facts. 9 on St Kitts and 5 on Nevis, the two islands as the region filter (card fact `island`). No capital games
(`noCaps`): the parishes' names already carry their towns (Saint George Basseterre, Saint Paul Charlestown...), so a capitals
game would only repeat them (a judgement call).
Card fact fields: see tools/at_facts.py; the country's own three: nature (volcano, beach or rainforest), sugar (sugar, the
railway or plantations), heritage (historic site). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/kn/wiki/); facts not found are left out.
Shapes: Natural Earth's 14 (public domain; geoBoundaries' are CC BY-SA: not used).
Names: English, "Saint" and "St." both accepted, with and without the town.
Populations: the Department of Statistics, the 2022 census: Table 2, "Population Movement by Parish 2001 - 2022", of its
census report (2021-2022; via the CARICOM statistics portal; found 2026-12-20, replacing the 2011 figures, which its 2011
column matches); they add up to 51,320, the census total (St Kitts 38,138, Nevis 13,182). Areas: measured from the shapes. No games 5 and 6 (no flags).
"""

A3, A2 = "KNA", "KN"
WINDOW = (-62.95, 17.05, -62.45, 17.48)
DETAIL = (-62.9, 17.08, -62.5, 17.45)
POP_SOURCE, POP_YEAR, TOTAL = "Department of Statistics, 2022 census", "2022", 51320
FLAGS = "no-flags"
CONT = "North America"
CAP_LL = {}

K = "Parish"
SK, NV = "St Kitts", "Nevis"


def P(saint, town, pop, area, island, **kw):
    name = f"{saint} {town}"
    short = saint.replace("Saint ", "St. "), saint.replace("Saint ", "St ")
    alt = [f"{s} {town}" for s in short if s != saint] + [f"{saint}, {town}", f"{saint} Parish"] if saint.startswith("Saint ") else [f"{saint} Parish"]
    return dict(name=name, names=alt, capital="", capAlt=[], pop=pop, area=area, **{"kind": K, **kw}), island


_P = {
    "03": P("Saint George", "Basseterre", 13652, 35, SK, kind="Parish (the capital)"),
    "11": P("Saint Peter", "Basseterre", 5667, 15, SK),
    "07": P("Saint John", "Figtree", 4416, 17, NV),
    "08": P("Saint Mary", "Cayon", 3341, 10, SK),
    "06": P("Saint John", "Capisterre", 2972, 21, SK),
    "02": P("Saint Anne", "Sandy Point", 2969, 17, SK),
    "13": P("Saint Thomas", "Middle Island", 2657, 30, SK),
    "04": P("Saint George", "Gingerland", 2323, 17, NV),
    "09": P("Saint Paul", "Capisterre", 2468, 13, SK),
    "12": P("Saint Thomas", "Lowland", 2265, 18, NV),
    "05": P("Saint James", "Windward", 2290, 32, NV),
    "01": P("Christ Church", "Nichola Town", 2064, 21, SK),
    "10": P("Saint Paul", "Charlestown", 1888, 4, NV),
    "14": P("Trinity", "Palmetto Point", 2348, 15, SK),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "03": dict(demonym="Kittitian or Nevisian", dialect="English (official); Saint Kitts Creole", dish="Stewed saltfish with spicy plantains, coconut dumplings and seasoned breadfruit", drink="Cane Spirit Rothschild (CSR) and Carib beer",
               club="Village Superstars and Garden Hotspurs", landmark="The Circus, Basseterre's Victorian clock tower", historic="Independence from Britain in 1983", known="Basseterre, the capital and cruise port",
               heritage="Independence Square, once the slave market", festival="Sugar Mas, the carnival (December–January)"),
    "13": dict(known="Middle Island and Old Road, where the English settled in 1623", heritage="The Carib petroglyphs at Old Road and Romney Manor's batik", nature="Mount Liamuiga's rainforest above"),
    "02": dict(known="Sandy Point, on the north-west coast", heritage="Brimstone Hill Fortress, the 'Gibraltar of the West Indies' (UNESCO)", unesco="Brimstone Hill Fortress National Park"),
    "06": dict(known="Capisterre and the north coast", nature="Mount Liamuiga, 1,156 m, the highest point", high="Mount Liamuiga, 1,156 m"),
    "11": dict(known="The east of Basseterre and the south-east peninsula", nature="Frigate Bay and the beaches of the peninsula"),
    "08": dict(known="Cayon on the windward coast", sugar="The St Kitts Scenic Railway, built for the sugar cane"),
    "09": dict(known="St Paul's at the northern tip", sugar="Sugar estates of the north (sugar ended in 2005)"),
    "01": dict(known="Nichola Town on the east coast", sugar="Old sugar estates of the windward coast"),
    "14": dict(known="Palmetto Point on the south-west coast", heritage="Bloody Point, where English and French settlers massacred the Kalinago (1626)"),
    "10": dict(known="Charlestown, Nevis' capital", person="Alexander Hamilton, born in Charlestown (1755 or 1757)", heritage="The Alexander Hamilton museum and the Bath Hotel"),
    "07": dict(known="Fig Tree, where Horatio Nelson married Fanny Nisbet (1787)", heritage="St John's Fig Tree Church, with the marriage record"),
    "04": dict(known="Gingerland in the south-east of Nevis", nature="Nevis Peak, 985 m, the island's volcano"),
    "05": dict(known="Windward, the north-east of Nevis", nature="Pinney's Beach is on the other side; Windward's coast faces the Atlantic"),
    "12": dict(known="Cotton Ground and the north-west of Nevis", nature="Pinney's Beach"),
}
for _c, _f in FACTS.items():
    _f["island"] = _P[_c][1]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
