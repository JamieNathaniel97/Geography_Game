"""Madagascar's 24 regions (Madagascar_plan.md): the config for tools/build_country.py and the Learning card facts. Decided by
the user on 2026-12-04: the regions (23 then; 24 since Ambatosoa was cut from Analanjirofo), with the 6 former provinces
(abolished 2009) as a region filter (`groups` on the card fact `province`). The Glorioso Islands (claimed from France, on the
disputes layer) aren't parts.
Card fact fields: see tools/at_facts.py; Madagascar's own three: wildlife (found only there), ethnic (main ethnic group),
crop (vanilla, cloves or other crop). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/mg/wiki/); facts not found are left out.
Shapes: geoBoundaries MDG ADM2 (CC BY 3.0 IGO, BNGRC/OCHA: credited), its 119 districts each placed in its region: by its
centre in geoBoundaries' 22 older regions (ADM1), then the districts of the newer regions moved by name (Ambatosoa:
Maroantsetra and Mananara-Avaratra; Vatovavy: Mananjary, Nosy-Varika, Ifanadiana; Fitovinany: Manakara, Vohipeno,
Ikongo); written to tools/downloads/mg/adm2_regions.geojson on first use, then dissolved (SHAPES).
Populations and areas: INSTAT, the 2018 census as listed by region (the regions' table in "Regions of Madagascar", the
new regions included); they add up to 25,767,958 (the final national total is a little lower, 25,674,196: the table's
figures are the provisional results). No games 5 and 6 (the regions have no flags).
"""
import pathlib as _pl

A3, A2 = "MDG", "MG"
WINDOW = (38.5, -27.5, 55.0, -11.0)   # Madagascar, the Comoros and the Mozambique coast, with room for a tall phone screen
DETAIL = (43.0, -25.7, 50.6, -11.8)   # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "INSTAT, 2018 census (provisional results, by region)", "2018", 25767958
FLAGS = "no-flags"

_MOVE = {"Maroantsetra": "Ambatosoa", "Mananara-Avaratra": "Ambatosoa", "Mananjary": "Vatovavy", "Nosy-Varika": "Vatovavy", "Ifanadiana": "Vatovavy",
         "Manakara Atsimo": "Fitovinany", "Vohipeno": "Fitovinany", "Ikongo": "Fitovinany"}
_f = _pl.Path(__file__).resolve().parent / "downloads" / "mg" / "adm2_regions.geojson"
if not _f.exists():
    import geopandas as _gpd
    _a2 = _gpd.read_file(_f.parent / "geoboundaries" / "MDG_ADM2.geojson")
    _a1 = _gpd.read_file(_f.parent / "geoboundaries" / "MDG_ADM1.geojson")
    _reg = []
    for _n, _g in zip(_a2.shapeName, _a2.geometry):
        _p = _g.representative_point()
        _r = next((r.shapeName for r in _a1.itertuples() if r.geometry.contains(_p)), min(_a1.itertuples(), key=lambda r: r.geometry.distance(_g)).shapeName)
        _reg.append(_MOVE.get(_n, _r))
    _a2["region"] = _reg
    _a2[["shapeName", "region", "geometry"]].to_file(_f, driver="GeoJSON")

SHAPES = dict(file="adm2_regions.geojson", name="region", groups={
    "DI": ["Diana"], "SV": ["Sava"], "IT": ["Itasy"], "AN": ["Analamanga"], "VA": ["Vakinankaratra"], "BO": ["Bongolava"], "SO": ["Sofia"], "BE": ["Boeny"],
    "BT": ["Betsiboka"], "ME": ["Melaky"], "AM": ["Alaotra-Mangoro"], "AT": ["Atsinanana"], "AB": ["Ambatosoa"], "AL": ["Analanjirofo"],
    "MA": ["Amoron'i Mania"], "HM": ["Matsiatra Ambony"], "VV": ["Vatovavy"], "FI": ["Fitovinany"], "AA": ["Atsimo-Atsinanana"], "IH": ["Ihorombe"],
    "MN": ["Menabe"], "AS": ["Atsimo-Andrefana"], "AD": ["Androy"], "AY": ["Anosy"]})
