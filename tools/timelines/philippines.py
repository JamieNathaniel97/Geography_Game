"""The Philippines, 1565–1946 (Timelines.md priority 2, the "C" half of "C + A": "Spanish rule; US rule 1898; Commonwealth
1935; independence 1946"): a story on the time machine's world map. The regions of 1972–2025 are the parts timeline on
the Philippines' own map (tools/timelines/ph.py).

Legazpi at Cebu (1565) and Spanish Manila (1571); Spain's rule spreading over the lowlands, and the Manila galleons; the
fort at Zamboanga (1635) in the wars with the Moro sultanates; Britain in Manila (1762–1764); the Gomburza priests
(1872); Davao, Cotabato, Jolo and Sulu's submission (1848–1878); the Katipunan's revolution and Rizal's execution (1896);
Manila Bay and the declaration of independence (1898); the Treaty of Paris and the fall of Iloilo (1898); the Philippine
Republic and the war with the US (1899–1902); the Commonwealth (1935); Japan's invasion (1941), Bataan and Corregidor
(1942), Laurel's republic (1943), Leyte (1944) and Manila (1945); independence (1946).

Shapes: Natural Earth's provinces (1:10m admin 1, public domain), grouped into the lands of the story, at their own
1:10m coast, which is the world map's at every zoom of the story (it draws Natural Earth's 1:10m land from 18 px a
degree), without its lakes (Laguna de Bay and Taal). The time machine draws its states on 1:110m land, which lacks most
of the islands (Bohol, Masbate, Catanduanes, Basilan, the Sulu islands...) and runs out into the sea in places, so
pieces cut to it would leave the world map's islands and shores showing; OWN keeps the time machine's states off the
Philippines' 1:110m land, whose coast would otherwise show past the pieces' close up. Each land's islands of under about
120 km² are a piece of their own, drawn without an outline (as in the Japan story), which would hide them; those under
about 12 km², and Batanes, aren't drawn.
Spain's rule spreads over Luzon and the Visayas as Cliopatria's shapes do (CC BY 4.0, the time machine's own): each
province in the first of its shapes (1572, 1579, 1588 or 1600) that covers most of it, those of 1572 from Manila's
founding in June 1571, Cebu from Legazpi's landing (1565) and Panay from 1569; northern Palawan from Cliopatria's shape
of 1629, the south from Brunei's cession (1749). In Mindanao, where Cliopatria's Spain covers almost all of the island
from 1609, the story follows the articles instead: Caraga, the north-east, from 1622; the north coast (Misamis and
Dapitan) and the fort at Zamboanga from 1635 (abandoned 1663–1718); Basilan from 1726; Davao from 1848; Bukidnon from
1850; the Cotabato basin, the Sultanate of Maguindanao's, partly from 1861, Sulu from 1878 and Lanao from 1895; the
south (South Cotabato and Sarangani) and the south-west of the Zamboanga peninsula outside Spanish rule until 1898.
The Cordillera (Benguet, Mountain Province, Ifugao, Kalinga and Apayao) is outside Spanish rule until La Montañosa
(1846), then partly under it. Land not yet under Spain, or never, is drawn as such from the story's start, so that
Cliopatria's own states don't show through. All approximate: drawn by today's provinces, and Spain's hold on many of the
interiors was loose.

1896–1897: the eight provinces under martial law are drawn in revolt (Manila itself stays Spanish). 1898: the
revolutionaries hold the provinces around Manila and Tayabas and the Camarines from late May (the articles' "late May and
June"), the rest of Luzon and Mindoro from August, Negros from 6 November and the rest of the Visayas from 17 November
(the first flag raised outside Luzon; Bohol's own government dates from August, Cebu's isn't dated in the articles);
Manila is Spanish until 13 August, then American; Mindanao and Palawan stay as they were until the war. 1899–1902:
Luzon, the Visayas and Mindoro are fought over, except Negros, which US troops entered unopposed and which was under US
protection; Mindanao and Sulu are under US control, gradually, with the Moros fighting until 1913; Palawan is American.
1941–1942 is drawn as fought over until Bataan's surrender (Manila, an open city, from 2 January 1942). In 1944–1945:
Samar and Leyte retaken from 20 October 1944, Mindoro from 15 December, Manila and the central plain of Luzon by 3 March
1945; Tayabas, the Bicol peninsula and the rest of the Visayas and Palawan by mid-1945; Mindanao and Sulu by Japan's
surrender (15 August); northern Luzon and the Cordillera, where Yamashita held out, on 2 September 1945.

Flags (Wikimedia Commons), as the table in "Flag of the Philippines" dates them: Spain's Cross of Burgundy (1565–1821,
public domain), then Spain's red and yellow flag (CC BY-SA 3.0, credited on Spain's card); the British East India
Company's (1762–1764); the revolutionaries' flag of 1898; the United States' of 45, 46 and 48 stars; the Philippine flag
of 1919 and of 1936; Japan's (1942–1943) and the Japanese-sponsored republic's (1943–1945); the Republic's of 1936 again
in 1946 (all public domain but Spain's of 1785). No flags for the Moro sultanates, the other peoples outside Spanish
rule, the Katipunan (its many flags are often mixed up) or the land fought over.

Facts from English Wikipedia (in tools/downloads/ph/wiki/en/, read 2026-12-22, in my own words): "Miguel López de
Legazpi" (Cebu on 27 April 1565, the first Spanish settlement; Rajah Tupas overpowered; the capital moved to Manila in
1571), "Cebu" (Tupas and other chiefs), "Bohol" (Sikatuna's blood compact, 16 March 1565; its cantonal government of
August 1898; taken over peacefully by US troops in March 1899), "History of the Philippines (1565–1898)" (Panay in 1569;
Goiti took Maynila in 1570; the islands named after Philip II; barangays gathered into towns; ruled from New Spain until
1821), "Battle of Manila (1570)" (Rajah Sulayman and Lakandula), "Manila" (Maynila; Rajah Sulayman, its last indigenous
ruler; Spanish Manila, 24 June 1571), "Captaincy General of the Philippines" and "Spanish East Indies" (under New Spain
until 1821, then Madrid), "Manila galleon" (Manila to Acapulco, 1565–1815), "Igorot people" (they stayed out of Spain's
rule), "Cordillera Administrative Region" (comandancias in the mountains), "Benguet" (La Montañosa, 1846; Benguet's
comandancia, 1854), "Mountain Province" (little done under Spain to bring it under control), "Caraga" (the Provincia de
Caraga of 1622), "Misamis Occidental", "Bukidnon" (part of Misamis from late 1850), "Basilan" (ceded by Sulu to Spain in
1726), "Spanish–Moro conflict" (Maynila a vassal of Brunei; the fort at Zamboanga, begun 23 June 1635; abandoned in
January 1663 because of Koxinga and rebuilt in 1718; raids for captives; Spain's forts on the Rio Grande; Lake Lanao,
unvisited by Spanish forces for two and a half centuries, until Weyler's campaign of 1891, and Marawi taken on 10 March
1895; Jolo taken in 1876; the treaty of the Sultan of Jolo submitting to Spain, 22 July 1878), "Cotabato City" (Spain's
garrison and the town of Cotabato, 30 April 1861; the sultan of Maguindanao Spain's vassal), "Confederate States of
Lanao", "Sultanate of Sulu" (Jolo taken in 1876, the court moved to Maimbung), "Moro Rebellion" (the treaty of 1878:
sovereignty in Spain's text, a protectorate in the Tausug text), "Sultanate of Maguindanao", "Davao City" (Datu Bago's
domain; Oyanguren's Nueva Vergara, 29 June 1848), "Palawan" (Brunei's and Sulu's; the Calamianes first under Spain;
southern Palawan ceded by Brunei in 1749), "British occupation of Manila" (Manila and Cavite, 6 October 1762 to April
1764, in the Seven Years' War; Simón de Anda's mostly Filipino troops), "1872 Cavite mutiny" (Gomez, Burgos and Zamora,
executed 17 February 1872), "Philippine Revolution" (the Katipunan's revolt, August 1896; martial law in Manila, Bulacan,
Cavite, Pampanga, Tarlac, Laguna, Batangas and Nueva Ecija, the flag's eight rays; the revolutionaries' gains of late May
and June 1898; Iloilo surrendered 25 December 1898), "Katipunan" and "José Rizal" (executed 30 December 1896), "Pact of
Biak-na-Bato" (14 December 1897; exile in Hong Kong), "Battle of Manila Bay" (1 May 1898), "Philippine Declaration of
Independence" (Kawit, 12 June 1898), "History of the Philippines (1898–1946)" (Manila surrendered 13 August 1898; Iloilo
yielded 26 December 1898; over a million Filipinos dead in the Second World War), "Federal State of the Visayas" (the
flag at Santa Barbara, 17 November 1898; the governments of Panay and Romblon, Bohol and Negros), "Flag of the
Philippines" (the first flag raised outside Luzon, Santa Barbara, 17 November 1898; the historical flags and their
dates), "Negros Revolution" (3–6 November 1898; US troops landed unopposed, 2 February 1899) and "Republic of Negros" (a
canton of the First Philippine Republic, then under US protection from 30 April 1899, annexed 1901), "Treaty of Paris
(1898)" (10 December 1898; $20 million; in force 11 April 1899), "First Philippine Republic" and "Malolos Constitution"
(inaugurated 23 January 1899), "Philippine–American War" (4 February 1899 – 4 July 1902; Aguinaldo captured 23 March
1901; over 20,000 Filipino and 4,200 American soldiers killed; 200,000 to 250,000 civilian deaths by modern historians'
estimates, mostly of famine and disease, some estimates up to a million; Bud Bagsak, 15 June 1913), "Kiram–Bates
Treaty" (August 1899), "Moro Province" (1 June 1903, under army governors), "Insular Government of the Philippine
Islands" (the Philippine Assembly from 1907, and its yearly resolutions for independence), "Tydings–McDuffie Act" and
"Commonwealth of the Philippines" (15 November 1935, Quezon; ten years to independence on 4 July 1946; the government in
exile, 1942–1945; Roxas elected in April 1946), "Philippines campaign (1941–1942)" (8 December 1941, hours after Pearl
Harbor; landings in northern Luzon on 10 December), "Battle of Bataan" (9 April 1942), "Battle of Corregidor" (5–6 May
1942), "Bataan Death March" (5,000 to 18,000 Filipino and 500 to 650 American prisoners died), "Second Philippine
Republic" (14 October 1943 – 17 August 1945; Laurel), "Japanese occupation of the Philippines" (guerrillas held 60% of
the islands; around 500,000 Filipinos died during the occupation), "Philippines campaign (1944–1945)" (Leyte, 20 October
1944; Mindoro, 15 December 1944; Lingayen, 9 January 1945; Tokyo's surrender order, 15 August 1945), "Battle of Leyte
Gulf" (23–26 October 1944, the war's largest naval battle), "Battle of Manila (1945)" (3 February – 3 March 1945; at
least 100,000 civilians killed, in mass murder by Japanese troops and by US fire), "Tomoyuki Yamashita" (Kiangan until
2 September 1945) and "Treaty of Manila (1946)" (4 July 1946).
"""
import functools

