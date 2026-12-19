"""How India's states formed (Timelines.md priority 2, kind A), 1947–2020, on India's own map in Learning mode.

Independence and Partition (1947), the princely states joining (Hyderabad in 1948), the Part A, B and C states of
1950, Andhra (1953), the French and Portuguese enclaves (1954, 1961), the 1956 reorganisation by language, Gujarat and
Maharashtra (1960), Nagaland (1963), Haryana (1966), the north-east (1972), Sikkim (1975), Goa (1987), the three states
of 2000, Telangana (2014), Jammu and Kashmir and Ladakh (2019) and the 2020 merger.

Drawn with today's states and union territories: each is shown as part of the state that held most of it then
(Gujarat as Saurashtra and Kutch until 1956, Madhya Pradesh as Madhya Bharat, Vindhya Pradesh and Bhopal, Karnataka as
Mysore, Kerala as Travancore–Cochin), so older borders inside today's states aren't drawn. Whether a unit was a state or
a union territory is in the captions. Kashmir follows the app's dispute rules: no side taken (the region's other parts,
held by Pakistan and China, are the map's own and don't change).

Facts from "States and union territories of India", "States Reorganisation Act, 1956" and "Political integration of
India" (English Wikipedia, 2026-12-19).
"""
TITLE = "How India's states formed"
KIND = "parts"
MAP = "in"
GROUP = "country"
SUBJECTS = ["IND"]
MIN, MAX = 1947, 2020
WHO = "India"
TWO_LINE = True

PARTS = {
    "IN-AN": [(1947, "@")], "IN-DL": [(1947, "@")], "IN-MN": [(1947, "@")], "IN-TR": [(1947, "@")],
    "IN-OD": [(1947, "@")], "IN-WB": [(1947, "@")],
    "IN-PB": [(1947, "PUN"), (1966, "@")], "IN-HR": [(1947, "PUN"), (1966, "@")], "IN-CH": [(1947, "PUN"), (1966, "@")],
    "IN-HP": [(1947, "PHS"), (1948, "@")],
    "IN-JK": [(1947, "JKS"), (2019, "@")], "IN-LA": [(1947, "JKS"), (2019, "@")],
    "IN-UP": [(1947, "UPR"), (2000, "@")], "IN-UK": [(1947, "UPR"), (2000, "@")],
    "IN-RJ": [(1947, "RPT"), (1949, "@")],
    "IN-GJ": [(1947, "SAU"), (1956, "BOM"), (1960, "@")],
    "IN-MH": [(1947, "BOM"), (1960, "@")],
    "IN-MP": [(1947, "CIA"), (1956, "MPR"), (2000, "@")],
    "IN-CG": [(1947, "CPB"), (1956, "MPR"), (2000, "@")],
    "IN-BR": [(1947, "BIH"), (2000, "@")], "IN-JH": [(1947, "BIH"), (2000, "@")],
    "IN-AS": [(1947, "ASM"), (1972, "@")], "IN-ML": [(1947, "ASM"), (1972, "@")], "IN-MZ": [(1947, "ASM"), (1972, "@")],
    "IN-AR": [(1947, "ASM"), (1972, "@")],
    "IN-NL": [(1947, "ASM"), (1963, "@")],
    "IN-TN": [(1947, "MAD"), (1956, "@")], "IN-LD": [(1947, "MAD"), (1956, "@")],
    "IN-AP": [(1947, "MAD"), (1953, "AND"), (1956, "APR"), (2014, "@")],
    "IN-TS": [(1947, "~HYD"), (1948, "HYD"), (1956, "APR"), (2014, "@")],
    "IN-KA": [(1947, "MYS"), (1956, "@")],
    "IN-KL": [(1947, "TRC"), (1956, "@")],
    "IN-GA": [(1947, "~POR"), (1961, "GDD"), (1987, "@")],
    "IN-DH": [(1947, "~POR"), (1954, "~FDN"), (1961, "DNH"), (2020, "@")],
    "IN-PY": [(1947, "~FRA"), (1954, "@")],
    "IN-SK": [(1947, "~SIK"), (1975, "@")],
}
UNITS = {
    "PUN": "East Punjab (Punjab from 1950)",
    "PHS": "the Punjab Hill States, princely states",
    "JKS": "the state of Jammu and Kashmir (the region is disputed)",
    "UPR": "the United Provinces (Uttar Pradesh from 1950)",
    "RPT": "the Rajputana princely states, which formed Rajasthan in 1948–1949",
    "SAU": "Saurashtra, Kutch and other former princely states, beside Bombay's districts",
    "BOM": "Bombay (the province, then Bombay State)",
    "CIA": "Madhya Bharat, Vindhya Pradesh and Bhopal (former princely states), and part of Madhya Pradesh",
    "CPB": "the Central Provinces and Berar (Madhya Pradesh from 1950)",
    "MPR": "Madhya Pradesh",
    "BIH": "Bihar",
    "ASM": "Assam",
    "MAD": "Madras (the province, then Madras State)",
    "AND": "Andhra State",
    "APR": "Andhra Pradesh",
    "HYD": "Hyderabad",
    "MYS": "Mysore (the princely state, then a state)",
    "TRC": "Travancore and Cochin (Travancore–Cochin from 1949; Malabar was part of Madras)",
    "GDD": "Goa, Daman and Diu, a union territory",
    "DNH": "Dadra and Nagar Haveli (Daman and Diu were a separate territory)",
    "POR": "Portuguese India",
    "FDN": "Free Dadra and Nagar Haveli, run by its own people after Portugal was thrown out",
    "FRA": "French India",
    "SIK": "Sikkim, a kingdom (an Indian protectorate from 1950)",
}
PAIRS = True  # (the map's file has no border pairs of its own)
STOPS = [
    (1947, "Independence and Partition; most princely states join; war begins over Kashmir"),
    (1948, "India takes over Hyderabad; hill states form Himachal Pradesh"),
    (1949, "The Rajputana states form Rajasthan; Manipur and Tripura merge into India"),
    (1950, "The Constitution: India is a republic of Part A, B and C states"),
    (1953, "Andhra State is split from Madras"),
    (1954, "France hands over Pondicherry; Dadra and Nagar Haveli throw out Portugal"),
    (1956, "States redrawn by language: Kerala, Mysore, Andhra Pradesh and others"),
    (1960, "Bombay State splits into Gujarat and Maharashtra"),
    (1961, "India takes Goa, Daman and Diu from Portugal"),
    (1963, "Nagaland becomes a state"),
    (1966, "Punjab is split: Haryana, Chandigarh, and hills to Himachal Pradesh"),
    (1972, "Meghalaya, Manipur and Tripura become states; Mizoram and Arunachal, territories"),
    (1975, "Sikkim joins India"),
    (1987, "Goa, Mizoram and Arunachal Pradesh become states"),
    (2000, "Chhattisgarh, Uttarakhand and Jharkhand are formed"),
    (2014, "Telangana is split from Andhra Pradesh"),
    (2019, "Jammu and Kashmir becomes two union territories, with Ladakh"),
    (2020, "Dadra and Nagar Haveli and Daman and Diu merge"),
]
CREDIT = "Dates: Wikipedia (\"States and union territories of India\"). Drawn with today's states."
NOTE = "Approximate: drawn with today's borders."
PREV, NEXT = "Previous change", "Next change"
