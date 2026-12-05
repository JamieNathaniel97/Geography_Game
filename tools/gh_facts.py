"""Ghana's 16 regions (since the 2018 referendum) (Ghana_plan.md): the config for tools/build_country.py and the Learning
card facts. Card fact fields: see tools/at_facts.py; Ghana's own three: ethnic (main ethnic group), kingdom (traditional
kingdom), cocoa (cocoa or gold). Written from general knowledge and the downloaded Wikipedia articles
(tools/downloads/gh/wiki/); facts not found are left out.
Shapes: geoBoundaries GHA ADM2's 260 districts (USAID and the Ghana Statistical Service, 2019; CC BY 4.0: credited on the
map) dissolved into the 16 regions. Each district's region is the one its inside point falls in on geoBoundaries' ADM1
(OpenStreetMap-derived, CC BY-SA, used only to look the region up, not drawn); the counts match the official ones (Ashanti
43 ... Ahafo 6). The districts with their regions are written to tools/downloads/gh/districts_by_region.geojson on first
use. Natural Earth has the 10 regions before 2019.
Populations: the 2021 census (Ghana Statistical Service; "Regions of Ghana", with Greater Accra's 5,455,692 for the table's
5,445,692 so the regions add up to the census); 30,832,019. Areas: the same table. No games 5 and 6 (only 5 of 16 regions
have flags on Commons, some for the old regions).
"""
import pathlib as _pl

A3, A2 = "GHA", "GH"
CONT = "Africa"
WINDOW = (-8.5, 2.0, 5.5, 13.5)       # Ghana, the Gulf of Guinea and its neighbours, with room for a tall phone screen
DETAIL = (-3.3, 4.7, 1.3, 11.2)       # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Ghana Statistical Service, 2021 census", "2021", 30832019
FLAGS = "no-flags"

_f = _pl.Path(__file__).resolve().parent / "downloads" / "gh" / "districts_by_region.geojson"
if not _f.exists():
    import geopandas as _gpd
    _d = _gpd.read_file(_f.parent / "geoboundaries" / "GHA_ADM2.geojson")
    _r = _gpd.read_file(_f.parent / "geoboundaries" / "GHA_ADM1.geojson")[["shapeName", "geometry"]].rename(columns={"shapeName": "region"})
    _pt = _d.copy(); _pt["geometry"] = _d.geometry.representative_point()
    _j = _gpd.sjoin(_pt, _r, predicate="within", how="left")
    _d["region"] = _j["region"].values
    _d[["shapeName", "region", "geometry"]].to_file(_f, driver="GeoJSON")

_R = {"AF": "Ahafo", "AH": "Ashanti", "BO": "Bono", "BE": "Bono East", "CP": "Central", "EP": "Eastern", "AA": "Greater Accra", "NE": "North East",
      "NP": "Northern", "OT": "Oti", "SV": "Savannah", "UE": "Upper East", "UW": "Upper West", "TV": "Volta", "WP": "Western", "WN": "Western North"}
SHAPES = dict(file="districts_by_region.geojson", name="region", groups={c: [f"{n} Region"] for c, n in _R.items()})
CAP_LL = {"Goaso": [-2.517, 6.800], "Kumasi": [-1.624, 6.688], "Sunyani": [-2.327, 7.339], "Techiman": [-1.930, 7.583], "Cape Coast": [-1.246, 5.106],
          "Koforidua": [-0.258, 6.094], "Accra": [-0.187, 5.603], "Nalerigu": [-0.366, 10.527], "Tamale": [-0.839, 9.401], "Dambai": [0.181, 8.069],
          "Damongo": [-1.818, 9.083], "Bolgatanga": [-0.851, 10.786], "Wa": [-2.501, 10.060], "Ho": [0.471, 6.601], "Sekondi-Takoradi": [-1.759, 4.934],
          "Sefwi Wiawso": [-2.485, 6.215]}

K = "Region"


def P(short, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=f"{short} Region", names=[short] + list(names), capital=cap, capAlt=list(capAlt), pop=pop, area=area, **{"kind": K, **kw})


PARTS = {
    "AF": P("Ahafo", "Goaso", 564668, 5196),
    "AH": P("Ashanti", "Kumasi", 5440463, 24389, "Asante"),
    "BO": P("Bono", "Sunyani", 1208649, 11113, "Brong", notTypo=["Bono East Region"]),
    "BE": P("Bono East", "Techiman", 1203400, 23248, notTypo=["Bono Region"]),
    "CP": P("Central", "Cape Coast", 2859821, 9826),
    "EP": P("Eastern", "Koforidua", 2925653, 19323),
    "AA": P("Greater Accra", "Accra", 5455692, 3245, "Accra Region"),
    "NE": P("North East", "Nalerigu", 658946, 9070, "Northeast", "North-East", notTypo=["Northern Region"]),
    "NP": P("Northern", "Tamale", 2310939, 26534, notTypo=["North East Region"]),
    "OT": P("Oti", "Dambai", 747248, 11066),
    "SV": P("Savannah", "Damongo", 653266, 34790, "Savanna"),
    "UE": P("Upper East", "Bolgatanga", 1301226, 8842, notTypo=["Upper West Region"]),
    "UW": P("Upper West", "Wa", 901502, 18476, notTypo=["Upper East Region"]),
    "TV": P("Volta", "Ho", 1659040, 9504),
    "WP": P("Western", "Sekondi-Takoradi", 2060585, 13842, capAlt=["Takoradi", "Sekondi"], notTypo=["Western North Region"]),
    "WN": P("Western North", "Sefwi Wiawso", 880921, 10079, capAlt=["Wiawso"], notTypo=["Western Region"]),
}

