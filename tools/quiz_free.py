"""Free from whom? (Empires_and_wars.md, T5l): which empire (or country) each of today's countries became independent from, and when, for the time machine's quiz.

The years and rulers are the country cards' own (data/countries.json, "ind"), read by tools/build_quizzes.py, so the two always agree. Here: what the card's words mean, the countries that aren't
asked about, other years that count as right too, and a line for after. The lines were checked against each country's Wikipedia article, 31 December 2026.
"""

# the card's words for the ruler: what the quiz calls it, and the time machine's names for its lands then
RULERS = {
    "UK": ("Britain", r"British|United Kingdom|East Africa Protectorate"), "Great Britain": ("Britain", r"Great Britain|British"), "France": ("France", r"^\(?(First |Second )?French|Kingdom of France"),
    "Spain": ("Spain", r"Spanish Empire|Spain"), "Portugal": ("Portugal", r"Portuguese|Estado Novo"), "Netherlands": ("the Netherlands", r"Netherlands|Dutch"), "Belgium": ("Belgium", r"Belg"),
    "Soviet Union": ("the Soviet Union", r"Union of Soviet"), "Yugoslavia": ("Yugoslavia", r"Yugoslavia"), "Ottoman Empire": ("the Ottoman Empire", r"Ottoman"), "Russia": ("Russia", r"Russian Empire"),
    "Japan": ("Japan", r"Empire of Japan"), "USA": ("the United States", r"United States of America"), "US-administered UN trusteeship": ("the United States", r"United States of America"),
    "Australia": ("Australia", r"Commonwealth of Australia|Papua"), "Australian-administered UN trusteeship": ("Australia", r"Commonwealth of Australia|Papua"), "New Zealand": ("New Zealand", r"New Zealand"),
    "South Africa": ("South Africa", r"South Africa"), "Denmark": ("Denmark", r"Denmark|Greenland"), "Qing China": ("China (the Qing dynasty)", r"Qing"), "Ethiopia": ("Ethiopia", r"Ethiopia"),
    "Sudan": ("Sudan", r"Republic of Sudan"), "Pakistan": ("Pakistan", r"Pakistan"), "Malaysia": ("Malaysia", r"^Malaysia"), "Colombia": ("Colombia", r"Republic of Colombia"), "Haiti": ("Haiti", r"Republic of Haiti"),
    "Brazil": ("Brazil", r"Empire of Brazil"), "UK and Egypt": ("Britain and Egypt", r"British|United Kingdom"), "UK and Italy": ("Britain and Italy", r"British|United Kingdom|Italian"),
    "UK and France": ("Britain and France", r"British|United Kingdom|^\(?French|New Hebrides"), "Sweden": ("Sweden", r"Sweden"),
}

# not asked: step by step (Australia, Canada, New Zealand, South Africa, Afghanistan), twice (the Baltic states, Cuba), a split in two (Czechia, Slovakia, Montenegro), by way of the UN (Libya, Timor-Leste),
# before the slider starts (the Netherlands), or a matter of dispute (Israel; Kosovo and Palestine have no such words on their cards)
SKIP = "AFG AUS CAN NZL ZAF EST LVA LTU CUB CZE SVK MNE LBY TLS NLD ISR YEM".split()

# cards that don't start "<year> from ...": the year and the ruler
THE = set("BHS GMB PHL MDV MHL SLB SYC COM ARE USA DOM CAF COG".split())  # ("the" before the name)
EXTRA = {"NOR": (1905, "Sweden")}

# the map's year to show with the answer, where the year before isn't a good one (a world war; the map's own gaps)
MAP = {"IDN": 1939, "VNM": 1939, "PRK": 1939, "KOR": 1939, "HTI": 1788, "LBN": 1939, "ISL": 1915, "BGR": 1870, "ROU": 1870, "SRB": 1800, "USA": 1775, "ARG": 1805, "BOL": 1805, "COL": 1805, "VEN": 1805, "PRY": 1805,
       "CHL": 1805, "MEX": 1805, "PER": 1805, "ECU": 1805, "ERI": 1988, "ZWE": 1960, "SYC": 1960, "VCT": 1960, "ATG": 1960}

