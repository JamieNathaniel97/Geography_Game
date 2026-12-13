# Job: Earth mode (geoscience), the build order plan

A non-human side of Gaia Quest: like Learning mode (tap anything, read its card), but for the Earth itself: plates, volcanoes, seas, currents, the ocean floor and, at the end, the continents rewound to Pangea. Decided with the user on 2026-11-28. **Nothing is built yet: this file is the plan.**

**Don't start a stage until the user says so.** Don't commit or push until the user says so.

## What's in it (approved 2026-11-28)

The user's own list, plus every extra idea except biomes (left out by the user):

| Feature | What you see | Tap it for |
| --- | --- | --- |
| Plate boundaries, named | the plates in soft colours, boundaries by type (ridge, trench, transform) | the plate's card: name, area, speed and direction, neighbours |
| Ocean ridges and trenches | ridges and trenches named along the boundaries | depth or height, length, spreading rate |
| Volcanoes | dots by type (stratovolcano, shield, caldera...) | type, height, last eruption, famous eruptions |
| Seas | the named seas and oceans (IHO areas) | area, depth, which ocean it's part of |
| Currents | warm (red) and cold (blue) currents with **animated arrows** showing the direction | warm or cold, speed, what it does to the climate nearby |
| Drain the ocean | the water fades away to show the seafloor (bathymetry) | the undersea features under the tap |
| Rewind to Pangea | a time slider: the continents drift back through 200 million years to Pangea | the period and what was happening |
| 1. Earthquakes | the largest historic quakes sized by magnitude; optionally the last 30 days (live) | magnitude, date, depth, the plates involved |
| 2. Hotspots | Hawaii, Iceland, Yellowstone, Réunion... with the island chains they left | how a hotspot works, the chain's ages |
| 3. Mountain ranges | named ranges, coloured by how they formed (collision, subduction, rifting) | height, age, how it formed |
| 4. The Ring of Fire | a highlight joining the Pacific's volcanoes, trenches and quakes | the story of the Ring of Fire |
| 5. Seafloor age | a colour layer: young crust at the ridges, the oldest near the trenches | the age under the tap |
| 6. Glaciers and ice sheets | today's ice; an **ice-age view** (the Last Glacial Maximum) with the ice sheets and the lower sea (Doggerland, the Bering land bridge) | the ice sheet or land bridge |
| 7. Sea-level slider | raise or lower the sea and watch the coast change | how much land floods or appears |
| 8. Climate zones | the Köppen zones | the zone's code, meaning and typical places |
| 10. Winds | trade winds, westerlies, polar easterlies and the jet stream, animated like the currents; Hadley, Ferrel and polar cells as an explainer card | the wind's name and why it blows that way |
| 11. Rivers and drainage basins | the big rivers and the areas they drain, and which ocean the water reaches | length, discharge, basin area |
| 12. Impact craters | Chicxulub, Vredefort, Sudbury, Meteor Crater... | size, age, what hit |
| 13. Geological wonders | the Grand Canyon, the Giant's Causeway, Uluru, Ha Long Bay... | how it formed |
| 14. Deep places and extremes | Challenger Deep, the Kola borehole, the Dead Sea shore, each continent's highest and lowest points | the record |
| 15. Fossil evidence for drift | Mesosaurus, Glossopteris, Lystrosaurus, Cynognathus on the coasts they share | why it shows the continents were joined; in the rewind, the dots line up as the continents close |

**Games: later** (kept in mind, not built in these stages; each stage's data is built so games can use it): Find the plate, volcano, sea, current or range; Name the feature; Which boundary type? (ridge, trench or transform); Warm or cold current?; Order the eruptions or Biggest quake; the Pangea puzzle (drag the continents back together).

## Decided with the user (2026-11-28)

1. **Its own tab:** a third tab in the menu beside Game and Learning, "Earth".
2. **The base map:** light coasts and no country borders, so the features stand out, with a switch to show the countries.
3. **Layers by checkboxes,** so several can be on at once. **Plates and volcanoes are separate checkboxes** (not one group). Ready-made groups can still tick several at once (for example the Ring of Fire: plates, trenches, volcanoes and quakes), but every layer has its own box.
4. **Globe and flat:** both, as now. The animated arrows and the drain effect are built for both.
5. **Live earthquakes: later in the app, but the code is written now.** `js/quakes-live.js` (done 2026-11-28, not loaded by index.html yet): it reads the USGS real-time feed (any range from the last hour to the last month, any lower magnitude), keeps the last good answer in localStorage for offline use (marked as old), and gives each quake's dot size (by magnitude) and depth band (shallow, intermediate, deep). Tested against the live feed: 485 quakes of M4.5+ in the last month; the cache, and the offline fallback, work. The service worker leaves the feed alone (it only caches the app's own files). Stage 3 adds the layer, the card and the "Live" checkbox; the historic list stays offline.

## Build order

Each stage ends like a country batch: build, test (light and dark themes, globe and flat, phone width), preview, decisions to check, and nothing committed until the user says so.