FACTS = {
    "AF": dict(known="Cocoa, timber and the Ahafo gold mine", company="Newmont's Ahafo mine", ethnic="Akan (Ahafo)", kingdom="Part of the Ashanti Kingdom's lands", cocoa="Cocoa and gold"),
    "AH": dict(dish="Fufu with light soup", festival="Akwasidae, with the Asantehene", club="Asante Kotoko", landmark="Manhyia Palace and Kumasi's Kejetia market",
               unesco="The Asante Traditional Buildings", historic="The Ashanti Empire (1701–1902), whose Golden Stool still symbolises the nation",
               known="Kumasi, the Asantehene, kente cloth and gold", ethnic="Akan (Asante)", kingdom="The Ashanti Kingdom: the Asantehene and the Golden Stool",
               cocoa="Gold (Obuasi) and cocoa"),
    "BO": dict(known="Sunyani, cocoa and cashews", ethnic="Akan (Bono)", kingdom="The Bono state, one of the oldest Akan kingdoms", cocoa="Cocoa and cashews",
               wonder="Bui National Park (part)"),
    "BE": dict(known="Techiman's huge market and yams", ethnic="Akan (Bono) and Gonja", kingdom="Techiman (Bono Manso)", wonder="Kintampo waterfalls",
               cocoa="Yams and maize: Techiman's market"),
    "CP": dict(landmark="Cape Coast and Elmina castles, of the Atlantic slave trade", unesco="The Forts and Castles of the Gold Coast", wonder="Kakum National Park's canopy walkway",
               known="The slave castles, Kakum and the University of Cape Coast", festival="Panafest and the Fetu Afahye", ethnic="Akan (Fante)", kingdom="The Fante states",
               cocoa="Fishing and cocoa"),
    "EP": dict(wonder="Lake Volta and the Akosombo Dam", landmark="The Aburi Botanical Gardens", known="Koforidua's beads, Akosombo and the first cocoa farm (Mampong, 1879)",
               ethnic="Akan (Akyem, Akuapem) and Krobo", kingdom="Akyem Abuakwa and the Krobo states", cocoa="Ghana's first cocoa farm (Tetteh Quarshie, 1879)"),
    "AA": dict(dish="Kenkey and fried fish, waakye", festival="Homowo, the Ga harvest festival", club="Accra Hearts of Oak", landmark="Independence Square (Black Star Square)",
               known="Accra, the capital, and Tema port", company="Tema Oil Refinery and Accra's banks", person="Kwame Nkrumah, buried at the Kwame Nkrumah Mausoleum",
               ethnic="Ga-Adangbe", kingdom="The Ga Mantse (the Ga state)", cocoa="Tema port, where much of the cocoa leaves"),
    "NE": dict(known="Nalerigu, the Mamprusi king's seat, and Gambaga", ethnic="Mamprusi", kingdom="The Mamprugu kingdom, one of the oldest in Ghana"),
    "NP": dict(dish="Tuo zaafi (TZ)", festival="Damba and the Fire Festival (Bugum)", known="Tamale, the Dagomba kingdom and shea butter", ethnic="Dagomba",
               kingdom="The Dagbon kingdom (Yaa Naa)", cocoa="Shea butter"),
    "OT": dict(known="Dambai, Lake Volta's eastern shore and yams", ethnic="Guan, Konkomba and Ewe", wonder="Lake Volta", cocoa="Yams"),
    "SV": dict(wonder="Mole National Park, with elephants", landmark="The Larabanga Mosque, West Africa's oldest", known="Mole National Park and the Larabanga Mosque",
               ethnic="Gonja", kingdom="The Gonja kingdom"),
    "UE": dict(landmark="Paga's crocodile ponds and Sirigu's painted houses", known="Bolga baskets, Paga's crocodiles and the Tongo hills", ethnic="Frafra (Gurune) and Kasena",
               kingdom="The Nankani and Kasena chiefdoms"),
    "UW": dict(known="Wa, the Wa Naa's palace and the hippo sanctuary at Wechiau", landmark="The Wa Naa's palace", ethnic="Dagaaba and Sissala", kingdom="The Wala kingdom (Wa Naa)",
               cocoa="Shea and cotton"),
    "TV": dict(wonder="Wli Falls, the highest in West Africa, and Mount Afadja", high="Mount Afadja (885 m), Ghana's highest point", known="Wli Falls, kente weaving (Ewe) and the Keta lagoon",
               ethnic="Ewe", kingdom="The Ewe states", festival="Hogbetsotso, the Anlo Ewe festival", cocoa="Fishing and cocoa"),
    "WP": dict(known="Takoradi's port, oil (the Jubilee field) and gold mines", company="The Jubilee offshore oil field", ethnic="Akan (Ahanta, Nzema, Wassa)",
               kingdom="The Ahanta and Nzema states", landmark="Fort Metal Cross, Dixcove", cocoa="Gold (Tarkwa), oil and cocoa"),
    "WN": dict(known="Cocoa, timber and the Bia forest", wonder="Bia National Park", ethnic="Akan (Sefwi)", kingdom="The Sefwi states", cocoa="Cocoa: one of the main growing areas"),
}
