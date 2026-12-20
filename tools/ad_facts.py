"""Andorra's 7 parishes (Andorra_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Andorra's own three: ski (ski area or mountain), church (church or historic house),
shop (shopping or tourism). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/ad/wiki/);
facts not found are left out.
Shapes: Natural Earth's 7 (public domain; geoBoundaries' AND ADM1 agrees).
Names: Catalan (the official language), with the plain spellings and the Spanish and French forms.
Populations: the Department of Statistics, 31 December 2025 (estimates from the register; via citypopulation.de); they add up
to 89,058, the national total. Areas: the same source.
Games 5 and 6 use the 7 parish coats of arms from Commons. Andorra la Vella's ("Emblem of Andorra la Vella.svg", by
Heralder) is CC BY-SA 4.0: the user approved it, with its credit on the map (2026-12-20).
"""

A3, A2 = "AND", "AD"
WINDOW = (1.30, 42.38, 1.85, 42.70)   # Andorra and its neighbours, with room for a tall phone screen
DETAIL = (1.38, 42.42, 1.80, 42.67)   # where the high-resolution data was downloaded (lakes: landlocked)
POP_SOURCE, POP_YEAR, TOTAL = "Department of Statistics, 31 December 2025", "2025", 89058
FLAGS, EMBLEMS = "coats", True   # (games 5 and 6 use the 7 coats of arms; Andorra la Vella's is credited on the map)
LANDLOCKED = True
CAP_LL = {"Andorra la Vella": [1.522, 42.507], "Canillo": [1.598, 42.567], "Encamp": [1.583, 42.535], "Escaldes-Engordany": [1.535, 42.510], "La Massana": [1.515, 42.545],
          "Ordino": [1.534, 42.568], "Sant Julià de Lòria": [1.492, 42.464]}

K = "Parish"
_ASCII = str.maketrans("àèéíòóúÀ", "aeeiooua")


def P(name, pop, area, *names, **kw):
    nm = [n for n in dict.fromkeys([name.translate(_ASCII), f"Parish of {name}", f"Parròquia de {name}"] + list(names)) if n != name]
    return dict(name=name, names=nm, capital=name, capAlt=[c for c in [name.translate(_ASCII)] if c != name], pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "07": P("Andorra la Vella", 24836, 27, "Andorra la Vieja", "Andorre-la-Vieille", kind="Capital (parish)"),
    "08": P("Escaldes-Engordany", 16162, 32, "Les Escaldes", "Escaldes"),
    "03": P("Encamp", 13520, 74),
    "04": P("La Massana", 12148, 61, "Massana"),
    "06": P("Sant Julià de Lòria", 10256, 60, "San Julián de Loria", "Sant Julia"),
    "02": P("Canillo", 6457, 121),
    "05": P("Ordino", 5679, 89),
}

FACTS = {
    "07": dict(demonym="Andorran", dialect="Catalan (official); Spanish, French and Portuguese widely spoken", dish="Escudella (meat and vegetable stew) and trinxat",
               drink="Ratafia (herb liqueur)", club="FC Andorra and Inter Club d'Escaldes", church="Casa de la Vall, the old parliament house (1580)",
               historic="Ruled jointly by two co-princes, the Bishop of Urgell and the President of France, since 1278", known="Andorra la Vella, the highest capital in Europe (1,023 m)",
               shop="Avinguda Meritxell, the tax-free shopping street"),
    "08": dict(known="Escaldes-Engordany, joined to the capital", shop="Caldea, the thermal spa", church="Sant Miquel d'Engolasters (Romanesque)"),
    "02": dict(known="Canillo, the largest parish", ski="Grandvalira (shared with Encamp), the biggest ski area in the Pyrenees", church="The Sanctuary of Meritxell, the national shrine"),
    "03": dict(known="Encamp and Pas de la Casa on the French border", ski="Grandvalira's Pas de la Casa slopes", shop="Pas de la Casa's shops for French visitors",
               unesco="The Madriu-Perafita-Claror Valley (UNESCO), shared with Escaldes and Sant Julià"),
    "04": dict(known="La Massana and Arinsal", ski="Vallnord-Pal Arinsal", church="Sant Cristòfol d'Anyós"),
    "05": dict(known="Ordino, the quietest parish", church="Casa d'Areny-Plandolit, a noble family's house, now a museum", ski="Ordino-Arcalís",
               high="Coma Pedrosa, 2,942 m, on the La Massana border"),
    "06": dict(known="Sant Julià de Lòria, the southernmost parish, by the Spanish border", shop="The Tobacco Museum", church="Sant Serni de Nagol (Romanesque)"),
}
for _c, _f in FACTS.items():
    _f["local"] = PARTS[_c]["name"]
    _f["lang"] = "Catalan"
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
