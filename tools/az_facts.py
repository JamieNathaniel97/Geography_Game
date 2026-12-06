"""Azerbaijan's 14 economic regions (the 2021 reform) (Azerbaijan_plan.md): the config for tools/build_country.py and the
Learning card facts. The default decided 2026-12-02: the 14 economic regions (iqtisadi rayonlar), Nakhchivan and Baku
among them; the 66 districts and 11 cities below them are downloaded for later. Card fact fields: see tools/at_facts.py;
Azerbaijan's own three: oil (oil or gas), nature (mud volcanoes or nature), carpet (carpet or music tradition: mugham).
Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/az/wiki/); facts not found are left
out. Nagorno-Karabakh: Azerbaijan has held all of it since 2023; the disputes layer's card already reads as history.
Shapes: Natural Earth's 78 districts and cities (public domain; written to tools/downloads/az/ne_districts.geojson on
first use, with a unique key per row: Natural Earth repeats a few codes, and its "AZ-LAN" row is Lachin), dissolved into
the regions (SHAPES) with the 2021 decree's membership (the table in "Economic regions of Azerbaijan").
Names: English and Azerbaijani (Qarabağ, Şəki-Zaqatala...), with and without the Azerbaijani letters.
Populations and areas: the State Statistical Committee, 2026 estimates (the regions' table); they add up to 10,262,400.
The regions have no capitals: the capitals games use each region's largest town (as Slovenia's); East Zangezur, whose
towns are still being rebuilt after the 1990s war, sits them out. No games 5 and 6 (the regions have no symbols).
"""
import pathlib as _pl

A3, A2 = "AZE", "AZ"
WINDOW = (42.5, 35.0, 52.5, 44.0)     # Azerbaijan, Nakhchivan and the neighbours, with room for a tall phone screen
DETAIL = (44.7, 38.3, 50.7, 41.95)    # where the high-resolution shoreline (the Caspian) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "State Statistical Committee, 2026 estimates", "2026", 10262400
FLAGS = "no-flags"
CAP_LL = {"Baku": [49.867, 40.409], "Sumgait": [49.668, 40.589], "Shamakhi": [48.637, 40.630], "Ganja": [46.361, 40.682],
          "Barda": [47.151, 40.374], "Shamkir": [46.019, 40.830], "Guba": [48.513, 41.361], "Lankaran": [48.851, 38.754],
          "Mingachevir": [47.060, 40.764], "Imishli": [48.059, 39.871], "Shaki": [47.170, 41.198], "Shirvan": [48.929, 39.932],
          "Nakhchivan": [45.413, 39.209]}

_f = _pl.Path(__file__).resolve().parent / "downloads" / "az" / "ne_districts.geojson"
if not _f.exists():
    import geopandas as _gpd
    _a1 = _gpd.read_file(_f.parent.parent / "ne10" / "ne_10m_admin_1_states_provinces.geojson")
    _r = _a1[_a1["adm0_a3"] == "AZE"][["iso_3166_2", "name", "geometry"]].copy()
    _seen, _keys = {}, []
    for _iso in _r["iso_3166_2"]:
        _seen[_iso] = _seen.get(_iso, 0) + 1
        _keys.append(_iso if _seen[_iso] == 1 else f"{_iso}-{_seen[_iso]}")
    _r["key"] = _keys
    _r.to_file(_f, driver="GeoJSON")

