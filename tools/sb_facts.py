"""Solomon Islands' 9 provinces and Honiara (Solomon_Islands_plan.md): the config for tools/build_country.py and the Learning
card facts. Temotu (the Santa Cruz islands, Tikopia and Anuta, far to the east) is moved into a scaled inset; Bougainville, just
north-west, is Papua New Guinea's (v19).
Card fact fields: see tools/at_facts.py; the country's own three: war (World War II site), lagoon (lagoon, reef or island),
custom (custom or craft). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/sb/wiki/);
facts not found are left out.
Shapes: Natural Earth's 10 (public domain; geoBoundaries' SLB ADM1 agrees); Natural Earth gives Western Province Choiseul's code
(NE_FIX).
Names: English.
Populations: the National Statistics Office, the 2019 census (as listed in "Provinces of the Solomon Islands", citing it);
they add up to 720,956, the census total (Guadalcanal without Honiara). Areas: the same table.
Games 5 and 6 use the 10 province flags (all on Commons).
"""

A3, A2 = "SLB", "SB"
WINDOW = (155.2, -12.7, 164.4, -5.0)
DETAIL = (155.4, -12.6, 170.2, -5.2)
POP_SOURCE, POP_YEAR, TOTAL = "National Statistics Office, 2019 census", "2019", 720956
CONT = "Oceania"
NE_FIX = {("SB-CH", "Western"): "WE"}
ISLES = [("CT", (159.96, -9.44), 0.07)]   # a circle for Honiara
INSETS = [dict(codes=["TE"], box=(165.6, -12.3, 169.0, -9.79), scale=0.55, to=(162.325, -11.68), part_box=True, pad=0.06, bar_at=(162.0, -11.33))]  # (clear of Makira, 2026-12-22)
CAP_LL = {"Tulagi": [160.150, -9.091], "Taro Island": [156.455, -6.703], "Honiara": [159.975, -9.440], "Buala": [159.589, -8.149], "Kirakira": [161.920, -10.454],
          "Auki": [160.704, -8.768], "Tigoa": [160.050, -11.550], "Lata": [165.800, -10.738], "Gizo": [156.835, -8.106]}

K = "Province"


def P(name, seat, pop, area, *names, capAlt=(), kind=K, **kw):
    return dict(name=name, names=[f"{name} Province"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, kind=kind, **kw)


PARTS = {
    "ML": P("Malaita", "Auki", 172740, 4225),
    "GU": P("Guadalcanal", "Honiara", 154022, 5336, notTypo=["Honiara"]),
    "CT": P("Honiara", "Honiara", 129569, 22, "Capital Territory", "Honiara City", kind="Capital territory"),
    "WE": P("Western", "Gizo", 94106, 7509, "Western Province"),
    "MK": P("Makira-Ulawa", "Kirakira", 51587, 3188, "Makira", "Makira and Ulawa", "Makira Ulawa"),
    "IS": P("Isabel", "Buala", 31420, 4136, "Santa Isabel"),
    "CH": P("Choiseul", "Taro Island", 30775, 3837, capAlt=["Taro"]),
    "CE": P("Central", "Tulagi", 30318, 615, "Central Province"),
    "TE": P("Temotu", "Lata", 22319, 868, "Santa Cruz Islands"),
    "RB": P("Rennell and Bellona", "Tigoa", 4100, 671, "Rennell-Bellona", "Rennell & Bellona"),
}

FACTS = {
    "CT": dict(demonym="Solomon Islander", dialect="English (official); Solomons Pijin and over 70 local languages", dish="Fish and root vegetables cooked in a motu (earth oven)", drink="Coconut water and Solbrew beer",
               club="Solomon Warriors and Kossa FC", landmark="The National Parliament and the Central Market", war="The Guadalcanal American Memorial on Skyline Ridge",
               historic="Independence from Britain in 1978; the 'ethnic tension' of 1998–2003 and the RAMSI mission", known="Honiara, the capital, on Guadalcanal"),
    "GU": dict(known="Guadalcanal, the largest island, round Honiara", war="The Guadalcanal campaign (1942–43), and Iron Bottom Sound with its sunken warships", high="Mount Popomanaseu, 2,335 m"),
    "ML": dict(known="Auki and Malaita, the most populous island", custom="Shell money of Langa Langa Lagoon, still used for bride price", lagoon="The artificial islands of Lau Lagoon"),
    "WE": dict(known="Gizo and the New Georgia islands", lagoon="Marovo Lagoon, among the largest saltwater lagoons", war="The PT-109 rescue of John F. Kennedy near Kennedy Island (1943)", custom="The carved war canoes (tomoko)"),
    "CE": dict(known="Tulagi, the old capital, and the Florida (Nggela) and Russell islands", war="Tulagi, seized by the Japanese in May 1942", lagoon="The Russell islands' plantations"),
    "IS": dict(known="Buala and Santa Isabel", lagoon="The Arnavon islands' hawksbill turtle rookeries"),
    "MK": dict(known="Kirakira and Makira", custom="The Ulawa and Makira carvings and shark rituals"),
    "CH": dict(known="Taro and Choiseul's forests", lagoon="The Choiseul reefs"),
    "TE": dict(known="Lata on Ndendo and the remote eastern islands", custom="Feather money (tevau) of Santa Cruz", lagoon="Tikopia and Anuta, Polynesian outliers"),
    "RB": dict(known="Rennell and Bellona, two Polynesian outlier islands", lagoon="Lake Tegano on East Rennell, the largest lake in the insular Pacific (UNESCO)", unesco="East Rennell"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
