"""Togo's 5 regions (Togo_plan.md): the config for tools/build_country.py and the Learning card facts. Few parts (as
Uganda's 4: the user accepted that there). Lomé, the capital, is in Maritime, whose seat is Tsévié.
Card fact fields: see tools/at_facts.py; Togo's own three: ethnic (main ethnic group), market (market, craft or tradition),
crop (cocoa, coffee or phosphate). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/tg/wiki/); facts not found are left out.
Shapes: Natural Earth's 5 (public domain; geoBoundaries' are ODbL, the same lines).
Names: English and French.
Populations: INSEED, the 2022 census; they add up to 8,095,498. Areas: the regions table. No games 5 and 6 (the regions
have no flags).
"""

A3, A2 = "TGO", "TG"
WINDOW = (-1.5, 5.3, 3.5, 11.6)       # Togo and its neighbours, with room for a tall phone screen
DETAIL = (-0.2, 6.0, 1.9, 11.2)       # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INSEED, 2022 census", "2022", 8095498
FLAGS = "no-flags"
NE_FIX = {("TG-C", "Centre"): "C"}
CAP_LL = {"Sokodé": [1.133, 8.983], "Kara": [1.186, 9.551], "Tsévié": [1.213, 6.426], "Atakpamé": [1.126, 7.527], "Dapaong": [0.208, 10.862]}

K = "Region"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Region", f"Région {'des ' + name if name in ('Plateaux', 'Savanes') else 'de la ' + name if name == 'Kara' else name}"] + list(names),
                capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "M": P("Maritime", "Tsévié", 3534991, 6100, "Région Maritime", capAlt=["Tsevie"]),
    "P": P("Plateaux", "Atakpamé", 1635946, 16975, "Plateaux Region", capAlt=["Atakpame"]),
    "C": P("Centrale", "Sokodé", 795529, 13317, "Centre", "Central", "Région Centrale", capAlt=["Sokode"]),
    "K": P("Kara", "Kara", 985512, 11738),
    "S": P("Savanes", "Dapaong", 1143520, 8470, "Savannah", "Savannes", capAlt=["Dapango"]),
}
for _p in PARTS.values():
    _p["names"] = [n for n in dict.fromkeys(_p["names"]) if n != _p["name"]]

FACTS = {
    "M": dict(local="Région Maritime", demonym="Togolese", dialect="Ewe and Mina; French", dish="Fufu with peanut or palm-nut soup, and akoumé (maize dough)",
              drink="Tchoukoutou (sorghum beer) and sodabi (palm spirit)", club="AS Togo-Port and Dynamic Togolais", landmark="Lomé's Independence Monument and Grand Marché",
              wonder="Lake Togo and its lagoon", historic="Togoville, where the German protectorate treaty was signed (1884)",
              known="Lomé, the capital and port, and Lake Togo", company="The Port of Lomé and Ecobank (headquartered in Lomé)", city="Lomé",
              ethnic="Ewe and Mina", market="The Akodessawa fetish market in Lomé", crop="Phosphate, mined at Hahotoé and shipped from Kpémé"),
    "P": dict(local="Région des Plateaux", high="Mont Agou (986 m), Togo's highest", wonder="The Kpimé and Akloa waterfalls", known="Atakpamé and Kpalimé, the green hills of the cocoa and coffee country",
              ethnic="Ewe and Akposso", crop="Cocoa and coffee round Kpalimé", market="Kpalimé's craft centre and market"),
    "C": dict(local="Région Centrale", known="Sokodé, Togo's second city", ethnic="Tem (Kotokoli)", wonder="Fazao-Malfakassa National Park", market="The Adossa, Sokodé's festival of knives"),
    "K": dict(local="Région de la Kara", unesco="Koutammakou, the Land of the Batammariba", known="Kara, the north's main town, and the Kabye mountains",
              festival="Evala, the Kabye wrestling initiation (July)", person="Gnassingbé Eyadéma, president from 1967 to 2005, born at Pya", ethnic="Kabye",
              market="The Takienta, the Batammariba's tower-houses of earth"),
    "S": dict(local="Région des Savanes", known="Dapaong and the dry north", wonder="The Nok caves, with their old granaries", ethnic="Moba and Gurma"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
