"""Kosovo's 7 districts (Kosovo_plan.md): the config for tools/build_country.py and the Learning card facts.
The districts of the UN era, still used for courts and statistics. Kosovo declared independence in 2008; Serbia doesn't
recognise it (on Serbia's map it's grey with its dispute card); the country card has the same neutral wording. The Serb-
majority municipalities of the north: a line on Mitrovica's card.
Card fact fields: see tools/at_facts.py; Kosovo's own three: faith (monastery or mosque), community (main community),
canyon (canyon, mountain or river). Written from general knowledge; facts not found are left out.
Shapes: Natural Earth's 30 municipalities (public domain; geoBoundaries' Kosovo files are CC BY-SA: not used) dissolved into
the 7 districts by Natural Earth's own district field (MERGE); the 8 municipalities made since 2008 (Gračanica, North
Mitrovica, Junik, Mamuša...) lie inside the old ones, in the same districts.
Names: English (the Albanian forms Kosovo uses), with the Serbian ones, Cyrillic too; Albanian and Serbian on the cards.
Populations: the Kosovo Agency of Statistics, the 2024 census (5 April; via citypopulation.de); the four northern
municipalities, which largely boycotted it, are the agency's estimates. They add up to 1,602,515, the census total.
Areas: measured from the shapes. No games 5 and 6 (no flags).
"""

A3, A2 = "KOS", "XK"   # (Natural Earth's code; the app's row is XKX, as the world map's)
WINDOW = (19.9, 41.75, 21.9, 43.35)   # Kosovo and its neighbours, with room for a tall phone screen
DETAIL = (20.0, 41.82, 21.8, 43.28)   # where the high-resolution data was downloaded (rivers and lakes: landlocked)
POP_SOURCE, POP_YEAR, TOTAL = "Kosovo Agency of Statistics, 2024 census", "2024", 1602515
FLAGS = "no-flags"
LANDLOCKED = True
MERGE = {"GJ": ["X02~", "X01~", "X17~"], "PZ": ["X03~", "X21~", "X14~", "X25~"], "GL": ["X05~", "X27~", "X10~"], "FE": ["X07~", "X24~", "X26~", "X23~"],
         "MI": ["X12~", "X29~", "X30~", "X22~", "X11~", "X28~"], "PR": ["X19~", "X20~", "X04~", "X15~", "X16~", "X09~", "X13~"], "PE": ["X06~", "X18~", "X08~"]}
CAP_LL = {"Pristina": [21.166, 42.663], "Prizren": [20.739, 42.213], "Peja": [20.288, 42.659], "Gjakova": [20.431, 42.380], "Mitrovica": [20.866, 42.891],
          "Gjilan": [21.469, 42.464], "Ferizaj": [21.155, 42.370]}

K = "District"


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} District"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), local


_P = {
    "PR": P("Pristina", "Pristina", 511307, 2103, "Rajoni i Prishtinës · Приштински округ", "Prishtina", "Prishtinë", "Priština", "Приштина", capAlt=["Prishtina", "Prishtinë", "Priština"]),
    "PZ": P("Prizren", "Prizren", 271386, 1715, "Rajoni i Prizrenit · Призренски округ", "Призрен"),
    "MI": P("Mitrovica", "Mitrovica", 190591, 2107, "Rajoni i Mitrovicës · Косовскомитровачки округ", "Mitrovicë", "Kosovska Mitrovica", "Митровица", capAlt=["Mitrovicë", "Kosovska Mitrovica"]),
    "FE": P("Ferizaj", "Ferizaj", 180583, 998, "Rajoni i Ferizajt · Урошевачки округ", "Uroševac", "Урошевац", capAlt=["Uroševac"]),
    "GJ": P("Gjakova", "Gjakova", 152216, 1213, "Rajoni i Gjakovës · Ђаковички округ", "Gjakovë", "Đakovica", "Djakovica", "Ђаковица", capAlt=["Gjakovë", "Đakovica", "Djakovica"]),
    "GL": P("Gjilan", "Gjilan", 150176, 1372, "Rajoni i Gjilanit · Гњилански округ", "Gnjilane", "Гњилане", capAlt=["Gnjilane"]),
    "PE": P("Peja", "Peja", 146256, 1405, "Rajoni i Pejës · Пећки округ", "Pejë", "Peć", "Pec", "Пећ", capAlt=["Pejë", "Peć", "Pec"]),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "PR": dict(demonym="Kosovar (Kosovan)", dialect="Albanian (Gheg) and Serbian, both official", dish="Flija (layered crêpes baked under a lid) and pite",
               drink="Macchiato coffee and rakia", club="FC Prishtina", landmark="The NEWBORN monument and the National Library", community="Albanians, with Serbs in Gračanica",
               historic="Independence declared in Pristina on 17 February 2008, recognised by about half the UN's members; Serbia doesn't recognise it",
               known="Pristina, the capital", faith="Gračanica Monastery (1321, UNESCO)", unesco="Medieval Monuments in Kosovo"),
    "PZ": dict(known="Prizren, the old Ottoman town on the Bistrica", faith="The Sinan Pasha Mosque and the Our Lady of Ljeviš church (UNESCO)",
               community="Albanians, with Bosniaks, Gorani and Turks (Mamuša is Turkish-majority)", historic="The League of Prizren (1878), a founding moment of Albanian nationalism",
               canyon="The Šar mountains and Brezovica", festival="DokuFest, the documentary film festival"),
    "PE": dict(known="Peja below the Rugova gorge", faith="The Patriarchate of Peć, seat of the Serbian Orthodox patriarchs (UNESCO)", canyon="The Rugova Canyon",
               community="Albanians, with Bosniaks and Serbs", drink="Birra Peja"),
    "GJ": dict(known="Gjakova and its old bazaar (Çarshia e Madhe)", faith="Visoki Dečani Monastery (UNESCO), guarded by KFOR", community="Albanians",
               canyon="The White Drin and the Accursed Mountains near Junik", high="Gjeravica, 2,656 m, the highest peak"),
    "MI": dict(known="Mitrovica, divided by the Ibar river between an Albanian south and a Serb north", community="Albanians in the south; Serbs in the four northern municipalities",
               historic="The four Serb-majority northern municipalities (North Mitrovica, Zvečan, Zubin Potok, Leposavić), which largely boycotted the 2024 census",
               company="The Trepča mines", canyon="The Ibar"),
    "FE": dict(known="Ferizaj, the rail town of the south", canyon="The Kaçanik gorge and the Šar mountains", community="Albanians, with Serbs in Štrpce",
               company="Camp Bondsteel, the US base of KFOR"),
    "GL": dict(known="Gjilan in the east (Anamorava)", community="Albanians, with Serbs in Klokot, Parteš and Ranilug", faith="The Serbian monasteries around Novo Brdo"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    _f["lang"] = "Albanian and Serbian"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
