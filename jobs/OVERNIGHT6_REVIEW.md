# Overnight run 6 – review

The queue is [OVERNIGHT6.md](OVERNIGHT6.md). The work is on branch `overnight6` in the worktree
`../Geography_Game-overnight6` and isn't pushed.

## Summary

(written in item Z)

## Sensitive timelines: user check before release

- **Germany, 1815–1990 (story `germany`).** Nazi Germany's flags: black, white and red 1933–1935, the swastika flag
  from September 1935, and the swastika flag again on the hatched "Occupied by Nazi Germany" lands 1939–1944. Each card
  says "Flags shown for historical accuracy". The 1942 Holocaust moment says "In the Holocaust, Nazi Germany murders
  around six million Jews, and millions of others.", with Auschwitz and Treblinka labelled. The 1945 card for "Land lost
  in 1945" says "Most Germans there fled or were expelled". East Germany's flag gains the hammer and compass in October
  1959. Check the wording and the flags as shown (see CREDITS.md, "Historical flags").
- **Japan, 1868–1990 (story `japan`).** These need checking:
  - **The army's rising-sun war flag** is shown on the hatched "Occupied by Japan" lands (1937–1945), with "shown for
    historical accuracy" on the card.
  - **Nanjing, 1937:** "Japanese troops massacre civilians and prisoners: estimates of the dead run from 40,000 to over
    300,000". The range is from Wikipedia's article: the Tokyo tribunal estimated more than 200,000, newer estimates
    say 100,000–200,000, and others run from 40,000 to over 340,000.
  - **The atomic bombs:** radiation symbols on Hiroshima and Nagasaki, and "killing 150,000 to 246,000 people, most of
    them civilians".
  - **The Kurils dispute:** the 1945 card for "Lost in 1945" says the Kurils went "to the Soviet Union; Japan still
    claims the four southernmost islands". The southern Kurils are drawn as Japan's 1855–1945 and not coloured after 1945.
  - **Taiwan in 1945:** the same card says Taiwan went "to the Republic of China".
  - **Korea:** "Japan annexes Korea. Its rule there lasts 35 years."
  - **Manchukuo** is called "a puppet state of Japan".

## Decisions to check