import shapely

import tlkit

P = functools.partial(tlkit.piece, clip=False, tol=0.01)  # (at the provinces' 1:10m coast, uncut: see above)
PI = functools.partial(tlkit.piece, clip=False, tol=0.003, nd=3, isl=1)  # (small islands, without the outline that hides them)

TITLE = "The Philippines, 1565–1946"
KIND = "story"
MAP = "world"
GROUP = "country"
SUBJECTS = ["PHL"]
OWN = ["PHL"]  # (the pieces cover all of the islands, at a finer coast than the time machine's: see above)
MIN, MAX = 1565, 1946
CREDIT = "Borders: Natural Earth, Cliopatria (CC BY 4.0) and the app's world map; approximate. Flags: Wikimedia Commons."
NOTE = "Borders are approximate."

# ----- the moments: years with fractions for the month -----
CEBU65 = 1565.32  # Legazpi lands at Cebu, 27 April 1565
PANAY69 = 1569.5  # the Spanish move to Panay, 1569
MANILA71 = 1571.48  # Spanish Manila, 24 June 1571
CLIO79, CLIO88 = 1579.0, 1588.0  # (Cliopatria's next shapes of Spanish Luzon)
LOWLANDS = 1600.0  # (Cliopatria's shape with Samar and Leyte: the stop on the lowlands and the galleons)
CARAGA22 = 1622.0  # the Provincia de Caraga, 1622
PALAWAN29 = 1629.0  # (Cliopatria's shape with northern Palawan)
ZAMBO35 = 1635.48  # the fort at Zamboanga, begun 23 June 1635
ZAMBO63, ZAMBO18 = 1663.0, 1718.0  # Zamboanga abandoned (January 1663) and rebuilt (1718)
BASILAN26 = 1726.0  # Basilan ceded by Sulu to Spain, 1726
PALAWAN49 = 1749.0  # southern Palawan ceded by Brunei to Spain, 1749
BRIT62 = 1762.77  # Britain takes Manila, 6 October 1762
BRIT64 = 1764.27  # Britain leaves, the first week of April 1764
MADRID21 = 1821.0  # ruled from Madrid, and Spain's flag, from Mexico's independence (1821)
MONTANOSA46 = 1846.0  # La Montañosa, Spain's military districts in the Cordillera, 1846
DAVAO48 = 1848.49  # Nueva Vergara (Davao) founded, 29 June 1848
BUKIDNON50 = 1850.75  # Bukidnon part of Misamis, late 1850
COTABATO61 = 1861.33  # Spain's garrison at Cotabato, 30 April 1861
GOMBURZA = 1872.13  # the three priests executed, 17 February 1872
SULU78 = 1878.55  # the Sultan of Jolo submits to Spain, 22 July 1878
LANAO95 = 1895.19  # Spain takes Marawi, on Lake Lanao, 10 March 1895
KKK96 = 1896.66  # martial law in eight provinces, 30 August 1896
TRUCE97 = 1897.95  # the Pact of Biak-na-Bato, 14 December 1897
REVOLT98 = 1898.4  # the revolutionaries' gains of late May and June 1898
INDEP98 = 1898.45  # the declaration at Kawit, 12 June 1898
LUZON98 = 1898.6  # (the rest of Luzon and Mindoro, by August 1898)
MANILA98 = 1898.62  # the US takes Manila, 13 August 1898
NEGROS98 = 1898.85  # the Negros revolution ends Spain's rule there, 6 November 1898
VISAYAS98 = 1898.88  # (the rest of the Visayas: the first flag raised outside Luzon, 17 November 1898)
ILOILO98 = 1898.99  # (after the Treaty of Paris, 10 December, and Spain's surrender of Iloilo, 25 or 26 December 1898)
WAR99 = 1899.09  # the war with the US begins, 4 February 1899 (US troops land on Negros, unopposed, on 2 February)
END02 = 1902.5  # the US declares the war over, 4 July 1902
FLAG08, FLAG12 = 1908.5, 1912.5  # the US flag's 46th and 48th stars (4 July 1908, 4 July 1912)
MORO13 = 1913.45  # Bud Bagsak, 15 June 1913
COMMON35 = 1935.87  # the Commonwealth, 15 November 1935
FLAG36 = 1936.23  # the flag's colours set, 25 March 1936
INVADE41 = 1941.94  # Japan attacks, 8 December 1941
OPEN42 = 1942.0  # Japan takes Manila, an open city, 2 January 1942
BATAAN42 = 1942.27  # Bataan surrenders, 9 April 1942
REP43 = 1943.79  # the Japanese-sponsored republic, 14 October 1943
LEYTE44 = 1944.8  # US and Filipino forces land on Leyte, 20 October 1944
MINDORO44 = 1944.96  # Mindoro, 15 December 1944
MANILA45 = 1945.17  # Manila retaken, 3 March 1945
LATER45 = 1945.4  # (the rest of the Visayas, Palawan, Tayabas and the Bicol peninsula, by mid-1945)
SURR45 = 1945.62  # Japan's surrender order, 15 August 1945 (Mindanao and Sulu)
YAMASHITA45 = 1945.67  # Yamashita's surrender, 2 September 1945 (northern Luzon and the Cordillera)
INDEP46 = 1946.0  # independence, 4 July 1946 (as 1946.0: a story's moments can't pass its MAX)