# iso: (other years that are right too, a line, rulers that would be arguable as wrong answers)
MORE = {
    "SGP": ([], "Britain's rule had ended in 1963, when it joined Malaysia.", ["Britain"]),
    "PHL": ([], "The United States had taken the islands from Spain in 1898.", ["Spain"]),
    "PAN": ([], "It had left Spain in 1821, and then joined Colombia.", ["Spain"]),
    "DOM": ([], "Haiti had ruled the whole island since 1822.", ["Spain", "France"]),
    "CMR": ([], "The part that Britain ran joined it in 1961.", ["Britain"]),
    "MAR": ([], "Spain gave up its zone in the north the same year.", ["Spain"]),
    "IDN": ([1949], "Declared in 1945; the Netherlands recognised it in 1949, after a war.", ["Japan"]),
    "GNB": ([1974], "Declared in 1973; Portugal recognised it in 1974.", []),
    "VNM": ([1954], "Declared in 1945; France gave it up in 1954, after a war.", ["Japan"]),
    "KOR": ([1948], "Japan's rule ended in 1945; the republic was founded in 1948.", []),
    "PRK": ([1948], "Japan's rule ended in 1945; the state was founded in 1948.", []),
    "MYS": ([1963], "Malaya became independent in 1957; Malaysia was formed in 1963.", []),
    "TZA": ([1964], "Tanganyika became independent in 1961, and joined with Zanzibar in 1964.", []),
    "SOM": ([], "A British colony and an Italian one became one country.", ["Britain", "Italy"]),
    "SDN": ([], "Britain and Egypt had run it together, on paper, since 1899.", ["Britain", "the Ottoman Empire"]),
    "VUT": ([], "Britain and France had run the islands together, as the New Hebrides.", ["Britain", "France"]),
    "BGR": ([], "It had governed itself since 1878, under the sultan in name.", ["Russia"]),
    "ISL": ([1918], "A kingdom of its own from 1918, under Denmark's king; a republic from 1944.", []),
    "URY": ([1828], "Declared in 1825; recognised in 1828, after Brazil and Argentina had fought over it.", ["Spain", "Argentina", "Portugal"]),
    "NAM": ([], "South Africa had taken it from Germany in the First World War.", ["Germany"]),
    "MNG": ([1921], "Declared in 1911, as the Qing dynasty fell; Chinese troops held it again from 1919 to 1921.", ["Russia"]),
    "NOR": ([], "The two kingdoms had shared a king since 1814.", ["Denmark"]),
    **{i: ([], "It then joined Mexico's empire, and from 1823 a federation of Central America.", []) for i in "CRI SLV GTM HND NIC".split()},
    "CPV": ([], "Its name in English was Cape Verde until 2013.", []), "SRB": ([], "It had governed itself, under the sultan in name, since 1815.", []),
    "ROU": ([1877], "It had governed itself, under the sultan in name, until Russia's war with him in 1877–78.", []), "ZWE": ([], "Its white minority had declared it independent in 1965; Britain recognised it in 1980, under majority rule.", []),
    "IRL": ([1921], "The treaty was signed in 1921. Northern Ireland stayed in the United Kingdom.", []),
    "GRC": ([1821], "Its revolt began in 1821; its independence was recognised in 1830.", []),
    "COL": ([1819], "Declared in 1810, and won in 1819.", []),
    "VEN": ([1821], "Declared in 1811, and won in 1821.", []),
    "MEX": ([1810], "The revolt began in 1810, and won in 1821.", []),
    "CHL": ([1810], "Its first government of its own was in 1810; independence was declared in 1818.", []),
    "PER": ([1824], "Declared in 1821, and won in 1824.", []),
    "USA": ([1783], "Declared in 1776; Britain recognised it in 1783.", []),
    "HTI": ([], "People who had been enslaved beat Napoleon's army.", ["Spain"]),
    "BGD": ([], "It had been East Pakistan since Britain left India in 1947.", ["Britain"]),
    "SSD": ([], "Its people voted to leave Sudan, after two long civil wars.", ["Britain", "Britain and Egypt"]),
    "ERI": ([1991], "It had fought for thirty years, and voted for independence in 1993.", ["Italy", "Britain"]),
    "WSM": ([], "New Zealand had taken it from Germany in 1914.", ["Germany"]),
    "NRU": ([], "Australia had run it for the UN, with Britain and New Zealand.", ["Britain", "New Zealand"]),
    "PNG": ([], "Australia had run both halves of it since the First World War.", ["Britain", "Germany"]),
    "MHL": ([], "The United States had run the islands for the UN since 1947.", ["Japan"]),
    "FSM": ([], "The United States had run the islands for the UN since 1947.", ["Japan"]),
    "PLW": ([], "The last place that the United States ran for the UN.", ["Japan"]),
    "EGY": ([], "British troops had been there since 1882, and stayed on.", ["the Ottoman Empire"]),
    "IND": ([], "British India was split into India and Pakistan.", []), "PAK": ([], "British India was split into India and Pakistan.", []),
    "BEL": ([], "It rose against the Dutch king in 1830.", ["France"]),
    "BRA": ([], "The Portuguese king's son declared it, and became its emperor.", []),
    "FIN": ([], "It left as the Russian Revolution broke the empire up.", ["the Soviet Union", "Sweden"]),
    "SYR": ([], "France had run it since 1920, after the Ottoman Empire's fall.", ["the Ottoman Empire"]), "LBN": ([], "France had run it since 1920, after the Ottoman Empire's fall.", ["the Ottoman Empire"]),
    "IRQ": ([], "Britain had run it since the Ottoman Empire's fall.", ["the Ottoman Empire"]), "JOR": ([], "Britain had run it, as Transjordan, since 1921.", ["the Ottoman Empire"]),
    "BIH": ([], "A war began there as it left.", []), "SVN": ([], "Yugoslavia's army fought for ten days to stop it.", []),
}