- **T0: stories play in the time machine**, on its world map of that year (Cliopatria drawn faintly behind), not on a
  country's own map. A country's story is opened from a "▶ <story title>" button on its Learning card on the world map
  (shown only where a story exists), from the new "Stories and timelines" list at the top of More games › History, and
  an empire's from "▶ Play its story" on its time-machine card. *Alternative:* country stories on the country's own map
  (but most stories reach past today's borders, so the world map fits better).
- **T0: ✕ on a story** opened from the list leaves you in the time machine (its own slider back); opened from a Learning
  card, ✕ takes you back to that card. *Alternative:* always back to where it was opened from.
- **T0: border pairs are stored in the timeline file** (`PAIRS = True` in its module) for maps whose own file has none
  (only `au-states.json` had them). Brazil's timeline still draws all of today's borders, as before; adding its pairs
  would show only the borders that existed each year (a small, visible improvement, left for the user to approve).
- **T1 Germany: one colour for "Germany" in every era.** Purple is used for Prussia, the North German Confederation,
  the Empire, Weimar, Nazi Germany and today's Germany, so the eye follows one country. East Germany is red and West
  Germany blue, as decided. Austria is gold, other Confederation states sage, Zollverein members green, lost lands
  orange, and the Saar, Danzig and Berlin's four sectors slate. *Alternative:* a different colour for each regime.
- **T1 Germany: Cliopatria's yearly shapes as one-year pieces.** Where Cliopatria's shape changes every year (Nazi
  Germany 1938–1944), each year is its own piece (`reich1939`...`reich1944`, `occ1939`...). It is cut into the Reich
  (Germany in 1937, Austria, the Sudetenland and Czech lands, the annexed Polish lands, Memel, Luxembourg,
  Alsace-Moselle, Eupen-Malmedy and northern Slovenia) and "occupied" (the rest). *Alternative:* Cliopatria's states drawn
  whole (POL rows): that needs a clip each frame, and it was too slow (see the speed test below).
- **T1 Germany: the Länder lines are hand-drawn and approximate.** These are the 1945–1952 line between the US and
  French zones across Baden-Württemberg, the South Baden / Württemberg-Hohenzollern line, and the line between West and
  East Berlin (`tools/timelines/_de.py`). They're accurate to a few kilometres. *Alternative:* a source with the
  historical Länder borders (none found that is free).
- **T1 Germany: which flags a caption shows.** A moment's caption shows at most 4 flags: those of states that appear at
  that moment, or whose flag has changed since the moment before. Every flag is also in the legend and on the cards.
  *Alternative:* no flags in captions.
- **T1: names on the map avoid each other.** Marker labels are placed first. Then each state's name goes on its biggest
  piece, biggest state first, at its middle or the nearest spot nearby that's still on it and clear of labels already
  placed; if none is clear, the name is left out. *Alternative:* every name, overlaps allowed.
- **T1: the stories speed test is now "story layer under 20 ms, and a whole frame under 50 ms".** The time machine's own
  frame at these views takes about 40–60 ms on this machine, with or without a story, so "every frame under 50 ms" failed
  for reasons outside the story. The story's own layer is timed by itself (0.5–7 ms for Germany), and the slowest whole
  frame is averaged over 5 draws after a warm-up (27–35 ms). *Alternative:* keep the old test and speed up the time
  machine (out of scope).
- **T1 Germany: 27 moments, about 2 minutes**, longer than the 30–90 s Timelines.md suggests, because it covers
  1815–1990. *Alternative:* split it into two stories (1815–1918 and 1918–1990).
- **T1 Germany: the zoomed Berlin moments (1961, 1989) cut the GDR's piece to the 1:50m land**, not the 1:110m land, so
  its coast is coloured when the camera goes in close. The rest of the story stays on the 1:110m land the time machine
  draws.

- **T1: a moment can fall within a year** (1945.47 for Okinawa in June, 1945.6 for the bombs, 1945.67 for the surrender), so
  three 1945 moments can show different states. The time machine shows the whole year; the story's pieces, legend,
  flags and cards follow the moment's exact time, and captions and cards show just the year. *Alternative:* one
  moment per year (the bombs and the surrender would then show the same map).
- **T1 Japan: colours.** Japan is red in every era (the Empire and today's Japan). Its colonies and the South Seas
  Mandate are light red. Land it occupied is hatched light red, with the army's flag. Manchukuo is gold, the Korean
  Empire and the Ryukyu Kingdom teal, and land lost in 1945 orange. Japan under Allied occupation 1945–1952 is slate, with
  no flag: flying the Hinomaru needed the occupation's permission until 1949. Land under US rule is blue, with the US
  flag of the year (48, 49, then 50 stars). *Alternative:* the occupation in Japan's red, hatched.
- **T1 Japan: which Cliopatria years.** The "1942, at its height" moment uses Cliopatria's 1943 shape, because its 1942
  row lacks most of the conquests of early 1942. The 1937 moment uses its 1938 shape (the conquests of 1937–1938).
  French Indochina counts as "Occupied by Japan" from 1941, with a card note that its French officials stayed until March
  1945. Shandong (1914–1922) and northern Sakhalin (1920–1925) aren't shown: no moment falls in those years.
- **T1: cameras fitted above the caption** (`tlkit.view(w, s, e, n)`), because the story's bar covers the bottom ~40%
  of a phone's map. Japan's views use it; Germany's were set by eye and left alone.
- **T1: names stay on screen.** A state's name isn't drawn off the map's edge or under the story's bar; it moves to a
  spot nearby, or is left out. A marker's label flips to the left of its icon at the map's right edge.
- **T1: pieces of small islands are drawn without an outline** (`isl=1`): Okinawa, Amami, Ogasawara, the Kurils and the
  mandate. The white outline that separates neighbouring states covered their fill.
- **T1 Japan: 23 moments, about 1¾ minutes** (the same reason as Germany's).
- **T1 Mexico: one timeline on Mexico's own map, not a story.** Mexico_plan.md asks for "Mexico's expansion and
  decline", like Russia's, and for the states forming. (Timelines.md's kind B says "the world map zoomed around it";
  T0's land timelines are drawn on the country's own map, as Russia's is, and Mexico's map shows its neighbours.) A
  map has one timeline bar, so both are in one land timeline:
  - The land Mexico held outside today's borders is drawn over the map in the history colour. It is red while held
    and faint once lost.
  - Mexico's own states are coloured to show how they formed: a state (the map's colour); "Not yet a state" (beige,
    for a territory or a state not yet made); or another country's then (grey: Chiapas before 1824, the Republic of
    Yucatán 1841–1848).
  - The states that change in a year are highlighted blue, as on the US timeline.
