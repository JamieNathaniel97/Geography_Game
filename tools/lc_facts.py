"""Saint Lucia's 10 districts (Saint_Lucia_plan.md): the config for tools/build_country.py and the Learning card facts.
The 10 districts (formerly quarters; Dauphin and Praslin long merged into Gros Islet and Micoud), as geoBoundaries draws them.
Natural Earth's 11 still have Dauphin and Praslin and lack Canaries.
Card fact fields: see tools/at_facts.py; Saint Lucia's own three: nature (peak, volcano or rainforest), beach (beach or bay),
heritage (historic site or culture). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/lc/wiki/); facts not found are left out.
Shapes: geoBoundaries LCA ADM1 (CC0), the 10; fitted to Natural Earth's outline (FILL_A3).
Names: English, with the French/Kwéyòl.
Populations: the Central Statistics Office, the 2022 census (12/13 March), household population by district: Table A.2 of
its provisional report (release 2, revisions 2.5 and 2.7 agree; stats.gov.lc, 2024; found 2026-12-20, replacing the 2010
figures); they add up to 171,835, one more than the table's household total, 171,834 (172,948 residents with the 1,114
in institutions). Areas: the same table.
No games 5 and 6 (no flags).
"""

A3, A2 = "LCA", "LC"
WINDOW = (-61.2, 13.65, -60.7, 14.15)
DETAIL = (-61.12, 13.69, -60.85, 14.12)
POP_SOURCE, POP_YEAR, TOTAL = "Central Statistics Office, 2022 census (provisional, household population)", "2022", 171834
TOTAL_TOL = 1   # (the table's districts add up to one more than its total)
FLAGS = "no-flags"
CONT = "North America"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/LCA_ADM1.geojson", name="shapeName", groups={"01": ["Anse la Raya"], "12": ["Canaries"], "02": ["Castries"], "03": ["Choiseul"],
              "05": ["Dennery"], "06": ["Gros Islet"], "07": ["Laborie"], "08": ["Micoud"], "10": ["Soufrière"], "11": ["Vieux Fort"]})
CAP_LL = {"Anse la Raye": [-61.040, 13.940], "Canaries": [-61.065, 13.906], "Castries": [-60.990, 14.010], "Choiseul": [-61.049, 13.773], "Dennery": [-60.893, 13.912],
          "Gros Islet": [-60.950, 14.081], "Laborie": [-60.994, 13.750], "Micoud": [-60.900, 13.820], "Soufrière": [-61.056, 13.856], "Vieux Fort": [-60.954, 13.728]}

K = "District"


def P(name, pop, mi2, *names, **kw):
    return dict(name=name, names=[f"{name} District", f"{name} Quarter"] + list(names), capital=name, capAlt=[], pop=pop, area=round(mi2 * 2.58999, 1), **{"kind": K, **kw})


PARTS = {
    "02": P("Castries", 60614, 39.65, kind="District (the capital)"),
    "06": P("Gros Islet", 29953, 38.73),
    "08": P("Micoud", 16693, 43.29),
    "11": P("Vieux Fort", 19669, 19.22, "Vieux-Fort"),
    "05": P("Dennery", 12943, 27.93),
    "10": P("Soufrière", 8322, 22.55, "Soufriere"),
    "07": P("Laborie", 8507, 13.05),
    "03": P("Choiseul", 7122, 10.00),
    "01": P("Anse la Raye", 5841, 14.52, "Anse-la-Raye", "Anse La Raye"),
    "12": P("Canaries", 2171, 9.38),
}

FACTS = {
    "02": dict(demonym="Saint Lucian", dialect="English (official); Saint Lucian Creole French (Kwéyòl)", dish="Green figs (bananas) and saltfish, the national dish", drink="Piton beer and Chairman's Reserve rum",
               club="Northern United", landmark="Derek Walcott Square and the Cathedral Basilica", historic="Changed hands between France and Britain 14 times; independent since 1979",
               known="Castries, the capital and cruise port", person="Derek Walcott, Nobel Prize in Literature (1992), born in Castries", heritage="Morne Fortune, the old fortress hill"),
    "10": dict(known="Soufrière, the old French capital", nature="The Pitons, two volcanic spires (UNESCO), and the drive-in volcano of Sulphur Springs", unesco="Pitons Management Area", beach="Sugar Beach between the Pitons"),
    "06": dict(known="Gros Islet, Rodney Bay and the resorts of the north", beach="Reduit Beach and Pigeon Island", heritage="Pigeon Island's British fort and the Friday night 'jump-up'", festival="The Saint Lucia Jazz Festival"),
    "11": dict(known="Vieux Fort and Hewanorra International Airport", beach="Anse de Sables and the Maria Islands nature reserve"),
    "08": dict(known="Micoud on the east coast", nature="The Mamiku Gardens and the Edmund Forest"),
    "05": dict(known="Dennery, the fishing town", nature="The Fond d'Or nature park", festival="Dennery Segment, the Saturday street party"),
    "07": dict(known="Laborie, a fishing village", beach="Laborie Bay"),
    "03": dict(known="Choiseul and its craftspeople", heritage="Choiseul's pottery and basket-weaving"),
    "01": dict(known="Anse la Raye, the fishing village of the west coast", heritage="The Friday night fish fry"),
    "12": dict(known="Canaries, the smallest district", nature="The Canaries river and falls"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
