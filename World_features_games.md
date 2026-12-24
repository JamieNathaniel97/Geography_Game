# World features games – Ideas and plans

Quizzes about the world's physical and human features rather than countries: lakes, rivers, mountains, seas, islands, deserts, landmarks, cities. Each idea has a number (F1, F2 and so on). Started 2026-12-11. **Built:** F1 Lakes (2026-12-11); F4 seas, F5 islands and F6 deserts and regions as Find / Name games (2026-12-12; `tools/build_features_game.py`, sharing the Lakes panel); F4 straits as areas (37 famous, 63 in all) and F2 rivers (2026-12-12; `tools/build_rivers.py`: Natural Earth's 1:10m rivers plus its detailed Europe, North America and Australia sets, about 900 rivers in the game; a tap within 16 px of a river counts, right or wrong, no distance score yet). Not yet: peaks, the rivers' extra quizzes (which river flows through this city, where it ends). **Open questions** are at the end of each idea and in the summary at the bottom.

## Where they go in the menu

A new **"World features"** group in **More games**, next to History and Misc (the airport codes game is there already). Each feature game has the usual setup: region (continents), set (below), Options (timer), and length (10, 20, 50 or Marathon, as in the History games).

## Three game shapes, reused everywhere

Almost every idea below is one of three shapes the app already has, so most of the work is data, not code:

| Shape | How it plays | Already used by |
| --- | --- | --- |
| **Find (shapes)** | a name at the top; tap the shape (a lake, a desert, an island) | game 1 (countries), the country maps |
| **Find (points)** | a name at the top; tap where it is; scored by distance (100 within 25 km, 0 from 12,500 km), Hint halves the score | H1a, H2a, H3a (people, battles, wrecks) |
| **Name** | the feature is highlighted; type the name or pick from 4 choices | game 2, H1b, H2b, H3b |

A fourth, new shape for rivers:

| **Find (lines)** | a river's name; tap anywhere along it. Full marks within a corridor around the line (about 15 px on screen), then the distance formula from the nearest point of the river | new |

Learning mode gets the same features as layers with cards (several are already in Earth mode: seas, ranges, straits, wonders, extremes).

---

## F1: Lakes (asked for by the user)