- **T1 Mexico: the lost land is drawn with today's US states**, cut at the old borders: the Adams–Onís line (the
  Arkansas River, then the 42nd parallel) and the Gila River.
  - Eastern New Mexico, south-west Kansas, the Oklahoma panhandle and parts of Colorado and Wyoming are shown as
    Mexico's until 1848. Texas claimed them from 1836 but never held them.
  - All of today's Texas is shown lost in 1836, though Mexico held the land south of the Nueces until 1846. The Texas
    card says so.
- **T1 Mexico: the Gadsden Purchase is drawn bigger than its stated size.** Wikipedia gives 29,640 sq mi (76,770 km²).
  The land between the Gila (and about 32°22′ N in New Mexico) and today's border measures about 95,000 km². The
  shape follows the river, as maps of the purchase do.
- **T1 Mexico: simplifications.**
  - The centralist years (1835–1846), when the states became departments, aren't shown: the states stay as they were.
  - Yucatán rejoined Mexico in 1843–1846. This is left out: "Territorial evolution of Mexico" gives 1841–1848.
  - Guerrero (1849) was made from parts of three states. It's drawn as coming from the State of Mexico.
  - Quintana Roo was divided between Yucatán and Campeche in 1931–1935. Its card says so, but its borders stay drawn.
  - Soconusco (part of Chiapas, which joined in 1842) isn't shown.
- **T1 Mexico: the map opens on Mexico**, so at first California and the north-west of the lost land are off the
  left edge: pinch out to see them. Land timelines have no camera of their own, and adding one would change how the
  map opens.
- **T1 Mexico: the flags** are on 9 captions, all public domain, because land timelines show no credit line:
  - the First Mexican Empire (1821), the Republic (1823 and 1867), the Second Empire (1864) and Mexico in 1917
  - Texas (1836) and Yucatán (1841)
  - the US with 27, 29 and 31 stars (1845, 1848, 1853)

  The Federal Republic of Central America's flag (CC BY-SA) is left out.
- **T1: a part's card for another country's land now says "(not part of Mexico then)"** (the timeline's `who`, or
  "the country"). It used to say "(not yet part of the country)", which was wrong for Yucatán's breakaway. This also
  changes the wording for East Germany's Länder on `de` (1952–1990).
- **T1: the blue "changed this year" highlight now marks only parts of the country.** It no longer marks a part that
  left it or became a territory. On `de` that means the eastern Länder aren't highlighted in 1952, when they went into
  the GDR's districts. They are highlighted in 1990.

## Waiting for data

## Problems

- **Cliopatria's labels for German states are odd** (worked around in the Germany story; recorded for later stories):
  - 470 "German Confederation" is Prussia's land, and its 1815–1819 row includes Hanover.
  - 1005 is Prussia with its 1866 annexations ("North German Confederation" 1868–1870).
  - 144 "British Empire" includes Hanover 1820–1839.
  - 797 is Neuchâtel (Prussian 1815–1857).
  - Dates are sometimes a year out.
- **Cliopatria has no Japan 1946–1952.** The "Empire of Japan" (391) ends in 1945 and "Japan" (620) starts in 1953, so
  the time machine's own map shows Japan empty in those years. The Japan story draws its own pieces, so it isn't
  affected. Cliopatria's Empire of Japan also takes in Manchukuo and the occupied lands (the story splits them out).

## Per item

### S0 Setup (2026-12-19)

- C: had 125 GB free (the rule is 8 GB).
- Worktree `../Geography_Game-overnight6` on branch `overnight6`, made from main 610c6125.
- `tools/downloads` in the worktree is a **directory junction** to the main folder's `tools/downloads` (git-ignored),
  so builders find the shared downloads. **Before removing this worktree, delete the junction first with
  `rmdir tools\downloads`** (that removes only the link), so nothing follows it into the main folder's downloads.

### T0 One timeline engine (2026-12-19)