GOLD, GREEN, SAGE, RUST, RED = "#d4a52e", "#4f8a4c", "#8fa77a", "#c0623a", "#c0423a"
GREY, USBLUE, TEAL, CRIMSON, NAVY = "#8a8a8a", "#5b84bd", "#3e9c8f", "#a8343a", "#2f5a96"
US_FLAGS = [(MIN, "us-1896"), (FLAG08, "us-1908"), (FLAG12, "us-1912")]

HOLDERS = {
    "spain": {"n": "The Spanish Philippines", "short": "Spanish", "col": GOLD, "flags": [(MIN, "new-spain"), (MADRID21, "es-1785")],
              "years": "1565–1898", "cap": "Manila (Cebu until 1571)",
              "note": "Ruled for Spain by a governor-general in Manila: as part of New Spain, governed from Mexico City, until "
                      "Mexico's independence in 1821, then from Madrid. The islands were named after King Philip II.",
              "flagNote": "Spain's Cross of Burgundy until 1821, then Spain's red and yellow flag."},
    "partsp": {"n": "Partly under Spanish rule", "short": "Partly Spanish", "col": GOLD, "light": True, "hatch": True,
               "years": "1846–1899",
               "note": "Lands where Spain held forts and districts but local rulers kept much of their power, and many fought "
                       "on: the Cordillera from 1846; the Sultanate of Maguindanao, whose sultan became Spain's vassal when "
                       "it took Cotabato in 1861; Sulu, whose sultan submitted in 1878 (to a protectorate, in the treaty's "
                       "Tausug text); and Lake Lanao, where Spain took Marawi in 1895."},
    "moro": {"n": "The Moro sultanates (Muslim, not under Spanish rule)", "short": "Moro sultanates", "col": GREEN,
             "years": "until 1899",
             "note": "The Muslim sultanates of Maguindanao, Sulu and Lake Lanao fought Spain for over three centuries, and "
                     "their raiders took captives on Spanish-ruled coasts. Brunei held southern Palawan until it ceded it to "
                     "Spain in 1749."},
    "free": {"n": "Other peoples and states, not under Spanish rule", "short": "Not under Spain", "col": SAGE, "light": True,
             "years": "until 1850",
             "note": "Spain came to islands of many separate communities and small states, such as Rajah Tupas's Cebu and "
                     "Rajah Sulayman's Maynila, and brought them under its rule from Cebu and Manila, gathering villages "
                     "into towns. The mountain peoples of the Cordillera kept it out until 1846, and Bukidnon, in Mindanao, "
                     "until 1850."},
    "britain": {"n": "Manila, occupied by Britain", "short": "British", "col": RUST, "flags": [(MIN, "eic-1707")],
                "years": "1762–1764", "cap": "Manila",
                "note": "Britain took Manila and the nearby port of Cavite in the Seven Years' War, but Simón de Anda's mostly "
                        "Filipino troops kept it from going further. It left in April 1764, after the peace.",
                "flagNote": "The British East India Company's flag, flown in occupied Manila and Cavite."},
    "revolt96": {"n": "In revolt against Spain (eight provinces under martial law)", "short": "In revolt", "col": RED,
                 "light": True, "hatch": True, "years": "1896–1897",
                 "note": "The Katipunan's revolution began around Manila in August 1896, and Spain put eight provinces "
                         "under martial law: the eight rays of the Philippine flag's sun. The Pact of Biak-na-Bato (14 "
                         "December 1897) paused the fighting, and the revolution's leaders went into exile in Hong Kong."},
    "rev98": {"n": "Held by the Philippine revolutionaries", "short": "Revolutionaries", "col": RED,
              "flags": [(MIN, "ph-1898")], "years": "1898–1899", "cap": "Malolos",
              "note": "Emilio Aguinaldo came back from exile after the US victory in Manila Bay, declared independence on 12 "
                      "June 1898 and set up a revolutionary government, which took most of the islands outside Manila by "
                      "the end of the year. The Philippine Republic was inaugurated at Malolos on 23 January 1899; neither "
                      "Spain nor the US recognised it.",
              "flagNote": "Designed by Aguinaldo and first flown in 1898; the exact shade of its blue is debated."},
    "war99": {"n": "Fought over by the US and the Philippine Republic", "short": "Fought over", "col": GREY, "light": True,
              "hatch": True, "years": "1899–1902",
              "note": "The Philippine–American War began at Manila on 4 February 1899. The Republic's army turned to "
                      "guerrilla war; the US answered with scorched-earth campaigns and camps for civilians. Aguinaldo was "
                      "captured on 23 March 1901, and the US declared the war over on 4 July 1902."},
    "us": {"n": "Under US rule", "short": "US", "col": USBLUE, "flags": US_FLAGS, "years": "1898–1935", "cap": "Manila",
           "note": "Ceded by Spain in 1898, for $20 million, and run by the US Insular Government, under a governor-general. "
                   "An elected Philippine Assembly met from 1907, and every year passed resolutions for independence.",
           "flagNote": "The US flag gained stars as states joined: 45 until 1908, 46 until 1912, then 48. From 1919 the "
                       "Philippine flag flew beside it."},
    "us_south": {"n": "Under US control, gradually; Moro resistance until 1913", "short": "US (the south)", "col": USBLUE,
                 "light": True, "hatch": True, "flags": US_FLAGS, "years": "1899–1913",
                 "note": "The US made a treaty with the Sultan of Sulu in August 1899 and ruled the Muslim south as the Moro "
                         "Province from 1903, under army governors. The Moros fought on until their defeat at Bud Bagsak, on "
                         "Jolo, on 15 June 1913."},
    "commonwealth": {"n": "The Commonwealth of the Philippines", "short": "Commonwealth", "col": TEAL,
                     "flags": [(MIN, "ph-1919"), (FLAG36, "ph-1936")], "years": "1935–1946", "cap": "Manila",
                     "note": "Self-governing under the US for ten years before independence, as the Tydings–McDuffie Act "
                             "of 1934 laid down. Manuel L. Quezon was its president; during Japan's occupation its "
                             "government was in exile in the US.",
                     "flagNote": "The Philippine flag, official since 1919, flew beside the US flag; its colours were set "
                                 "in 1936."},
    "war41": {"n": "Fought over: Japan's invasion", "short": "Fought over", "col": GREY, "light": True, "hatch": True,
              "years": "1941–1942",
              "note": "Japan attacked on 8 December 1941. US and Filipino forces under MacArthur fell back to Bataan and "
                      "Corregidor, which held out until April and May 1942."},
    "japan": {"n": "Under Japanese occupation", "short": "Japanese", "col": CRIMSON, "flags": [(MIN, "jp-1870"), (REP43, "ph-1943")],
              "years": "1942–1945",
              "note": "Japan occupied the islands from 1942 and in October 1943 set up a Philippine Republic under José P. "
                      "Laurel. Guerrillas fought on and held much of the countryside. Around 500,000 Filipinos died during "
                      "the occupation.",
              "flagNote": "Japan's flag until October 1943, when the Japanese-sponsored republic raised the Philippine flag "
                          "again, with the lighter blue and red of 1898."},
    "rp": {"n": "The Republic of the Philippines", "short": "Philippines", "col": NAVY, "flags": [(MIN, "ph-1936")],
           "years": "since 1946", "cap": "Manila",
           "note": "Independent since 4 July 1946, when the US recognised the Republic in the Treaty of Manila. Manuel Roxas "
                   "was its first president."},
}

