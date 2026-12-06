"""Myanmar's 7 regions, 7 states and the Naypyidaw Union Territory (Myanmar_plan.md): the config for tools/build_country.py
and the Learning card facts. The official parts, with no areas of control drawn; the civil war since the 2021 coup is a
plain line on the country card. Bago Region's two halves and the self-administered zones stay inside their parts.
Card fact fields: see tools/at_facts.py; Myanmar's own three: pagoda (pagoda or temple), ethnic (main ethnic group),
river (lake or river). Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/mm/wiki/);
facts not found are left out.
Shapes: OpenStreetMap's 15 (osm/admin4.geojson, ODbL, credited): the only source with the Naypyidaw Union Territory;
fitted to Natural Earth's outline (FILL_A3).
Names: English with the other spellings (Ayeyarwady / Irrawaddy, Kayin / Karen, Rakhine / Arakan...); Burmese script on the
cards (a new font subset, fonts/gq-myanmar.woff).
Populations: the 2024 census (Ministry of Immigration and Population, via Wikidata), held under military rule, with
estimates for areas it couldn't reach; they add up to its national total, 51,316,756. Areas: the parts' table in
"Administrative divisions of Myanmar". Games 5 and 6 use the flags (all 15 on Commons: a judgement call, as the plan
expected none).
"""

A3, A2 = "MMR", "MM"
WINDOW = (88.0, 8.0, 104.0, 30.0)     # Myanmar and its neighbours, with room for a tall phone screen
DETAIL = (92.1, 9.5, 101.2, 28.6)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "2024 census (Ministry of Immigration and Population; held under military rule, partly estimated)", "2024", 51316756
FLAGS = "flags"
FILL_A3 = True
SHAPES = dict(file="osm/admin4.geojson", name="ISO3166-2", groups={c: [f"MM-{c}"] for c in
              ["01", "02", "03", "04", "05", "06", "07", "11", "12", "13", "14", "15", "16", "17", "18"]})
CAP_LL = {"Sagaing": [95.986, 21.880], "Bago": [96.479, 17.336], "Magway": [94.933, 20.150], "Mandalay": [96.083, 21.975], "Dawei": [98.198, 14.083],
          "Yangon": [96.156, 16.806], "Pathein": [94.733, 16.783], "Myitkyina": [97.395, 25.383], "Loikaw": [97.209, 19.674], "Hpa-An": [97.633, 16.883],
          "Hakha": [93.611, 22.648], "Mawlamyine": [97.625, 16.491], "Sittwe": [92.900, 20.150], "Taunggyi": [97.033, 20.783], "Naypyidaw": [96.130, 19.745]}

def P(name, seat, pop, area, *names, capAlt=(), **kw):
    kind = "State" if name.endswith("State") else "Region"
    return dict(name=name, names=[name.rsplit(" ", 1)[0]] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area, **{"kind": kind, **kw})


PARTS = {
    "06": P("Yangon Region", "Yangon", 7370010, 10277, "Rangoon", "Rangoon Region", capAlt=["Rangoon"]),
    "04": P("Mandalay Region", "Mandalay", 6283663, 30888),
    "18": dict(name="Naypyidaw Union Territory", names=["Naypyidaw", "Nay Pyi Taw", "Naypyitaw", "Nay Pyi Taw Union Territory", "Naypyitaw Union Territory"],
               capital="Naypyidaw", capAlt=["Nay Pyi Taw", "Naypyitaw"], pop=1129344, area=7057, kind="Union territory (the capital)"),
    "01": P("Sagaing Region", "Sagaing", 6015590, 93703),
    "02": P("Bago Region", "Bago", 4453691, 39405, "Pegu", "Pegu Region", capAlt=["Pegu"]),
    "03": P("Magway Region", "Magway", 4078504, 44821, "Magwe", capAlt=["Magwe"]),
    "05": P("Tanintharyi Region", "Dawei", 1380567, 43345, "Tenasserim", capAlt=["Tavoy"]),
    "07": P("Ayeyarwady Region", "Pathein", 5546281, 35032, "Irrawaddy", "Irrawaddy Region", "Ayeyarwaddy", capAlt=["Bassein"]),
    "11": P("Kachin State", "Myitkyina", 2197283, 89042),
    "12": P("Kayah State", "Loikaw", 296903, 11732, "Karenni", "Karenni State"),
    "13": P("Kayin State", "Hpa-An", 1490968, 30383, "Karen", "Karen State", capAlt=["Hpa An", "Pa-an"]),
    "14": P("Chin State", "Hakha", 373024, 36019, capAlt=["Haka"]),
    "15": P("Mon State", "Mawlamyine", 1717166, 12297, capAlt=["Moulmein"]),
    "16": P("Rakhine State", "Sittwe", 2466385, 36778, "Arakan", "Arakan State", capAlt=["Akyab"]),
    "17": P("Shan State", "Taunggyi", 6517377, 155802),
}

