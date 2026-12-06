"""Liberia's 15 counties (Liberia_plan.md): the config for tools/build_country.py and the Learning card facts. All 15 county
flags are on Commons: games 5 and 6 with flags. The two civil wars (1989–2003): nothing drawn (the country card stands).
Card fact fields: see tools/at_facts.py; Liberia's own three: ethnic (main ethnic group), resource (rubber, iron ore or
timber), founding (founding history: the settlements from 1822). Written from general knowledge and the downloaded
Wikipedia articles (tools/downloads/lr/wiki/); facts not found are left out.
Shapes: Natural Earth's 15 (public domain; geoBoundaries' agree).
Names: English.
Populations and areas: LISGIS, the 2022 census (the table in "Counties of Liberia"; Bong's and Lofa's from it, missing in
Wikidata); they add up to 5,250,187.
"""

A3, A2 = "LBR", "LR"
WINDOW = (-12.5, 3.5, -6.5, 9.2)      # Liberia and its neighbours, with room for a tall phone screen
DETAIL = (-11.6, 4.3, -7.3, 8.6)      # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "LISGIS, 2022 census", "2022", 5250187
NE_FIX = {("LR-X1~", "Gbapolu"): "GP", ("LR-X2~", "River Gee"): "RG"}
CAP_LL = {"Tubmanburg": [-10.817, 6.871], "Gbarnga": [-9.472, 6.995], "Bopolu": [-10.589, 7.067], "Buchanan": [-10.047, 5.881], "Robertsport": [-11.367, 6.753],
          "Zwedru": [-8.128, 6.067], "Barclayville": [-8.233, 4.674], "Voinjama": [-9.746, 8.422], "Kakata": [-10.352, 6.531], "Harper": [-7.717, 4.375],
          "Bensonville": [-10.645, 6.446], "Sanniquellie": [-8.709, 7.362], "River Cess": [-9.611, 5.452], "Fish Town": [-7.871, 5.197], "Greenville": [-9.039, 5.011]}

K = "County"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} County"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


GR = ["Grand Bassa", "Grand Cape Mount", "Grand Gedeh", "Grand Kru"]
PARTS = {
    "MO": P("Montserrado", "Bensonville", 1920965, 1180, capAlt=["Bentol"]),
    "NI": P("Nimba", "Sanniquellie", 621841, 11600),
    "BG": P("Bong", "Gbarnga", 467561, 8770),
    "LO": P("Lofa", "Voinjama", 367376, 9980),
    "MG": P("Margibi", "Kakata", 304946, 2600),
    "GB": P("Grand Bassa", "Buchanan", 293689, 7940, "Bassa", notTypo=GR[1:]),
    "GG": P("Grand Gedeh", "Zwedru", 216692, 10480, notTypo=[g for g in GR if g != "Grand Gedeh"]),
    "CM": P("Grand Cape Mount", "Robertsport", 178867, 5160, "Cape Mount", notTypo=[g for g in GR if g != "Grand Cape Mount"]),
    "MY": P("Maryland", "Harper", 172587, 2300),
    "SI": P("Sinoe", "Greenville", 151149, 10140, capAlt=["Sinoe"]),
    "BM": P("Bomi", "Tubmanburg", 133705, 1200),
    "RG": P("River Gee", "Fish Town", 124653, 5110, "Rivergee", notTypo=["Rivercess"], capAlt=["Fishtown"]),
    "GK": P("Grand Kru", "Barclayville", 109342, 3900, notTypo=GR[:3]),
    "GP": P("Gbarpolu", "Bopolu", 95995, 9690),
    "RI": P("Rivercess", "River Cess", 90819, 5600, "River Cess", notTypo=["River Gee"], capAlt=["Cestos City", "Rivercess"]),
}

FACTS = {
    "MO": dict(demonym="Liberian", dialect="Liberian English, with Kpelle, Bassa and over a dozen other languages", dish="Jollof rice, palm butter soup and fufu",
               drink="Palm wine and cane juice (rum)", club="Mighty Barrolle and Invincible Eleven", landmark="Providence Island, where the first settlers landed, and the ruined Ducor Hotel",
               known="Monrovia, the capital, home to nearly four in ten Liberians", city="Monrovia", company="The Freeport of Monrovia",
               person="George Weah, footballer of the year (1995) and president (2018–2024), born in Monrovia", ethnic="Every group (Kpelle and Bassa the largest)",
               founding="Monrovia, founded in 1822 by freed African Americans of the American Colonization Society, named after US President James Monroe"),
    "MG": dict(known="Kakata, Harbel and Roberts International Airport", company="Firestone Liberia", ethnic="Kpelle and Bassa",
               resource="Firestone's rubber plantation at Harbel, once the world's largest (from 1926)"),
    "GB": dict(known="Buchanan, the second port", ethnic="Bassa", resource="Buchanan's port, shipping iron ore from Nimba",
               founding="Bassa Cove, settled in the 1830s by the Pennsylvania colonization societies (Quakers among them)"),
    "NI": dict(known="Sanniquellie, Ganta and the iron mines at Yekepa; the 1959 Sanniquellie meeting of Tubman, Touré and Nkrumah, a step towards African unity",
               ethnic="Mano and Gio (Dan)", resource="Iron ore from the Nimba range (Yekepa)"),
    "LO": dict(high="Mount Wuteve (1,440 m), Liberia's highest", known="Voinjama and the northern forests, by Guinea and Sierra Leone", ethnic="Kissi, Lorma and Mandingo"),
    "BG": dict(known="Gbarnga, Cuttington University and the Bong Mines", ethnic="Kpelle", resource="Iron ore at Bong Mines"),
    "BM": dict(known="Tubmanburg and the Bomi Hills", ethnic="Gola and Vai", resource="The Bomi Hills, Liberia's first iron mine (1951)"),
    "CM": dict(wonder="Lake Piso, Liberia's largest lake", known="Robertsport's surf beaches and Lake Piso", ethnic="Vai",
               historic="The Vai script, one of Africa's few writing systems of its own (about 1830s)", founding="Robertsport, named after Joseph Jenkins Roberts, the first president"),
    "GP": dict(known="Bopolu, once the capital of the Condo confederation, and gold mining", ethnic="Gola and Kpelle", resource="Gold and timber"),
    "RI": dict(known="River Cess and the forests of the coast", ethnic="Bassa", resource="Timber"),
    "SI": dict(wonder="Sapo National Park, Liberia's largest rainforest park", known="Greenville and Sapo National Park", ethnic="Kru and Sapo",
               founding="Mississippi in Africa, settled from 1838 by freed slaves from Mississippi"),
    "GG": dict(known="Zwedru and the eastern forests", ethnic="Krahn", person="Samuel Doe, president from 1980 to 1990, a Krahn"),
    "RG": dict(known="Fish Town, the county made in 2000", ethnic="Grebo"),
    "GK": dict(known="Barclayville and the Kru coast", ethnic="Kru and Grebo"),
    "MY": dict(known="Harper, Cape Palmas and William V. S. Tubman University", ethnic="Grebo", resource="The Cavalla rubber plantation",
               person="William Tubman, president from 1944 to 1971, born in Harper",
               founding="Maryland in Africa, a colony of the Maryland State Colonization Society, which joined Liberia in 1857"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
