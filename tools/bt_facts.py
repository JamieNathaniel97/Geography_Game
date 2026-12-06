"""Bhutan's 20 districts (dzongkhags) (Bhutan_plan.md): the config for tools/build_country.py and the Learning card facts.
Doklam (the 2017 stand-off) and the north-western valleys: governed by Bhutan and claimed by China on the app's disputes layer
(and in Natural Earth), so they stay in Haa and Gasa, and a tap there in Learning mode adds the dispute to the district's
card (a judgement call: the batch file said "held by China"; the app's own dispute card says Bhutan governs it).
Card fact fields: see tools/at_facts.py; Bhutan's own three: dzong (dzong or monastery), tshechu (festival: the tshechus),
wild (mountain, valley or wildlife). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/bt/wiki/); facts not found are left out.
Shapes: Natural Earth's 20 (public domain; geoBoundaries' BTN ADM1 agrees).
Names: English, with the older spellings Natural Earth uses (Samchi, Geylegphug, Tashigang...); Dzongkha (Tibetan script,
Noto Serif Tibetan) on the cards.
Populations: the National Statistics Bureau, the 2017 Population and Housing Census (the latest by district); they add up
to 727,145. Areas: measured from the shapes. No games 5 and 6 (no flags).
"""

A3, A2 = "BTN", "BT"
WINDOW = (88.4, 26.3, 92.5, 28.6)     # Bhutan and its neighbours, with room for a tall phone screen
DETAIL = (88.7, 26.6, 92.2, 28.4)     # where the high-resolution data was downloaded (lakes only: landlocked)
POP_SOURCE, POP_YEAR, TOTAL = "National Statistics Bureau, 2017 census", "2017", 727145
FLAGS = "no-flags"
CONT = "Asia"
LANDLOCKED = True
CAP_LL = {"Paro": [89.413, 27.431], "Tsimasham": [89.536, 27.098], "Haa": [89.281, 27.368], "Samtse": [89.099, 26.899], "Thimphu": [89.639, 27.472],
          "Damphu": [90.124, 27.008], "Daga": [89.877, 27.075], "Punakha": [89.862, 27.582], "Bajo": [89.896, 27.484], "Sarpang": [90.268, 26.862],
          "Trongsa": [90.505, 27.502], "Jakar": [90.752, 27.549], "Zhemgang": [90.659, 27.217], "Trashigang": [91.554, 27.333], "Mongar": [91.240, 27.275],
          "Pemagatshel": [91.420, 27.038], "Lhuntse": [91.183, 27.667], "Samdrup Jongkhar": [91.502, 26.800], "Gasa": [89.727, 27.906], "Trashiyangtse": [91.498, 27.612]}

K = "District"


def P(name, seat, pop, area, local, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} District", f"{name} Dzongkhag"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw}), local


_P = {
    "15": P("Thimphu", "Thimphu", 138736, 1895, "ཐིམ་ཕུ་རྫོང་ཁག"),
    "12": P("Chukha", "Tsimasham", 68966, 1853, "ཆུ་ཁ་རྫོང་ཁག", "Chhukha", capAlt=["Chukha"]),
    "14": P("Samtse", "Samtse", 62590, 1689, "བསམ་རྩེ་རྫོང་ཁག", "Samchi", capAlt=["Samchi"]),
    "11": P("Paro", "Paro", 46316, 1258, "སྤ་རོ་རྫོང་ཁག"),
    "31": P("Sarpang", "Sarpang", 46004, 2191, "གསར་སྤང་རྫོང་ཁག", "Geylegphug", "Gelephu"),
    "41": P("Trashigang", "Trashigang", 45518, 2314, "བཀྲིས་སྒང་རྫོང་ཁག", "Tashigang", capAlt=["Tashigang"]),
    "24": P("Wangdue Phodrang", "Bajo", 42186, 4051, "དབང་འདུས་ཕོ་བྲང་རྫོང་ཁག", "Wangdi Phodrang", "Wangdue", capAlt=["Wangdue Phodrang", "Bajothang"]),
    "42": P("Mongar", "Mongar", 37150, 1978, "མོང་སྒར་རྫོང་ཁག", "Monggar"),
    "45": P("Samdrup Jongkhar", "Samdrup Jongkhar", 35079, 2178, "བསམ་གྲུབ་ལྗོངས་མཁར་རྫོང་ཁག"),
    "23": P("Punakha", "Punakha", 28740, 965, "སྤུ་ན་ཁ་རྫོང་ཁག"),
    "22": P("Dagana", "Daga", 24965, 1397, "དར་དཀར་ན་རྫོང་ཁག", "Daga", capAlt=["Dagana", "Dagapela"]),
    "43": P("Pemagatshel", "Pemagatshel", 23632, 475, "པདྨ་དགའ་ཚལ་རྫོང་ཁག", "Pemagatsel", capAlt=["Pemagatsel"]),
    "21": P("Tsirang", "Damphu", 22376, 638, "རྩི་རང་རྫོང་ཁག", "Chirang"),
    "32": P("Trongsa", "Trongsa", 19960, 1805, "ཀྲོང་གསར་རྫོང་ཁག", "Tongsa", capAlt=["Tongsa"]),
    "33": P("Bumthang", "Jakar", 17820, 2780, "བུམ་ཐང་རྫོང་ཁག", capAlt=["Chamkhar"]),
    "34": P("Zhemgang", "Zhemgang", 17763, 2108, "གཞམ་སྒང་རྫོང་ཁག", "Shemgang", capAlt=["Shemgang"]),
    "TY": P("Trashiyangtse", "Trashiyangtse", 17300, 1809, "བཀྲིས་གཡང་རྩེ་རྫོང་ཁག", "Tashi Yangtse", "Trashi Yangtse", capAlt=["Tashi Yangtse"]),
    "44": P("Lhuntse", "Lhuntse", 14437, 2938, "ལྷུན་རྩེ་རྫོང་ཁག", "Lhuentse", "Lhuntshi", capAlt=["Lhuentse"]),
    "13": P("Haa", "Haa", 13655, 1685, "ཧཱ་རྫོང་ཁག", "Ha"),
    "GA": P("Gasa", "Gasa", 3952, 4414, "མགར་ས་རྫོང་ཁག"),
}
PARTS = {c: v[0] for c, v in _P.items()}

