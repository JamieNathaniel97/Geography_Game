"""Mongolia's 21 provinces (aimags) and Ulaanbaatar (Mongolia_plan.md): the config for tools/build_country.py and the
Learning card facts. Card fact fields: see tools/at_facts.py; Mongolia's own three: nomad (nomadic life or the ger), desert
(desert or steppe), naadam (Naadam sport: wrestling, horse racing, archery). Written from general knowledge and the
downloaded Wikipedia articles (tools/downloads/mn/wiki/); facts not found are left out.
Names: English, the other transliterations (Khövsgöl / Hövsgöl, Övörkhangai...) and Mongolian Cyrillic (the traditional
script is left out: it runs top to bottom).
Populations and areas: the National Statistics Office, the 2020 census (the provinces' table in "Provinces of Mongolia");
they add up to the national total, 3,296,866. Games 5 and 6 use the provinces' coats of arms (all 22; the flags too).
"""

A3, A2 = "MNG", "MN"
WINDOW = (85.0, 37.0, 122.0, 54.0)    # Mongolia and its neighbours, with room for a tall phone screen
DETAIL = (87.6, 41.5, 120.0, 52.2)    # where the high-resolution shoreline (Khövsgöl, Uvs and the lakes) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "National Statistics Office, 2020 census", "2020", 3296866
FLAGS, EMBLEMS = "coats", True
LANDLOCKED = True
CAP_LL = {"Erdenet": [104.044, 49.027], "Darkhan": [105.950, 49.487], "Chinggis City": [110.656, 47.317], "Mörön": [100.154, 49.635],
          "Khovd": [91.642, 48.005], "Ulaangom": [92.067, 49.981], "Zuunmod": [106.708, 47.707], "Sükhbaatar": [106.197, 50.231],
          "Baruun-Urt": [113.279, 46.681], "Dalanzadgad": [104.430, 43.570], "Arvaikheer": [102.775, 46.264], "Uliastai": [96.850, 47.742],
          "Mandalgovi": [106.270, 45.763], "Choibalsan": [114.531, 48.072], "Sainshand": [110.140, 44.892], "Choir": [108.360, 46.358],
          "Altai": [96.255, 46.373], "Bulgan": [103.534, 48.812], "Bayankhongor": [100.718, 46.196], "Ölgii": [89.966, 48.968],
          "Tsetserleg": [101.454, 47.476], "Ulaanbaatar": [106.917, 47.919]}

K = "Province"


def P(name, cyr, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[name.replace(" Province", ""), cyr, cyr.replace(" аймаг", "")] + list(names), capital=seat, capAlt=list(capAlt),
                pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "1": dict(name="Ulaanbaatar", names=["Ulan Bator", "Улаанбаатар", "Ulaanbaatar City", "UB"], capital="Ulaanbaatar", capAlt=["Ulan Bator"],
              pop=1539810, area=4704, kind="Capital city"),
    "073": P("Arkhangai Province", "Архангай аймаг", "Tsetserleg", 94994, 55314, "Arhangay"),
    "069": P("Bayankhongor Province", "Баянхонгор аймаг", "Bayankhongor", 88672, 115978, "Bayanhongor"),
    "071": P("Bayan-Ölgii Province", "Баян-Өлгий аймаг", "Ölgii", 108530, 45705, "Bayan-Olgii", "Bayan-Ölgiy", capAlt=["Olgii"]),
    "067": P("Bulgan Province", "Булган аймаг", "Bulgan", 62089, 48733),
    "037": P("Darkhan-Uul Province", "Дархан-Уул аймаг", "Darkhan", 107018, 3275, "Darhan-Uul"),
    "061": P("Dornod Province", "Дорнод аймаг", "Choibalsan", 82054, 123597),
    "063": P("Dornogovi Province", "Дорноговь аймаг", "Sainshand", 71014, 109472, "Dornogobi"),
    "059": P("Dundgovi Province", "Дундговь аймаг", "Mandalgovi", 47104, 74690, "Dundgobi"),
    "065": P("Govi-Altai Province", "Говь-Алтай аймаг", "Altai", 57748, 141448, "Govi-Altay", "Gobi-Altai"),
    "064": P("Govisümber Province", "Говьсүмбэр аймаг", "Choir", 17928, 5542, "Govisumber", "Govĭ-Sümber", "Govi-Sumber"),
    "039": P("Khentii Province", "Хэнтий аймаг", "Chinggis City", 77957, 80325, "Hentiy", "Khentiy", capAlt=["Chinggis", "Öndörkhaan"]),
    "043": P("Khovd Province", "Ховд аймаг", "Khovd", 89712, 76060, "Hovd", capAlt=["Hovd"], notTypo=["Khövsgöl Province"]),
    "041": P("Khövsgöl Province", "Хөвсгөл аймаг", "Mörön", 135095, 100629, "Khovsgol", "Hövsgöl", "Huvsgul", capAlt=["Moron", "Muren"], notTypo=["Khovd Province"]),
    "035": P("Orkhon Province", "Орхон аймаг", "Erdenet", 107634, 844, "Orhon"),
    "053": P("Ömnögovi Province", "Өмнөговь аймаг", "Dalanzadgad", 69187, 165380, "Omnogovi", "South Gobi", "Ömnögobi"),
    "055": P("Övörkhangai Province", "Өвөрхангай аймаг", "Arvaikheer", 116732, 62895, "Ovorkhangai", "Övörhangay"),
    "049": P("Selenge Province", "Сэлэнгэ аймаг", "Sükhbaatar", 110110, 41153, capAlt=["Sukhbaatar"], notTypo=["Sükhbaatar Province"]),
    "051": P("Sükhbaatar Province", "Сүхбаатар аймаг", "Baruun-Urt", 63182, 82287, "Sukhbaatar", "Sühbaatar", notTypo=["Selenge Province"]),
    "047": P("Töv Province", "Төв аймаг", "Zuunmod", 94250, 74042, "Tov", "Central Province"),
    "046": P("Uvs Province", "Увс аймаг", "Ulaangom", 83223, 69585),
    "057": P("Zavkhan Province", "Завхан аймаг", "Uliastai", 72823, 82456, "Dzavhan", "Zavhan"),
}

