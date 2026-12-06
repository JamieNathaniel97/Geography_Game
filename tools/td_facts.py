"""Chad's 23 provinces (Chad_plan.md): the config for tools/build_country.py and the Learning card facts. **The count built:
23**, N'Djamena among them (the provinces of 2018; Ennedi split into Est and Ouest in 2012). The Aouzou Strip (Libya's
claim; the International Court of Justice ruled for Chad in 1994): a line on Tibesti's card.
Card fact fields: see tools/at_facts.py; Chad's own three: feature (lake, desert or plateau), ethnic (main ethnic group),
park (wildlife park). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/td/wiki/);
facts not found are left out.
Shapes: geoBoundaries TCD ADM1 (UNHCR, 2024; CC BY 4.0: credited), the 23; fitted to Natural Earth's outline (FILL_A3).
Names: French and English spellings; Arabic on the cards.
Populations: INSEED's projections for 1 July 2023 (the table in "Provinces of Chad", which cites no source for the column;
the census is 2009), the latest set for all 23; they add up to 16,822,485. Areas: the same table. No games 5 and 6 (the
provinces have no flags).
"""

A3, A2 = "TCD", "TD"
WINDOW = (11.0, 6.0, 27.5, 24.5)      # Chad and its neighbours, with room for a tall phone screen
DETAIL = (13.4, 7.4, 24.1, 23.5)      # where the high-resolution shoreline (Lake Chad) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INSEED, projections for 1 July 2023 (the census is 2009)", "2023", 16822485
LANDLOCKED = True
FLAGS = "no-flags"
FILL_A3 = True
SHAPES = dict(file="geoboundaries/TCD_ADM1.geojson", name="shapeISO", groups={c: [f"TD-{c}"] for c in
              ["BA", "BG", "BO", "CB", "EE", "EO", "GR", "HL", "KA", "LC", "LO", "LR", "MA", "MC", "ME", "MO", "ND", "OD", "SA", "SI", "TA", "TI", "WF"]})
CAP_LL = {"Moussoro": [16.490, 13.641], "Ati": [18.334, 13.212], "Faya-Largeau": [19.110, 17.924], "Massenya": [16.170, 11.403], "Amdjarass": [22.833, 16.067],
          "Fada": [21.583, 17.183], "Mongo": [18.693, 12.184], "Massakory": [15.729, 12.996], "Mao": [15.313, 14.119], "Bol": [14.714, 13.459],
          "Moundou": [16.084, 8.567], "Doba": [16.851, 8.660], "Koumra": [17.553, 8.912], "Bongor": [15.372, 10.281], "Pala": [14.925, 9.364],
          "Sarh": [18.392, 9.143], "Abéché": [20.832, 13.829], "Am Timan": [20.283, 10.987], "Goz Beïda": [21.414, 12.224], "Laï": [16.300, 9.398],
          "Bardaï": [17.000, 21.354], "Biltine": [20.923, 14.533], "N'Djamena": [15.044, 12.107]}

K = "Province"


def P(name, seat, pop, area, *names, capAlt=(), **kw):
    plain = name.replace("é", "e").replace("ï", "i")
    return dict(name=name, names=[n for n in dict.fromkeys([plain, f"{name} Province"] + list(names)) if n != name], capital=seat,
                capAlt=[c for c in dict.fromkeys([seat.replace("é", "e").replace("ï", "i")] + list(capAlt)) if c != seat], pop=pop, area=area, **{"kind": K, **kw})