SHAPES = dict(file="ne_districts.geojson", name="key", groups={
    "BA": ["AZ-BA"],
    "AX": ["AZ-SM", "AZ-ABS", "AZ-XIZ"],
    "DS": ["AZ-SMI", "AZ-AGU", "AZ-ISM", "AZ-QOB"],
    "GD": ["AZ-GA", "AZ-NA", "AZ-DAS", "AZ-GOR", "AZ-GYG", "AZ-SMX"],
    "QR": ["AZ-XA", "AZ-AGC", "AZ-AGM", "AZ-BAR", "AZ-FUZ", "AZ-XCI", "AZ-XVD", "AZ-SUS", "AZ-X01~", "AZ-TAR"],
    "QT": ["AZ-AGA", "AZ-GAD", "AZ-QAZ", "AZ-SKR", "AZ-TOV"],
    "QX": ["AZ-XAC", "AZ-QBA", "AZ-QUS", "AZ-SIY", "AZ-SBN"],
    "LA": ["AZ-AST", "AZ-CAL", "AZ-LA", "AZ-LA-2", "AZ-LER", "AZ-MAS", "AZ-YAR"],
    "MA": ["AZ-MI", "AZ-YEV", "AZ-YEV-2", "AZ-AGS", "AZ-GOY", "AZ-KUR", "AZ-UCA", "AZ-ZAR"],
    "MM": ["AZ-BEY", "AZ-IMI", "AZ-SAT", "AZ-SAB"],
    "SZ": ["AZ-BAL", "AZ-QAX", "AZ-QAB", "AZ-OGU", "AZ-SA", "AZ-SA-2", "AZ-ZAQ"],
    "EZ": ["AZ-CAB", "AZ-KAL", "AZ-QBI", "AZ-LAN", "AZ-ZAN"],
    "SS": ["AZ-SR", "AZ-BIL", "AZ-HAC", "AZ-NEF", "AZ-SAL"],
    "NX": ["AZ-NX", "AZ-BAB", "AZ-CUL", "AZ-KAN", "AZ-ORD", "AZ-SAD", "AZ-SAH", "AZ-SAR"],
})

K = "Economic region"
_ASCII = str.maketrans("əğıöşüçƏĞİÖŞÜÇ", "egiosucEGIOSUC")


def P(name, az, seat, pop, area, *names, capAlt=(), **kw):
    short = name.replace(" Economic Region", "")
    return dict(name=name, names=list(dict.fromkeys([short, f"{short} Region", az, az.translate(_ASCII)] + list(names))), capital=seat,
                capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "BA": P("Baku Economic Region", "Bakı", "Baku", 2356200, 2140, "Baku", "Baki", capAlt=["Bakı", "Baki"], notTypo=[]),
    "AX": P("Absheron-Khizi Economic Region", "Abşeron-Xızı", "Sumgait", 880200, 3730, "Absheron-Xizi", "Absheron", capAlt=["Sumqayıt", "Sumqayit"]),
    "DS": P("Mountainous Shirvan Economic Region", "Dağlıq Şirvan", "Shamakhi", 324500, 6130, "Daghlig Shirvan", "Mountain Shirvan",
            capAlt=["Şamaxı", "Samaxi", "Shemakha"]),
    "GD": P("Ganja-Dashkasan Economic Region", "Gəncə-Daşkəsən", "Ganja", 600400, 5270, "Ganja-Dashkesan", capAlt=["Gəncə", "Gence"]),
    "QR": P("Karabakh Economic Region", "Qarabağ", "Barda", 751100, 8844, "Karabakh", "Garabagh", "Qarabag", capAlt=["Bərdə", "Berde"]),
    "QT": P("Gazakh-Tovuz Economic Region", "Qazax-Tovuz", "Shamkir", 683000, 7033, "Qazakh-Tovuz", "Gazakh Tovuz", capAlt=["Şəmkir", "Semkir"]),
    "QX": P("Guba-Khachmaz Economic Region", "Quba-Xaçmaz", "Guba", 552800, 6960, "Quba-Khachmaz", "Guba Khachmaz", capAlt=["Quba"]),
    "LA": P("Lankaran-Astara Economic Region", "Lənkəran-Astara", "Lankaran", 949300, 6066, "Lenkoran-Astara", "Lankaran Astara",
            capAlt=["Lənkəran", "Lenkeran", "Lenkoran"]),
    "MA": P("Central Aran Economic Region", "Mərkəzi Aran", "Mingachevir", 727600, 6129, "Central Aran", "Aran", capAlt=["Mingəçevir", "Mingecevir"]),
    "MM": P("Mil-Mughan Economic Region", "Mil-Muğan", "Imishli", 530500, 5670, "Mil-Mugan", "Mil Mughan", capAlt=["İmişli", "Imisli"]),
    "SZ": P("Shaki-Zagatala Economic Region", "Şəki-Zaqatala", "Shaki", 630900, 8842, "Sheki-Zagatala", "Shaki Zagatala", capAlt=["Şəki", "Seki", "Sheki"]),
    "EZ": P("East Zangezur Economic Region", "Şərqi Zəngəzur", "", 303700, 7436, "Eastern Zangezur", "East Zangazur",
            capNote="None yet: its towns, destroyed in the 1990s war, are being rebuilt"),
    "SS": P("Shirvan-Salyan Economic Region", "Şirvan-Salyan", "Shirvan", 499800, 6079, "Shirvan Salyan", capAlt=["Şirvan", "Sirvan"]),
    "NX": P("Nakhchivan Economic Region", "Naxçıvan", "Nakhchivan", 472400, 5500, "Nakhchivan", "Nakhichevan", "Naxcivan",
            "Nakhchivan Autonomous Republic", capAlt=["Naxçıvan", "Naxcivan", "Nakhichevan"], kind="Autonomous republic (economic region)"),
}