- **Find the lake** (shapes) and **Name the lake**.
- **Sets:** the **Great Lakes** (Superior, Michigan, Huron, Erie, Ontario), the **African Great Lakes** (Victoria, Tanganyika, Malawi/Nyasa, Albert, Edward, Kivu, Turkana), the **world's 50 largest lakes**, lakes by continent, **deepest lakes** (Baikal, Tanganyika, Caspian...), **salt lakes** (Caspian, Dead Sea, Great Salt Lake, Aral).
- **Small lakes** use the adaptive rings the tiny countries use (Lake Titicaca is big, Loch Ness is not).
- **Later, on the country maps:** the lakes of a country (Finland's, Canada's, Scotland's lochs, the Lake District), like the counties.
- **Learning card:** area, max depth, countries it touches, rivers in and out, a fact ("Baikal holds about 20% of the world's unfrozen fresh water").
- **Shrinking lakes:** the Aral Sea (1960 vs today) and Lake Chad as a before/after toggle on the card.
- **Data:** the world map already draws 111 lakes from Natural Earth 1:50m (`data/lakes.json`, names only). Natural Earth 1:10m lakes (public domain) has about 1,350 with names and rank; enough for every set above. Depth, area and facts are hand-written (a `lakes_facts.py`, like the country facts), positions checked against Wikidata (CC0).
- **Open questions:** Is the Caspian a lake (it's the usual answer in quizzes, and it's in Natural Earth's lakes)? Do reservoirs count (Lake Volta, Lake Kariba, Lake Nasser are huge)?

## F2: Rivers

- **Find the river** (lines) and **Name the river** (the river is drawn bold, the others faint).
- **Sets:** the 30 longest rivers, rivers by continent, **rivers through capitals** (Thames, Seine, Danube, Nile...).
- **Extra quizzes:** "Which river flows through this city?" (a capital is shown: Budapest → Danube), "Where does it end?" (tap the sea, lake or river it flows into), "Which countries does the Danube flow through?" (tap them all, like a Sporcle list: it flows through 10).
- **Data:** Earth mode's `data/earth/rivers.json` has 935 river lines but most have no names. Natural Earth 1:10m rivers and lake centrelines (public domain) are named; join the pieces of each river into one line so a river is one answer.

## F3: Mountains and peaks

- **Peaks** (points): the **Seven Summits**, the **fourteen 8,000 m peaks**, the highest point of each continent, famous peaks (Fuji, Kilimanjaro, Matterhorn, Mont Blanc).
- **Ranges** (shapes): the 45 GMBA ranges already in Earth mode.
- **Highest point of a country:** a country is highlighted, name or tap its highest point (the country cards already have some of these).
- **Data:** peaks from Wikidata (CC0: position, height, first ascent); ranges are in `data/earth/ranges.json`.

## F4: Seas, gulfs, bays and straits

- **Find the sea** (shapes) and **Name the sea**, using Earth mode's 161 seas (`data/earth/seas.json`).
- **Straits and canals** (points): the 37 in `data/earth/straits.json` plus the canals (Suez, Panama, Kiel, Corinth).
- **Sets:** oceans and big seas, the Mediterranean's seas (Adriatic, Aegean, Tyrrhenian, Ligurian...), straits and chokepoints.

## F5: Islands

- **Find the island** (shapes): the **50 largest islands** (Greenland, New Guinea, Borneo, Madagascar...), famous islands (Easter Island, Galápagos, Tristan da Cunha, Svalbard), island groups (Hebrides, Azores, Canaries).
- **Name the island.**
- **Data:** Natural Earth minor and major islands (public domain), names checked by hand.

## F6: Deserts, plateaus, peninsulas and other regions

- **Find** (shapes): deserts (Sahara, Gobi, Atacama, Kalahari, Namib, Arabian, Great Victoria), peninsulas (Iberian, Arabian, Kamchatka, Yucatán), plateaus (Tibetan, Deccan), basins (Amazon, Congo), plains, rainforests.
- **Data:** Natural Earth's "geography regions" polygons (public domain) have deserts, plateaus, peninsulas, ranges and basins, already named.

## F7: Landmarks (asked for by the user)

The biggest one. Famous places built by people, plus the natural wonders already in Earth mode.

- **Find the landmark** (points, distance score, Hint): "Machu Picchu", "Angkor Wat", "Christ the Redeemer".
- **Where is this? (photo game):** a **photo** of the landmark is shown, without its name; the user taps where it is on the map. Scored by distance. Then the name, the place and a fact appear. This is the most fun version, and works for natural wonders too (Uluru, Victoria Falls, Ha Long Bay).
- **Name the landmark:** the photo or the place on the map; type or pick from 4.
- **Sets:**
  - **Seven Wonders of the Ancient World** (only the Great Pyramid still stands; the others at their sites).
  - **New Seven Wonders** (2007) and the 44 natural wonders already in Earth mode.
  - **Famous buildings and monuments** (about 150): Eiffel Tower, Taj Mahal, Colosseum, Sydney Opera House, Burj Khalifa, Great Wall, Petra, Chichen Itza, Hagia Sophia, Forbidden City, Alhambra, Stonehenge, Moai, Great Zimbabwe, Lalibela, Djenné mosque, Borobudur, Potala Palace...
  - **Religious sites**, **bridges**, **statues**, **castles and palaces**, **ancient ruins**, **skyscrapers**.
  - **UNESCO World Heritage Sites** (about 1,200) as an expert set, filterable by country.
- **Country maps:** each country's landmarks appear on its own map (a "landmarks" set per country page), like Vatican City's landmark map.
- **Data:** positions and descriptions from **Wikidata** (CC0, as for the History games). **Photos** from Wikimedia Commons with a free licence, checked file by file, credited under the picture, 480 px WebP, loaded on demand and cached once seen: the same pipeline as the people portraits (`tools/build_people.py --images`). UNESCO's own list is used only for which sites exist (positions from Wikidata).
- **Disputed places:** listed under the country that controls them, with an asterisk and a note on the card (decided 2026-12-12): the Western Wall and the Dome of the Rock show as **Israel\*** ("Jerusalem's Old City is under Israeli control; its status is disputed and most countries do not recognise it as Israeli territory."). Data: `"disputed"` in `data/landmarks.json`.
- **Hand-picked list:** like the people and battles, a `landmarks_extra.py` balances the set across every continent (fame on Wikipedia leans towards Europe).

## F8: Cities

- **Find the city** (points, distance score): the world's 100 biggest cities, capitals (already a game, but on the plain map without borders it's much harder: "expert mode"), cities by country.
- **Higher or lower:** two cities, which has more people?
- **Which is further north?** Two cities, tap the one further north (or south, east, west). Full of surprises: Rome is level with New York, London is further north than Calgary, Reno is west of Los Angeles.
- **Data:** GeoNames cities (CC BY 4.0, already used for UK towns), populations from the latest UN figures for the top 100.

## F9: Shapes and neighbours

- **Silhouettes:** a country's outline alone, no map around it; type or pick the country. Works on the country maps too (Name the county from its shape).
- **Neighbours:** a country is highlighted; tap every country that borders it (Sporcle-style, until all are found).
- **Border chain:** get from France to China by tapping a chain of neighbours, in as few countries as possible. (The border pairs are already computed for the country cards.)
- **Lines on the map:** tap every country the Equator crosses, or the Tropic of Cancer, the Prime Meridian, the Arctic Circle. Landlocked countries; doubly landlocked (Liechtenstein and Uzbekistan).

## F10: Extremes and records

- From Earth mode's 37 extremes: the hottest, coldest, wettest, driest, deepest, highest places. "Tap the driest place on Earth."
- **Rank them:** put 5 lakes, mountains, rivers or countries in order by size (drag to sort).

## F11: Distance and direction

- **How far?** "London to Tokyo": a slider for kilometres, scored by how close.
- **Which way?** Standing in Cairo, which way is Moscow? Tap the compass.

## F12: Daily challenge

- **Five questions a day**, mixed from all the games (a country, a flag, a lake, a landmark photo, a battle), the same five for everyone on the same day (chosen from the date, so it works offline). A streak counter on the stats page. Works for the History games too.

---

## Data summary

| Feature | Source | Licence | Already in the app? |
| --- | --- | --- | --- |
| Lakes | Natural Earth 1:10m lakes | public domain | 111 drawn (names only) |
| Rivers | Natural Earth 1:10m rivers | public domain | 935 lines in Earth mode, mostly unnamed |
| Peaks | Wikidata | CC0 | no |
| Ranges | GMBA | (used already, credited) | 45 in Earth mode |
| Seas, straits | Natural Earth marine areas + own list | public domain | 161 seas, 37 straits in Earth mode |
| Islands, deserts, regions | Natural Earth geography regions + islands | public domain | no |
| Landmarks | Wikidata + Commons photos | CC0 + each photo's free licence | 44 natural wonders in Earth mode |
| Cities | GeoNames | CC BY 4.0 | UK towns only |

## Suggested build order

1. **F1 Lakes** (asked for, data mostly there, reuses Find/Name shapes as they are).
2. **F7 Landmarks**, starting with Find the landmark (reuses the History games' point engine), then the photo game.
3. **F2 Rivers** (the new "lines" tap needs a little new code).
4. F4, F5, F6 (cheap once lakes work: same shape games, Natural Earth data).
5. F9 shapes and neighbours, F8 cities, then the rest.

## Open questions for the user

1. ~~Which first?~~ **Decided 2026-12-11: lakes, then landmarks.**
2. **Is the Caspian a lake?** And do big reservoirs count?
3. **Landmark photos:** are photos wanted (adds maybe 5–10 MB over time, loaded only when seen)?
4. **Landmark sets:** which ones? Is UNESCO's full list worth it as an expert set?
5. **Daily challenge:** wanted?