CAP_LL = {"Antsiranana": [49.292, -12.278], "Sambava": [50.167, -14.267], "Miarinarivo": [46.900, -18.950], "Antananarivo": [47.521, -18.910],
          "Antsirabe": [47.033, -19.867], "Tsiroanomandidy": [46.050, -18.767], "Antsohihy": [47.983, -14.883], "Mahajanga": [46.317, -15.717],
          "Maevatanana": [46.833, -16.950], "Maintirano": [44.017, -18.050], "Ambatondrazaka": [48.417, -17.833], "Toamasina": [49.400, -18.150],
          "Maroantsetra": [49.733, -15.433], "Fenoarivo Atsinanana": [49.400, -17.383], "Ambositra": [47.250, -20.533], "Fianarantsoa": [47.083, -21.450],
          "Mananjary": [48.333, -21.217], "Manakara": [48.017, -22.150], "Farafangana": [47.833, -22.817], "Ihosy": [46.117, -22.400],
          "Morondava": [44.283, -20.283], "Toliara": [43.667, -23.350], "Ambovombe": [46.083, -25.167], "Tôlanaro": [46.983, -25.033]}

K = "Region"


def P(name, prov, seat, pop, area, *names, capAlt=(), **kw):
    return dict(name=name, names=[f"{name} Region", f"Faritra {name}"] + list(names), capital=seat, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, "_prov": prov, **kw})


TN, TS, FN, MJ, TM, TL = "Antananarivo", "Antsiranana", "Fianarantsoa", "Mahajanga", "Toamasina", "Toliara"
PARTS = {
    "AN": P("Analamanga", TN, "Antananarivo", 3618128, 16911, capAlt=["Tana", "Tananarive"]),
    "VA": P("Vakinankaratra", TN, "Antsirabe", 2074358, 16599),
    "IT": P("Itasy", TN, "Miarinarivo", 897962, 6993),
    "BO": P("Bongolava", TN, "Tsiroanomandidy", 674474, 16688),
    "DI": P("Diana", TS, "Antsiranana", 889736, 19266, capAlt=["Diego Suarez", "Diego-Suarez"]),
    "SV": P("Sava", TS, "Sambava", 1123013, 25518),
    "SO": P("Sofia", MJ, "Antsohihy", 1500227, 50100),
    "BE": P("Boeny", MJ, "Mahajanga", 931171, 31046, capAlt=["Majunga"]),
    "BT": P("Betsiboka", MJ, "Maevatanana", 394561, 30025),
    "ME": P("Melaky", MJ, "Maintirano", 309805, 38852),
    "AM": P("Alaotra-Mangoro", TM, "Ambatondrazaka", 1255514, 31948, "Alaotra Mangoro"),
    "AT": P("Atsinanana", TM, "Toamasina", 1484403, 21934, capAlt=["Tamatave"]),
    "AB": P("Ambatosoa", TM, "Maroantsetra", 491077, 11196),
    "AL": P("Analanjirofo", TM, "Fenoarivo Atsinanana", 659012, 11188, capAlt=["Fénérive Est", "Fenerive Est"]),
    "MA": P("Amoron'i Mania", FN, "Ambositra", 833919, 16141, "Amoron i Mania", "Amoroni Mania"),
    "HM": P("Haute Matsiatra", FN, "Fianarantsoa", 1447296, 21080, "Matsiatra Ambony", "Upper Matsiatra"),
    "VV": P("Vatovavy", FN, "Mananjary", 724250, 11662),
    "FI": P("Fitovinany", FN, "Manakara", 801504, 7943),
    "AA": P("Atsimo-Atsinanana", FN, "Farafangana", 1026674, 18863, "Atsimo Atsinanana"),
    "IH": P("Ihorombe", FN, "Ihosy", 418520, 26391),
    "MN": P("Menabe", TL, "Morondava", 700577, 46121),
    "AS": P("Atsimo-Andrefana", TL, "Toliara", 1799088, 66236, "Atsimo Andrefana", capAlt=["Tuléar", "Tulear", "Toliary"]),
    "AD": P("Androy", TL, "Ambovombe", 903376, 19317, capAlt=["Ambovombe-Androy"]),
    "AY": P("Anosy", TL, "Tôlanaro", 809313, 25731, capAlt=["Tolanaro", "Fort-Dauphin", "Taolagnaro"]),
}
_PROV = {k: v.pop("_prov") for k, v in PARTS.items()}

