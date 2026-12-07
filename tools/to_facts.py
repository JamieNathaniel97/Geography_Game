"""Tonga's 5 island divisions (Tonga_plan.md): the config for tools/build_country.py and the Learning card facts.
Tongatapu, Vava'u, Ha'apai, 'Eua and the Niuas; the small island groups get ovals. The Minerva Reefs (claimed by Fiji too)
are a line on Tongatapu's card.
Card fact fields: see tools/at_facts.py; Tonga's own three: ancient (ancient site or royal tombs), sea (whales, reef or island),
volcano. Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/to/wiki/); facts not found are
left out.
Shapes: Natural Earth's 5 (public domain; geoBoundaries' TON ADM1 agrees).
Names: Tongan, with and without the fakauʻa (ʻ), and English forms.
Populations: the Tonga Statistics Department, the 2021 census (30 November; via citypopulation.de); they add up to 100,179, the
census total. Areas: measured from the shapes. No games 5 and 6 (no flags).
"""

A3, A2 = "TON", "TO"
WINDOW = (-176.6, -22.6, -173.0, -15.3)   # from 'Ata to the Niuas, with room for a tall phone screen
DETAIL = (-176.3, -22.4, -173.5, -15.5)
POP_SOURCE, POP_YEAR, TOTAL = "Tonga Statistics Department, 2021 census", "2021", 100179
FLAGS = "no-flags"
CONT = "Oceania"
ISLES = [("03", (-174.7, -15.8), 0.95, 0.3), ("02", (-174.4, -19.8), 0.35, 0.45), ("05", (-174.0, -18.65), 0.25, 0.2), ("01", (-174.95, -21.38), 0.12, 0.15)]
CAP_LL = {"Nuku'alofa": [-175.220, -21.138], "Neiafu": [-173.983, -18.650], "Pangai": [-174.350, -19.800], "'Ohonua": [-174.946, -21.336], "Hihifo": [-173.762, -15.960]}

K = "Division"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.replace("'", "")
    nm = [n for n in dict.fromkeys([plain, name.replace("'", "ʻ"), f"{name} Division"] + list(names)) if n != name]
    return dict(name=name, names=nm, capital=seat, capAlt=[c for c in dict.fromkeys([seat.replace("'", "")] + list(capAlt)) if c != seat], pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "04": P("Tongatapu", "Nuku'alofa", 74320, 260),
    "05": P("Vava'u", "Neiafu", 14182, 131),
    "02": P("Ha'apai", "Pangai", 5665, 92),
    "01": P("'Eua", "'Ohonua", 4864, 79, "Eua"),
    "03": P("Niuas", "Hihifo", 1148, 56, "Ongo Niua", "The Niuas"),
}

FACTS = {
    "04": dict(demonym="Tongan", dialect="Tongan and English", dish="'Ota 'ika (raw fish) and lu pulu (corned beef in taro leaves), baked in the 'umu", drink="Kava",
               club="Lotoha'apai United", landmark="The Royal Palace in Nuku'alofa (1867)", ancient="The Ha'amonga 'a Maui trilithon (about 1200) and the langi, royal tombs, at Lapaha",
               historic="The only Pacific kingdom never colonised; a British protectorate until 1970", known="Nuku'alofa, the capital", sea="The Minerva Reefs to the south-west, claimed by Fiji too",
               volcano="Hunga Tonga–Hunga Ha'apai, whose eruption of January 2022 was the largest in the world for a century"),
    "05": dict(known="Neiafu and its sheltered harbour", sea="Humpback whales, which calve here from July to October", ancient="'Ene'io and the old fortifications"),
    "02": dict(known="Pangai on Lifuka and the low coral islands", sea="The beaches of Uoleva and Foa", historic="The mutiny on the Bounty (1789), off Tofua", volcano="Tofua and Kao, the volcanic islands"),
    "01": dict(known="'Ohonua on 'Eua, the oldest island", sea="'Eua's cliffs, caves and rainforest", ancient="'Eua National Park"),
    "03": dict(known="Niuatoputapu and Niuafo'ou, the remote north", volcano="Niuafo'ou, 'Tin Can Island', a volcanic ring round a crater lake", sea="Mail once swum to ships in tins"),
}
for _c, _f in FACTS.items():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