# ----- the lands: Natural Earth's provinces (admin 1; cities are units of their own there) -----
METRO = ["Manila", "Caloocan", "Las Pinas", "Makati", "Malabon", "Mandaluyong City", "Marikina", "Muntinlupa", "Navotas",
         "Paranaque", "Pasay", "Pasig", "Pateros", "Quezon City", "San Juan", "Taguig", "Valenzuela"]
LANDS = {  # key: provinces (in this order: each takes only land the ones before it haven't)
    "manila": METRO,
    "tagalog": ["Bulacan", "Pampanga", "Angeles", "Tarlac", "Cavite", "Rizal"],
    "tagalog2": ["Laguna", "Batangas", "Nueva Ecija"],
    "bataan": ["Bataan"],
    "zambales": ["Zambales", "Olongapo"],
    "tayabas": ["Quezon", "Lucena", "Camarines Norte", "Camarines Sur", "Naga"],
    "pangasinan": ["Pangasinan", "Dagupan", "La Union", "Ilocos Sur"],
    "albay": ["Albay", "Sorsogon", "Catanduanes"],
    "north": ["Ilocos Norte", "Abra", "Cagayan", "Isabela", "Santiago", "Nueva Vizcaya", "Quirino", "Aurora"],
    "cord": ["Benguet", "Baguio", "Mountain Province", "Ifugao", "Kalinga", "Apayao"],
    "mindoro": ["Mindoro Occidental", "Mindoro Oriental", "Marinduque"],
    "panay": ["Aklan", "Antique", "Capiz", "Iloilo", "Guimaras", "Romblon"],
    "negros": ["Negros Occidental", "Negros Oriental", "Bacolod"],
    "cebu": ["Cebu", "Lapu-Lapu", "Mandaue"],
    "isles": ["Bohol", "Siquijor", "Masbate"],
    "samarleyte": ["Samar", "Eastern Samar", "Northern Samar", "Leyte", "Southern Leyte", "Biliran", "Ormoc", "Tacloban"],
    "palawan": ["Palawan", "Puerto Princesa"],
    "caraga": ["Surigao del Norte", "Surigao del Sur", "Agusan del Norte", "Agusan del Sur", "Butuan", "Davao Oriental"],
    "misamis": ["Misamis Oriental", "Cagayan de Oro", "Misamis Occidental", "Zamboanga del Norte", "Camiguin"],
    "bukidnon": ["Bukidnon"],
    "davao": ["Davao", "Davao del Sur", "Davao del Norte", "Compostela Valley"],
    "zambo": ["Zamboanga"],
    "cotabato": ["Maguindanao", "Cotabato", "Sultan Kudarat"],
    "lanao": ["Lanao del Norte", "Iligan", "Lanao del Sur"],
    "moro": ["South Cotabato", "General Santos", "Sarangani", "Zamboanga del Sur", "Zamboanga Sibugay"],
    "sulu": ["Sulu", "Tawi-Tawi"],
    "basilan": ["Basilan"],
}
BIG, SMALLEST = 0.01, 0.001  # (square degrees: islands under about 120 km² have no outline; under about 12 km², no piece)