FACTS = {
    "AN": dict(local="Faritra Analamanga", demonym="Malagasy", dish="Romazava (beef and greens stew) and ravitoto (cassava leaves with pork)", drink="Ranon'apango (rice-crust water) and THB beer",
               festival="Famadihana, the 'turning of the bones' (winter, in the highlands)", landmark="The Rova (Queen's Palace) of Antananarivo and the Royal Hill of Ambohimanga",
               unesco="Royal Hill of Ambohimanga", historic="The Merina kingdom, which united most of the island in the 19th century", known="Antananarivo, the capital on its twelve hills",
               company="Air Madagascar (Madagascar Airlines) and Telma", wildlife="Lemurs at Tsimbazaza zoo; the highlands are mostly farmland", ethnic="Merina", crop="Rice terraces"),
    "VA": dict(local="Faritra Vakinankaratra", landmark="Antsirabe's spa town and Lake Andraikiba", known="Antsirabe, its rickshaws (pousse-pousse) and the brewery", company="STAR brewery (THB)",
               ethnic="Merina and Betsileo", crop="Rice, potatoes and fruit", wildlife="Lake Tritriva, a crater lake"),
    "IT": dict(local="Faritra Itasy", wonder="Lake Itasy and the Lily waterfalls", known="Lake Itasy and volcanic hills", ethnic="Merina", crop="Rice and fish farming"),
    "BO": dict(local="Faritra Bongolava", known="Cattle markets of Tsiroanomandidy", ethnic="Merina and Sakalava", crop="Zebu cattle and rice"),
    "DI": dict(local="Faritra Diana", wonder="Amber Mountain and Ankarana's tsingy, and Nosy Be island", landmark="Diego Suarez Bay, one of the world's largest natural harbours",
               known="Nosy Be's beaches, the Emerald Sea and Ankarana", wildlife="Crowned lemurs in Ankarana and the tiny Brookesia chameleons of Amber Mountain",
               ethnic="Antakarana and Sakalava", crop="Ylang-ylang (for perfume) on Nosy Be, and cocoa at Ambanja"),
    "SV": dict(local="Faritra Sava", wonder="Marojejy National Park and Masoala's rainforest (shared)", known="The vanilla capital: Sambava, Antalaha, Andapa and Vohemar",
               wildlife="Silky sifakas in Marojejy", ethnic="Betsimisaraka and Tsimihety", crop="Vanilla: about 80% of the world's supply comes from Madagascar, most from here"),
    "SO": dict(local="Faritra Sofia", known="The largest region, Antsohihy and the Mandritsara highlands", ethnic="Tsimihety and Sakalava", crop="Rice, coffee and raffia", wildlife="Coquerel's sifakas"),
    "BE": dict(local="Faritra Boeny", wonder="Ankarafantsika National Park and the Cirque Rouge", landmark="Mahajanga's giant baobab and seafront", known="Mahajanga, the northwest's port, and its baobab",
               wildlife="Coquerel's sifaka and the mongoose lemur in Ankarafantsika", ethnic="Sakalava", crop="Rice and cashew"),
    "BT": dict(local="Faritra Betsiboka", river="Betsiboka (its red silt reaches the sea)", known="The red Betsiboka river and gold panning", ethnic="Sakalava and Tsimihety", crop="Rice"),
    "ME": dict(local="Faritra Melaky", wonder="Tsingy de Bemaraha's stone forest", unesco="Tsingy de Bemaraha Strict Nature Reserve", known="The Tsingy de Bemaraha and the emptiest region",
               wildlife="Decken's sifaka leaping across the tsingy", ethnic="Sakalava", crop="Zebu cattle"),
    "AM": dict(local="Faritra Alaotra-Mangoro", wonder="Lake Alaotra and Andasibe-Mantadia National Park", known="Lake Alaotra, the rice basket, and Andasibe's indri",
               wildlife="The indri, the largest lemur, whose song carries 2 km, and the Alaotra gentle lemur found only in the lake's reeds", ethnic="Sihanaka and Bezanozano",
               crop="Rice (the island's granary)", company="Ambatovy nickel and cobalt mine (Moramanga)"),
    "AT": dict(local="Faritra Atsinanana", known="Toamasina (Tamatave), the main port, and the Pangalanes canal", company="Port of Toamasina", city="Toamasina",
               ethnic="Betsimisaraka", crop="Cloves, lychees and coffee", wildlife="The Pangalanes lagoons"),
    "AB": dict(local="Faritra Ambatosoa", wonder="Masoala National Park and Nosy Mangabe", unesco="Rainforests of the Atsinanana (Masoala)", known="The newest region (cut from Analanjirofo), Masoala and Antongil Bay's whales",
               wildlife="The aye-aye on Nosy Mangabe and humpback whales in Antongil Bay", ethnic="Betsimisaraka", crop="Vanilla and cloves"),
    "AL": dict(local="Faritra Analanjirofo", landmark="Île Sainte-Marie (Nosy Boraha), a pirates' haven", known="Sainte-Marie's whales and pirate cemetery, and cloves",
               wildlife="Humpback whales off Sainte-Marie (July-September)", ethnic="Betsimisaraka", crop="Cloves: the 'region of the cloves'"),
    "MA": dict(local="Faritra Amoron'i Mania", landmark="Ambositra's Zafimaniry woodcarving", unesco="Woodcrafting knowledge of the Zafimaniry (intangible heritage)",
               known="Ambositra, the woodcarving capital", ethnic="Betsileo and Zafimaniry", crop="Rice terraces and silk"),
    "HM": dict(local="Faritra Matsiatra Ambony", landmark="Fianarantsoa's old town and Andringitra National Park", known="Fianarantsoa, the Betsileo capital, wine and tea, and Andringitra",
               wildlife="Ring-tailed lemurs at Anja reserve", ethnic="Betsileo", crop="Wine, tea (Sahambavy) and rice", high="Pic Boby (2,658 m) in Andringitra, the second highest"),
    "VV": dict(local="Faritra Vatovavy", wonder="Ranomafana National Park", known="Mananjary and Ranomafana's rainforest", wildlife="The golden bamboo lemur in Ranomafana",
               ethnic="Antambahoaka and Tanala", crop="Coffee, lychees and pepper", festival="The Sambatra circumcision festival of Mananjary (every seven years)"),
    "FI": dict(local="Faritra Fitovinany", known="Manakara, the end of the Fianarantsoa–Côte Est railway", ethnic="Antemoro", crop="Coffee and pepper"),
    "AA": dict(local="Faritra Atsimo-Atsinanana", known="Farafangana and the southeast coast", ethnic="Antaisaka", crop="Coffee and cloves"),
    "IH": dict(local="Faritra Ihorombe", wonder="Isalo National Park's sandstone canyons", known="Isalo and the zebu cattle country", wildlife="Ring-tailed lemurs in Isalo", ethnic="Bara",
               crop="Zebu cattle"),
    "MN": dict(local="Faritra Menabe", landmark="The Avenue of the Baobabs", wonder="Kirindy forest and the Avenue of the Baobabs",
               known="Morondava's Avenue of the Baobabs and Kirindy's fossa", wildlife="Grandidier's baobabs and the fossa", ethnic="Sakalava", crop="Rice and sugar"),
    "AS": dict(local="Faritra Atsimo-Andrefana", wonder="The spiny forest and the Ifaty reef", known="Toliara, the spiny desert, Anakao and Ifaty's beaches", wildlife="Radiated tortoises and the spiny forest",
               ethnic="Vezo (sea nomads), Mahafaly and Masikoro", crop="Fishing and sisal"),
    "AD": dict(local="Faritra Androy", known="The dry far south, the Antandroy and recurring famine (kere)", wildlife="The spiny forest's octopus trees", ethnic="Antandroy", crop="Sisal and cassava"),
    "AY": dict(local="Faritra Anosy", wonder="Berenty reserve and the Andohahela forests", landmark="Fort-Dauphin (Tôlanaro), the first French settlement (1643)",
               known="Fort-Dauphin's bays, Berenty's 'dancing' sifakas and ilmenite mining", wildlife="Verreaux's sifakas dancing at Berenty", ethnic="Antanosy",
               crop="Lobster and sisal", company="QIT Madagascar Minerals (Rio Tinto)"),
}
for _c, _f in FACTS.items():
    _f["province"] = _PROV[_c]
    for _k in [k for k, v in _f.items() if not v]:
        del _f[_k]
