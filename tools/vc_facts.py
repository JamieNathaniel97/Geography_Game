"""Saint Vincent and the Grenadines' 6 parishes (Saint_Vincent_and_the_Grenadines_plan.md): the config for tools/build_country.py
and the Learning card facts. The Grenadines parish (Bequia, Mustique, Canouan, Union Island and the rest of the southern
Grenadines) gets an oval.
Card fact fields: see tools/at_facts.py; the country's own three: nature (volcano, falls or reef), isle (island), heritage
(historic site or culture). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/vc/wiki/);
facts not found are left out.
Shapes: Natural Earth's 6 (public domain; geoBoundaries' VCT ADM1 agrees).
Names: English, "Saint" and "St." both accepted.
Populations: the Statistical Office, the 2023 census (15 June), household population by census division (via
citypopulation.de), summed into the parishes: St George = Kingstown, its suburbs and Calliaqua; Charlotte = Georgetown,
Colonarie, Sandy Bay, Bridgetown and Marriaqua (a judgement call from the 2000 parish figures: with Marriaqua, Charlotte's
2012 divisions come to its 2000 size; checked 2026-12-20: the census has no parish figures, and Marriaqua, Kingstown, its
suburbs and Layou each straddle two parishes (Statoids, from the 2001 census report), so only the Grenadines and St David
are exact: the other four cards say "2023 estimate"); St Andrew = Layou; St David = Chateaubelair; St Patrick = Barrouallie; the Grenadines
= the Northern and Southern Grenadines. They add up to 108,764 (the census total, 109,296, also counts 532 people in
institutions). Areas: the parishes list article. No games 5 and 6 (no flags).
"""

A3, A2 = "VCT", "VC"
WINDOW = (-61.6, 12.45, -60.95, 13.45)
DETAIL = (-61.5, 12.5, -61.05, 13.4)
POP_SOURCE, POP_YEAR, TOTAL = "Statistical Office, 2023 census (household population by census division; parish totals approximate)", "2023", 108764
FLAGS = "no-flags"
CONT = "North America"
ISLES = [("06", (-61.3, 12.78), 0.16, 0.3)]   # the Grenadines
CAP_LL = {"Georgetown": [-61.127, 13.282], "Port Elizabeth": [-61.244, 13.013], "Layou": [-61.243, 13.199], "Chateaubelair": [-61.243, 13.290], "Kingstown": [-61.227, 13.158],
          "Barrouallie": [-61.274, 13.236]}

K = "Parish"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    alt = [name.replace("Saint ", "St. "), name.replace("Saint ", "St ")] if name.startswith("Saint ") else []
    return dict(name=name, names=alt + [f"{name} Parish"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "04": P("Saint George", "Kingstown", 52955, 52, popYear="2023 estimate"),
    "01": P("Charlotte", "Georgetown", 30219, 149, popYear="2023 estimate"),
    "06": P("Grenadines", "Port Elizabeth", 8722, 43, "The Grenadines", "Grenadines Parish"),
    "02": P("Saint Andrew", "Layou", 6344, 29, popYear="2023 estimate"),
    "05": P("Saint Patrick", "Barrouallie", 5624, 37, popYear="2023 estimate"),
    "03": P("Saint David", "Chateaubelair", 4900, 80),
}

FACTS = {
    "04": dict(demonym="Vincentian", dialect="English (official); Vincentian Creole", dish="Roasted breadfruit and fried jackfish, the national dish", drink="Sunset rum and Hairoun beer",
               club="System 3 FC", landmark="Fort Charlotte above Kingstown and the Botanic Gardens (1765), among the oldest in the Americas", heritage="The breadfruit tree brought by Captain Bligh (1793)",
               historic="Independence from Britain in 1979", known="Kingstown, the capital", festival="Vincy Mas, the carnival (June–July)"),
    "03": dict(known="Chateaubelair and the north-west", nature="La Soufrière volcano (1,234 m, the highest point), which erupted in April 2021, and the Falls of Baleine", high="La Soufrière, 1,234 m"),
    "01": dict(known="Georgetown and the windward east coast, the largest parish", heritage="Sandy Bay and Fancy, home of the Garifuna and Kalinago descendants", nature="The Rabacca dry river"),
    "06": dict(known="Port Elizabeth on Bequia, and the Grenadine islands", isle="Mustique and Canouan's resorts, Union Island and Mayreau", nature="The Tobago Cays marine park, with sea turtles",
               heritage="Bequia's whaling tradition and model-boat building"),
    "02": dict(known="Layou on the leeward coast", heritage="Petroglyphs of the Kalinago at Layou"),
    "05": dict(known="Barrouallie, the fishing town", heritage="Wallilabou Bay, a Pirates of the Caribbean set"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
