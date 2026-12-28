"""Women's right to vote, 1893–2024 (Timelines.md, "C. World stories", 23): a story on the time machine's map.

Shapes: today's countries (data/story-world.json).

Years: English Wikipedia's table "Women's suffrage", by country, checked against its "Timeline of women's suffrage" where a year looked odd: the year the law let women vote in national
elections. "Some women" is where the law shut out women it let men of the same kind past (by age, property, schooling), or shut out people by race. Where the first
votes were only for town councils it isn't counted, except in Saudi Arabia, which has no others. Colonies are today's countries. Grey: no such right yet, or no national elections at all
(Eritrea; Afghanistan since 2021; Spain under Franco). India's 1921–1950, Pakistan's and Bangladesh's 1921–1947 are the provinces of British India.

Facts: English Wikipedia, in my own words: "Women's suffrage in New Zealand" (19 September 1893), "Commonwealth Franchise Act 1902", "Suffragette", "Nineteenth Amendment", "Women's suffrage in Switzerland"
(1959, 1971, 1990), "Women's suffrage in Saudi Arabia" (December 2015).
"""
import tlkit
from worldstory import WORLD, stop

TITLE = "Women's right to vote, 1893–2024"
KIND, MAP, GROUP, SUBJECTS = "story", "world", "world", []
MIN, MAX = 1893, 2025
CREDIT = WORLD
NOTE = "The right in law. Real elections, and a free choice, are another matter."

HOLDERS = {
    "all": {"n": "Women could vote, by law, as men could", "short": "Women can vote", "col": "#8e5bc0", "note": "The right in law. In some countries elections were not free, or some people were kept from voting, men and women."},
    "some": {"n": "Only some women could vote", "short": "Only some women", "col": "#d9a8e8", "hatch": True, "note": "Others were shut out by their age, property, schooling or race."},
}


def _y(**when):
    """{ISO3: year} women could vote as men could; or (year some could, year all could)"""
    return {c: [(y, None, "all")] if isinstance(y, (int, float)) else [(y[0], y[1], "some"), (y[1], None, "all")] for c, y in when.items()}


ISO = {
    **_y(NZL=1893, AUS=(1902, 1962), FIN=1906, NOR=1913, DNK=1915, ISL=(1915, 1920), RUS=1917, UKR=1917, EST=1917, LVA=1917, ARM=1917, LTU=1918, AZE=1918, GEO=1918, KGZ=1918, POL=1918, DEU=1918, AUT=1918,
         GBR=(1918, 1928), IRL=(1918, 1922), CAN=(1917, 1960), NLD=1919, BLR=1919, SWE=1919, LUX=1919, BEL=(1919, 1948), HUN=(1919, 1945), USA=(1920, 1965), CZE=1920, SVK=1920, ALB=(1920, 1945)),
    **_y(MNG=1924, KAZ=1924, TJK=1924, TKM=1924, UZB=1938, TTO=(1925, 1945), ECU=(1929, 1967), ZAF=(1930, 1994), LKA=1931, PRT=(1931, 1976), BRA=1932, THA=1932, URY=1932, MDV=1932, TUR=1934, CUB=1934, PHL=1937,
         BGR=(1937, 1944), BOL=(1938, 1952), SLV=(1939, 1950), ROU=(1939, 1946), MDA=(1939, 1940), PAN=(1941, 1946), DOM=1942),
    **_y(FRA=1944, JAM=1944, ITA=1945, JPN=1945.96, HRV=1945, SVN=1945, SRB=1945, BIH=1945, MNE=1945, MKD=1945, XKX=1945, IDN=1945, SEN=1945, TGO=1945, GTM=(1945, 1965), VNM=1946, PRK=1946, CMR=1946, DJI=1946, LBR=1946,
         VEN=1946, ARG=1947, MLT=1947, SGP=1947, TWN=1947, KOR=1948, ISR=1948, NER=1948, SUR=1948, SYC=1948, CHL=1949, CHN=1949, CRI=1949, SYR=1949, IND=(1921, 1950), PAK=(1921, 1947), BGD=(1921, 1947), MMR=(1922, 1935),
         HTI=1950, BRB=1950, NPL=1951, ATG=1951, DMA=1951, GRD=1951, KNA=1951, LCA=1951, VCT=1951, GRC=1952, CIV=1952, LBN=1952, BTN=1953, GUY=1953, MEX=1953, COL=1954, GHA=1954, BLZ=1954, KHM=1955, ETH=1955,
         HND=1955, NIC=1955, PER=1955, MYS=1955, BEN=1956, COM=1956, EGY=1956, GAB=1956, MLI=1956, MUS=1956, SOM=1956, TUN=1957, BFA=1958, TCD=1958, GIN=1958, LAO=1958, NGA=(1958, 1978), MDG=1959, SMR=1959, TZA=1959, BRN=1959),
    **_y(BHS=1960, CYP=1960, GMB=1960, TON=1960, BDI=1961, MWI=1961, MRT=1961, PRY=1961, RWA=1961, SLE=1961, DZA=1962, MCO=1962, UGA=1962, ZMB=1962, COG=1963, GNQ=1963, FJI=1963, IRN=1963, KEN=1963, LBY=1963, MAR=1963, SDN=1964,
         SSD=1964, PNG=1964, BWA=1965, LSO=1965, COD=1967, KIR=1967, TUV=1967, SWZ=1968, NRU=1968, AND=1970, YEM=1970, CHE=1971, JOR=(1955, 1974), SLB=1974, AGO=1975, CPV=1975, MOZ=1975, STP=1975, VUT=1975, TLS=1976, GNB=1977,
         ZWE=(1919, 1978), MHL=1979, FSM=1979, PLW=1979, IRQ=1980, LIE=1984, CAF=1986, NAM=1989, WSM=1990, PSE=1996, QAT=1997, BHR=2002, OMN=2003, KWT=2005, ARE=2006, SAU=2015),
    "AFG": [(1919, 1929, "all"), (1964, 1996, "all"), (2001, 2021, "all")], "ERI": [(1955, 1993, "all")], "ESP": [(1931, 1939, "all"), (1977, None, "all")],
    "T-248": [(1906, None, "all")], "T-304": [(1948, None, "all")], "T-344": [(1949, None, "all")], "T-France overseas": [(1944, None, "all")],
}


