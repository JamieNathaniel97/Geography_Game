"""Bangladesh's 8 divisions (bibhag) (Bangladesh_plan.md): the config for tools/build_country.py and the Learning card
facts. Card fact fields: see tools/at_facts.py; Bangladesh's own three: river (big river), textile (textiles, jute or
tea), nature (mangroves, hills or beach). The local name is the Bengali name (Wikidata), on the card. Written from
general knowledge and the downloaded Wikipedia articles (tools/downloads/bd/wiki/); facts not found are left out.
Shapes: geoBoundaries BGD ADM1 (the 8 divisions since Mymensingh was split from Dhaka in 2015; CC0; Natural Earth has 7).
The 64 districts stay downloaded for a possible second set (BGD_ADM2, wikidata.json, wiki/, census.json).
Populations: the 2022 census (Bangladesh Bureau of Statistics, the preliminary report's enumerated count, which the 64
districts on Wikidata add up to as well); 165,158,616. Areas: the divisions' articles. No games 5 and 6 (no divisional
flags).
"""

A3, A2 = "BGD", "BD"
CONT = "Asia"
WINDOW = (83.5, 17.0, 96.5, 30.0)     # Bangladesh, the Bay of Bengal and India round it, with room for a tall phone screen
DETAIL = (88.0, 20.6, 92.7, 26.7)     # where the high-resolution shoreline was downloaded
POP_SOURCE, POP_YEAR, TOTAL = "Bangladesh Bureau of Statistics, 2022 census (enumerated)", "2022", 165158616
FLAGS = "no-flags"
MIN_PIECE = 0.0001                    # (a 100 m² speck in geoBoundaries' Rangpur, on the Brahmaputra, left off)
SHAPES = dict(file="geoboundaries/BGD_ADM1.geojson", name="shapeName", groups={
    "A": ["Barisal"], "B": ["Chittagong"], "C": ["Dhaka"], "D": ["Khulna"], "E": ["Rajshani"], "F": ["Rangpur"], "G": ["Sylhet"], "H": ["Mymensingh"]})
CAP_LL = {"Barishal": [90.353, 22.701], "Chattogram": [91.832, 22.336], "Dhaka": [90.408, 23.811], "Khulna": [89.568, 22.816],
          "Rajshahi": [88.604, 24.374], "Rangpur": [89.275, 25.746], "Sylhet": [91.872, 24.894], "Mymensingh": [90.407, 24.747]}

K = "Division"


def P(short, cap, pop, area, *names, capAlt=(), **kw):
    return dict(name=f"{short} Division", names=[short, f"{short} Bibhag"] + list(names), capital=cap, capAlt=list(capAlt), pop=pop, area=area,
                **{"kind": K, **kw})


PARTS = {
    "A": P("Barishal", "Barishal", 9100102, 13225, "Barisal", "Barisal Division", capAlt=["Barisal"]),
    "B": P("Chattogram", "Chattogram", 33202326, 34530, "Chittagong", "Chittagong Division", capAlt=["Chittagong"]),
    "C": P("Dhaka", "Dhaka", 44215107, 20509, "Dacca"),
    "D": P("Khulna", "Khulna", 17416645, 22284),
    "E": P("Rajshahi", "Rajshahi", 20353119, 18174),
    "F": P("Rangpur", "Rangpur", 17610956, 16185),
    "G": P("Sylhet", "Sylhet", 11034863, 12298),
    "H": P("Mymensingh", "Mymensingh", 12225498, 10584),
}

FACTS = {
    "A": dict(local="বরিশাল বিভাগ", dish="Hilsa fish (ilish) and sweets", known="Rivers, canals and floating guava markets: 'the Venice of Bengal'",
              wonder="Kuakata beach, where you see both sunrise and sunset over the sea", landmark="The Durga Sagar pond and Kuakata",
              river="Meghna, Kirtankhola and the delta's channels", textile="Rice and betel nut farming", nature="Kuakata beach"),
    "B": dict(local="চট্টগ্রাম বিভাগ", dialect="Chittagonian, and the Chakma and Marma languages of the hills", dish="Mezban beef feasts",
              wonder="Cox's Bazar, the longest natural sea beach in the world, and the Chittagong Hill Tracts", high="Saka Haphong (1,052 m), Bangladesh's highest point (Bandarban)",
              landmark="Cox's Bazar and Saint Martin's Island", known="Chattogram, the main port, Cox's Bazar and the hill tracts", company="Chittagong Port and its shipbreaking yards",
              river="Karnaphuli", textile="Tea gardens and the port's garment exports", nature="Cox's Bazar beach and the Chittagong Hill Tracts"),
    "C": dict(local="ঢাকা বিভাগ", dish="Kacchi biryani and Old Dhaka's bakarkhani bread", festival="Pohela Boishakh, the Bengali New Year, with the Mangal Shobhajatra",
              club="Abahani Limited Dhaka and Mohammedan SC", river="Buriganga and Padma", landmark="Lalbagh Fort, Ahsan Manzil and the National Parliament (Louis Kahn)",
              historic="Dhaka, the Mughal capital of Bengal (17th century)", unesco="The Mangal Shobhajatra procession (intangible heritage)",
              known="Dhaka, one of the world's most crowded cities, its rickshaws and garment factories", company="Beximco, Square and the garment exporters",
              textile="Ready-made garments, Bangladesh's biggest export, and Dhaka muslin", nature="The Padma and its chars (river islands)"),
    "D": dict(local="খুলনা বিভাগ", wonder="The Sundarbans, the largest mangrove forest, home of the Bengal tiger", unesco="The Sundarbans and the Mosque City of Bagerhat",
              landmark="The Sixty Dome Mosque, Bagerhat", known="The Sundarbans, shrimp farms and Mongla port", river="Rupsa and the Sundarbans' channels",
              textile="Shrimp and jute mills", nature="The Sundarbans mangroves", person="Lalon (Baul mystic poet, of Kushtia)"),
    "E": dict(local="রাজশাহী বিভাগ", dish="Mangoes (Rajshahi and Chapai Nawabganj)", landmark="Paharpur's Buddhist monastery", unesco="The Ruins of the Buddhist Vihara at Paharpur",
              historic="Pundranagara (Mahasthangarh), one of the oldest cities in Bengal", known="Mangoes, silk and Paharpur", river="Padma (the Ganges)",
              textile="Rajshahi silk", nature="The Barind Tract's red soil"),
    "F": dict(local="রংপুর বিভাগ", landmark="Kantajew Temple, Dinajpur", known="Tobacco, rice and the Kantajew terracotta temple", river="Teesta",
              textile="Tobacco and rice farming", nature="The Teesta's sandbanks and views of the Himalayas on clear days"),
    "G": dict(local="সিলেট বিভাগ", dialect="Sylheti, spoken by most (and by many British Bangladeshis)", wonder="Ratargul swamp forest and the Jaflong hills",
              landmark="The Shrine of Shah Jalal", known="Tea gardens, Srimangal and Britain's 'curry houses' (many owners came from Sylhet)", river="Surma and Kushiyara",
              textile="Tea: most of Bangladesh's tea gardens", nature="Tea hills, haors (wetlands) and Ratargul swamp forest"),
    "H": dict(local="ময়মনসিংহ বিভাগ", known="The Brahmaputra, Garo hills and Shashi Lodge", landmark="Shashi Lodge, a zamindar's palace", river="Old Brahmaputra",
              textile="Rice and fish farming", nature="The Garo hills on the Indian border", historic="Part of Dhaka Division until 2015"),
}
