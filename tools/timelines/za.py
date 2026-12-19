"""How South Africa's provinces formed (Timelines.md priority 2, kind A; the story, kind C, is southafrica.py),
1652–1994, on South Africa's own map in Learning mode.

The Dutch East India Company's station at the Cape (1652) and its colony; British rule (1795, and for good from 1806);
the Natalia Republic (1839) and the Colony of Natal (1843); the Cape pushed to the Orange River and the Keiskamma
(1847), and the Orange River Sovereignty (1848); the South African Republic (the Transvaal, 1852) and the Orange Free
State (1854); Basutoland (British from 1868, part of the Cape 1871–1884); the Transvaal under Britain (1877–1881);
Swaziland under the Transvaal (1894) and Britain (1902–1903); both republics annexed (1900); the Union's four provinces
(1910); Lesotho's and Eswatini's independence (1966, 1968); the four homelands declared independent (1976–1981: in the
captions, plain and factual, not drawn); and the nine provinces of 1994.

Drawn with today's nine provinces, and Lesotho and Eswatini, which are on South Africa's map: each part is shown in the
unit that held most of it then, worked out from the story's shapes (southafrica.py): the Western Cape was mostly in the
Dutch colony by 1780; the Eastern and Northern Cape mostly in the British one from 1847–1848 (about 70% of each), when
Governor Harry Smith pushed its borders to the Orange River and the Keiskamma; KwaZulu-Natal in Natalia, then Natal
(about 38% of it, against the Zulu Kingdom's 35%, until Zululand joined Natal in 1897); North West in the Transvaal
(57%; the rest was British Bechuanaland, part of the Cape from 1895). So the older borders inside today's provinces
aren't drawn: the eastern frontier's rivers, Griqualand West (1871), British Kaffraria (1847), the Transkei (1879–1894),
Zululand (1887–1897) and the 1903 move of Vryheid and Utrecht from the Transvaal to Natal. Land outside the colonies and
Boer republics (the lands of the Xhosa, Zulu, Sotho, Swazi, Tswana, Pedi and other African peoples, and of the Griqua)
is shown as such: "Outside the colonies and Boer republics".

Facts from "Dutch Cape Colony", "Cape Colony", "History of South Africa", "Xhosa Wars", "Natalia Republic", "Colony of
Natal", "Orange River Sovereignty", "Orange Free State", "South African Republic", "Basutoland", "Swaziland
Protectorate", "Union of South Africa", "Provinces of South Africa", "Bantustan", "Transkei", "Bophuthatswana",
"Venda (Bantustan)" and "Ciskei" (English Wikipedia, read 2026-12-19).
"""
TITLE = "How South Africa's provinces formed"
KIND = "parts"
MAP = "za"
GROUP = "country"
SUBJECTS = ["ZAF"]
MIN, MAX = 1652, 1994
WHO = "South Africa"
TWO_LINE = True
SPEED = 1100
UNFORMED = "Outside the colonies and Boer republics"

TV = [(1652, None), (1852, "ZAR"), (1877, "BTV"), (1881, "ZAR"), (1900, "TVC"), (1910, "TVP"), (1994, "@")]
PARTS = {
    "ZA-WC": [(1652, None), (1780, "VOC"), (1795, "CAPE"), (1910, "CPV"), (1994, "@")],
    "ZA-EC": [(1652, None), (1848, "CAPE"), (1910, "CPV"), (1994, "@")],
    "ZA-NC": [(1652, None), (1848, "CAPE"), (1910, "CPV"), (1994, "@")],
    "ZA-FS": [(1652, None), (1848, "ORS"), (1854, "OFS"), (1900, "ORC"), (1910, "OFP"), (1994, "@")],
    "ZA-NL": [(1652, None), (1839, "NTA"), (1843, "NAT"), (1910, "NAP"), (1994, "@")],
    "ZA-GT": TV, "ZA-MP": TV, "ZA-LP": TV, "ZA-NW": TV,
    "ZA-LS": [(1652, None), (1868, "~BAS"), (1871, "CAPE"), (1884, "~BAS"), (1966, "~LSO")],
    "ZA-SZ": [(1652, None), (1894, "~SWP"), (1902, "~SWB"), (1968, "~SWZ")],
}
UNITS = {
    "VOC": "the Cape Colony, the Dutch East India Company's",
    "CAPE": "the Cape Colony (British from 1795; Dutch again in 1803–1806)",
    "NTA": "the Natalia Republic, the Voortrekkers'",
    "NAT": "the Colony of Natal (British)",
    "ORS": "the Orange River Sovereignty (British)",
    "OFS": "the Orange Free State, a Boer republic",
    "ZAR": "the South African Republic (the Transvaal), a Boer republic",
    "BTV": "the Transvaal, annexed by Britain",
    "TVC": "the Transvaal Colony (British)",
    "ORC": "the Orange River Colony (British)",
    "CPV": "the Cape Province",
    "NAP": "the Province of Natal",
    "TVP": "the Transvaal Province",
    "OFP": "the Orange Free State Province",
    "BAS": "Basutoland, under British rule",
    "LSO": "Lesotho, independent since 1966",
    "SWP": "Swaziland, a protectorate of the South African Republic",
    "SWB": "Swaziland, under British rule",
    "SWZ": "Swaziland (Eswatini), independent since 1968",
}
PAIRS = True  # (the map's file has no border pairs of its own)
STOPS = [
    (1652, "The Dutch East India Company sets up a station at the Cape to supply its ships"),
    (1780, "The Cape Colony covers the south-west; its eastern border is set at the Great Fish River"),
    (1795, "Britain takes the Cape from the Dutch (who hold it again in 1803–1806)"),
    (1839, "After beating a Zulu army at Blood River, Voortrekkers found the Natalia Republic"),
    (1843, "Britain annexes Natalia as the Colony of Natal"),
    (1848, "Britain pushes the Cape to the Orange River, and takes the land between the Orange and Vaal"),
    (1852, "Britain recognises the South African Republic (the Transvaal), north of the Vaal"),
    (1854, "The Orange Free State, a Boer republic, takes over from British rule"),
    (1868, "At King Moshoeshoe's request, Britain takes Basutoland (Lesotho) under its rule"),
    (1871, "Britain annexes the diamond fields at Kimberley; Basutoland is joined to the Cape"),
    (1877, "Britain annexes the Transvaal"),
    (1881, "The Transvaal wins back its independence in the First Boer War"),
    (1884, "Basutoland becomes a British colony apart from the Cape"),
    (1894, "Swaziland becomes a protectorate of the South African Republic"),
    (1900, "In the Second Boer War, Britain annexes both Boer republics; the war goes on until 1902"),
    (1902, "The war ends; Swaziland comes under British rule"),
    (1910, "The four British colonies unite as the Union of South Africa, as its four provinces"),
    (1966, "Basutoland becomes independent as Lesotho"),
    (1968, "Swaziland becomes independent"),
    (1976, "South Africa declares the Transkei homeland independent; no other country recognises it"),
    (1981, "Bophuthatswana (1977), Venda (1979) and Ciskei (1981) are declared independent too"),
    (1994, "The homelands rejoin South Africa, and nine provinces replace the four"),
]
CREDIT = "Dates: Wikipedia (\"Cape Colony\", \"Provinces of South Africa\" and others). Drawn with today's provinces."
NOTE = "Approximate: drawn with today's borders. The homelands (1976–1994) aren't drawn."
PREV, NEXT = "Previous change", "Next change"
