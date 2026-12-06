"""Kuwait's 6 governorates (Kuwait_plan.md): the config for tools/build_country.py and the Learning card facts.
Card fact fields: see tools/at_facts.py; Kuwait's own three: landmark (island, tower or landmark), oil (oil field), pearl
(pearling or sea heritage). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/kw/wiki/);
facts not found are left out.
Shapes: Natural Earth's 6 (public domain; geoBoundaries' are ODbL, the same lines).
Names: English, with the other spellings; Arabic on the cards.
Populations: the Central Statistical Bureau, the 2021 census (register-based; via citypopulation.de); they add up to 4,381,139
(the census total, 4,385,717, also counts 4,578 people with no stated governorate). Areas: the same source.
"""

A3, A2 = "KWT", "KW"
WINDOW = (46.3, 28.3, 48.9, 30.4)     # Kuwait and its neighbours, with room for a tall phone screen
DETAIL = (46.5, 28.5, 48.5, 30.1)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Central Statistical Bureau, 2021 census", "2021", 4381139
FLAGS = "no-flags"
CAP_LL = {"Al Ahmadi": [48.083, 29.077], "Kuwait City": [47.978, 29.369], "Farwaniya": [47.958, 29.278], "Hawalli": [48.029, 29.333],
          "Al Jahra": [47.658, 29.337], "Mubarak Al-Kabeer": [48.066, 29.193]}

K = "Governorate"


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Governorate"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw}), local


_P = {
    "FA": P("Farwaniya", "Farwaniya", 1110560, 198, "محافظة الفروانية", "Al Farwaniyah", "Farwaniyah"),
    "HA": P("Hawalli", "Hawalli", 926170, 83, "محافظة حولي", "Hawally", capAlt=["Hawally"]),
    "AH": P("Ahmadi", "Al Ahmadi", 923043, 4433, "محافظة الأحمدي", "Al Ahmadi", capAlt=["Ahmadi"]),
    "KU": P("Capital", "Kuwait City", 574839, 182, "محافظة العاصمة", "Al Asimah", "Asimah", "Capital Governorate", capAlt=["Kuwait"]),
    "JA": P("Jahra", "Al Jahra", 566861, 12296, "محافظة الجهراء", "Al Jahra", "Al Jahrah", capAlt=["Jahra"]),
    "MU": P("Mubarak Al-Kabeer", "Mubarak Al-Kabeer", 279666, 101, "محافظة مبارك الكبير", "Mubarak Al Kabeer", "Mubarak al-Kabir"),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "KU": dict(demonym="Kuwaiti", dialect="Kuwaiti (Gulf) Arabic; English widely spoken", dish="Machboos (spiced rice with meat or fish)", drink="Cardamom coffee (gahwa) and sweet tea",
               club="Kuwait SC", landmark="The Kuwait Towers (1979)", historic="Failaka Island, with remains of Bronze Age Dilmun and the Greek town of Ikaros",
               known="Kuwait City, the capital, and the Seif Palace", company="Kuwait Petroleum Corporation", pearl="The dhow harbour and the Kuwait Maritime Museum"),
    "AH": dict(known="Al Ahmadi, the oil town built by the Kuwait Oil Company (1946), and Fahaheel", company="Kuwait Oil Company",
               oil="The Greater Burgan field, the world's second-largest oil field", pearl="Fahaheel's fish market and the Khiran coast"),
    "JA": dict(known="Al Jahra and the desert north, with Bubiyan and Warbah islands", historic="The Red Fort at Jahra, of the battle of 1920",
               landmark="Bubiyan, Kuwait's largest island", oil="The northern fields of Raudhatain and Sabriya"),
    "HA": dict(known="Salmiya and Hawalli, the busiest districts", landmark="The Scientific Center and Marina Mall in Salmiya", club="Qadsia SC"),
    "FA": dict(known="Farwaniya and Jleeb Al-Shuyoukh, home to many of the expatriates, and Kuwait International Airport"),
    "MU": dict(known="The newest governorate (1999), named after Mubarak the Great", historic="Mubarak Al-Sabah, 'the Great', who signed the 1899 treaty with Britain"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