# other answers that could be argued for (an occupation, an earlier ruler, an earlier independence): never offered as wrong
NOT = {"HTI": ["the United States"], "DOM": ["the United States"], "PHL": ["Japan"], "MMR": ["Japan"], "KHM": ["Japan", "Thailand"], "LAO": ["Japan", "Thailand"], "MYS": ["Japan"], "BRN": ["Japan"], "SGP": ["Japan"], "KOR": ["China", "the Soviet Union", "the United States"],
       "PRK": ["China", "the Soviet Union", "the United States"], "MNG": ["the Soviet Union"], "VNM": ["China"], "BIH": ["Austria-Hungary", "the Ottoman Empire"], "HRV": ["Austria-Hungary"], "SVN": ["Austria-Hungary"], "MDA": ["Romania"],
       "UKR": ["Poland"], "ALB": ["Italy"], "KWT": ["the Ottoman Empire"], "QAT": ["the Ottoman Empire"], "SLB": ["Japan"], "NAM": ["Britain"]}

# wrong answers for some, better than their continent's
OFFER = {}
for isos, who in {
    "BLR UKR MDA": ["Poland", "Germany", "Yugoslavia", "Czechoslovakia"], "GEO ARM AZE": ["Iran", "Turkey", "Yugoslavia", "Britain"], "KAZ KGZ TJK TKM UZB": ["China", "Iran", "Mongolia", "Britain"],
    "BIH HRV SVN MKD": ["the Soviet Union", "Czechoslovakia", "Italy", "Greece"], "GRC BGR ROU SRB ALB": ["Austria", "Russia", "Venice", "Britain"], "NOR": ["Britain", "Germany", "Russia"], "FIN": ["Germany", "Denmark", "Norway"],
    "IRL": ["France", "Denmark", "Spain"], "ISL": ["Norway", "Britain", "Sweden"], "BEL": ["Germany", "Britain", "Spain"], "MLT": ["Italy", "Spain", "Greece"], "CYP": ["Greece", "Turkey", "France"],
    "BHR QAT ARE KWT": ["Saudi Arabia", "Iran", "France", "the United States"], "JOR IRQ": ["France", "Iran", "Italy", "Egypt"], "SYR LBN": ["Britain", "Italy", "Egypt", "Iran"],
    "IND PAK LKA MDV": ["France", "Portugal", "the Netherlands", "Japan"], "BGD": ["India", "Myanmar", "France"], "MMR": ["France", "the Netherlands", "China", "Thailand"], "KHM LAO VNM": ["Britain", "the Netherlands", "Portugal", "the United States"],
    "MNG": ["Japan", "Britain", "Korea"], "KOR PRK": ["Britain", "France", "Russia", "the Netherlands"], "PHL": ["Britain", "the Netherlands", "Portugal"], "MYS": ["the Netherlands", "Portugal", "Thailand", "France"],
    "BRN": ["Malaysia", "the Netherlands", "Indonesia", "Portugal"], "IDN": ["Britain", "Portugal", "France"], "SGP": ["Indonesia", "China", "the Netherlands"], "SSD": ["Ethiopia", "Egypt", "Uganda"], "ERI": ["Sudan", "Egypt", "France"],
    "PAN": ["Mexico", "Britain", "the Netherlands"],
}.items():
    OFFER.update({i: who for i in isos.split()})

# wrong answers, by continent
WRONG = {
    "Africa": ["Britain", "France", "Portugal", "Belgium", "Italy", "Germany", "Spain", "the Ottoman Empire"],
    "Asia": ["Britain", "France", "the Netherlands", "Japan", "the Ottoman Empire", "Portugal", "the Soviet Union", "the United States"],
    "Europe": ["the Ottoman Empire", "Austria-Hungary", "Russia", "the Soviet Union", "Yugoslavia", "Britain", "Germany", "Denmark", "Italy"],
    "North America": ["Britain", "Spain", "France", "the Netherlands", "the United States", "Portugal", "Denmark"],
    "South America": ["Spain", "Portugal", "Britain", "the Netherlands", "France"],
    "Oceania": ["Britain", "France", "Australia", "New Zealand", "the United States", "Germany", "Japan"],
}