def _split(whole, groups):
    """{key: shape} of `whole` cut along `groups` (shapes that roughly cover it, in order: each takes only what the ones
    before it left, so no two overlap); the slivers left over go to the piece each touches most (bits that touch none,
    the islands of no group, are dropped)."""
    out, taken = {}, shapely.Polygon()
    for k, g in groups.items():
        out[k] = tlkit.polygonal(whole.intersection(g).difference(taken))
        taken = tlkit.union(taken, out[k])
    left = tlkit.polygonal(whole.difference(taken))
    for bit in getattr(left, "geoms", [left]):
        if bit.is_empty or bit.area < 1e-7:
            continue
        touch = {k: out[k].intersection(bit.buffer(0.02)).area for k in out}
        k = max(touch, key=touch.get)
        if touch[k] > 0:
            out[k] = tlkit.union(out[k], bit)
    return out


def _by_size(g):
    """(g's islands of BIG or more, with its parts of the bigger islands; its islands between SMALLEST and BIG)."""
    parts = [p for p in getattr(g, "geoms", [g]) if not p.is_empty]
    big = [p for p in parts if p.area >= BIG]
    small = [p for p in parts if SMALLEST <= p.area < BIG]
    return tlkit.union(big) if big else shapely.Polygon(), tlkit.union(small) if small else shapely.Polygon()


