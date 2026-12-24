# Empires and wars – Ideas and plans

A **time machine** for the world map: drag a slider from 3000 BC to today and watch empires rise, spread and fall, wars break out and end, and the map fill with today's countries. Every year has facts: who ruled where, who was fighting whom, what was happening. Then quizzes built on all of it. Started 2026-12-11 at the user's request ("go crazy on empire timelines and warfare timelines"). Nothing is built yet. The numbered parts are **T1** (the time machine), **T2** (empires), **T3** (wars), **T4** (the "what's happening" layers) and **T5** (the quizzes). **Open questions** are collected at the end.

This builds on what's already there: the statehood timeline slider (US, Canada, Australia, Russia's expansion and decline), the History games (1,074 people, 214 battles, wrecks), the 22 world snapshots from 1300 to 1994 downloaded in `tools/downloads/hist/`, and the country-map timelines queued in jobs/README.md (Germany, Japan, Mexico).

---

## T1: The time machine

### Where it lives

- **Learn › History** in the menu (v123; until then a "Time machine" row in More games, History), opening its own screen (like Rewind to Pangea): the world map with historical borders, a year slider along the bottom, and a card that opens when anything is tapped.
- The same slider can also be switched on in **Learning mode** on the world map (the "time slider" idea in PLAN.md).

### The slider

- **Range:** 3000 BC to today (decided 2026-12-11).
- **The scale is not even:** ancient centuries are short on the slider and recent decades long, because far more changes per year in the 20th century (a square-root-style scale, with era labels under it: Ancient, Classical, Medieval, Early modern, Modern, 20th century).
- **‹ › arrows** jump to the previous or next change (a border change, a war starting or ending), like the statehood timeline's arrows.
- **Play** runs through time with a speed choice (a century a second for antiquity, a year a second for the world wars).
- **Type a year** to jump straight there ("1066", "-44" or "44 BC").

### What the map shows

