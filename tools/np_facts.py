"""Nepal's 7 provinces (pradesh) since 2015, with their names of 2018–2023 (Nepal_plan.md): the config for
tools/build_country.py and the Learning card facts. Card fact fields: see tools/at_facts.py; Nepal's own three: peak
(Himalayan peak), ethnic (main ethnic group), temple (temple or stupa). The local name is the Nepali name in Devanagari
(Wikidata), on the card. Written from general knowledge and the downloaded Wikipedia articles (tools/downloads/np/wiki/);
facts not found are left out.
Shapes: geoBoundaries NPL ADM1 (Survey Department of Nepal, 2020; CC BY 3.0 IGO: credited on the map); Natural Earth has
the 14 old zones. Kalapani, Lipulekh and Limpiyadhura (India governs them; Nepal claims them and put them on its 2020 map, which
geoBoundaries follows): the parts are cut to Natural Earth's outline of Nepal (CLIP_A3), so the area is India's grey, and
the disputes layer's Kalapani area opens its dispute card in Learning mode.
Populations: the 2021 census (National Statistics Office; via Wikidata); they add up to the national total, 29,164,578.
Areas: the provinces' articles. No games 5 and 6 (only some provinces have adopted flags, none on Wikidata).
"""

A3, A2 = "NPL", "NP"
CONT = "Asia"
WINDOW = (76.5, 22.0, 92.0, 34.5)     # Nepal, the Himalaya, Tibet and the Indian plains, with room for a tall phone screen
DETAIL = (80.0, 26.3, 88.2, 30.5)     # where the high-resolution shoreline (lakes) was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "National Statistics Office, 2021 census", "2021", 29164578
LANDLOCKED = True
FLAGS = "no-flags"
CLIP_A3 = True                        # the Survey Department's 2020 outline includes Kalapani (India governs it): cut to Natural Earth's
SHAPES = dict(file="geoboundaries/NPL_ADM1.geojson", name="shapeName", groups={
    "P1": ["Biratnagar"], "P2": ["Janakpur"], "P3": ["Bagmati"], "P4": ["Gandaki"], "P5": ["Lumbini"], "P6": ["Karnali"], "P7": ["Sudurpaschim"]})
CAP_LL = {"Biratnagar": [87.282, 26.455], "Janakpur": [85.925, 26.729], "Hetauda": [85.032, 27.428], "Pokhara": [83.986, 28.209],
          "Deukhuri": [82.47, 27.97], "Birendranagar": [81.633, 28.602], "Godawari": [80.62, 28.97]}

K = "Province"


def P(short, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=f"{short} Province", names=[short, f"{short} Pradesh"] + list(names), capital=cap, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "P1": P("Koshi", "Biratnagar", 4961412, 25905, "Kosi", "Province No. 1", "Province 1"),
    "P2": P("Madhesh", "Janakpur", 6114600, 9661, "Madhesh Pradesh", "Province No. 2", "Province 2", capAlt=["Janakpurdham"]),
    "P3": P("Bagmati", "Hetauda", 6116866, 20300, "Province No. 3", "Province 3"),
    "P4": P("Gandaki", "Pokhara", 2466427, 21504, "Province No. 4", "Province 4"),
    "P5": P("Lumbini", "Deukhuri", 5122078, 22288, "Province No. 5", "Province 5", capAlt=["Butwal", "Rapti Valley"]),
    "P6": P("Karnali", "Birendranagar", 1688412, 27984, "Province No. 6", "Province 6", capAlt=["Surkhet"]),
    "P7": P("Sudurpashchim", "Godawari", 2694783, 19999, "Sudurpaschim", "Far-Western", "Province No. 7", "Province 7", capAlt=["Dhangadhi"]),
}

FACTS = {
    "P1": dict(local="कोशी प्रदेश", river="Koshi (Sapta Koshi)", high="Mount Everest (8,849 m), the world's highest, and Kangchenjunga",
               wonder="Sagarmatha National Park and Koshi Tappu wetlands", unesco="Sagarmatha National Park", known="Everest, Ilam's tea gardens and Biratnagar's industry",
               drink="Ilam tea", peak="Mount Everest (Sagarmatha), Kangchenjunga and Makalu", ethnic="Rai, Limbu and Sherpa", temple="Tengboche Monastery, below Everest"),
    "P2": dict(local="मधेश प्रदेश", dialect="Maithili, Bhojpuri and Bajjika", festival="Chhath and Vivaha Panchami at Janakpur", known="The flat Terai plains, Mithila painting and Janakpur",
               landmark="Janaki Mandir, Janakpur", historic="Mithila, the kingdom of Sita's father, King Janaka", ethnic="Madhesi (Maithili and Bhojpuri speakers) and Tharu",
               temple="Janaki Mandir, Sita's birthplace"),
    "P3": dict(local="बागमती प्रदेश", dish="Momos and dal bhat", drink="Chiya (milk tea)", festival="Indra Jatra and Dashain", club="Manang Marshyangdi Club",
               river="Bagmati", high="Langtang Lirung and Gaurishankar", wonder="Chitwan National Park (part) and Langtang", unesco="The Kathmandu Valley's seven monument zones",
               landmark="Boudhanath, Swayambhunath and Pashupatinath", historic="The Malla kingdoms of Kathmandu, Patan and Bhaktapur", known="Kathmandu, the capital, and its temples",
               city="Kathmandu (the province's capital is Hetauda)", peak="Langtang Lirung and Gaurishankar", ethnic="Newar, Tamang and Khas (Brahmin and Chhetri)",
               temple="Boudhanath stupa and Pashupatinath temple"),
    "P4": dict(local="गण्डकी प्रदेश", wonder="The Annapurna range and Phewa Lake", landmark="Pokhara's Phewa Lake and the World Peace Pagoda", known="Pokhara, the Annapurna Circuit and Gurkha soldiers",
               historic="Gorkha, where King Prithvi Narayan Shah began unifying Nepal (1743)", peak="Annapurna, Dhaulagiri and Machapuchare", ethnic="Gurung, Magar and Thakali",
               temple="Muktinath, sacred to Hindus and Buddhists"),
    "P5": dict(local="लुम्बिनी प्रदेश", unesco="Lumbini, the birthplace of the Buddha", landmark="The Maya Devi Temple, Lumbini", wonder="Bardia National Park (part) and Banke",
               known="Lumbini, the Buddha's birthplace, and the Terai's farmland", person="Siddhartha Gautama, the Buddha (born at Lumbini)", ethnic="Tharu, Magar and Khas",
               temple="Maya Devi Temple, where the Buddha was born", city="Butwal"),
    "P6": dict(local="कर्णाली प्रदेश", river="Karnali", wonder="Rara Lake, Nepal's largest, and Shey Phoksundo", known="Remote mountains, Rara Lake and Dolpo",
               peak="Kanjiroba and the Dolpo Himalaya", ethnic="Khas (Chhetri) and Magar", temple="Shey Gompa, Dolpo"),
    "P7": dict(local="सुदूरपश्चिम प्रदेश", dialect="Doteli", wonder="Shuklaphanta National Park, with swamp deer", known="The far west: Shuklaphanta, Khaptad and Api Himal",
               peak="Api and Saipal", ethnic="Khas (Chhetri and Brahmin) and Tharu", temple="Khaptad Baba's ashram and Badimalika", city="Dhangadhi"),
}