FACTS = {
    "15": dict(demonym="Bhutanese", dialect="Dzongkha; English widely used", dish="Ema datshi (chillies and cheese), the national dish", drink="Suja (butter tea) and ara (rice spirit)",
               club="Thimphu City FC", landmark="The Buddha Dordenma, a giant bronze Buddha above Thimphu", dzong="Tashichho Dzong, seat of the government and the monk body",
               tshechu="The Thimphu Tshechu (autumn)", known="Thimphu, the capital, with no traffic lights", historic="Gross National Happiness, the country's guiding idea since the 1970s"),
    "11": dict(known="Paro, Bhutan's only international airport", dzong="Paro Taktsang (Tiger's Nest), clinging to a cliff 900 m above the valley",
               tshechu="The Paro Tshechu (spring), with the great thangka unveiled at dawn", historic="Rinpung Dzong and the National Museum in Ta Dzong"),
    "23": dict(known="Punakha, the old capital (until 1955)", dzong="Punakha Dzong, at the meeting of the Pho Chhu and Mo Chhu rivers",
               river="The Pho Chhu and Mo Chhu", tshechu="The Punakha Drubchen, re-enacting a battle against Tibet"),
    "33": dict(known="Bumthang's four valleys, the religious heartland", dzong="Jakar Dzong and Jambay Lhakhang, one of the oldest temples (7th century)",
               tshechu="Jambay Lhakhang Drup, with its midnight fire dance", wild="The Tang and Chokhor valleys"),
    "GA": dict(known="The far north, the least populated district", wild="The Jigme Dorji National Park, home of snow leopards and takins",
               high="Gangkhar Puensum (7,570 m), the highest unclimbed mountain in the world", wonder="The Gasa hot springs"),
    "24": dict(known="Wangdue Phodrang and the Phobjikha valley", wild="Phobjikha, winter home of the black-necked cranes", tshechu="The crane festival at Gangtey"),
    "32": dict(known="Trongsa, the ancestral seat of the royal family", dzong="Trongsa Dzong, the largest in Bhutan"),
    "12": dict(known="Phuentsholing, the border town, and the hydropower plants", company="Chukha and Tala hydropower stations", river="The Wang Chhu"),
    "41": dict(known="Trashigang, the largest town in the east", dzong="Trashigang Dzong above the Drangme Chhu", tshechu="The Merak and Sakteng herders' festivals"),
    "TY": dict(known="Trashiyangtse, known for wooden bowls and paper", dzong="Chorten Kora, modelled on Boudhanath in Kathmandu", wild="Bumdeling, winter home of black-necked cranes"),
    "13": dict(known="Haa, the valley closest to Doklam", tshechu="The Haa Summer Festival"),
    "14": dict(known="Samtse and the southern foothills", wild="The Phibsoo Wildlife Sanctuary"),
    "31": dict(known="Gelephu, chosen for the Gelephu Mindfulness City project", wild="Royal Manas National Park, with tigers and elephants"),
    "34": dict(known="Zhemgang and the forests of central Bhutan", wild="Golden langurs, found only in Bhutan and Assam"),
    "42": dict(known="Mongar, gateway to the east", dzong="Mongar Dzong"),
    "44": dict(known="Lhuntse, home of the royal family's ancestors", historic="Kishuthara silk weaving"),
    "45": dict(known="Samdrup Jongkhar, the south-eastern border town"),
    "22": dict(known="Dagana and its orange orchards"),
    "21": dict(known="Tsirang and its cardamom and oranges"),
    "43": dict(known="Pemagatshel and the Yongla Gonpa monastery"),
}
for _c, _f in FACTS.items():
    _f["local"] = _P[_c][1]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