def pieces():
    return []


V = tlkit.view
V_ALL = V(-120, -45, 150, 65)
V_EU = V(-11, 35, 42, 69)
V_PAC = V(112, -47, 179, -9)
V_AS = V(60, -11, 146, 46)
V_ME = V(24, 12, 72, 42)
STOPS = [
    stop(1893.75, "On 19 September 1893 New Zealand becomes the first self-governing country to let women vote in national elections, Māori women too.", V_PAC, [("capital", 174.78, -41.29, "Wellington")]),
    stop(1902.5, "In 1902 Australia is next, and women can stand for parliament too. But most Aboriginal people can't vote until 1962.", V_PAC, [("capital", 144.96, -37.81, "Melbourne")]),
    stop(1913.9, "Finland is the first in Europe, in 1906. A year later 19 women are elected to its parliament, the world's first. Norway follows in 1913.", V_EU, [("city", 24.94, 60.17, "Helsinki")]),
    stop(1918.95, "Women demand the vote, and in Britain many go to prison for it. Russia's women win it in 1917, Germany's in 1918, and some of Britain's, over 30.", V_EU, [("capital", -0.13, 51.5, "London")]),
    stop(1920.7, "In the United States it's law in August 1920. But in the South, many Black women, like Black men, are kept from voting until 1965.", V(-128, 12, -60, 56), [("capital", -77.04, 38.9, "Washington")]),
    stop(1934.95, "Sri Lanka's women can vote from 1931, Brazil's from 1932 and Turkey's from 1934. In South Africa, from 1930, only white women can.", V_ALL),
    stop(1945.9, "As the Second World War ends, women win the vote in France (1944), Italy (1945) and much of eastern Europe.", V_EU, [("capital", 2.35, 48.86, "Paris"), ("capital", 12.5, 41.9, "Rome")]),
    stop(1946.3, "Japan's women get the vote in December 1945. In April 1946 they use it for the first time, and 39 women are elected to parliament.", V(118, 26, 150, 48),
         [("capital", 139.69, 35.69, "Tokyo")]),
    stop(1950.1, "In 1950 India's constitution gives every adult the vote: men and women, rich and poor, whatever their caste or faith.", V_AS, [("capital", 77.21, 28.61, "New Delhi")]),
    stop(1964.9, "As new countries become independent, in Africa and Asia, most let women and men vote from the start.", V(-19, -36, 53, 38)),
    stop(1971.2, "In Switzerland only men can decide it. They say no in 1959, and yes in 1971. One canton holds out until a court orders it in 1990.", V(-10, 36, 20, 55), [("city", 9.41, 47.33, "Appenzell")]),
    stop(1994.4, "In April 1994 South Africans of every race vote together for the first time. Black women and men can vote at last.", V(10, -36, 42, -8), [("capital", 28.19, -25.75, "Pretoria")]),
    stop(2015.96, "Women can vote in Kuwait from 2005 and in Saudi Arabia, for town councils, from December 2015.", V_ME, [("capital", 46.7, 24.7, "Riyadh")]),
    stop(2024.5, "Today, almost everywhere that people vote, women can. Afghanistan has held no elections since the Taliban took power in 2021.", V_ALL),
]