@functools.cache
def lands():
    """{key: (its land, its small islands)}, at the provinces' 1:10m coast (the world map's own at the story's zooms)."""
    ph = tlkit.admin1("PHL", tlkit.admin1_names("PHL"), grow=0)
    ph = tlkit.union([shapely.Polygon(p.exterior) for p in getattr(ph, "geoms", [ph])])  # (no slits between provinces)
    ph = tlkit.polygonal(ph.difference(tlkit.lakes10(116, 4, 127, 21)))
    L = _split(ph, {k: tlkit.admin1("PHL", names) for k, names in LANDS.items()})
    north_pal = tlkit.polity(1357, 1629)  # (Cliopatria's Spanish Empire in 1629: northern Palawan)
    pal = L.pop("palawan")
    L["pal_n"] = tlkit.polygonal(pal.intersection(north_pal))
    L["pal_s"] = tlkit.polygonal(pal.difference(north_pal))
    return {k: _by_size(g) for k, g in L.items()}


# ----- what each land was, year by year: (from, to, holder) -----
def _merged(held):
    """held with neighbouring spans of one holder joined."""
    out = []
    for a, b, k in held:
        if out and out[-1][2] == k and out[-1][1] == a:
            out[-1] = (out[-1][0], b, k)
        else:
            out.append((a, b, k))
    return out


def _after_spain(rev, retaken, war=True):
    """From the revolution of 1898 to independence: the revolutionaries' from `rev`, fought over (or, war=False,
    American) from the war's start, American, the Commonwealth, Japan's invasion and occupation until `retaken`."""
    return [*([(rev, WAR99, "rev98")] if rev else []), (WAR99, END02, "war99" if war else "us"), (END02, COMMON35, "us"),
            (COMMON35, INVADE41, "commonwealth"), (INVADE41, BATAAN42, "war41"), (BATAAN42, retaken, "japan"),
            (retaken, INDEP46, "commonwealth"), (INDEP46, None, "rp")]


def _south(retaken=SURR45):
    """Mindanao and Sulu from the war's start: under US control, gradually, until 1913, then as the rest."""
    return [(WAR99, MORO13, "us_south"), (MORO13, COMMON35, "us"), (COMMON35, INVADE41, "commonwealth"),
            (INVADE41, BATAAN42, "war41"), (BATAAN42, retaken, "japan"), (retaken, INDEP46, "commonwealth"),
            (INDEP46, None, "rp")]


def _eight(spain):
    """The eight provinces of 1896: Spanish from `spain`, in revolt 1896–1897, the revolutionaries' from late May 1898."""
    return [(MIN, spain, "free"), (spain, KKK96, "spain"), (KKK96, TRUCE97, "revolt96"), (TRUCE97, REVOLT98, "spain"),
            *_after_spain(REVOLT98, MANILA45)]


def _luzon(spain, rev, retaken):
    """Not under Spain until `spain`, Spanish until the revolutionaries' `rev`, then as _after_spain."""
    return [(MIN, spain, "free"), (spain, rev, "spain"), *_after_spain(rev, retaken)]