- **Polities** (empires, kingdoms, states, tribes' lands where known) coloured, with **each empire keeping one colour through its whole life** (Rome's purple, the British Empire's pink, the Ottomans' green, the Mongols' gold). Colonies and vassals get a lighter shade of their ruler's colour, with a pattern for vassals.
- **Unclaimed or unknown land** in the sand colour the statehood timeline already uses for "unformed".
- **Names** on the map for the big polities (smaller ones show on tap).
- **Today's coastlines and rivers** throughout, except one treat: before about 6000 BC (if the range goes that far) the coast comes from Earth mode's sea-level data, so Doggerland and the land bridges to Australia and Alaska show.
- **Ghost of today:** a toggle to draw today's borders as faint lines on top, to see that the Ottoman Empire covered 30+ of today's countries.
- **Tap anything:** a polity card (T2) or a war card (T3).

### Data (the hardest part; Phase 0 below probes it)

Candidates, each checked for licence before use:

| Source | What | Years | Licence | Notes |
| --- | --- | --- | --- | --- |
| **Cliopatria** (Seshat Global History Databank, 2025) | ~1,600 polities with yearly start/end years for each shape | 3400 BC – 2024 | believed **CC BY 4.0** (to confirm) | the best fit: every shape has a date range, so the map can change in any year, not just at snapshots |
| **historical-basemaps** (aourednik) | world snapshots with overlord ("subject of") field | about 50 snapshots, 123,000 BC – 2010 | **GPL-3.0** | 22 already downloaded (1300–1994); rough in places; only snapshots, so the map jumps |
| **CShapes 2.0** | precise state borders, month by month | 1886 – 2019 | CC BY-NC-SA (**non-commercial**) | the most accurate modern borders, but not if the app is ever sold |
| Hand-drawn keyframes | the featured empires and wars (below) at a finer step | any | our own | for the stories, where the sources are too coarse |

- **Plan:** Cliopatria for the main map if its licence is confirmed; historical-basemaps as a fallback and cross-check; CShapes for 1886–2019 in the normal build only (non-commercial; the `--commercial` build leaves it out, see Decided 1); hand-drawn keyframes for the featured stories.
- **Size:** 5,000 years of shapes is big. Store each shape once with its years, simplified to about 2 km at world zoom, packed with `tools/geopack.py`, and split into era files (one per 250–500 years), loaded only when the slider reaches them and cached once seen. Target: under 10 MB in total, a few hundred KB per era.
- **Cutting the size (done 2026-12-12):** the evening prototype came out at 31 MB raw (about 7.5 MB compressed, which
  is what phones download and what git stores). Its 13,790 shapes held 2.07 million border segments but only about
  95,000 different ones: Cliopatria repeats a whole shape whenever anything in it changes, and each border was stored
  once for each side. Now (`tools/build_history_map.py`, read by `js/timemachine.js`):
  1. **Each stretch of border is stored once** (shared arcs, as TopoJSON) in `data/history/arcs.json`: 54,879 arcs,
     150,000 points, as whole 0.02° steps, each point the step from the one before.
  2. **The era files list arc numbers only**: a shape is polygons of rings of arc numbers (~i walks arc i backwards),
     each number the change from the one before, so runs of arcs become 1, 1, 1. A shape spanning two eras costs only
     its numbers twice.
  3. **The same shape in rows straight after each other is one row with longer years.**
  4. **Checked:** the build checks that every ring rebuilt from its arcs is exactly the ring it started as. The time
     machine tests check that the rebuilt shapes are closed, and that Rome in AD 117 is still the Roman Empire under a tap.
  - **Result:** 6.5 MB raw (was 31 MB), **1.16 MB compressed** (was about 7.5 MB). `arcs.json` (1.2 MB raw) loads
    with the first era; each era file is 12–1,100 KB raw.
  - **Later, if needed:** a coarser set of arcs for the zoomed-out world view, loaded first.
  - The prototype's 31 MB was taken out of the branch's history before merging, so it never reached main.
- **Coasts (done 2026-12-23, v118):** Cliopatria's own coast stops short of the sea (13% of today's coast is more than
  3 km outside it) and leaves out headlands and islands, and the app cut the states to its crudest land outline.
  1. **The build carries every shape to the sea and a little past it** (`tools/coast.py`, whose top lists the rules):
     neighbours share the gap, land nobody held stays empty, an island goes with the state shown on it or the nearest
     land of its present-day country. Needs `pip install scipy`.
  2. **The app cuts the states to the land exactly as it has drawn it**, at every zoom (`landNow` in `js/mapview.js`).
     A tap on the sea is a tap on the sea.
  3. **Countries of 1914 / 1938 / 1960** take the same shapes, cut to the 1:50m land that game draws.
  - **Cost:** 1.53 MB compressed (was 1.21 MB). Small islands far out that the source leaves out (Ulleungdo,
    Hachijojima) stay empty.