LOG, MK, EN = ["Logone Occidental", "Logone Oriental"], ["Mayo-Kebbi Est", "Mayo-Kebbi Ouest"], ["Ennedi-Est", "Ennedi-Ouest"]
PARTS = {
    "ND": dict(name="N'Djamena", names=["NDjamena", "N'Djaména", "Ndjamena", "Ville de N'Djamena"], capital="N'Djamena", capAlt=["NDjamena", "Ndjamena"],
               pop=1434592, area=408, kind="Province (the capital)"),
    "BG": P("Bahr el Gazel", "Moussoro", 407256, 58525, "Barh el Gazel", "Bahr el-Gazel", "Barh-el-Ghazal", "Bahr el Ghazal"),
    "BA": P("Batha", "Ati", 748395, 93732),
    "BO": P("Borkou", "Faya-Largeau", 154865, 271513, capAlt=["Faya", "Faya Largeau"]),
    "CB": P("Chari-Baguirmi", "Massenya", 884924, 47226, "Chari Baguirmi"),
    "EE": P("Ennedi-Est", "Amdjarass", 175321, 81696, "Ennedi Est", "East Ennedi", "Ennedi East", capAlt=["Am Djarass"], notTypo=[EN[1]]),
    "EO": P("Ennedi-Ouest", "Fada", 109753, 117686, "Ennedi Ouest", "West Ennedi", "Ennedi West", notTypo=[EN[0]]),
    "GR": P("Guéra", "Mongo", 824161, 62678),
    "HL": P("Hadjer-Lamis", "Massakory", 870231, 31376, "Hadjer Lamis", capAlt=["Massakori"]),
    "KA": P("Kanem", "Mao", 505839, 70516),
    "LC": P("Lac", "Bol", 509258, 20543, "Lake", "Lac Province"),
    "LO": P("Logone Occidental", "Moundou", 1053958, 8969, "Logone-Occidental", "West Logone", "Western Logone", notTypo=[LOG[1]]),
    "LR": P("Logone Oriental", "Doba", 1184567, 24119, "Logone-Oriental", "East Logone", "Eastern Logone", notTypo=[LOG[0]]),
    "MA": P("Mandoul", "Koumra", 1002346, 17761),
    "ME": P("Mayo-Kebbi Est", "Bongor", 1179260, 18458, "Mayo-Kebbi East", "Mayo Kebbi Est", notTypo=[MK[1]]),
    "MO": P("Mayo-Kebbi Ouest", "Pala", 858593, 12787, "Mayo-Kebbi West", "Mayo Kebbi Ouest", notTypo=[MK[0]]),
    "MC": P("Moyen-Chari", "Sarh", 902311, 42307, "Middle Chari", "Moyen Chari"),
    "OD": P("Ouaddaï", "Abéché", 1102467, 30790, "Wadai", "Ouaddai"),
    "SA": P("Salamat", "Am Timan", 470256, 69631),
    "SI": P("Sila", "Goz Beïda", 591300, 36745),
    "TA": P("Tandjilé", "Laï", 1007812, 17891),
    "TI": P("Tibesti", "Bardaï", 52626, 135896),
    "WF": P("Wadi Fira", "Biltine", 792394, 56362),
}