HISTORY = [  # key, name, held
    # ---- Luzon
    ("manila", "Manila",
     [(MIN, MANILA71, "free"), (MANILA71, BRIT62, "spain"), (BRIT62, BRIT64, "britain"), (BRIT64, MANILA98, "spain"),
      (MANILA98, COMMON35, "us"), (COMMON35, INVADE41, "commonwealth"), (INVADE41, OPEN42, "war41"),
      (OPEN42, MANILA45, "japan"), (MANILA45, INDEP46, "commonwealth"), (INDEP46, None, "rp")]),
    ("tagalog", "Bulacan, Pampanga, Tarlac, Cavite and Rizal", _eight(MANILA71)),
    ("tagalog2", "Laguna, Batangas and Nueva Ecija", _eight(CLIO79)),
    ("bataan", "Bataan", _luzon(MANILA71, REVOLT98, MANILA45)),
    ("zambales", "Zambales", _luzon(MANILA71, LUZON98, MANILA45)),
    ("tayabas", "Tayabas (Quezon) and the Camarines", _luzon(CLIO79, REVOLT98, LATER45)),
    ("pangasinan", "Pangasinan, La Union and Ilocos Sur", _luzon(CLIO79, LUZON98, MANILA45)),
    ("albay", "Albay, Sorsogon and Catanduanes", _luzon(CLIO79, LUZON98, LATER45)),
    ("north", "Northern Luzon: the Ilocos coast and the Cagayan valley", _luzon(CLIO88, LUZON98, YAMASHITA45)),
    ("cord", "The Cordillera", [(MIN, MONTANOSA46, "free"), (MONTANOSA46, WAR99, "partsp"), *_after_spain(None, YAMASHITA45)]),
    # ---- the Visayas, Mindoro and Palawan
    ("mindoro", "Mindoro and Marinduque", _luzon(MANILA71, LUZON98, MINDORO44)),
    ("panay", "Panay, Guimaras and Romblon", _luzon(PANAY69, VISAYAS98, LATER45)),
    ("negros", "Negros", [(MIN, MANILA71, "free"), (MANILA71, NEGROS98, "spain"), *_after_spain(NEGROS98, LATER45, war=False)]),
    ("cebu", "Cebu", _luzon(CEBU65, VISAYAS98, LATER45)),
    ("isles", "Bohol, Siquijor and Masbate", _luzon(MANILA71, VISAYAS98, LATER45)),
    ("samarleyte", "Samar, Leyte and Biliran", _luzon(LOWLANDS, VISAYAS98, LEYTE44)),
    ("pal_n", "Northern Palawan and the Calamianes",
     [(MIN, PALAWAN29, "moro"), (PALAWAN29, WAR99, "spain"), *_after_spain(None, LATER45, war=False)]),
    ("pal_s", "Southern Palawan",
     [(MIN, PALAWAN49, "moro"), (PALAWAN49, WAR99, "spain"), *_after_spain(None, LATER45, war=False)]),
    # ---- Mindanao and Sulu
    ("caraga", "Caraga (Mindanao's north-east)", [(MIN, CARAGA22, "free"), (CARAGA22, WAR99, "spain"), *_south()]),
    ("misamis", "Misamis and Dapitan (Mindanao's north coast)", [(MIN, ZAMBO35, "free"), (ZAMBO35, WAR99, "spain"), *_south()]),
    ("bukidnon", "Bukidnon", [(MIN, BUKIDNON50, "free"), (BUKIDNON50, WAR99, "spain"), *_south()]),
    ("davao", "The Davao Gulf", [(MIN, DAVAO48, "moro"), (DAVAO48, WAR99, "spain"), *_south()]),
    ("zambo", "Zamboanga",
     [(MIN, ZAMBO35, "moro"), (ZAMBO35, ZAMBO63, "spain"), (ZAMBO63, ZAMBO18, "moro"), (ZAMBO18, WAR99, "spain"), *_south()]),
    ("cotabato", "The Cotabato basin (Maguindanao)", [(MIN, COTABATO61, "moro"), (COTABATO61, WAR99, "partsp"), *_south()]),
    ("lanao", "Lanao", [(MIN, LANAO95, "moro"), (LANAO95, WAR99, "partsp"), *_south()]),
    ("moro", "Mindanao's south and the south-west of the Zamboanga peninsula", [(MIN, WAR99, "moro"), *_south()]),
    ("sulu", "The Sulu islands (Jolo and Tawi-Tawi)", [(MIN, SULU78, "moro"), (SULU78, WAR99, "partsp"), *_south()]),
    ("basilan", "Basilan", [(MIN, BASILAN26, "moro"), (BASILAN26, WAR99, "spain"), *_south()]),
]
SMALL = {"manila": dict(tol=0.005, nd=3), "zambo": dict(tol=0.005, nd=3)}  # (pieces drawn close up)


def pieces():
    L = lands()
    out = []
    for key, name, held in HISTORY:
        held = _merged(held)
        land, isles = L[key]
        out.append(P(key, name, land, held, **SMALL.get(key, {})))
        if not isles.is_empty:
            of = name[0].lower() + name[1:] if name.startswith("The ") else name
            out.append(PI(f"{key}-isl", f"Small islands of {of}", isles, held))
    return out


