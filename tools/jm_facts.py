"""Jamaica's 14 parishes (Jamaica_plan.md): the config for tools/build_country.py and the Learning card facts.
The 3 historic counties (Cornwall, Middlesex, Surrey) are the region filter (card fact `county`); Kingston and St Andrew are
separate parishes (tiny Kingston gets a circle).
Card fact fields: see tools/at_facts.py; Jamaica's own three: nature (beach, falls or mountain), music (reggae, ska,
dancehall), town (historic town or plantation). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/jm/wiki/); facts not found are left out.
Shapes: Natural Earth's 14 (public domain; geoBoundaries' are CC BY-SA: not used).
Names: English, with "Saint" and "St." both accepted.
Populations: the Statistical Institute of Jamaica, the 2022 census (12 September; via citypopulation.de); they add up to
2,774,538, the census total. Areas: the same source. No games 5 and 6 (no flags).
"""

A3, A2 = "JAM", "JM"
WINDOW = (-78.6, 17.6, -76.0, 18.65)  # the island, with room for a tall phone screen
DETAIL = (-78.45, 17.65, -76.15, 18.6)
POP_SOURCE, POP_YEAR, TOTAL = "Statistical Institute of Jamaica, 2022 census", "2022", 2774538
FLAGS = "no-flags"
CONT = "North America"
ISLES = [("01", (-76.79, 17.97), 0.045)]   # a circle for Kingston
CAP_LL = {"Kingston": [-76.793, 17.971], "Half Way Tree": [-76.799, 18.012], "Morant Bay": [-76.409, 17.882], "Port Antonio": [-76.451, 18.176], "Port Maria": [-76.890, 18.370],
          "St. Ann's Bay": [-77.202, 18.432], "Falmouth": [-77.656, 18.489], "Montego Bay": [-77.919, 18.471], "Lucea": [-78.181, 18.441], "Savanna-la-Mar": [-78.133, 18.219],
          "Black River": [-77.849, 18.026], "Mandeville": [-77.505, 18.042], "May Pen": [-77.245, 17.965], "Spanish Town": [-76.957, 17.991]}

K = "Parish"
CW, MX, SY = "Cornwall", "Middlesex", "Surrey"


def P(name, seat, pop, area, county, *names, capAlt=(), **kw):
    alt = [name.replace("Saint ", "St. "), name.replace("Saint ", "St "), name.replace("Saint ", "")] if name.startswith("Saint ") else []
    nm = [n for n in dict.fromkeys(alt + [f"{name} Parish", f"Parish of {name}"] + list(names)) if n != name]
    return dict(name=name, names=nm, capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), county


_P = {
    "02": P("Saint Andrew", "Half Way Tree", 583718, 435, SY, capAlt=["Halfway Tree"]),
    "14": P("Saint Catherine", "Spanish Town", 542763, 1194, MX),
    "13": P("Clarendon", "May Pen", 258643, 1198, MX),
    "12": P("Manchester", "Mandeville", 193694, 837, MX),
    "08": P("Saint James", "Montego Bay", 188656, 593, CW, capAlt=["MoBay"]),
    "06": P("Saint Ann", "St. Ann's Bay", 175310, 1205, MX, capAlt=["Saint Ann's Bay", "St Ann's Bay"]),
    "11": P("Saint Elizabeth", "Black River", 153201, 1204, CW),
    "10": P("Westmoreland", "Savanna-la-Mar", 146205, 788, CW, capAlt=["Savanna la Mar", "Sav-la-Mar"]),
    "05": P("Saint Mary", "Port Maria", 116498, 612, MX),
    "03": P("Saint Thomas", "Morant Bay", 94485, 743, SY),
    "01": P("Kingston", "Kingston", 89186, 22, SY, kind="Parish (the capital)"),
    "04": P("Portland", "Port Antonio", 84972, 814, SY),
    "07": P("Trelawny", "Falmouth", 77427, 871, CW),
    "09": P("Hanover", "Lucea", 69780, 451, CW),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "01": dict(demonym="Jamaican", dialect="English (official); Jamaican Patois", dish="Ackee and saltfish, the national dish, and jerk chicken", drink="Blue Mountain coffee and rum (Appleton, Wray & Nephew)",
               club="Harbour View and Tivoli Gardens", landmark="The Bob Marley Museum (in St Andrew) and the Ward Theatre", music="Kingston's Trench Town, where reggae and ska grew up",
               town="Port Royal, the pirate city sunk by the 1692 earthquake", historic="Independence from Britain in 1962", known="Kingston, the capital and port"),
    "02": dict(known="The capital's suburbs and the hills above them", music="The Bob Marley Museum at 56 Hope Road", nature="The Blue Mountains, from St Andrew to Portland",
               high="Blue Mountain Peak, 2,256 m (on the Portland–St Thomas border)", unesco="The Blue and John Crow Mountains (UNESCO)", person="Usain Bolt trained at the University of the West Indies here"),
    "14": dict(known="Spanish Town, the old capital, and Portmore", town="Spanish Town, capital from 1534 to 1872, with its Georgian square"),
    "06": dict(known="Ocho Rios and St Ann's Bay", nature="Dunn's River Falls, climbed by visitors from the sea", music="Nine Mile, Bob Marley's birthplace and resting place",
               person="Bob Marley, born at Nine Mile (1945)", historic="Marcus Garvey, born in St Ann's Bay (1887)"),
    "08": dict(known="Montego Bay, the tourist capital", nature="Doctor's Cave Beach", music="Reggae Sumfest, the biggest reggae festival", festival="Reggae Sumfest"),
    "04": dict(known="Port Antonio and the wet north-east", nature="The Blue Lagoon and rafting on the Rio Grande", historic="The Windward Maroons of Moore Town (UNESCO intangible heritage)"),
    "07": dict(known="Falmouth's Georgian port", nature="The Martha Brae river and the Luminous Lagoon", town="Falmouth, a Georgian town built on the sugar trade", person="Usain Bolt, born in Sherwood Content"),
    "11": dict(known="Black River and the south coast", nature="YS Falls and the Black River's crocodiles", town="Appleton Estate, the rum distillery"),
    "10": dict(known="Savanna-la-Mar and Negril", nature="Negril's Seven Mile Beach and its cliffs"),
    "09": dict(known="Lucea", town="Lucea's fort and clock tower"),
    "12": dict(known="Mandeville, in the hills", company="Bauxite and alumina mines"),
    "13": dict(known="May Pen and the plains", town="Halse Hall Great House"),
    "05": dict(known="Port Maria", person="Ian Fleming wrote the James Bond novels at Goldeneye, near Oracabessa"),
    "03": dict(known="Morant Bay", historic="The Morant Bay rebellion of 1865, led by Paul Bogle"),
}
for _c, _f in FACTS.items():
    _f["county"] = _P[_c][1]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
