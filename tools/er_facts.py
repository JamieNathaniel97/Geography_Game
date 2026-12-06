"""Eritrea's 6 regions (Eritrea_plan.md): the config for tools/build_country.py and the Learning card facts. Badme (the 2002
boundary ruling, handed over in 2018): a line on Gash-Barka's card.
Card fact fields: see tools/at_facts.py; Eritrea's own three: heritage (Italian colonial or ancient heritage), ethnic (main
ethnic group), coast (coast, islands or highland). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/er/wiki/); facts not found are left out.
Shapes: Natural Earth's 6 (public domain; geoBoundaries' agree).
Names: English and Tigrinya transliterations; Tigrinya (Ge'ez script) and Arabic on the cards.
Populations: the National Statistics and Evaluation Office's estimates (the regions table in "Regions of Eritrea"; undated):
the only official figures by region. Eritrea has never held a census, and estimates of the total range from 3.6 to 6.7
million; these add up to 5,822,875. Areas: the same table. No games 5 and 6 (no flags).
"""

A3, A2 = "ERI", "ER"
WINDOW = (36.0, 11.8, 44.0, 18.6)     # Eritrea and its neighbours, with room for a tall phone screen
DETAIL = (36.4, 12.3, 43.2, 18.1)     # where the high-resolution shoreline (the Red Sea, the Dahlak islands) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "National Statistics and Evaluation Office, estimates (no census has been held)", "estimate", 5822875
FLAGS = "no-flags"
CAP_LL = {"Asmara": [38.925, 15.322], "Keren": [38.451, 15.778], "Barentu": [37.590, 15.107], "Mendefera": [38.815, 14.886], "Massawa": [39.449, 15.609],
          "Assab": [42.742, 13.009]}

K = "Region"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Region"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


RS = ["Northern Red Sea", "Southern Red Sea"]
PARTS = {
    "MA": P("Maekel", "Asmara", 1053254, 1300, "Central", "Central Region", "Ma'ekel"),
    "AN": P("Anseba", "Keren", 893587, 23200),
    "GB": P("Gash-Barka", "Barentu", 1103742, 33200, "Gash Barka"),
    "DU": P("Debub", "Mendefera", 1476765, 8000, "Southern", "Southern Region"),
    "SK": P("Northern Red Sea", "Massawa", 897454, 27800, "Semienawi Keyih Bahri", "Semenawi Keyih Bahri", capAlt=["Mitsiwa"], notTypo=["Southern Red Sea"]),
    "DK": P("Southern Red Sea", "Assab", 398073, 27600, "Debubawi Keyih Bahri", capAlt=["Asseb", "Aseb"], notTypo=["Northern Red Sea"]),
}

FACTS = {
    "MA": dict(local="ዞባ ማእከል / إقليم المركزية", demonym="Eritrean", dialect="Tigrinya; Arabic and English widely used", dish="Injera with zigni (spicy stew) and shiro",
               drink="The coffee ceremony (bun) and suwa (sorghum beer)", club="Red Sea FC", unesco="Asmara: A Modernist African City",
               landmark="The Fiat Tagliero service station (1938) and the Cathedral of St Mary", historic="Hamasien",
               known="Asmara, the capital, 2,325 m up on the highland plateau", ethnic="Tigrinya", heritage="The Italian colonial capital, nicknamed 'Piccola Roma'",
               coast="The highland plateau (the kebessa)"),
    "AN": dict(local="ዞባ ዓንሰባ / إقليم عنسبا", known="Keren, a market town with its Monday camel market", historic="Senhit", ethnic="Tigre and Bilen",
               heritage="Keren's Italian fort and the war cemeteries of the Battle of Keren (1941)"),
    "GB": dict(local="ዞባ ጋሽ ባርካ / منطقة القاش وبركا", known="Barentu, Tesseney and the farmland of the west; Badme, awarded to Eritrea by the 2002 boundary ruling and handed over in 2018",
               historic="Barka and Gash-Setit", ethnic="Tigre, Kunama, Nara and Hidareb"),
    "DU": dict(local="ዞባ ደቡብ / المنطقة الجنوبية", high="Emba Soira (3,018 m), Eritrea's highest", heritage="Qohaito and Metera, ancient towns of the Aksumite era",
               known="Mendefera, Adi Keyh and Dekemhare", historic="Seraye and Akele Guzay", ethnic="Tigrinya and Saho", coast="The edge of the highland escarpment"),
    "SK": dict(local="ዞባ ሰሜናዊ ቀይሕ ባሕሪ / منطقة البحر الأحمر الشمالية", heritage="Massawa's Ottoman and Italian old town", historic="Adulis, the Red Sea port of the kingdom of Aksum",
               known="Massawa, the main port, and the Dahlak islands", ethnic="Tigre and Rashaida", coast="The Dahlak Archipelago's islands and coral reefs"),
    "DK": dict(local="ዞባ ደቡባዊ ቀይሕ ባሕሪ / منطقة البحر الأحمر الجنوبية", known="Assab, the southern port", historic="Denkalia", ethnic="Afar",
               coast="The Danakil coast, one of the hottest places on Earth"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
