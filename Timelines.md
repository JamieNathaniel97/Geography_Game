# Timelines – catalogue

Every country timeline and empire story planned for Gaia Quest, written 2026-12-18 when the user asked for "as many
country and empire timelines as possible". The overnight queue that builds them is [jobs/OVERNIGHT6.md](jobs/OVERNIGHT6.md).
The empire cards (43) and the time machine are already built (see [Empires_and_wars.md](Empires_and_wars.md)).

**Already in the app:** the US statehood timeline (1787–1959), Australia (to 1915), Brazil (to 1988), and Russia (land
held over time, to 2023). They are special cases in `js/app.js` (`TL_MAX`, `tlKind`, `setRuTimeline`).

## The three kinds

| Kind | What it shows | Where | Built from |
| --- | --- | --- | --- |
| **A. Parts** | the country's own parts appearing, joining, splitting or merging year by year (like the US statehood timeline). Land not yet formed is the sand colour. | the country's own map, Learning mode | the map's parts, plus hand-checked dates; parts that no longer exist (Nigeria's 1967 states, India's 1950 states) as unions of today's parts where they match, or simple hand-drawn shapes with an "approximate" note |
| **B. Land held** | which land the country (or its earlier states) held in each year, drawn on the world map zoomed around it (like Russia's timeline, but able to reach past today's borders) | the world map, a "Timeline" button on the country's Learning card and on its own map | Cliopatria's polities (already in `data/history/`) where they're good enough; otherwise today's parts or countries, or hand-drawn keyframes |
| **C. Story** | a guided animation with Play: the camera moves, the map changes, captions appear at key moments, markers flash (battles from H2, capitals, a white flag, a radiation symbol), about 30–90 s | the time machine (empires and world stories) or a country map (country stories) | keyframes: year, camera view, caption, which polities or parts are highlighted, markers |

A country can have more than one kind. Germany has A (the Länder 1945–1990) and C (unification, the Nazi era, the
division and reunification).

## Shared rules

- **Facts:** checked against at least one source (Wikipedia, Wikidata, Britannica). Uncertain items get `"check": true`
  and go in the review. Plain words. Captions are at most about 12 words. Death tolls are given as ranges with their
  source.
- **Disputed land** follows the app's dispute rules: dotted outlines and grey where the app already greys it,
  controller-with-asterisk wording, and no side taken in the captions. This applies to Crimea and occupied Ukraine
  2014– and 2022–, Kashmir, Western Sahara, Northern Cyprus, Palestine, Israel's borders, Taiwan, Kosovo, Somaliland,
  Abkhazia and South Ossetia, Transnistria, Nagorno-Karabakh to 2023, and the Kuril Islands. Each of these timelines
  goes on the review list for the user's check.
- **Historical flags and symbols, for accuracy (the user, 2026-12-18):** each polity shows the flag and emblem it
  actually used at that year. That includes Nazi Germany's swastika flag, the Imperial Japanese rising-sun war flag,
  the Soviet hammer and sickle, the Confederate flag, apartheid South Africa's flag and colonial flags. Flags go on the
  polity's card, in the story's legend, and beside the caption when a polity first appears. They are dated
  ("1935–1945") and always shown in context: never as decoration, and never on the splash, the icon or a menu. If a
  polity changed flags (Germany 1871 / 1919 / 1933 / 1935 / 1949), use the one in use at the slider's year. Files come
  from Wikimedia Commons (most historical flags are public domain). Check each licence (rule 3) and pace the downloads.
  Map markers come from a small set: battle swords, a capital dot, a white flag, a radiation symbol (Hiroshima and
  Nagasaki, as the user decided), a treaty scroll, a crown and a ship.
- **Colours:** each empire keeps one colour through its whole life, as in the time machine. On a country's own
  timeline, the country is its usual colour and everything else is muted.