- **A page before the map, a pace of its own, fewer buttons (done 2026-12-23, v119; the user's asks after v117):**
  1. **The page:** All empires (from a ready or a typed year), Just one (a tap follows it from its birth to its end) or
     Several (up to 8, each in its own colour, with a key in the bar). The same page is the map's "Choose empires" panel
     (`#tmPanel` moves between the two). Back returns to it. It is to become the Learn tab's History page (release 2).
  2. **The pace:** each year lasts as long as the chosen speed gives it, or longer (2.4 s at most at 1×) by the share of
     the land in view that changes that year; following, only the followed empires' changes count, and they count for more.
     3× and 10× shorten the busy years less than the quiet ones. Stretches with none of them on the map take about a second.
     Data: `data/history/pace.json` (83 KB compressed, `tools/build_history_pace.py`, which the map's builder runs too).
  3. **No Borders or Disputed buttons** over the time machine's map or its games.
  - **Known:** the list gives the usual dates of the 43 featured empires, but Play runs over the years their states have on this
    map, which can be wider (Alexander's empire starts with Macedon in 675 BC) or narrower (the Spanish Empire, 1516).
- **Accuracy:** the card says how precise each border is ("approximate before 1500", historical-basemaps' BORDERPRECISION field). Nomadic and contested lands are drawn as fuzzy-edged areas, not hard lines.

---

## T2: Empires

### The empire card

Tap a polity at any year:

- **Name** (and its own name in its script, using the app's script fonts: Ῥωμαῖοι, 大清, دولت عليه عثمانیه), **years** (founded, fell), **capital at that year** (a dot on the map), **ruler at that year**, **area and share of the world's land at that year**, and **peak area and when**.
- **Population at that year** (estimate), **languages**, **religion**, **government** (monarchy, republic, caliphate, khaganate...).
- **How it rose** and **how it fell**, one line each.
- **Successor states:** tap to jump forward to them.
- **Wars it was in at that year** (T3), with links.
- **A mini chart** of its area over its whole life (the rise-and-fall curve), with a marker at the current year: tap the chart to jump.

### Featured empire stories (40)

For the biggest empires, a **"Play its story"** button runs a guided animation: the camera follows the expansion, captions appear at the key moments ("218 BC: Hannibal crosses the Alps"), the battles from H2 flash where they happened, then the empire's peak and its fall. About 30–60 seconds each. Hand-checked keyframes give smoother growth than the main data.

| Era | Empires |
| --- | --- |
| Ancient | Akkadian, Egypt (New Kingdom), Assyria, Achaemenid Persia, Alexander's empire, Maurya, Qin and Han China, Rome (Republic and Empire), Parthia, Kushan |
| Late antique and medieval | Sasanian Persia, Gupta, Byzantium, the Umayyad and Abbasid caliphates, Tang China, the Carolingians, the Khmer, the Holy Roman Empire, Srivijaya, Ghana, Mali, the Seljuks |
| The great conquests | the **Mongols** (the largest land empire: from Temujin's tribe in 1206 to the four khanates), the Timurids, the Ottomans, Songhai, the Aztecs, the Inca |
| Early modern | Ming and Qing China, the Mughals, the Safavids, Spain, Portugal, the Dutch, Russia (reusing Russia's existing timeline), Ethiopia, Kongo, Benin |
| Modern | the **British Empire** (largest ever, 1920), France's colonial empire, the German Empire, Austria-Hungary, the Empire of Japan, the Zulu kingdom, the Comanche (Comanchería) |

### Big map stories (not single empires)

- **The Scramble for Africa (1880–1914):** in 1870 about 10% of Africa was ruled by Europeans; by 1914, all of it but Ethiopia and Liberia. Animated with the Berlin Conference marked.
- **Decolonisation (1945–1975 and after):** each country appears in its own colour on the day of its independence, with the empire it left. Easy and exact: every country's independence date is already on its card.
- **The end of the USSR and Yugoslavia (1989–1992).**
- **The Cold War map:** NATO, the Warsaw Pact and the Non-Aligned Movement, year by year.
- **The Age of Exploration:** the voyages of Zheng He, Columbus, da Gama, Magellan–Elcano, Cook, drawn as moving ships along their routes (with dates and the people from H1).
- **The spread of religions** (Christianity, Islam, Buddhism) as soft shading over the centuries.
- **The Black Death (1346–1353):** the plague front spreading along trade routes, with the share of people who died.
- **The Silk Roads and the spice routes**, the **Atlantic slave trade** (the numbers carried, plainly stated, from the Trans-Atlantic Slave Trade Database).

---

## T3: Wars

### The war layer

When the slider is at a year, **every war being fought that year** shows on the map:

- The sides drawn as **red against blue** hatching over the polities taking part (switchable: off, the war under the finger, all wars).
- A **"Wars in this year"** list at the side: "1916: First World War · Arab Revolt · Easter Rising · ...", each tappable.
- **Battles of that year** (from H2's 214 battles, which already have a "war" field) as crossed swords where they happened.

### The war card

- **Name, years**, the **sides** (each side's members, with when they joined and left: Italy switched sides in 1915 and 1943), **who won** and **what the treaty was**.
- **Why it started** and **what changed** (territory, a new country, an empire's fall), one or two lines each.
- **Deaths** (soldiers and civilians, ranges where historians disagree; plain numbers, no adjectives).
- **Key battles** (links to H2), **key people** (links to H1: the commanders and leaders).
- **Before and after:** a toggle that flips the map between the year it started and the year after it ended.

### Featured war stories (about 30)

Like the empire stories: a guided animation with **front lines** moving month by month or year by year (hand-drawn keyframes), armies as arrows, battles flashing, captions.

| Era | Wars |
| --- | --- |
| Ancient | the Greco-Persian Wars, the Peloponnesian War, Alexander's conquests, the Punic Wars, the Warring States and Qin unification, Caesar's Gallic War, the Three Kingdoms |
| Medieval | the early Muslim conquests, the Viking raids, the Crusades, the Mongol conquests, the Hundred Years' War, the Reconquista, the Wars of the Roses |
| Early modern | the Spanish conquest of the Aztecs and the Inca, the Imjin War, the Thirty Years' War, the English Civil War, the Seven Years' War (the first world war: Europe, America and India at once) |
| 1775–1914 | the American Revolutionary War, the Napoleonic Wars (Napoleon's empire at its height in 1812, then the retreat from Moscow), the Latin American wars of independence (Bolívar and San Martín), the Opium Wars, the Taiping Rebellion, the American Civil War, the Paraguayan War, the wars of German and Italian unification, the Anglo-Zulu War, the Boer Wars, the Russo-Japanese War |
| 1914–1945 | the **First World War** (the Western Front barely moving for four years), the Russian Civil War, the Chinese Civil War, the Spanish Civil War, the **Second World War** in Europe and the Pacific (the Axis at its height in 1942, then pushed back; ending with the atomic bombs and the surrender, linking to the Japan timeline already planned) |
| After 1945 | the partition of India, the Arab–Israeli wars, the Korean War (the front sweeping down to Pusan, up to the Yalu, back to the 38th parallel), the Vietnam War, the Iran–Iraq War, the Falklands War, the Soviet–Afghan War, the Gulf War, the Yugoslav Wars |

### War data

- **A curated list of wars** in `tools/wars_extra.py`, like the hand-picked battles: about 300–500 wars with sides, members' join/leave years, winner, treaty, deaths, links to battles and people. Hand-checked, because the sources disagree and Wikidata's "participants" are messy.
- **Sources to draw it from:** Wikidata (CC0: dates, participants, "part of", locations), the **Correlates of War** datasets (free with citation: every war between states 1816–2007 with participants, dates and battle deaths), **UCDP** (CC BY 4.0: every armed conflict since 1946), and Brecke's Conflict Catalog (1400–2000, to check its terms).
- **Front lines:** hand-drawn keyframes in `tools/war_fronts.geojson` (one feature per war per date), drawn from historical atlases, like the big-area battle shapes in H2. Each featured war is finished only when its keyframes are.

---

## T4: "What's happening in YEAR"

A panel that opens from the year label: a snapshot of the world in that year.

- **The world:** population (HYDE / Our World in Data, CC BY), the largest empire and its share of the land, the biggest city (historical city populations), how many independent states.
- **Rulers:** who ruled the big polities that year (England, France, China, Rome, the Ottomans, the Mughals, the papacy, the US presidents...).
- **Wars ongoing** (T3) and **battles that year** (H2).
- **Born and died that year** (H1's 1,074 people).
- **Shipwrecks** (H3), **inventions and discoveries**, **famous buildings finished** (from F7's landmarks: "1889: the Eiffel Tower opens"), **eruptions and earthquakes** (Earth mode's data: Tambora 1815, Krakatoa 1883).
- **"On this day"** for the date the app is opened (a tiny extra on the History tab).

---

## T5: The quizzes

All in the History column, with the usual setup (era, region, length, timer).

| # | Game | How it plays |
| --- | --- | --- |
| T5a | **Who's at war?** (asked for by the user) | A year at the top ("1756"). Two polities are highlighted red and blue: **name the war** (type or 4 choices). Or the reverse: a war and a year, **tap the polities fighting in it**. |
| T5b | **Pick the sides** | A war is named ("First World War, 1917"). Tap each country to colour it: tap once for side A, twice for side B, three times for neutral. Score per country. Great for the world wars, the Thirty Years' War, the Seven Years' War, the Napoleonic coalitions. |
| T5c | **Enemies of ...** | One polity is highlighted at a year ("Prussia, 1757"); tap every polity it was at war with, Sporcle-style. |
| T5d | **Find the empire** | The map at a year, with no names: "The Mali Empire, 1350"; tap it. The same as game 1, on historical maps. |
| T5e | **Name the empire** | One polity is highlighted at a year; type or pick its name. |
| T5f | **Countries of 1914 / 1938 / 1960** | The full Find and Name countries games (games 1 and 2) on a historical map: name every country of 1914 (Austria-Hungary, the Ottoman Empire, Serbia, Montenegro...). |
| T5g | **Which year is it?** | A map with no names and no labels, just the borders; **guess the year** on the slider. Scored by how close, on a log scale like the distance games (exact year 100; 10 years off about 70; 500 years off about 10). Hint: shows one name. |
| T5h | **Who ruled here?** | A pin on a place and a year ("Jerusalem, 1100"); tap or pick the polity that held it (the Kingdom of Jerusalem). Good for cities that changed hands many times: Jerusalem, Constantinople/Istanbul, Kyiv, Strasbourg, Lviv. |
| T5i | **Who won?** | A war or battle and its sides; pick the winner (including "Inconclusive"). |
| T5j | **Order them** | 5 wars, empires' peaks or events; drag them into date order. |
| T5k | **Bigger empire?** | Higher or lower: two empires, which was larger at its peak? |
| T5l | **Free from whom?** | Decolonisation: a country is highlighted; which empire did it leave, and when? (Year scored by closeness.) |
| T5m | **Empire capitals** | Tap or name the capital of an empire at a year (Rome, Chang'an, Baghdad, Karakorum, Cuzco, Tenochtitlan). |

---

## Sensitivity

- Wars, conquests, genocides, the slave trade and famines are part of this. The cards use **plain facts and numbers** with sources, no adjectives, like the war graves on the wreck cards. Where historians disagree, the card gives the range.
- **Names:** polities are called by the usual English name, with their own name in their own script on the card.
- **Recent wars:** included up to today (decided 2026-12-11), plain facts only, ongoing wars marked as such (the battles set still stops at 1993).

---

## Phases

0. **Data probe (a download day):** download Cliopatria, the rest of the historical-basemaps snapshots, Correlates of War and UCDP; confirm every licence; measure the size; compare the two map sources over a few test years (Europe 1648, Africa 1914, the Americas 1500) and report which is better where. Prototype the slider on a scratch page.
1. **The time machine (T1):** the screen, the slider, the era files, polity colours that last an empire's whole life, the polity card (basic).
2. **Empire cards and stories (T2):** facts for the 40 featured empires (a `empires_facts.py`), the area chart, the "Play its story" animations, decolonisation and the Scramble for Africa.
3. **Wars (T3):** the curated wars list, the war layer and card, then featured war stories with front lines (the world wars and the Napoleonic Wars first).
4. **"What's happening" (T4).**
5. **Quizzes (T5):** T5d, T5e and T5f first (they reuse games 1 and 2 almost as they are), then T5a and T5b (who's at war, pick the sides), then T5g (which year), then the rest.
6. **Country-map timelines** (Germany, Japan, Mexico from jobs/README.md) reuse the same keyframe and story code.

Each phase is a good overnight job once its data and decisions are settled, like the country batches.

---

## Decided (the user, 2026-12-11)

1. **Licences: plan for both commercial and non-commercial use.** Every data source is tagged in the build as `free` (public domain, CC0, CC BY, GPL) or `nc` (non-commercial, such as CShapes). The builders take a switch, `--commercial`, that leaves out every `nc` source and falls back to the next-best free one (CShapes → Cliopatria or historical-basemaps for 1886–2019). The normal build may use `nc` data; a commercial release is built with the switch and its credits list changes to match. The Phase 0 probe records each source's tag, and a test checks that a `--commercial` build contains nothing tagged `nc`.
2. **Start year: 3000 BC.**
3. **Recent wars: as recent as possible**, up to today (Ukraine, Sudan, Gaza, Myanmar and others), with plain facts only. Ongoing wars are marked "ongoing" with no end year or winner, their front lines dated ("as of <month year>"), and the data is refreshed at each release. (The H2 battles set keeps its 1993 cut-off unless the user says otherwise.)
4. **Suggested order accepted:** the time machine first, then Countries of 1914/1938/1960 and Find the empire, then Who's at war and Pick the sides. On the geography side, lakes then landmarks.

## Still open

1. **Which empires and wars matter most to you** for the first featured stories? (The suggestion: Rome, the Mongols, the British Empire, Napoleon, the two world wars.)
2. **Deaths and atrocities:** show death tolls on war cards (as ranges), and include genocides and the slave trade as their own stories, or keep them to a line on the cards?