FACTS = {
    "BA": dict(local="Bakı iqtisadi rayonu", demonym="Bakuvian", dish="Plov (pilaf) and dolma", drink="Black tea with jam",
               festival="Novruz and the Baku Formula 1 Grand Prix", club="Neftçi Baku", landmark="The Flame Towers, the Maiden Tower and the Heydar Aliyev Centre",
               unesco="Walled City of Baku with the Shirvanshahs' Palace and the Maiden Tower", historic="The Shirvanshahs' Baku; the world's first oil boom (1870s)",
               person="Garry Kasparov (chess champion, born in Baku)", known="The capital on the Caspian, 28 m below sea level, the lowest capital in the world",
               company="SOCAR (the state oil company) and Azercell", oil="Bibi-Heybat, where the first industrial oil well was drilled (1846)",
               nature="Yanar Dag's burning hillside is just outside, in Absheron", carpet="The Azerbaijan Carpet Museum, shaped like a rolled carpet"),
    "AX": dict(local="Abşeron-Xızı iqtisadi rayonu", landmark="Yanar Dag, a hillside that burns all the time, and the Ateshgah fire temple",
               known="Sumgait's industry, the Absheron beaches and Khizi's candy-cane mountains", company="Sumgait's chemical and aluminium plants",
               oil="Neft Daşları ('Oil Rocks'), a city on stilts in the Caspian (1949)", nature="Khizi's striped Candy Cane Mountains and Absheron National Park",
               carpet="Absheron carpets", city="Sumgait"),
    "DS": dict(local="Dağlıq Şirvan iqtisadi rayonu", landmark="The Juma Mosque of Shamakhi and the Diri Baba Mausoleum",
               historic="Shamakhi, capital of the Shirvanshahs", known="Shamakhi's wine and observatory, Ismayilli's Lahij copper craftsmen",
               drink="Shamakhi's wines (Madrasa grape)", nature="Pirguli forests and the Shamakhi Astrophysical Observatory", carpet="Shirvan carpets and Lahij copperware"),
    "GD": dict(local="Gəncə-Daşkəsən iqtisadi rayonu", river="Kura and Ganja", landmark="The Nizami Mausoleum and the Bottle House, Ganja",
               historic="Ganja, capital of the Ganja Khanate", person="Nizami Ganjavi (12th-century poet, born in Ganja)", known="Ganja, Azerbaijan's second city, and Naftalan's oil baths",
               city="Ganja", oil="Naftalan's medicinal oil baths", nature="Lake Göygöl, formed by an earthquake in 1139", carpet="Ganja carpets"),
    "QR": dict(local="Qarabağ iqtisadi rayonu", river="Kura, Tartar and Araz", landmark="Shusha's Govhar Agha Mosque and fortress walls",
               historic="Nagorno-Karabakh, fought over 1988-2023; retaken by Azerbaijan in 2020 and 2023", known="Shusha, the capital of Azerbaijani culture, and the war-ruined Aghdam",
               nature="The Topkhana forest and Shusha's plateau", carpet="Karabakh carpets and Shusha, the cradle of mugham",
               festival="Khari Bulbul music festival, Shusha"),
    "QT": dict(local="Qazax-Tovuz iqtisadi rayonu", river="Kura", known="The western border with Georgia and Armenia, its vineyards and Gadabay's gold mine", company="Gadabay gold and copper mine (Anglo Asian Mining)",
               nature="The Lesser Caucasus forests", carpet="Gazakh carpets, among the best-known Caucasian rugs"),
    "QX": dict(local="Quba-Xaçmaz iqtisadi rayonu", high="Bazardüzü (4,466 m), Azerbaijan's highest, on the border", wonder="Khinalug, one of the highest villages in the Caucasus",
               landmark="Khinalug village and Krasnaya Sloboda, the Mountain Jews' town", known="Guba's apples, Khinalug and Shahdag's ski resort",
               dish="Guba apples", nature="Shahdag National Park", carpet="Guba carpets", dialect="Lezgin, spoken in Gusar; Juhuri of the Mountain Jews"),
    "LA": dict(local="Lənkəran-Astara iqtisadi rayonu", dialect="Talysh, spoken by many", wonder="Hirkan National Park's ancient forests",
               known="Tea, citrus and rice of the subtropical south, and the Talysh mountains", dish="Lavangi (stuffed chicken or fish)",
               drink="Lankaran tea", nature="Hirkan National Park, with Persian ironwood forests", carpet="Talysh carpets"),
    "MA": dict(local="Mərkəzi Aran iqtisadi rayonu", river="Kura (the Mingachevir reservoir)", landmark="The Mingachevir reservoir, the country's largest",
               known="Mingachevir's dam and power station, Goychay's pomegranates", festival="Goychay Pomegranate Festival", dish="Goychay pomegranates",
               nature="The Kura plain", city="Mingachevir"),
    "MM": dict(local="Mil-Muğan iqtisadi rayonu", river="Kura and Araz", known="Cotton and grain farms of the Mil and Mughan plains", nature="The Mil and Mughan steppes",
               carpet="Mughan carpets"),
    "SZ": dict(local="Şəki-Zaqatala iqtisadi rayonu", wonder="Zagatala State Reserve and the Greater Caucasus forests",
               landmark="The Palace of the Shaki Khans, with its shebeke stained glass", unesco="Historic Centre of Sheki with the Khan's Palace",
               historic="The Shaki Khanate; Caucasian Albania's church at Kish", known="Shaki's palace, its halva and silk, and Gabala's resorts",
               dish="Shaki halva and piti (lamb stew)", nature="Zagatala and Ilisu reserves", carpet="Shaki silk and kelaghayi (silk scarves, UNESCO intangible heritage)",
               dialect="Avar and Tsakhur in Zagatala and Balakan"),
    "EZ": dict(local="Şərqi Zəngəzur iqtisadi rayonu", river="Araz and Hakari", known="Lands retaken in the 2020 war, being rebuilt (Zangilan's 'smart village')",
               nature="The Basitchay plane-tree reserve", historic="Armenian-held from 1993 to 2020"),
    "SS": dict(local="Şirvan-Salyan iqtisadi rayonu", river="Kura (its delta)", known="The Kura delta, Shirvan National Park's gazelles and Neftchala's oil",
               nature="Shirvan National Park, home of goitered gazelles, and its mud volcanoes", oil="Neftchala's oil and iodine works", carpet="Salyan carpets"),
    "NX": dict(local="Naxçıvan Muxtar Respublikası", river="Araz", high="Kapudzhukh (3,906 m), on the Armenian border", wonder="Duzdag salt mine and Batabat's lakes",
               landmark="The Momine Khatun Mausoleum (1186) and Alinja Castle", historic="Nakhchivan, an exclave cut off from the rest of Azerbaijan by Armenia",
               known="The exclave between Armenia, Iran and Turkey", person="Heydar Aliyev (president, born in Nakhchivan)",
               nature="The Duzdag salt cave, used for asthma treatment", carpet="Nakhchivan carpets"),
}
for _f in FACTS.values():
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