- **Size:** one timeline or story is under about 300 KB packed. Shapes are reused from existing files wherever
  possible. Nothing goes in the precache: files load on demand and are cached once seen.

---

## A/B/C. Country timelines (by priority)

Priority 1 = already decided by the user. Priority 2 = clear, well-known border stories. Priority 3 = good but smaller
or harder. **Shelved before** = the user shelved or wanted to discuss it in 2026-11; built at the end and flagged.

### Priority 1 (decided 2026-11-18)

| Map | Kind | Span | Stops |
| --- | --- | --- | --- |
| **Germany** (de) | C + A | 1815–1990 | German Confederation 1815; Zollverein; Prussia's wars 1864/1866; German Empire 1871. Zoom out: Treaty of Versailles 1919; Saar; Rhineland 1936; Anschluss and Sudetenland 1938; 1939–42 expansion; collapse 1945. Four occupation zones; **East red, West blue** 1949; Berlin; Saarland 1957; the Wall 1961/1989; reunification 3 Oct 1990. A: the Länder 1946–1952 (Baden-Württemberg 1952) and the five new Länder 1990. |
| **Japan** (jp) | C | 1868–1990 | Meiji 1868; Hokkaido; Ryukyu 1879; Taiwan 1895; Karafuto 1905; Korea 1910; Manchukuo 1932; war in China 1937; greatest extent 1942. Collapse; **radiation symbol** on Hiroshima (6 Aug) and Nagasaki (9 Aug 1945); **white flag**, surrender 2 Sep 1945. Occupation; Ogasawara 1968, Okinawa 1972 returned; the **tech-boom** era as captions (Shinkansen 1964, Walkman 1979...). |
| **Mexico** (mx) | A + B | 1821–1974 | Independence 1821; the First Mexican Empire to Central America 1822–23; Texas 1836; the US war 1846–48 (Mexican Cession); Gadsden 1853. States forming through to Baja California Sur and Quintana Roo in 1974 (as decided in Mexico's plan). |

### Priority 2

| Map | Kind | Span | Stops |
| --- | --- | --- | --- |
| **Canada** (ca) | A | 1867–1999 | Confederation of 4 provinces; Manitoba 1870; BC 1871; PEI 1873; NWT changes; Yukon 1898; Alberta and Saskatchewan 1905; boundary extensions 1912; Newfoundland 1949; Nunavut 1999. |
| **India** (in) | A | 1947–2020 | Partition 1947; princely states joining 1947–50; 1950 states (Part A/B/C/D); reorganisation 1956; Bombay split 1960; Nagaland 1963; Punjab/Haryana 1966; NE states 1972; Sikkim 1975; Goa 1987; three new states 2000; Telangana 2014; J&K to UTs 2019; DNH+DD merge 2020. |
| **Nigeria** (ng) | A | 1914–1996 | Amalgamation 1914; independence 1960 (3 regions); Mid-West 1963; 12 states 1967 (Biafra 1967–70 as a dotted story overlay); 19 in 1976; 21 in 1987; 30 in 1991; 36 in 1996; Abuja the capital 1991. |
| **United Kingdom & Ireland** (uk) | C + A | 1536–1999 | Wales 1536/1543; Union of the Crowns 1603; Great Britain 1707; UK of GB and Ireland 1801; Irish Free State 1922 and Northern Ireland; Éire 1937, Republic 1949. A: devolution 1999 as captions. |
| **Italy** (it) | C | 1815–1954 | **(shelved before)** Italian states 1815; Lombardy 1859; central Italy and the Two Sicilies 1860; Kingdom of Italy 1861; Venetia 1866; Rome 1870; Trentino, South Tyrol and Trieste 1919; Fiume 1924; losses 1947; Trieste 1954. |
| **Spain** (es) | C + A | 711–1983 | **(to discuss before)** Umayyad conquest 711; the **Reconquista** step by step (Toledo 1085, Las Navas 1212, Córdoba 1236, Seville 1248, Granada 1492); Navarre 1512. A: the autonomous communities 1979–83. |
| **Poland** (pl) | C | 966–1945 | Mieszko 966; Poland–Lithuania 1569; **partitions** 1772, 1793, 1795; Duchy of Warsaw 1807; Congress Poland 1815; rebirth 1918–22; 1939 division; borders moved west 1945. |
| **Greece** (gr) | B | 1832–1947 | 1832 kingdom; Ionian Islands 1864; Thessaly 1881; Crete, Macedonia, Epirus 1913; Western Thrace 1920; Smyrna 1919–22 (lost); Dodecanese 1947. |
| **Turkey** (tr) | C | 1912–1939 | Balkan Wars; WWI; Sèvres 1920 (never applied); war of independence; Lausanne 1923; republic 1923; Hatay 1939. |
| **Saudi Arabia** (sa) | B | 1902–1934 | Riyadh 1902; al-Hasa 1913; Ha'il 1921; Hejaz 1925; kingdom 1932; Asir/Jazan 1934. |
| **Argentina** (ar) | A | 1810–1991 | **(to discuss before)** May Revolution; provinces; Buenos Aires rejoins 1861; Conquest of the Desert 1878–85; national territories becoming provinces 1951–55; Tierra del Fuego 1990–91. Falklands/Malvinas = dispute rules. |
| **Chile** (cl) | B | 1818–1929 | independence; Magallanes 1843; Araucanía 1861–83; War of the Pacific 1879–84 (Antofagasta, Tarapacá); Tacna returned 1929. |
| **Bolivia** (bo) | B | 1825–1938 | independence; Litoral lost 1884; Acre 1903; Chaco 1935–38. |
| **China** (cn) | C + A | 1644–1999 | Qing; Taiwan 1683; Xinjiang 1759; Hong Kong 1842/1898; Republic 1912; Outer Mongolia 1911/1921/1945; PRC 1949; Tibet 1950–51; Hainan 1988; Hong Kong 1997; Macau 1999; Chongqing 1997. Taiwan = dispute rules. |
| **South Africa** (za) | C + A | 1652–1994 | Cape 1652; British Cape 1806; Natal; Boer republics; Union 1910; homelands 1976–81 (plain, factual); 9 provinces 1994. |
| **Pakistan & Bangladesh** (pk, bd) | C | 1947–2018 | Partition 1947 (two wings); One Unit 1955–70; 1971 Bangladesh; FATA merged 2018. Kashmir = dispute rules. |
| **Yugoslavia → today** (rs, hr, ba, si, mk, me, xk) | C | 1918–2008 | Kingdom of SCS 1918; Yugoslavia 1929; SFRY; independence 1991–92; FRY; Montenegro 2006; Kosovo 2008 (dispute rules). Played on each of these maps. |
| **USSR → 15 states** (ru and the 14 others) | C | 1922–1991 | the 1922 union; SSRs formed and changed 1924–40; the Baltic states 1940; independence 1990–91. |
| **Netherlands** (nl) | A | 1815–1986 | the United Kingdom of the Netherlands, Belgium 1830/1839, Luxembourg 1890; land reclaimed (Wieringermeer 1930, Noordoostpolder 1942, Flevoland 1957–68, the province 1986). |
| **Switzerland** (ch) | A | 1291–1979 | the three founding cantons 1291; 8 by 1353; 13 by 1513; the Helvetic Republic; 1815 cantons (Geneva, Valais, Neuchâtel); Jura 1979. |
| **Malaysia & Singapore** (my, sg) | A | 1948–1965 | Federation of Malaya 1948/1957; Malaysia 1963 (Sabah, Sarawak, Singapore); Singapore leaves 1965. |
| **Indonesia** (id) | A + B | 1945–2022 | independence; Dutch handover 1949; West New Guinea 1963/1969; East Timor 1975–99 (dispute rules); province splits up to 38 (2022). |
| **Korea** (kr, kp) | C | 1910–1953 | Japanese rule 1910; division at the 38th parallel 1945; the war's fronts 1950–53 (four keyframes); the 1953 line. |
| **Vietnam** (vn) | C | 1858–1976 | French conquest 1858–87; Indochina; division 1954; reunification 1976. |
| **Austria / Hungary** (at, hu) | C | 1867–1955 | Austria-Hungary 1867; Bosnia 1908; Trianon and Saint-Germain 1919–20; Anschluss 1938; occupation zones 1945–55. |
| **Ethiopia & Eritrea** (et, er) | A + C | 1889–2023 | Menelik's expansion; Italian occupation 1936–41; federation 1952; annexation 1962; Eritrea 1993; regions 1995; Sidama 2020; South West 2021; 2023 splits. |
| **Sudan & South Sudan** (sd, ss) | C | 1899–2011 | Anglo-Egyptian Sudan 1899; independence 1956; South Sudan 2011; Abyei (dispute). |
| **Yemen** (ye) | C | 1918–1990 | North Yemen 1918; Aden and the protectorates; South Yemen 1967; unification 1990. |
| **UAE** (ae) | A | 1971–1972 | six emirates 2 Dec 1971; Ras Al Khaimah 1972. |
| **Philippines** (ph) | C + A | 1565–2019 | Spanish rule; US rule 1898; Commonwealth 1935; independence 1946; regions created up to BARMM 2019. |
| **Thailand** (th) | B | 1867–1909 | Siam's losses to France and Britain (Cambodia 1867/1907, Laos 1893/1904, the Malay states 1909). |
| **Iran** (ir) | B + A | 1501–2004 | Safavid core; Qajar losses to Russia 1813/1828; Herat 1857; provinces to the 2004 Khorasan split. |
| **Morocco** (ma) | C | 1912–1979 | French and Spanish protectorates 1912; Tangier zone; independence 1956; Tarfaya 1958; Ifni 1969; Western Sahara 1975/79 (dispute rules, two shades as on the map). |
| **Egypt** (eg) | C | 1882–1982 | British occupation 1882; independence 1922; republic 1953; United Arab Republic 1958–61; Sinai 1967–82. |
| **Colombia & Panama** (co, pa) | C | 1819–1903 | Gran Colombia 1819–31; New Granada; Panama leaves 1903. |
| **Peru** (pe) | B | 1821–1942 | independence; War of the Pacific; Tacna 1929; the 1942 Ecuador border. |
| **Paraguay** (py) | B | 1811–1938 | independence; the Paraguayan War losses 1870; the Chaco gained 1938. |

### Priority 3

| Map | Kind | Span | Stops |
| --- | --- | --- | --- |
| **France** (fr) | B + C | 1789–1947 | **(shelved before)** revolutionary France; Napoleon's empire at its height 1812; 1815; Savoy and Nice 1860; Alsace-Lorraine 1871/1918/1940/1945; Tende and La Brigue 1947. |
| **Denmark** (dk) | B | 1658–1920 | Skåne lost 1658; Norway lost 1814; Schleswig-Holstein 1864; North Schleswig 1920; Iceland 1918/1944. |
| **Sweden & Norway** (se, no) | B | 1611–1905 | Swedish Empire peak 1658; Finland lost 1809; union with Norway 1814–1905. |
| **Finland** (fi) | B | 1809–1947 | Grand Duchy 1809; independence 1917; Petsamo 1920; Karelia and Salla lost 1940/44. |
| **Baltic states** (ee, lv, lt) | C | 1918–1991 | independence 1918; Vilnius 1920/1939; 1940; 1991. |
| **Romania** (ro) | B | 1859–1947 | Wallachia and Moldavia united 1859; Dobruja 1878; Greater Romania 1918; 1940 losses; 1947. |
| **Bulgaria** (bg) | B | 1878–1940 | San Stefano vs Berlin 1878; Eastern Rumelia 1885; Balkan Wars; Southern Dobruja 1940. |
| **Serbia** (rs) | B | 1804–1913 | uprisings; principality; 1878; 1913. |
| **Czechia & Slovakia** (cz, sk) | C | 1918–1993 | Czechoslovakia 1918; Munich 1938; 1939; 1945; split 1993. |
| **Ukraine** (ua) | C | 1917–2022 | the 1917–21 republics; SSR 1922; west 1939; Crimea 1954; independence 1991; 2014 and 2022 (dispute rules, ongoing, "as of" date). |
| **Belgium & Luxembourg** (be, lu) | C | 1830–1925 | independence 1830/1839; Luxembourg 1839/1890; Eupen-Malmedy 1920. |
| **Ireland** (ie) | C | 1801–1949 | the Union; 1922; 1937; 1949. |
| **Kenya** (ke) | A | 1963–2013 | provinces; the 47 counties 2013. |
| **Tanzania** (tz) | C | 1885–1964 | German East Africa; Tanganyika 1961; Zanzibar 1963; union 1964. |
| **Cameroon** (cm) | C | 1884–1961 | Kamerun; British and French Cameroons; 1960–61 (Southern Cameroons joins, Northern goes to Nigeria). |
| **Somalia** (so) | C | 1960–1991 | union of British and Italian Somaliland 1960; Somaliland 1991 (dispute rules). |
| **Libya** (ly) | C | 1911–1951 | Italian conquest 1911; Tripolitania, Cyrenaica and Fezzan; independence 1951. |
| **Algeria / Tunisia** (dz, tn) | C | 1830–1962 | French conquest from 1830; Tunisian protectorate 1881; independence 1956/1962. |
| **DR Congo** (cd) | C + A | 1885–2015 | Congo Free State 1885; Belgian Congo 1908; independence 1960; Katanga 1960–63; provinces 2015 (26). |
| **Myanmar** (mm) | B | 1824–1948 | the three Anglo-Burmese wars; part of British India; 1937; independence 1948. |
| **Afghanistan** (af) | B | 1747–1919 | Durrani Empire; Durand Line 1893; independence 1919. |
| **Mongolia** (mn) | C | 1911–1945 | Bogd Khanate 1911; 1921; Tuva 1944; recognised 1945. |
| **Central Asia** (kz, uz, tm, kg, tj) | C | 1924–1936 | the national delimitation; ASSRs becoming SSRs. |
| **Caucasus** (ge, am, az) | C | 1918–2023 | the 1918 republics; Transcaucasian SFSR 1922–36; 1991; Karabakh to 2023 (dispute rules). |
| **Israel & Palestine** (il, ps) | C | 1917–2005 | Mandate 1920; UN plan 1947 (not applied); 1949 lines; 1967; Sinai returned 1982; Gaza withdrawal 2005. Strict dispute rules, neutral captions; **user check before release**. |
| **Cyprus** (cy) | C | 1878–1974 | British 1878; independence 1960; 1974 (dispute rules). |
| **New Zealand** (nz) | A | 1841–1876 | colony; provinces 1853–76; abolition 1876. |
| **Venezuela** (ve) | A | 1830–1998 | states and territories becoming states (Amazonas, Delta Amacuro 1991–92; Vargas 1998). |
| **Brazil** (br) | (exists) | | extend back to the captaincies and the Acre 1903 annexation (B). |
| **USA** (us) | (exists) | | extend with B: the Louisiana Purchase, Florida, Texas, the Oregon Treaty, the Mexican Cession, Gadsden, Alaska 1867, Hawaii 1898. |
| **Australia** (au) | (exists) | | add the territories (ACT 1911, NT changes). |

## C. Empire stories (on the time machine)

A "Play its story" button on each empire card. **The 43 empires already in `data/empires.json`** come first, in
this order: Mongols, Rome, British Empire, Alexander, Ottomans, Inca, Aztec, Qing, Spanish, Russian, Mughal,
Achaemenid, Han, Tang, Ming, Umayyad, Abbasid, Byzantine, Holy Roman, Carolingian, Mali, Songhai, Ghana, Maurya,
Gupta, Kushan, Parthia, Sasanian, Seljuk, Timurid, Safavid, Khmer, Srivijaya, Portuguese, French colonial, Empire
of Japan, Ethiopian, Kongo, Benin, Akkadian, New Kingdom Egypt, Neo-Assyrian, Comanchería.

**New empires to add (with a card and a story):**

- **Ancient:** Hittite, Old Babylonian (Hammurabi), Neo-Babylonian, Kush, Carthage, Macedon (Philip II), Seleucid,
  Ptolemaic, Xiongnu, Qin.
- **Late antiquity to the Middle Ages:** Rashidun Caliphate, Göktürk Khaganate, Tibetan Empire, Aksum, Bulgarian
  Empire, Kievan Rus', Fatimid, Ayyubid, Mamluk Sultanate, Almoravid, Almohad, Delhi Sultanate, Chola, Song, Liao,
  Jin (Jurchen), Yuan, Golden Horde, Ilkhanate, Chagatai Khanate, Serbian Empire (Dušan), Angevin Empire, Cnut's North
  Sea Empire, Venetian Republic, Majapahit, Kanem-Bornu, Great Zimbabwe and Mutapa.
- **Early modern:** Vijayanagara, Ayutthaya, Poland–Lithuania, Swedish Empire, Dutch Empire, Maratha, Durrani, Sikh
  Empire, Ashanti, Oyo, Sokoto Caliphate, Zulu kingdom, Joseon, Hawaiian Kingdom.
- **Modern:** Napoleon's French Empire, Austria-Hungary, Prussia and the German Empire, the Italian colonial empire,
  the Belgian colonial empire, Gran Colombia, the Empire of Brazil, the Soviet Union, Nazi Germany (its flag shown
  as described in the shared rules; "occupied" as a lighter shade).
- **Pre-Columbian Americas** (where the data allows): the Maya city-states (as an area story), Tiwanaku and Wari, the
  Toltecs, the Haudenosaunee Confederacy (as an area, with an "approximate" note).

That's about 43 + 70 = **~113 empire stories**.

## C. World stories (on the time machine)

From Empires_and_wars.md, plus new ones:

1. The Scramble for Africa (1880–1914)
2. Decolonisation (1945–1975 and after): each country appears on its independence day
3. The end of the USSR and Yugoslavia (1989–1992)
4. The Cold War map: NATO, the Warsaw Pact and the Non-Aligned Movement by year
5. The Age of Exploration: Zheng He, Columbus, da Gama, Magellan–Elcano and Cook as moving ships
6. The spread of Islam 622–750
7. The spread of Christianity and Buddhism (soft shading)
8. The Black Death 1346–1353
9. The Silk Roads and the spice routes
10. The Atlantic slave trade (numbers from the Trans-Atlantic Slave Trade Database, plainly stated)
11. The independence of the Americas (1776–1825, Cuba 1898)
12. The fall of the Western Roman Empire (376–476)
13. The Viking expansion (793–1066), with Vinland
14. The Crusades (1095–1291)
15. Europe in 1914 vs 1919: the Treaty of Versailles and the new states
16. The partition of India (1947)
17. The Polynesian settlement of the Pacific (approximate dates, with an "approximate" note)
18. The Bantu expansion (approximate, area story)
19. European integration: EEC 1957 to EU 2013, Brexit 2020
20. NATO enlargement (1949–2024)
21. The Arab conquests and the Reconquista seen together (711–1492)
22. The Napoleonic Wars' map (1799–1815)
23. Women's right to vote by country (a "map filling in" story, from Wikipedia's list)
24. Independence days: every country's own independence date, played as one story (the world filling in)