FACTS = {
    "06": dict(local="ရန်ကုန်တိုင်းဒေသကြီး (Yangon)", dish="Mohinga (fish noodle soup) and lahpet thoke (tea-leaf salad)", drink="Laphet yay (milky tea) and Myanmar Beer",
               festival="Thingyan, the water festival of the Burmese New Year (April)", club="Yangon United", landmark="The Shwedagon Pagoda and the colonial downtown",
               historic="Rangoon, the British colonial capital and the capital until 2005", known="The largest city and commercial capital, and the Shwedagon",
               company="Myanma Airways and the Port of Yangon", person="Aung San Suu Kyi (Nobel Peace Prize 1991, born in Yangon)", pagoda="The Shwedagon Pagoda, gilded, about 2,500 years old by tradition",
               ethnic="Bamar", river="Yangon River and Inya Lake", city="Yangon"),
    "04": dict(local="မန္တလေးတိုင်းဒေသကြီး (Mandalay)", landmark="Mandalay Palace, Mandalay Hill and Bagan's temples", unesco="Bagan",
               historic="Mandalay, the last royal capital (1857-1885); Bagan, the Pagan Kingdom's capital", known="Mandalay, Bagan's plain of 2,000 temples and the U Bein teak bridge",
               pagoda="Bagan's Ananda and Shwezigon temples, and the Mahamuni Buddha", ethnic="Bamar", river="Irrawaddy, and the U Bein Bridge over Taungthaman Lake", club="Yadanarbon FC"),
    "18": dict(local="နေပြည်တော် (Nay Pyi Taw)", landmark="The Uppatasanti Pagoda and the 20-lane boulevards", historic="Built in secret and made the capital in 2005",
               known="The purpose-built capital, with wide empty roads", pagoda="The Uppatasanti Pagoda, a copy of the Shwedagon", ethnic="Bamar"),
    "01": dict(local="စစ်ကိုင်းတိုင်းဒေသကြီး (Sagaing)", landmark="Sagaing Hill's pagodas and monasteries", known="Sagaing Hill, the Chindwin and the Naga hills in the north",
               pagoda="Sagaing Hill's hundreds of stupas", ethnic="Bamar, with Naga and Shanni in the north", river="Chindwin and Irrawaddy"),
    "02": dict(local="ပဲခူးတိုင်းဒေသကြီး (Bago)", landmark="The Shwemawdaw Pagoda and the Shwethalyaung reclining Buddha", historic="Bago (Pegu), capital of the Mon and Taungoo kingdoms",
               unesco="Pyu Ancient Cities (Sri Ksetra, near Pyay)", known="Bago's pagodas, Pyay and the teak of the Bago Yoma", pagoda="The Shwemawdaw, Myanmar's tallest pagoda",
               ethnic="Bamar, with Karen", river="Sittaung and Irrawaddy"),
    "03": dict(local="မကွေးတိုင်းဒေသကြီး (Magway)", known="The dry zone's oil fields at Yenangyaung and peanuts", company="Yenangyaung's oil fields, among the oldest in the world",
               pagoda="The Mya Tha Lun Pagoda", ethnic="Bamar", river="Irrawaddy"),
    "05": dict(local="တနင်္သာရီတိုင်းဒေသကြီး (Tanintharyi)", wonder="The Mergui Archipelago, about 800 islands", known="The long southern tail, the Mergui islands and the Moken sea nomads",
               ethnic="Bamar, Dawei and the Moken (sea nomads)", river="Tanintharyi River and the Andaman Sea's islands", pagoda="Dawei's Shin Mokhti Pagoda"),
    "07": dict(local="ဧရာဝတီတိုင်းဒေသကြီး (Ayeyarwady)", wonder="The Irrawaddy delta", known="The rice bowl of Myanmar, Chaungtha beach, and Cyclone Nargis (2008)",
               ethnic="Bamar and Karen", river="The Irrawaddy delta", pagoda="Pathein's Shwemokhtaw Pagoda", festival="Pathein's parasols"),
    "11": dict(local="ကချင်ပြည်နယ် (Kachin)", high="Hkakabo Razi (5,881 m), Southeast Asia's highest", wonder="Indawgyi Lake and Hkakabo Razi", known="Jade from Hpakant, the Manau festival and the Himalaya's tail",
               company="The Hpakant jade mines, the world's largest", festival="The Manau festival", ethnic="Kachin (Jingpo)", river="The Irrawaddy's source at Myitsone"),
    "12": dict(local="ကယားပြည်နယ် (Kayah)", known="The smallest state, and the Kayan 'long-neck' women", ethnic="Karenni (Kayah) and Kayan", river="Balu Chaung and the Lawpita falls",
               pagoda="Taung Kwe Pagoda, Loikaw"),
    "13": dict(local="ကရင်ပြည်နယ် (Kayin)", landmark="Mount Zwegabin and the Kyauk Kalat pagoda", known="Hpa-An's limestone karsts and caves, and the Thai border", ethnic="Karen (Kayin)",
               river="Thanlwin (Salween)", pagoda="Kyauk Kalat, a pagoda on a rock pillar in a lake"),
    "14": dict(local="ချင်းပြည်နယ် (Chin)", high="Mount Victoria (Nat Ma Taung, 3,053 m)", known="Mountains, the women's old face tattoos and the poorest state", ethnic="Chin (many groups)",
               river="Kaladan and the heart-shaped Rih Lake"),
    "15": dict(local="မွန်ပြည်နယ် (Mon)", landmark="The Golden Rock (Kyaiktiyo Pagoda)", known="The Golden Rock, Mawlamyine and the world's longest reclining Buddha (Win Sein Taw Ya)",
               pagoda="Kyaiktiyo, a gilded boulder balanced on a cliff", ethnic="Mon", river="Thanlwin (Salween) mouth at Mawlamyine"),
    "16": dict(local="ရခိုင်ပြည်နယ် (Rakhine)", landmark="Mrauk U's temples and Ngapali beach", historic="Mrauk U, capital of the Arakan kingdom (1430-1785)",
               known="Mrauk U, Ngapali beach and the Rohingya crisis (2017)", ethnic="Rakhine, and the Rohingya", pagoda="Mrauk U's Shittaung Temple",
               river="Kaladan and the Bay of Bengal coast"),
    "17": dict(local="ရှမ်းပြည်နယ် (Shan)", wonder="Inle Lake's floating gardens", landmark="Inle Lake, Pindaya Caves and Kalaw's hill station", known="Inle Lake, tea hills and the Golden Triangle",
               ethnic="Shan, with Pa-O, Intha, Wa, Palaung and others", river="Inle Lake and the Thanlwin (Salween)", pagoda="The Pindaya Caves' 8,000 Buddha images",
               festival="The Phaung Daw Oo Pagoda festival on Inle Lake"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