- **One engine, `js/timelines.js`**, three kinds, each a packed file in `data/timelines/<id>.json` listed in
  `data/timelines/index.json` (loaded on demand, not precached):
  - `parts` (a country map's own parts forming, joining, splitting, merging; US, Australia, Brazil),
  - `land` (land held over time on the country's own map; Russia), able to show several holders in their colours,
  - `story` (a guided story on the time machine's map: camera keyframes, captions, markers, holders with colours and
    dated historical flags, pieces and/or Cliopatria states, the world of that year drawn faintly behind).
- **Builder:** `tools/build_timelines.py` with one module per timeline in `tools/timelines/` (`tools/tlkit.py` holds the
  shape helpers: today's countries, Natural Earth provinces, the app's own map parts, Cliopatria's states, border pairs).
  `tools/build_ru.py` now writes `data/timelines/ru.json`; the old `data/ru-history.json` is gone.
- **app.js special cases removed** (`TL_MAX`, `tlKind`, `tlYear`, `setTimeline`, `setRuTimeline`, `AU_TL`, `BR_TL`,
  `isUnformed`, `tlBorders`, `joinYears`...); the app now calls `GG.Timelines.bar.openFor(map)` and asks it which parts
  hide, which are new and how they're filled.
- **Port proved:** the old and new apps (a detached copy of the S0 commit beside the new one) were shot at 5 years each
  of the US, Australia, Brazil and Russia, plus at open: **identical canvas pixel hashes** at every one, and identical
  labels, legends, taps, arrows and Play. Two small intended fixes: the arrows' labels on the US/Australia/Brazil bars
  now say "Previous/Next state to join" (they said "change"), and a part's card no longer adds a note naming itself.
- **Marker set** (drawn on the canvas, no image files): battle swords, capital, city, white flag, radiation symbol,
  treaty scroll, crown, ship, star, wall, a label, and a historical flag (from `data/flags/hist/`).
- **Tests:** new `timelines` suite (39 checks: every file sound, years in order, every part on its map, each stop draws
  under 50 ms and says its year, parts not yet formed can't be tapped, ‹ › and Play, the US/Russia wording, a tap on
  Lithuania in Russia's 1795) and `stories` suite (every story opens, each moment shows its caption and year and draws
  under 50 ms, taps, ‹ ›, ✕, Play, leaving the time machine ends it; vacuous until T1). Quick set: **610 passed, 1
  failed**, the known perf timing (world flat Europe 2.97 ms; it was 2.95 ms on the unchanged code, so it's this
  machine, not the change).

### T1 Germany (2026-12-19)

- **Story `germany`, "Germany, 1815–1990"** (`tools/timelines/germany.py`, 99 KB, 27 moments). It runs from the
  German Confederation and the Zollverein, through the wars of 1864, 1866 and 1870, the Empire, Versailles, the Saar and
  Danzig, Nazi Germany's annexations and conquests year by year (occupied lands hatched), and the Holocaust. Then come
  the 1945 surrender (white flag), the four zones and Berlin's sectors, the Saar Protectorate, the two states, the Saar
  joining in 1957, the Wall (zoomed in on Berlin) and its fall, and reunification. It opens from Germany's Learning card
  and the "Stories and timelines" list.
- **Parts timeline `de`, "Germany's Länder, 1945–1990"** on Germany's own map. It shows the Länder forming in 1945–1947,
  Württemberg-Baden, South Baden and Württemberg-Hohenzollern merging into Baden-Württemberg in 1952, the eastern
  Länder merging into the GDR's districts in 1952, the Saar joining in 1957, and the eastern Länder and Berlin in 1990.
  The 1945–1952 inner lines and the Berlin line are drawn as timeline `lines` (new in the builder and engine).
- **Historical flags:** 43 flags from Wikimedia Commons in `data/flags/hist/` (320 px WebP), with each file's author and
  licence checked through the Commons API and kept in `credits.json`. They are fetched by `tools/fetch_hist_flags.py`
  from the list in `tools/hist_flags.py`, which also has the flags for Japan and Mexico. A state's card shows its flag's
  credit. CREDITS.md has a new section on the flags and §86a.
- **Engine changes (`js/timelines.js`):**
  - flags beside captions and in legends (at most 4 per caption)
  - names placed so they don't cover each other or the markers' labels
  - a piece's name on its biggest polygon
  - pieces drawn without a clip each frame (the builder cuts them to the time machine's 1:110m land)
  - `lines` for parts timelines
  - the time machine ignores a year that loads after a story has closed (it threw an error)
- **Tests:** `stories` now checks that Play reaches the last moment and stops, and times the story layer separately
  (see "Decisions to check"). `timelines` covers `de` (bar, stops, arrows, Play).
- Checked in the real app with screenshots at 1834, 1919, 1938, 1942 (both moments), 1945, 1947, 1949, 1961 and 1990, in
  light and dark mode, and on the Nazi Germany card (flag, note, credit).

### T1 Japan (2026-12-19)

- **Story `japan`, "Japan, 1868–1990"** (`tools/timelines/japan.py`, 60 KB, 23 moments). It runs from the Meiji
  Restoration through Hokkaidō (1869), the Kurils (1875), Ryukyu (1879), Taiwan (1895), the Russo-Japanese War and the
  Korean protectorate (1905), Korea's annexation (1910) and the South Seas Mandate (1919). Then come Manchukuo (1932),
  the war in China and Nanjing (1937), Pearl Harbor (1941), the greatest extent and Midway (1942), Saipan and Leyte
  (1944), Iwo Jima and Okinawa, the atomic bombs (radiation symbols), and the surrender (white flag). After the war: the
  occupation and the 1947 constitution, independence in 1952 (Okinawa and Ogasawara under US rule), the Shinkansen and
  the Olympics (1964), Ogasawara (1968) and Okinawa (1972) returned, the Walkman (1979) and the bubble (1990). It opens
  from Japan's Learning card and the "Stories and timelines" list.
- **Engine changes:** moments within a year, cameras fitted above the caption (`tlkit.view`), names kept on screen,
  marker labels that flip at the edge, island pieces with no outline, and a `clip="50"` option for pieces with islands
  or a close-up coast (`tlkit.tidy`).
- **Facts** checked against Wikipedia's articles on the bombings, Nanjing, the 1875 treaty, the Ryukyu Kingdom, Hokkaidō,
  the Bonin and Amami Islands, the Okinawa reversion, the South Seas Mandate, Kwantung, Manchukuo and the bubble (cited
  in the module's docstring). One claim was dropped: "the world's second-largest economy by 1968", which the sources
  don't agree on.
- **Tests:** stories 18/18 alone (Japan's layer 7.3 ms at worst, a whole frame 33.7 ms), timelines 49/49. One quick-set
  run (3 pages at a time) failed Japan's whole frame: 66 ms at the 1942 globe view, where the time machine alone
  draws in 22–47 ms. The wartime pieces then moved to the 1:110m land (the story's layer there 6 ms), and the suite
  passes. **The whole-frame check can still fail under the quick set's parallel load:** that is the time machine's own
  frame. Checked in the real app with screenshots of every moment and of the "Occupied by Japan" card (flag, note,
  credit).

### T1 Mexico (2026-12-19)

- **Land timeline `mx`, "Mexico's expansion and decline"** (`tools/timelines/mx.py`, 49 KB, 26 stops), on Mexico's
  own map:
  - **The land:** independence (1821); Central America in the Mexican Empire (1822–1823); Texas (1836); the Republic
    of Yucatán (1841–1848); the land lost to the US in 1848; the Gadsden Purchase (1853).
  - **The states forming:** the 1823–1824 states, then Sonora and Sinaloa (1830), Aguascalientes (1835, 1857),
    Guerrero (1849), Colima and Tlaxcala (1856), Nuevo León and Coahuila (1857–1864), Campeche (1858, 1863),
    Hidalgo and Morelos (1869), Tepic/Nayarit (1884, 1917), Quintana Roo (1902, 1931, 1935), Baja California (1952),
    and Baja California Sur and Quintana Roo (1974).
  - **Captions:** Maximilian's empire (1864–1867) and the 1917 constitution, with the flags of their years.
- **Engine changes:**
  - A land timeline can carry `PARTS` (builder and `js/timelines.js`): borders, fills, card notes, and a "Not yet a
    state" key in the legend.
  - A tap on a `base` piece goes to the part under it while the parts are shown (`js/app.js`).
  - Land timeline stops can show flags (`"f"`).
  - The card wording and the highlight changes are under "Decisions to check".
- **Facts** are from "Territorial evolution of Mexico", "List of states of Mexico" and "Gadsden Purchase" (English
  Wikipedia, in `tools/downloads/mx/wiki/`). Campeche's 1858 split and Quintana Roo's 1931–1935 division were added
  from the first.
- **The draw-time check is now best of 3 at the slowest stop.** A quick-set run failed "ru: no stop takes 50 ms to
  draw" at 119 ms. Russia's slowest stop takes 38 ms alone; the quick set runs three pages at a time. The slowest stop
  is now timed again three times and the best time counts.
- **Tests:** `timelines` 62/62. It now also checks parts on land timelines, Mexico's 1836 caption, its legend, a tap
  on Texas in 1840, the card note on Sonora in 1826 ("part of Sonora and Sinaloa"), and that Yucatán can't be tapped
  in 1845. `stories` 18/18.
- Checked in the real app with screenshots at 1821, 1822, 1823, 1824, 1836, 1841, 1848, 1853, 1857, 1858, 1902, 1931,
  1974 and today, and of the Texas and Gadsden cards.