N_ALL = "Herders on horseback in gers; about a quarter of Mongolians still live nomadic lives"
FACTS = {
    "1": dict(local="Улаанбаатар (Ulaanbaatar)", demonym="Ulaanbaatarian", dish="Buuz (steamed dumplings) and khuushuur", drink="Airag (fermented mare's milk) and suutei tsai (milk tea)",
              festival="Naadam's opening at the National Sports Stadium (11 July)", club="Erchim FC", river="Tuul",
              landmark="Sükhbaatar Square, Gandan Monastery and the Zaisan memorial", historic="Founded as a moving monastery, Örgöö, in 1639; settled here in 1778",
              known="The world's coldest capital, home to half of all Mongolians", company="MIAT Mongolian Airlines and Mongolian Mining Corporation",
              nomad="The ger districts round the city", desert="The Bogd Khan mountain, a protected area since 1778", naadam="The national Naadam's wrestling and archery",
              wonder="Bogd Khan Uul and the Genghis Khan equestrian statue (Töv, nearby)"),
    "073": dict(local="Архангай аймаг", wonder="Terkhiin Tsagaan Lake and the Khorgo volcano", landmark="Tsetserleg's Zayain Gegeenii monastery", nomad=N_ALL,
                desert="The Khangai mountains' forests and steppe", naadam="Horse racing on the Khangai pastures", unesco="Orkhon Valley Cultural Landscape (shared)"),
    "069": dict(local="Баянхонгор аймаг", known="From the Khangai to the Gobi, and its hot springs", nomad=N_ALL,
                desert="The Gobi Desert's north edge", naadam="Camel herding and racing in the south"),
    "071": dict(local="Баян-Өлгий аймаг", dialect="Kazakh, spoken by most", high="Khüiten Peak (4,374 m), Mongolia's highest, in the Altai Tavan Bogd",
                wonder="Altai Tavan Bogd National Park and its glaciers", landmark="The Golden Eagle Festival", unesco="Petroglyphic Complexes of the Mongolian Altai",
                festival="The Golden Eagle Festival (October)", known="Kazakh eagle hunters and the Altai mountains", nomad="Kazakh eagle hunters", naadam="Eagle hunting (a Kazakh tradition)"),
    "067": dict(local="Булган аймаг", known="Forests and the Khogno Khan mountain", nomad=N_ALL, desert="Forest steppe", naadam="Horse racing"),
    "037": dict(local="Дархан-Уул аймаг", known="Darkhan, the second-largest industrial city", city="Darkhan", company="Darkhan's metallurgical plant", nomad="The Orkhon-Selenge farmland",
                desert="Steppe and farmland", naadam="Wrestling"),
    "061": dict(local="Дорнод аймаг", river="Kherlen", wonder="The eastern steppe's gazelle herds and Lake Buir", historic="The Battle of Khalkhin Gol (1939)",
                known="The great eastern steppe, Mongolian gazelles and Choibalsan", nomad=N_ALL, desert="The eastern steppe, one of the world's largest grasslands", naadam="Horse racing"),
    "063": dict(local="Дорноговь аймаг", landmark="Khamaryn Khiid monastery and its 'energy centre'", known="The railway to China at Zamyn-Üüd and the eastern Gobi", nomad=N_ALL,
                desert="The eastern Gobi", naadam="Camel racing"),
    "059": dict(local="Дундговь аймаг", wonder="Tsagaan Suvarga, the 'White Stupa' cliffs", known="The Middle Gobi's cliffs and Baga Gazryn Chuluu", nomad=N_ALL,
                desert="The Middle Gobi", naadam="Horse racing"),
    "065": dict(local="Говь-Алтай аймаг", wonder="The Great Gobi Strictly Protected Area (Gobi bears, wild camels)", known="Mongolia's second-largest aimag, its mountains and the Gobi bear",
                nomad=N_ALL, desert="The Great Gobi Reserve, home of the last Gobi bears", naadam="Camel racing"),
    "064": dict(local="Говьсүмбэр аймаг", known="The smallest aimag by population, on the railway at Choir", nomad=N_ALL, desert="Gobi steppe", naadam="Horse racing"),
    "039": dict(local="Хэнтий аймаг", river="Onon and Kherlen", wonder="The Khentii mountains and Burkhan Khaldun", unesco="Great Burkhan Khaldun Mountain and its sacred landscape",
                historic="The birthplace of Genghis Khan (Temüjin) on the Onon", person="Genghis Khan (born near the Onon, about 1162)",
                known="Genghis Khan's homeland and Chinggis City", nomad=N_ALL, desert="The Khentii forests and the steppe", naadam="Horse racing"),
    "043": dict(local="Ховд аймаг", wonder="Khar Us Lake and the Altai", known="Mongolia's most ethnically varied aimag (Khalkha, Zakhchin, Torguud, Kazakh...)", nomad=N_ALL,
                desert="The Great Lakes Depression", naadam="Horse racing"),
    "041": dict(local="Хөвсгөл аймаг", wonder="Lake Khövsgöl, holding about 70% of Mongolia's fresh water", known="Lake Khövsgöl and the Tsaatan reindeer herders",
                nomad="The Dukha (Tsaatan) reindeer herders of the taiga", desert="The taiga and Lake Khövsgöl", naadam="Horse racing and wrestling", landmark="Uushigiin Uver's deer stones"),
    "035": dict(local="Орхон аймаг", known="Erdenet, one of the world's largest copper mines", company="Erdenet Mining Corporation", city="Erdenet", nomad="The copper town of Erdenet",
                desert="Forest steppe", naadam="Wrestling"),
    "053": dict(local="Өмнөговь аймаг", wonder="Khongoryn Els sand dunes, the Flaming Cliffs (Bayanzag) and Yolyn Am's ice gorge",
                historic="Bayanzag, where the first dinosaur eggs were found (1923)", known="The Gobi's dunes, dinosaurs and the Oyu Tolgoi copper-gold mine",
                company="Oyu Tolgoi (copper and gold) and Tavan Tolgoi (coal)", nomad="Camel herders of the Gobi", desert="The Gobi: Khongoryn Els, the 'singing dunes'",
                naadam="Camel racing"),
    "055": dict(local="Өвөрхангай аймаг", landmark="Erdene Zuu Monastery and Karakorum", unesco="Orkhon Valley Cultural Landscape",
                historic="Karakorum, the Mongol Empire's capital (13th century)", known="Karakorum, Erdene Zuu and the Orkhon waterfall", nomad=N_ALL,
                desert="The Khangai mountains and the Orkhon valley", naadam="Horse racing"),
    "049": dict(local="Сэлэнгэ аймаг", river="Selenge and Orkhon", landmark="Amarbayasgalant Monastery", known="Mongolia's breadbasket and Amarbayasgalant",
                nomad="Wheat farms of the north", desert="Forest steppe", naadam="Wrestling"),
    "051": dict(local="Сүхбаатар аймаг", wonder="Shiliin Bogd, an extinct volcano on the steppe", known="The eastern steppe's horses, the Dariganga region", nomad=N_ALL,
                desert="The eastern steppe", naadam="Horse racing (the region's famous racehorses)"),
    "047": dict(local="Төв аймаг", landmark="The Genghis Khan equestrian statue and Gorkhi-Terelj National Park", known="The aimag round Ulaanbaatar, Terelj and the giant Genghis statue",
                wonder="Gorkhi-Terelj National Park and Turtle Rock", nomad="Tourist ger camps at Terelj", desert="The Khentii foothills", naadam="Horse racing"),
    "046": dict(local="Увс аймаг", wonder="Uvs Lake, Mongolia's largest lake", unesco="Uvs Nuur Basin (shared with Russia)", known="Uvs Lake and the far northwest", nomad=N_ALL,
                desert="Desert, steppe and taiga round Uvs Lake", naadam="Wrestling"),
    "057": dict(local="Завхан аймаг", wonder="Otgontenger, the sacred peak of the Khangai", known="Uliastai, an old Qing garrison town", nomad=N_ALL, desert="The Khangai and sand dunes",
                naadam="Horse racing"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
