"""Armenia's 10 provinces (marzer) and Yerevan (Armenia_plan.md): the config for tools/build_country.py and the Learning
card facts. Card fact fields: see tools/at_facts.py; Armenia's own three: monastery (monastery or church), ararat (Mount
Ararat view or lake: Sevan), khachkar (khachkar or old script heritage). Written from general knowledge and the
downloaded Wikipedia articles (tools/downloads/am/wiki/); facts not found are left out.
Names: English, Armenian (in the Armenian script: a new font subset, fonts/gq-armenian.woff) and the other
transliterations (Kotaik, Siunik, Erevan...).
Populations and areas: Armstat, the 2022 census (the provinces' table in "Administrative divisions of Armenia"); they add
up to the national total, 2,932,731. (A 2025 estimate is published for Yerevan only in the downloads: one census keeps the
parts comparable.) Gegharkunik's area includes Lake Sevan. No games 5 and 6 (1 flag and 4 coats of arms on Commons).
"""

A3, A2 = "ARM", "AM"
WINDOW = (40.0, 36.0, 50.0, 44.5)     # Armenia and its neighbours, with room for a tall phone screen
DETAIL = (43.4, 38.8, 46.7, 41.4)     # where the high-resolution shoreline (Lake Sevan) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Armstat, 2022 census", "2022", 2932731
LANDLOCKED = True
FLAGS = "flags"
CAP_LL = {"Ashtarak": [44.362, 40.299], "Artashat": [44.550, 39.954], "Armavir": [44.038, 40.155], "Gavar": [45.127, 40.359],
          "Hrazdan": [44.766, 40.497], "Vanadzor": [44.488, 40.813], "Gyumri": [43.847, 40.789], "Kapan": [46.406, 39.208],
          "Ijevan": [45.149, 40.879], "Yeghegnadzor": [45.350, 39.761], "Yerevan": [44.514, 40.182]}

K = "Province"


def P(name, hy, seat, pop, area, *names, capAlt=(), **kw):
    short = name.replace(" Province", "")
    return dict(name=name, names=[short] + list(names), capital=seat, capAlt=list(capAlt),  # (Armenian script on the card only: the name games take Latin)
                pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "ER": dict(name="Yerevan", names=["Erevan", "Yerevan City", "Erivan"], capital="Yerevan", capAlt=["Erevan"],
               pop=1086677, area=223, kind="Capital city"),
    "AG": P("Aragatsotn Province", "Արագածոտնի մարզ", "Ashtarak", 128941, 2773, "Aragacotn"),
    "AR": P("Ararat Province", "Արարատի մարզ", "Artashat", 248982, 2090, notTypo=["Armavir Province"]),
    "AV": P("Armavir Province", "Արմավիրի մարզ", "Armavir", 253493, 1231, notTypo=["Ararat Province"]),
    "GR": P("Gegharkunik Province", "Գեղարքունիքի մարզ", "Gavar", 209669, 5351, "Gegharkunik'", "Geghark'unik'"),
    "KT": P("Kotayk Province", "Կոտայքի մարզ", "Hrazdan", 269883, 2076, "Kotaik", "Kotayk'"),
    "LO": P("Lori Province", "Լոռու մարզ", "Vanadzor", 222805, 3799),
    "SH": P("Shirak Province", "Շիրակի մարզ", "Gyumri", 235484, 2680, capAlt=["Giumri", "Leninakan"]),
    "SU": P("Syunik Province", "Սյունիքի մարզ", "Kapan", 114488, 4506, "Siunik", "Syunik'", "Zangezur"),
    "TV": P("Tavush Province", "Տավուշի մարզ", "Ijevan", 114940, 2704, "Tavush"),
    "VD": P("Vayots Dzor Province", "Վայոց ձորի մարզ", "Yeghegnadzor", 47369, 2310, "Vayots Dzor", "Vayk", "Vayots' Dzor", capAlt=["Eghegnadzor"]),
}