ENNEDI = "Ennedi Massif: Natural and Cultural Landscape"
FACTS = {
    "ND": dict(local="انجمينا", demonym="Chadian", dialect="Chadian Arabic and French, the official languages; Sara and over 120 others",
               dish="Boule (millet or sorghum porridge) with gombo (okra) sauce", drink="Karkanji (hibiscus) and bili-bili (millet beer)", club="Renaissance FC and Elect-Sport",
               landmark="The Grand Mosque and the Place de la Nation", historic="Fort-Lamy, founded by the French in 1900, renamed N'Djamena in 1973",
               known="The capital where the Chari meets the Logone, opposite Cameroon", river="Chari and Logone", ethnic="Every group of the country"),
    "LC": dict(local="البحيرة", feature="Lake Chad, a tenth of its size in the 1960s, with its islands", ethnic="Kanembu and Buduma (Yedina)",
               known="Bol and the islands of Lake Chad; attacks by Boko Haram"),
    "KA": dict(local="كانم", historic="The Kanem Empire (from about the 9th century)", ethnic="Kanembu and Arabs", known="Mao, seat of the Alifa (sultan) of Kanem"),
    "BG": dict(local="بحر الغزال", feature="The Bahr el Gazel, a dry valley that once carried Lake Chad's water north", ethnic="Daza (Goran) and Arabs",
               known="Moussoro and the Sahel's camel herders"),
    "BO": dict(local="بوركو", wonder="The Bodélé Depression, the dustiest place on Earth", feature="The Djourab desert and Faya's palm groves", ethnic="Tebu (Daza)",
               known="Faya-Largeau, the oasis town of the north, and the Djourab, where the skull of Toumaï (about 7 million years old) was found in 2001"),
    "TI": dict(local="تبستي", high="Emi Koussi (3,415 m), Chad's and the Sahara's highest", feature="The Tibesti Mountains' volcanoes", wonder="Trou au Natron, a vast volcanic crater",
               known="The Tibesti and the Aouzou Strip, claimed by Libya until the International Court of Justice ruled for Chad (1994)", ethnic="Tebu (Teda)"),
    "EO": dict(local="إنيدي الغربية", unesco="Lakes of Ounianga; " + ENNEDI, feature="The Ennedi plateau's sandstone arches and the Ounianga lakes",
               wonder="The Guelta d'Archei, a desert pool, home to some of the Sahara's last crocodiles", known="Fada, the Ennedi plateau and the Ounianga lakes", ethnic="Tebu and Bideyat"),
    "EE": dict(local="إنيدي الشرقية", unesco=ENNEDI, feature="The Ennedi plateau's eastern side", known="Amdjarass, on the way to the Sudan border", ethnic="Zaghawa and Bideyat"),
    "WF": dict(local="وادي فيرا", known="Biltine and Iriba; camps for refugees from Darfur", ethnic="Zaghawa and Tama"),
    "OD": dict(local="وداي", historic="The Sultanate of Wadai, ruled from Abéché until the French took it (1909)", known="Abéché, the east's main town, and camps for refugees from Sudan's war",
               ethnic="Maba"),
    "SI": dict(local="سيلا", historic="The Dar Sila Sultanate", known="Goz Beïda and the camps for refugees from Darfur", ethnic="Dadjo and Masalit"),
    "SA": dict(local="سلامات", park="Zakouma National Park, where the elephants are recovering", wonder="Zakouma's herds of elephants and buffalo", known="Am Timan and Zakouma National Park",
               ethnic="Salamat Arabs"),
    "GR": dict(local="قيرا", known="Mongo and the granite hills of the Guéra", ethnic="Hadjerai peoples"),
    "BA": dict(local="البطحاء", feature="Lake Fitri, a Sahel lake and wetland", known="Ati and Lake Fitri", ethnic="Arabs and Bilala"),
    "HL": dict(local="حجر لميس", known="Massakory and the farmland north of the capital", ethnic="Arabs and Kotoko"),
    "CB": dict(local="شاري باقرمي", historic="The Sultanate of Baguirmi, ruled from Massenya", river="Chari", known="Massenya, the old Baguirmi capital"),
    "ME": dict(local="مايو كيبي الشرقية", known="Bongor, on the Logone opposite Cameroon", river="Logone", ethnic="Massa and Moussey"),
    "MO": dict(local="مايو كيبي الغربية", feature="Lake Léré and the Gauthiot Falls", known="Pala, Léré and the Gauthiot Falls", ethnic="Moundang"),
    "LO": dict(local="لوقون الغربية", known="Moundou, Chad's second city, and its brewery (Gala beer)", company="Brasseries du Logone (Gala)", river="Logone", ethnic="Ngambaye (Sara)"),
    "LR": dict(local="لوقون الشرقية", known="Doba and the oil fields of the south", company="The Doba oil fields and the Chad–Cameroon pipeline", ethnic="Sara"),
    "MA": dict(local="ماندول", known="Koumra and the cotton country", ethnic="Sara"),
    "MC": dict(local="شاري الأوسط", known="Sarh, the third city, its sugar and cotton", park="Manda National Park, near Sarh", river="Chari", ethnic="Sara",
               company="Compagnie Sucrière du Tchad (sugar, at Banda)"),
    "TA": dict(local="تانجيلي", known="Laï on the Logone and its rice fields", river="Logone", ethnic="Sara"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