### Stage 1: the solid Earth (static layers)

Plates (named), ridges and trenches, volcanoes, seas, the Ring of Fire highlight, hotspots and their chains.

- The Earth tab, the base map, the layer checkboxes (decisions 1–3), the card layout (reusing Learning mode's card).
- Line labels that follow a boundary or ridge (new: today's labels sit at a point).
- Volcano dots sized by height and clustered at world zoom (there are about 1,300 Holocene volcanoes).
- **Data:** plates and boundaries: PB2002 (Bird 2003), in Hugo Ahlenius's GeoJSON version; check the licence (ODC-By is expected). Volcanoes: the Smithsonian Global Volcanism Program, free with a citation; check its terms. Seas: the IHO sea areas from Marine Regions (CC BY 4.0 expected). Ridges, trenches and undersea names: the GEBCO undersea feature gazetteer (SCUFN). Hotspots: Wikipedia's list cross-checked with a published hotspot catalogue.

### Stage 2: things that move (animation)

Currents and winds with animated arrows.

- **New: an animation layer** that draws moving arrows (or flowing dashes) along each path on the canvas, for globe and flat; paused when the tab is hidden and with reduced motion; light on a phone's battery.
- Currents: about 30 major surface currents (Gulf Stream, Kuroshio, Humboldt, Antarctic Circumpolar...), warm or cold. Drawn by hand as paths from standard ocean-circulation maps (NOAA and textbook sources, recorded); the shapes are general, not measured data.
- Winds: the global wind belts and the jet streams, drawn by hand the same way; the cells as an explainer card with a diagram.

### Stage 3: what the Earth records

Earthquakes, mountain ranges, seafloor age, impact craters, geological wonders, deep places and extremes, fossil evidence.

- Earthquakes: the USGS catalogue (public domain): the largest historic quakes (offline), and the live feed through `js/quakes-live.js` (written already: decision 5), behind its own checkbox.
- Mountain ranges: the GMBA Mountain Inventory v2 (CC BY 4.0 expected), with how each formed.
- Seafloor age: the EarthByte age grid (Seton et al. 2020, CC BY expected), as a colour layer; check its size for a phone (a coarse tile set).
- Impact craters: the Earth Impact Database (check its terms) or Wikipedia's list.
- Geological wonders and extremes: a hand-picked list (about 50) with Wikipedia articles for the cards, as the country cards' facts.
- Fossil evidence: the four classic fossils' areas, drawn from the standard maps.

### Stage 4: the ocean floor and the water

Drain the ocean, the sea-level slider, glaciers and the ice-age view, rivers and drainage basins, climate zones.

- **Drain the ocean:** GEBCO's global bathymetry grid as shaded relief tiles (a coarse world set plus finer tiles when zoomed in, like the country maps' detail tiles); the water fades out over a couple of seconds. Check the size: it's the biggest data in the app.
- **Ridges and trenches, a more natural look** (the user, 2026-11-28: "they look bad as just a collection of straight lines"; think now, build with the bathymetry). Why they look so: PB2002's lines have a corner about every 46 km (2,480 straight pieces in the 42 named features), and a ridge steps sideways at every transform fault (52 turns sharper than 60°), all drawn as one thick, even line. Ideas:
  1. *The seafloor does the work:* with the shaded relief above (depth-tinted: dark blue chasms, lighter raised spines), ridges and trenches show by themselves, as on Google Earth; the lines become thin guides with their names (and stay as tap targets), or fade when the relief is on.
  2. *Better lines:* trace each named feature on the GEBCO grid (a ridge's crest, a trench's deepest line) and smooth it gently, keeping the transform offsets crisp; or take them from a finer plate model (GPlates/EarthByte, Müller et al., CC BY).
  3. *Map symbols, not lines:* trenches with "teeth" (small triangles on the overriding side, decision 7), ridges as a soft glowing band with a thin core, transform faults thin with half-arrows for the slip; tapered ends.
  4. *Meanwhile, cheaply:* soften the current lines (a glow under a thinner core, corners rounded a little) and add the trench teeth.
- **Sea level:** the same grid gives the coast at any level (-130 m for the ice age, up to +70 m if all the ice melted), drawn as a contour.
- **Glaciers:** today's ice from Natural Earth (public domain); the Last Glacial Maximum ice sheets from published reconstructions (Dalton et al. 2020 for North America, DATED for Eurasia; check the licences), with the sea at -120 m.
- **Rivers and basins:** Natural Earth rivers (public domain) and HydroBASINS (check the licence) for the big basins.
- **Climate zones:** the Köppen map from Beck et al. 2018 (CC BY 4.0 expected), simplified to the 30 zones.

### Stage 5: Rewind to Pangea (the hardest)

- A time slider from today back to 200 million years ago (Pangea), with play/pause, like the Russia and US timelines.
- The continents (and, where possible, the plates, the fossils and the mountain ranges) move with the published plate reconstructions: GPlates and EarthByte (the Müller et al. model; CC BY expected). The rotations are worked out at build time into a few dozen time steps the app blends between, so the phone doesn't run the model.
- Key moments on the slider: Pangea (~200 Ma), the Atlantic opening, India hitting Asia, today; each with a short card.
- The fossil dots line up as the continents close (idea 15).

## Licences and credits

As for the country maps: each source's licence is recorded with its download, credited on the map where it needs it (the map credit), and anything share-alike is avoided unless the user approves it. Hand-drawn layers (currents, winds, fossils) record the references they were drawn from.

## Stage 1: done (2026-11-28), not committed until the user says so

**What's in it:** a third tab in the menu, **Earth** (its own panel and Start; the map's Globe / Flat choice under Options, as Learning mode). On the map: coasts only (country borders off; the map's **Borders** chip shows them, Earth mode's own choice), a **Layers** button (top right) with a checkbox for each layer and four ready-made groups (Plates, Ring of Fire, Volcanoes, Oceans; each ticks exactly its layers). The layers are chosen in the Earth tab before Start (the same groups and checkboxes, a line about each) and remembered on the phone. Tap anything for its card (the Learning card, which folds away to just its name: the button beside ✕, or a tap on the name; it stays folded for the next card); the tapped thing is highlighted. The back button closes the Layers panel, then the card.