FACTS = {
    "ER": dict(local="Երևան (Yerevan)", demonym="Yerevantsi", dish="Khorovats (barbecue) and lavash", drink="Ararat brandy",
               festival="Yerevan's birthday, Erebuni-Yerevan (October)", club="FC Pyunik and FC Ararat Yerevan", river="Hrazdan",
               landmark="Republic Square, the Cascade and Tsitsernakaberd, the Armenian Genocide Memorial",
               historic="Erebuni, the Urartian fortress founded in 782 BC", person="Arno Babajanyan (composer, born in Yerevan)",
               known="'The Pink City' of tuff stone, one of the world's oldest continuously lived-in cities", company="The Yerevan Brandy Company (Ararat)",
               monastery="Saint Gregory the Illuminator Cathedral", ararat="Mount Ararat fills the skyline across the Turkish border",
               khachkar="The Matenadaran, the library of ancient manuscripts in Mesrop Mashtots's alphabet"),
    "AG": dict(local="Արագածոտնի մարզ (Aragatsotni marz)", high="Mount Aragats (4,090 m), Armenia's highest", wonder="Mount Aragats and Lake Kari",
               landmark="Amberd fortress and Saghmosavank", known="Mount Aragats, the Armenian Alphabet Monument and Byurakan's observatory",
               monastery="Saghmosavank and Hovhannavank on the Kasagh gorge", ararat="Ararat's view from Mount Aragats",
               khachkar="The Armenian Alphabet Monument (giant letters, Artashavan) and Oshakan, where Mesrop Mashtots is buried",
               dialect="Yazidi (Kurmanji), spoken in its villages"),
    "AR": dict(local="Արարատի մարզ (Araratu marz)", river="Araks (the border)", landmark="Khor Virap Monastery, below Mount Ararat",
               historic="Artashat, capital of ancient Armenia (founded 176 BC)", known="Khor Virap, the closest view of Ararat, and its vineyards and apricots",
               wonder="Khosrov Forest State Reserve", monastery="Khor Virap, where Gregory the Illuminator was imprisoned",
               ararat="The closest view of Mount Ararat, across the border", drink="Ararat valley wine and apricot brandy"),
    "AV": dict(local="Արմավիրի մարզ (Armaviri marz)", river="Araks and Metsamor", landmark="Etchmiadzin Cathedral",
               unesco="The Cathedral and Churches of Echmiatsin and Zvartnots", historic="Armavir, Urartian and ancient Armenian capital",
               known="Etchmiadzin, seat of the Armenian Apostolic Church, and the Metsamor nuclear power plant",
               company="Metsamor Nuclear Power Plant", monastery="Etchmiadzin Cathedral (4th century), the oldest cathedral in the world",
               ararat="Ararat's view over the plain", khachkar="Zvartnots Cathedral's ruins (7th century)"),
    "GR": dict(local="Գեղարքունիքի մարզ (Gegharkunik'i marz)", wonder="Lake Sevan, one of the world's largest high lakes", landmark="Sevanavank and Noratus cemetery",
               known="Lake Sevan, its trout (ishkhan) and beaches", dish="Sevan trout (ishkhan)", monastery="Sevanavank, on the Sevan peninsula",
               ararat="Lake Sevan", khachkar="Noratus cemetery, the largest field of khachkars"),
    "KT": dict(local="Կոտայքի մարզ (Kotayk'i marz)", river="Hrazdan and Azat", landmark="The Temple of Garni and Geghard Monastery",
               unesco="Monastery of Geghard and the Upper Azat Valley", historic="Garni, the only standing Greco-Roman temple in the former Soviet Union",
               known="Garni, Geghard and Tsaghkadzor's ski resort", drink="Bjni and Arzni mineral water",
               monastery="Geghard, carved into the cliff", ararat="Ararat's view from Garni", khachkar="Geghard's rock-cut khachkars"),
    "LO": dict(local="Լոռու մարզ (Lorru marz)", river="Debed", landmark="Haghpat and Sanahin monasteries", unesco="Monasteries of Haghpat and Sanahin",
               known="The Debed canyon's monasteries, Vanadzor and Alaverdi's copper", person="Hovhannes Tumanyan (poet, born in Dsegh)",
               monastery="Haghpat and Sanahin", khachkar="Haghpat's Amenaprkich khachkar (1273)"),
    "SH": dict(local="Շիրակի մարզ (Shiraku marz)", river="Akhurian (the border)", landmark="Gyumri's Kumayri historic district and Marmashen",
               historic="Ani, the medieval capital, is just across the Turkish border", known="Gyumri, Armenia's second city, and the 1988 earthquake",
               city="Gyumri", monastery="Marmashen Monastery", ararat="Mount Aragats and Ararat from the Shirak plain",
               khachkar="Harichavank's manuscripts school"),
    "SU": dict(local="Սյունիքի մարզ (Syunik'i marz)", river="Vorotan", high="Mount Kaputjugh (3,906 m)", wonder="Shikahogh reserve and the Vorotan gorge",
               landmark="Tatev Monastery and the Wings of Tatev, the world's longest reversible cable car", historic="Zorats Karer (Carahunge), standing stones",
               known="Tatev, Goris's cave dwellings, Kajaran's copper and molybdenum", company="Zangezur Copper Molybdenum Combine (Kajaran)",
               monastery="Tatev Monastery",
               khachkar="Zorats Karer's standing stones and Tatev's medieval university"),
    "TV": dict(local="Տավուշի մարզ (Tavushi marz)", river="Aghstev", wonder="Dilijan National Park, 'Armenia's Switzerland', and Lake Parz",
               landmark="Haghartsin and Goshavank monasteries", known="Dilijan's forests and spa town", monastery="Haghartsin and Goshavank",
               ararat="Lake Parz", khachkar="Goshavank's lace-carved khachkar (1291)"),
    "VD": dict(local="Վայոց ձորի մարզ (Vayots' dzori marz)", river="Arpa", wonder="Jermuk's waterfall and springs", landmark="Noravank Monastery and Areni-1 cave",
               historic="Areni-1, with the world's oldest known winery (about 4100 BC) and leather shoe", known="Noravank, Areni wine and Jermuk's mineral water",
               drink="Areni wine and Jermuk mineral water", festival="Areni Wine Festival", monastery="Noravank, in a red-rock gorge",
               khachkar="Momik's carvings at Noravank"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