# the cameras: tlkit.view fits a box (w, s, e, n) above the caption
V = tlkit.view
V_PH = V(116.9, 4.6, 126.7, 19.2)  # the whole country
V_LUZON = V(119.4, 12.3, 124.6, 18.8)  # Luzon
V_CENTRAL = V(119.6, 13.2, 122.6, 16.6)  # central Luzon
V_MANILA = V(119.9, 13.5, 122.1, 15.9)  # Manila and the provinces around it
V_SOUTH = V(119.6, 4.8, 126.8, 11.4)  # the Visayas, Mindanao and Sulu
S = lambda y, t, v, m=(), **k: {"y": y, "t": t, "v": list(v), "m": [list(x) for x in m], **k}
MANILA, CEBU, KAWIT, MALOLOS = (120.98, 14.6), (123.89, 10.31), (120.9, 14.44), (120.81, 14.84)
ZAMBOANGA, JOLO, DAVAO, COTABATO = (122.08, 6.91), (121.0, 6.05), (125.61, 7.07), (124.25, 7.22)
STOPS = [
    S(CEBU65, "Sailing from New Spain (Mexico), Miguel López de Legazpi lands at Cebu (27 April 1565) and founds Spain's "
              "first settlement in the islands, which are named after King Philip II.",
      V_PH, [("city", *CEBU, "Cebu")]),
    S(MANILA71, "After defeating Rajah Sulayman, Legazpi founds Spanish Manila (24 June 1571), the capital of Spain's East "
                "Indies, which are ruled from Mexico City.",
      V_PH, [("capital", *MANILA, "Manila"), ("city", *CEBU, "Cebu")]),
    S(LOWLANDS, "Within 30 years Spain rules the lowlands of Luzon and the Visayas. Every year galleons sail between Manila "
                "and Acapulco, a trade that lasts until 1815.",
      V_PH, [("capital", *MANILA, "Manila"), ("ship", 124.3, 15.2, "To Acapulco")]),
    S(ZAMBO35, "Spain builds a fort at Zamboanga (1635; abandoned 1663–1718) in its long wars with the Muslim sultanates "
               "of Mindanao and Sulu, whose raiders seize captives on Spanish-ruled coasts.",
      V_SOUTH, [("city", *ZAMBOANGA, "Zamboanga"), ("label", 121.0, 5.75, "Sulu"), ("label", 124.9, 6.4, "Maguindanao")]),
    S(BRIT62, "In the Seven Years' War, Britain takes Manila (6 October 1762). Simón de Anda's mostly Filipino troops keep it "
              "to Manila and Cavite, and it leaves in 1764.",
      V_MANILA, [("battle", *MANILA, "Manila")]),
    S(GOMBURZA, "Ruled from Madrid since 1821, Spain executes three Filipino priests, Gomez, Burgos and Zamora, after a "
                "mutiny at Cavite (17 February 1872), stirring Filipino nationalism.",
      V_MANILA, [("capital", *MANILA, "Manila")]),
    S(SULU78, "Spain pushes south: it founds Davao (1848), takes Cotabato (1861) and Jolo (1876), and the Sultan of Sulu "
              "submits (22 July 1878). Lake Lanao stays free until the 1890s.",
      V_SOUTH, [("city", *DAVAO, "Davao"), ("city", *COTABATO, "Cotabato"), ("battle", *JOLO, "Jolo"),
                ("label", 124.25, 7.9, "Lake Lanao")]),
    S(KKK96, "The Katipunan, a secret society, rises against Spain (August 1896), and eight provinces are put under martial "
             "law. Spain executes the writer José Rizal on 30 December.",
      V_LUZON, [("capital", *MANILA, "Manila")]),
    S(INDEP98, "The US destroys Spain's fleet in Manila Bay (1 May 1898). Back from exile, Emilio Aguinaldo declares "
               "independence at Kawit (12 June); his forces take most of the countryside.",
      V_LUZON, [("star", *KAWIT, "Kawit")]),
    S(ILOILO98, "US troops take Manila (13 August). In the Treaty of Paris (10 December) Spain cedes the islands to the US for "
                "$20 million. At the year's end it leaves Iloilo, its last capital, to the revolutionaries.",
      V_PH, [("capital", *MANILA, "Manila"), ("city", 122.56, 10.72, "Iloilo")]),
    S(WAR99, "The Philippine Republic is inaugurated at Malolos (23 January 1899), but the US doesn't recognise it, and war "
             "breaks out at Manila on 4 February.",
      V_CENTRAL, [("capital", *MALOLOS, "Malolos"), ("battle", *MANILA, "Manila")]),
    S(END02, "Aguinaldo is captured (1901), and the US declares the war over (4 July 1902): over 20,000 Filipino and 4,200 "
             "American soldiers died, and 200,000 to 250,000 civilians, mostly of famine and disease.",
      V_PH, [("capital", *MANILA, "Manila")]),
    S(COMMON35, "The Commonwealth of the Philippines, under President Manuel L. Quezon, begins ten years of self-rule (15 "
                "November 1935), with independence set for 4 July 1946.",
      V_PH, [("capital", *MANILA, "Manila")]),
    S(INVADE41, "Japan attacks the Philippines on 8 December 1941, hours after Pearl Harbor, and lands troops in northern "
                "Luzon two days later.",
      V_PH, [("battle", *MANILA, "Manila")]),
    S(BATAAN42, "US and Filipino troops on Bataan surrender (9 April 1942). On the Death March that follows, 5,000 to 18,000 "
                "Filipino and 500 to 650 American prisoners die. Corregidor falls on 6 May.",
      V_MANILA, [("whiteflag", 120.45, 14.6, "Bataan"), ("battle", 120.57, 14.38, "Corregidor")]),
    S(REP43, "Japan sets up a Philippine Republic under José P. Laurel (14 October 1943). The Commonwealth's government is "
             "in exile in the US, and guerrillas hold much of the countryside.",
      V_PH, [("capital", *MANILA, "Manila")]),
    S(LEYTE44, "US and Filipino forces land on Leyte (20 October 1944). The Battle of Leyte Gulf (23–26 October) is the "
               "largest naval battle of the Second World War.",
      V_PH, [("battle", 125.6, 10.9, "Leyte Gulf")]),
    S(MANILA45, "Manila is retaken after a month of fighting (3 February – 3 March 1945) that kills at least 100,000 "
                "civilians, many murdered by Japanese troops and others by US shelling.",
      V_PH, [("battle", *MANILA, "Manila")]),
    S(INDEP46, "The US recognises the independent Republic of the Philippines (4 July 1946). 500,000 to over a million "
               "Filipinos had died in the Second World War.",
      V_PH, [("capital", *MANILA, "Manila")]),
]