| Layer | What's drawn | Its card |
| --- | --- | --- |
| Plates | the 52 PB2002 plates in 6 soft colours (neighbours never share one), names when there's room | name, kind, area, motion, neighbours, a note; More: its boundary lengths by type |
| Plate boundaries | every boundary: divergent (orange-red), convergent (blue), transform (green) | the two plates, the type, speed, length, average depth, ocean floor age (measured from PB2002's 5,824 steps) |
| Ridges & trenches | 42 named features, thicker, with names along the line (turned to follow it) | kind, plates, length, speed, deepest point, a note and facts |
| Volcanoes | 1,209 Holocene volcanoes as triangles (famous ones bigger); thinned to one per screen cell at world zoom (the famous, then the recently active, first); names zoomed in | type, country, height, last eruption, what it's known for; More: setting, rock, the Smithsonian's geological summary (loaded when the card opens, one small file per region) |
| Hotspots | 16 hotspots; the trails of Hawaii, Yellowstone, Réunion and Tristan dotted, with their ages (Ma) zoomed in | what it built, its trail, the oldest part |
| Ring of Fire | a soft orange band along the subduction zones round the Pacific (43,160 km in PB2002) | the story, its length, volcanoes and earthquakes |
| Seas & oceans | the names of 161 oceans, seas, gulfs and bays (fewer at world zoom; gulfs and bays once zoomed in) | kind, which ocean, area, deepest point (oceans) |

**Files:** `tools/fetch_earth.py` (downloads), `tools/earth_facts.py` (the hand-picked facts), `tools/build_earth.py` → `data/earth/` (2.2 MB, of which 1.2 MB is cached for offline use with the app; the volcano summaries are fetched when needed). `js/earth.js` (the layers, drawing, taps, cards, Layers panel); `js/mapview.js` has two hooks (draw the layers after the base map; Earth mode takes every tap). Credits: in the Layers panel and on the cards.

**Tests** (`_bench_earth.html`, git-ignored): the menu tab and Start; every plate and sea the right way round (the plates add up to exactly the whole sphere); taps on the globe and the flat map open the right card for a volcano (Etna, with its summary), a hotspot over a volcano (Hawaii), five named features, a plain boundary, the Ring of Fire, two seas, three plates, and nothing on empty sea; the Layers panel (a group, the back button), the Borders chip, the card folding; leaving Earth mode puts the map back (borders, markers, the Borders chip). Phone-width screenshots in light and dark. The earlier benches (menu, the four fixes, the back button) still pass.

### Decisions to check (stage 1)

1. **Seas come from Natural Earth's marine areas** (public domain), not Marine Regions' IHO areas as planned: smaller and simpler, with the same names for the main seas. The IHO set could replace it later.
2. **Ridges and trenches are picked out of PB2002** by plate pair, boundary type and a box (`tools/earth_facts.py`), not from GEBCO's undersea names: 42 named features, so each follows the plate boundary exactly. GEBCO's gazetteer could add the smaller ones later.
3. **The hand-written facts** (plate motions, trench depths, famous eruptions, hotspot trails' ages, the Ring of Fire's figures) are rounded, well-known figures from general reference knowledge; worth a read. Lengths, speeds, depths along boundaries and ocean floor ages are measured from PB2002.
4. **Plate kinds:** the 7 big plates are "major" and 13 named ones "minor" (the usual textbook lists); the rest are "minor" if over 1 million km², otherwise "microplate". The Africa plate's card says it's also called the Nubian plate.
5. **Ring of Fire:** the subduction zones touching a Pacific plate (Indonesia's Sunda Trench included, as most maps do; the Caribbean's, Scotia's and the Mediterranean's left out).
6. **Two famous volcanoes aren't in the Smithsonian's Holocene list** (it only has those active in the last 12,000 years): Kilimanjaro and Yellowstone. Yellowstone is on the map as a hotspot. Sakurajima and Parícutin are under their volcanic systems' names (Aira, Michoacán-Guanajuato).
7. **Subduction "teeth"** (the triangles on the overriding side of a trench, as in textbooks) aren't drawn yet: trenches are blue lines. They could come with a later stage.
8. **Country taps do nothing in Earth mode** (its layers take every tap); country borders are the map's Borders chip (Earth mode's own choice, off at first; a checkbox in the Layers panel until the user's change in the log).

## Stage 3: done (2026-11-29), on branch `earth-stage3`, not pushed

Eight new layers (and five groups: Earthquakes, Mountains, Wonders & records, Drift evidence, Seafloor spreading; the Ring of Fire group now has the quakes too):

| Layer | What's drawn | Its card |
| --- | --- | --- |
| Earthquakes | every quake of M7+ since 1900 (1,620, USGS ComCat) plus six famous smaller ones (Kobe, Loma Prieta, Northridge, Christchurch, L'Aquila, Bam): circles sized by magnitude (about twice as wide per step), coloured by depth (shallow red, intermediate orange, deep violet); the 32 famous ones ringed | its name (famous ones) or magnitude, the date, depth, the plate boundary it's on (or the plate it's inside), what's near, the energy against an M7.0, a note (famous ones: what happened; the rest: what that kind of boundary does) |
| Live earthquakes | the last 30 days of M4.5+ from USGS's live feed (js/quakes-live.js, now loaded): open rings, a second ring for the last day; the last good copy kept for offline use (a toast says how old) | magnitude, place, how long ago, depth, the plate, felt reports, the tsunami flag, a link to the USGS page |
| Mountain ranges | 45 named ranges from the GMBA Mountain Inventory v2 (CC BY 4.0), coloured by how they formed: collision, subduction, rift, volcanic, ancient; names when there's room | how it formed, the highest peak, when it formed, area, countries, how it formed and a fact |

| Geological wonders | 44 famous landforms as teal stars (the Grand Canyon, Giant's Causeway, Uluru, Ha Long Bay, Victoria Falls, Þingvellir…); names zoomed in | its kind, country, age, how it formed and a fact |
| Extremes | 37 records as round badges: each continent's highest (arrow up) and lowest (arrow down) points, Mauna Kea and Chimborazo, each ocean's deepest point, the deepest hole, cave and lake, the longest cave, the biggest cave passage, the highest waterfall and tides, Point Nemo, and the weather records (hottest, coldest, wettest, driest, windiest) | the record, the figure, where, a note |

| Impact craters | 29 confirmed craters as rings at their real size (at least 5 px; Vredefort, Chicxulub, Sudbury, Popigai, Manicouagan… down to Meteor Crater and Kaali) and 3 airbursts or falls as starbursts (Tunguska 1908, Sikhote-Alin 1947, Chelyabinsk 2013); names zoomed in | size, age, a note |
| Fossils of drift | the four classic fossils (Glossopteris, Mesosaurus, Lystrosaurus, Cynognathus) as dashed, tinted areas on the southern continents and India; tap again where they overlap for the next | what it was, when it lived, where else, why it shows the continents were joined |

| Seafloor age | the age of the ocean floor as a smooth gradient, red (new, at the ridges) to blue (180 million years and older), under the other layers | the age at the tap, the period it formed in, how seafloor spreading works, and the age scale with the tap marked; on a shelf, why there's no age |

**Files:** `tools/earth3_facts.py` (the ranges' facts, the famous quakes' names and notes), `tools/earth3_places.py` (the wonders and extremes; `data/earth/places.json`, 21 KB), `tools/earth3_craters.py` (craters and fossils; `data/earth/craters.json`, 12 KB), the seafloor age (`data/earth/seafloor.png`, 458 KB: the ages as grey levels at 0.1°), `tools/build_earth3.py` (downloads into tools/downloads/earth3/, builds `data/earth/quakes.json` 162 KB and `ranges.json` 121 KB, both cached for offline use).

### Decisions to check (stage 3)

1. **Which boundary a quake is on:** a subduction zone within 300 km (the biggest quakes strike under the overriding plate, often 100-200 km from the trench), else the nearest boundary within 150 km, else "inside the plate". Using PB2002's boundary classes; a few land up debatable (Kaikōura 2016 on the Kermadec-Hikurangi subduction zone; Gujarat 2001 and Sichuan 2008 "inside a plate").
2. **The famous quakes' figures** (death tolls, the 1960 tsunami, Concepción moving 3 m) are rounded, well-known figures from general knowledge; the 2025 Kamchatka and Myanmar notes are from my knowledge up to mid-2026.
3. **The ranges are drawn a little fuller than GMBA's units:** the small gaps between units are closed (0.1°) so each range reads as one shape at world zoom; some gaps stay (the Appalachian plateaus).
4. **No Antarctic ranges:** GMBA doesn't cover Antarctica, so the Transantarctic Mountains aren't there.
5. **How each range formed** is one of five kinds, simplified: the Rockies and the Sierra Nevada are "subduction" (the Laramide; old subduction granite), the Tian Shan, Kunlun and Altai "collision" (lifted again by India's push, far from the collision), the Ethiopian Highlands "rift" (a lava dome being split), the Drakensberg "volcanic" (lava floods).
6. **Live earthquakes need the internet** and come straight from USGS's servers (the phone fetches them; no other service). Off at first.
7. **The wonders and extremes are hand-picked and written by me** from general knowledge (not copied from Wikipedia, whose text is share-alike); figures rounded. Positions come from Wikidata (CC0) where they're within 80 km of mine; for big features I kept my own point on the record spot (the Sunda Trench's deepest point, the Factorian Deep, the Bay of Fundy's Minas Basin, a point on the Great Barrier Reef, the Li River at Yangshuo, the Caspian's Russian shore).
8. **Some records are debated or depend on definitions:** Death Valley's 56.7 °C (1913); Elbrus as Europe's highest (Mont Blanc if the Caucasus isn't Europe); the Caspian Sea as Europe's lowest point.
9. **The Antarctic records show only on the globe** (Mount Vinson, the Denman trough, Vostok, Commonwealth Bay, the Factorian Deep): the flat map stops at 60°S.
10. **Craters are hand-picked** (the Earth Impact Database's terms aren't clear for reuse): 29 confirmed ones with rounded sizes and ages from general knowledge (some are debated: Vredefort's original size, Lonar's age, Haughton's age). Seven had no Wikidata position by their title, so my own positions are used (Popigai, Acraman, Yarrabubba, Mistastin, Haughton, Gosses Bluff, Wolfe Creek).
11. **The fossil areas are rough ellipses** drawn from the classic textbook map, not the fossil sites; only the Gondwana finds are drawn (Lystrosaurus is also found in China and Russia, said on its card).
12. **Seafloor age** (changed 2026-11-29 after the user: the bands were too coarse, too many colours): a smooth gradient from red (new, at the ridges) to blue (180 million years and older), through violet, on a stretched scale (most ocean floor is under 100 million years old). From the 6-minute grid (Seton et al. 2020, GTS2012) as a greyscale image (`data/earth/seafloor.png`, now 0.1°, 458 KB), coloured by the app as it draws; taps read the same image. **Where there's no age** (the user asked): continental shelves (the continents' own crust under shallow sea: the North Sea, Hudson Bay, the Sunda Shelf, the Arctic's shelves) and a few basins the grid doesn't date; a tap there says so.
13. **The user, 2026-11-29:** the geological wonders and the extremes felt alike, so they're **one layer, "Wonders & records"** (stars for the landforms, badges for the records; a phone that had either on gets the merged one); the fossils were too few, so the Fossils layer now has **31 famous fossil sites** too (ammonite markers: Mistaken Point and Ediacara, the Burgess Shale and Chengjiang, Solnhofen's Archaeopteryx, Liaoning's feathered dinosaurs, Hell Creek, Messel, La Brea, Lucy at Hadar, Olduvai, Laetoli, Dmanisi, Atapuerca…) with the four drift fossils' areas. The sites' facts are mine from general knowledge; positions from Wikidata where close (kept mine for the Ediacara Hills and Hell Creek, whose Wikidata points are 130 and 400 km off).
14. **Continental shelves** (the user, 2026-11-29: "the gaps look a bit odd"): the sea with no ocean floor age is filled in a dark navy, and the land and lakes are cut out of the layer with the map's own outlines, so it ends exactly at the shore. The age image is now 0.1° (458 KB), so the edges between shelf and dated floor are smoother. Some deep basins the grid doesn't date (parts of the Caribbean, the Black Sea, the Caspian) are navy too; the card says so.
15. **The continental shelves' age** (the user, 2026-11-29, who approved using the GPL-3.0 data, credited): the age of the continent's crust under each shelf, from Hasterok et al. (2022)'s geological provinces (`tools/downloads/earth3/crust/`, from github.com/dhasterok/global_tectonics): each province's last mountain-building event, given a rounded date (`OROGENS` in tools/earth3_craters.py and js/earth.js: e.g. Caledonian 420, Grenvillian 1,000, Trans-Hudson 1,850 million years; a craton 2,700). Coloured on the same scale as the ocean floor (the user's choice), carried on past 180 million years into deeper blues to the darkest navy at 3 billion; so shelves on young crust (the Mediterranean's Alpine-Himalayan, about 40) look reddish like young ocean floor. A tap names the event. Provinces with no event (failed rifts) and places no province covers stay the darkest navy, "age not known" (parked: "Improvement ideas" 3). The image codes: 0-200 ocean floor (Myr), 201+ the event, 255 unknown (507 KB). **Licence:** `data/earth/seafloor.LICENSE.txt` says the image's continental part is derived from GPL-3.0 data and is available under the GPL too; credited in the Layers panel and the card.

## Stage 4: built overnight (2026-11-29/30), on branch `earth-stage4`, not pushed

The overnight run (jobs/STAGE4_OVERNIGHT.md; its review, with the decisions to check, in jobs/STAGE4_REVIEW.md). Seven new
layers: **Climate zones** (Köppen-Geiger 1991-2020, Beck et al. 2023), **Rivers** (Natural Earth; 34 great rivers with facts;
no drainage basins: HydroBASINS's licence isn't CC BY), **Drain the ocean** (NOAA ETOPO 2022 relief, a world image and zoom
tiles, the water fading away; the ridge and trench lines become thin guides), **Sea level** (a slider from -130 m to +70 m
with the ice age, today and all-the-ice-melted buttons), **Glaciers & ice sheets** (today's, Natural Earth) and **Ice age**
(the ice sheets of 20,000 years ago, drawn by hand from the standard maps, with the coasts of a sea 120 m lower). Tools:
tools/build_earth4.py, tools/earth4_facts.py. The world images share one drawing routine with the seafloor age
(loadRaster/drawRaster in js/earth.js).

## Improvements from the user's list (2026-12-05), on `main`

- **Straits & passages:** a new layer, 37 hand-written (tools/earth5_straits.py: Natural Earth lacks Hormuz, Bering, Dover,
  Messina and Kerch), each with what it joins, the lands either side, the narrowest width and why it matters; in the
  Oceans group.
- **Polar climate:** tundra and ice cap were pale grey and near-white (they looked like no colour at all): now slate grey
  and lilac. The Arctic and Antarctic Circles and the Tropics are drawn and labelled with the climate zones, and a tap
  on the polar seas opens "The Arctic" or "The Antarctic".
- **Drain the ocean is part of the sea-level slider:** below today's level the dry sea floor is the sand colours with the
  drained ocean's relief laid over them (greyscale, multiplied), the water left the map's own sea; a "Drained" button
  on the bar and a "Drain the ocean" group (the sea level at −10,500 m). Saved "drain" layers become the sea level at
  its lowest.
- **Sea ice in Glaciers & ice:** NSIDC Sea Ice Index v4 (approved by the user 2026-12-05: no licence named, cited as it
  asks), every month since November 1978, both poles (tools/build_earth5_seaice.py; data/earth/seaice/<year>.json,
  about 115 KB a year, loaded as shown; only the index and the latest year are pre-cached). The month bar shows with
  the layer; the sea-ice bar has the year slider and plays through the years month by month; a tap on the ice gives
  that month's area, 1979's, and the least and most on record.
- **The sea-level bar** no longer stays over the games after leaving Earth mode (the ice bar goes too).
- Seen, not fixed: Natural Earth's Antarctica outline has a seam along 180°, drawn as a thin line from the pole to the
  coast on the glaciers layer (from before).

## Stage 5: Rewind to Pangea, built (2026-12-06), on branch `pangea`, not pushed

The user's brief: "smooth transitions, era names, play button and scroll bar, more natural looking features, anything
else you can think of". Decided with the user: **its own screen** (opened from the Earth tab and the Layers panel), **back
to 230 million years ago** (the Müller et al. 2016 plate model), **natural colours** (no plate outlines).

- **Data:** tools/build_pangea.py -> data/earth/pangea.json (920 KB, loaded when the screen opens, cached by the service
  worker as used). Every plate's rotation every 2.5 million years (unit quaternions, each different sequence stored once);
  today's land (Natural Earth) and continental shelves (ETOPO, down to 200 m) cut by the model's static plate polygons,
  each piece riding its own plate and appearing only once its crust exists (FROMAGE: Iceland's is young), split into 20°
  cells so the app can skip the far side; the Fossils layer's four fossil areas cut the same way; continent and ocean
  names (Pangaea, Panthalassa, Tethys, Laurasia, Gondwana, then today's), each over its span of time.
- **Motion:** quaternion slerp between the steps for every frame, so play, gliding and the slider are smooth at any time.
  The globe follows Africa (Pangaea's heart) until it's dragged; a double tap follows again.
- **Time bar:** play / pause (eases in, slows a little at each moment so its card can be read, stops at today; from
  today it starts again at 230), a slider (230 Ma on the left, today on the right), the geological periods as a coloured
  band in the ICS chart's colours (tap one to glide there), 12 key moments as ticks (tap: the globe glides there),
  previous / next moment, the speed (1×, 2×, 4×: 12, 24, 48 million years a second).
- **Names of the time:** the age, the epoch and era (Late Triassic · Mesozoic), and the card: the moment's (within 6
  million years of one) or the period's.
- **Natural look:** a deep-blue ocean with a faint graticule, pale shelves, the land coloured by the climate belt of its
  own latitude at that time (wet tropics, dry subtropics, temperate, cold, tundra), Antarctica's ice from 34 Ma and the
  Arctic's from 3 Ma (fading in, soft edged), and the globe lit from the top left. Options: globe or flat map (Equal
  Earth), the fossils, the names, today's coastlines (dashed) for comparison.
- **Speed:** about 6 to 16 ms a frame on the globe in the tests' headless Chrome (was about 180 ms in the first draft): the
  belts are one image redrawn only when the globe's tilt changes; pieces wholly on the far side are skipped and those wholly
  on the near side are drawn straight to the screen with one matrix (no d3 clipping); rings end with a line to their start
  (Chrome's closePath was most of the time). The flat map is about 35 ms.
- **Tests:** tests/suites/pangea.js (in the quick set, 43 checks): the data (every piece has a rotation, today is today,
  Brazil touches Cameroon and Florida West Africa at 230 Ma, India moves north), the time bar, the cards, play to today,
  the options, the draw time (under 40 ms), dragging, the X and the back button.
- **Decisions to check:** the climate belts are a sketch from latitude (not a palaeoclimate model: Pangaea's dry interior
  is only as dry as its latitude); today's inland seas (Hudson Bay, the Baltic) show as sea all the way back; the follow
  view's tilt is fixed at 10° north.

## Improvement ideas (parked, to come back to)

From the user's reviews; nothing here is built yet.

1. **Hurricane simulation, maybe** (stage 2, 2026-11-29): tropical cyclones forming over warm seas in their season
   (Atlantic hurricanes June to November, typhoons, cyclones), drifting west with the trade winds and curving away towards
   the poles, spinning the right way for each hemisphere. Real tracks (NOAA's IBTrACS, public domain) for famous storms, or
   a few typical seasonal tracks.
2. **The monsoon's turbulence, maybe** (stage 2, 2026-11-29): the monsoon seasons drawn less smoothly (swirls, changeable
   flow, the onset bursts), so they read differently from the steady trade winds.
3. **Shelves with no age** (stage 3, seafloor age, 2026-11-29): the darkest navy where no province covers the sea or the
   province's last event is a failed rift (decision 15). Ideas: date the failed rifts (each by its own rifting age), fill
   the uncovered gaps from the neighbouring province or the ocean-continent boundary (oc_boundaries in the same download),
   or a second source for the continents' crust.
4. **Ridges and trenches, a more natural look** (stage 1, 2026-11-28): see stage 4 above (with the bathymetry).

## Log

- 2026-12-12: **Hurricanes layer** (improvement idea 1): NOAA IBTrACS v04r01 (public domain) -> data/earth/storms.json (tools/build_storms.py, 490 KB): every storm since 1980 that reached category 3 (1,118), shown in the month of its peak with the month bar, coloured along the track by Saffir-Simpson category; 31 famous storms (Katrina, Haiyan, Tip, Bhola, Tracy...) always shown, bolder and named, with hand-written facts. Group "Storms". **Rivers** zoomed in: data/earth/rivers-detail.json (6,640 more pieces from Natural Earth's 1:10m and regional sets, loaded past 8 px a degree). Still waiting: drainage basins (HydroSHEDS licence unchanged, checked 2026-12-12), the measured ice-age ice sheets (Batchelor et al.: still no scriptable download), the monsoon's turbulence (idea 2, not started).

- 2026-11-28: stage 1 built and tested (see "Stage 1: done" above).
- 2026-12-06: **stage 5, Rewind to Pangea, built** on branch `pangea` (see "Stage 5" above).
- 2026-11-29: **stage 2 built (currents and winds), in the preview, not pushed.** Two layers: **Ocean currents** (28, warm orange
  / cold blue) and **Winds** (the six wind belts as curved streamlines all round the world, and four jet streams), drawn by
  hand in tools/build_flows.py from the standard circulation maps (general shapes, not measured) -> data/earth/currents.json,
  winds.json (85 KB, cached for offline). Dashes flow along each line on a canvas of their own over the map (#earthAnim:
  only it redraws, about 30 times a second; nothing while the app is hidden; still dashes when the phone asks for less
  motion), with a faint track and small arrowheads on the map so the direction shows even when still. Cards: speed,
  warm or cold, ocean, facts, a note; the wind belts' and jet streams' cards show the three circulation cells (Hadley,
  Ferrel, Polar) side on, the belt's own cell lit, a jet stream marked where two cells meet. Groups: Oceans now includes
  the currents; a new "Currents & winds" group. Decisions to check: the Somali Current drawn in its summer direction
  (it reverses with the monsoon); the North Pacific Current marked warm (it's mild); the wind belts drawn every 30° of
  longitude over land and sea alike (a textbook picture, not the day's weather); no monsoon or local winds yet.
- 2026-11-29 (later), the user's changes to stage 2: **shapes** tell them apart: currents are ribbons with dashes moving along
  them and solid arrowheads, winds trails of moving dots with open arrowheads. **Seasons:** a month bar on the map (top
  left: back, the month, on, play/pause; it plays through the year, one month every 2.5 s, from the current month; a
  tap on back or on stops it; still when the phone asks for less motion). The wind belts and jet streams move with the
  tropical rain belt (about 5° each way, furthest north in July and August; the northern polar jet twice as far); the
  Indian Ocean's monsoons come and go (south-west June to September, north-east December to March), with their two
  monsoon currents; the Somali Current turns round (south November to March). The Layers panel's ✕ stays at the top.
- 2026-11-29 (later still): the wind dots slowed to under half their speed; every wind line has a faint track the dots
  follow (the polar easterlies start a little further from the poles, where they crowded); the months glide into each
  other (the wind belts move a little every eighth of a month; a monsoon, a monsoon current or the Somali Current's
  other direction fades in or out over the last third of the month; a tap on back or on glides there in 0.6 s). All of
  the currents and winds are on their own canvas now, so the map isn't drawn again as the months go by.
- 2026-11-29: the winds' dots are drawn along the lines projected afresh each frame at the season's exact latitude (no
  steps: the stepped paths made the dots hop along the lines, worst zoomed out); every line gets at least one arrowhead
  (the polar winds had none at world zoom).
- **2026-11-29: stage 2 parked by the user** (in the preview, not pushed; to come back to). Improvements to make then (1 and 2 done later that day; 3 and 4 are under "Improvement ideas" above):
  1. **Arrowheads should move forward along the lines.** As the months change they slide backwards: they're placed at
     fixed distances from each line's start, so when a line shifts and its length on screen changes they drift
     against the flow. Tie them to the flow instead (moving along with the dots, or fixed to points on the line).
  2. **Dots fading in and out** along each stream (each dot fading in at its start and out at its end, or a soft
     fade by age) for a seamless, smoother look, instead of dots popping on and off at the ends of the lines.
  3. **Hurricane simulation, maybe:** tropical cyclones forming over warm seas in their season (Atlantic hurricanes
     June to November, typhoons, cyclones), drifting west with the trade winds and curving away towards the poles,
     spinning the right way for each hemisphere. Could use the real tracks (NOAA's IBTrACS, public domain) for famous
     storms, or a few typical seasonal tracks.
  4. **The monsoon's turbulence, maybe:** the monsoon seasons drawn less smoothly (swirls and changeable flow, the
     onset bursts), so they read differently from the steady trade winds.
- 2026-11-29 (back to stage 2), **improvements 1 and 2 done:** the dots and arrowheads are placed by distance along each
  line on the ground (degrees), not on screen, so they stay on the same stretch of a line as it moves with the seasons (or
  is cut by the globe's edge), and they all move on with the flow (arrowheads too: the currents' with their dashes, the
  winds' with their dots). Their spacing is a power of two in degrees nearest the old spacing on screen, so zooming keeps
  the marks already there and adds more between. Dots fade in over the first three at a line's start and out over the
  last three at its end; arrowheads fade over about 30 px. Short lines still get at least one arrowhead. Still to think
  about: 3 (hurricanes) and 4 (monsoon turbulence).
- 2026-11-29, the user: some arrows faded and flashed back, and the round-the-world winds should loop cleanly. The lines'
  pieces cut at the date line are joined again for the moving marks (they had faded out and in there, and short stubs
  got crowded, flickering arrows); a line that comes back to its start (the jet streams) is a loop: a whole number of
  marks round it and no fading; an arrowhead's direction comes from a little behind to a little ahead (at a line's start
  it could point the wrong way for a moment). The jet streams' second ripple is now a whole number of waves round the
  world too (2.3 times the first had left the polar jet 3.7° out where it met itself).
- 2026-11-28 (later), the user after trying stage 1: the layers are chosen in the Earth tab before Start (still changeable on the map); country borders are the map's Borders chip, not in the Layers panel; the card folds away to just its name (it took too much of the screen). Ridges and trenches should look more natural: ideas under stage 4 (with the bathymetry), nothing built yet.
- 2026-11-28: plan written with the user (their list plus ideas 1–8 and 10–15; biomes left out; games later). The five questions answered the same day; `js/quakes-live.js` written and tested.
- 2026-12-13: **Drainage basins and HydroSHEDS rivers** (the user, 2026-12-12: "use it", knowing the licence). tools/build_hydro.py: HydroBASINS level 5 -> data/earth/basins.json (2.8 MB, 1 MB gzipped; 165 basins over 100,000 km2, 60 named after their river; the rest one shape per ocean), coloured by the ocean the water reaches (Caspian and other closed basins: inland). HydroRIVERS (reaches draining 10,000 km2+) -> data/earth/hydrorivers.json (796 KB), loaded zoomed in on the Rivers layer, replacing rivers-detail.json; finer reaches (2,000 km2+) in 47 tiles of 30 degrees (data/earth/hydrorivers/, 1.6 MB), loaded past 30 px a degree. Neither is in the service worker's shell: cached when first used. The licence's required statement is on the cards and in CREDITS.md. Clause 2.1.2 (end users bound by terms at least as protective): terms.html, the user's choice 2026-12-13. Fixed on the way: seas.json gave 11 enclosed seas the wrong ocean (the Black Sea "Indian", the Gulf of Bothnia "Arctic"...): OCEAN_FIX in build_earth.py. Rivers game: Natural Earth's "Paraná River" is the lower Paraná plus the Paraguay, now cut at their meeting; same-named rivers get their country ("Mackenzie (Australia)"); Wikidata ids only join pieces within 4 degrees.
