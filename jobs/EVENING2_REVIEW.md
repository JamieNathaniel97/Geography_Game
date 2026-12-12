# Evening run 2 review (started 2026-12-12)

The queue is [EVENING2.md](EVENING2.md). The summary goes here at the end (N11).

## Summary

Run on 12 December 2026 (with a pause while the user was offline). Branch `evening2`, merged into main and pushed at
the end (the user: "work through jobs/EVENING2.md, then push"). CACHE `gaia-quest-v105`.

**Built**
- **N1** Ongoing wars checked against December 2026 news: the Gaza war is still ongoing (ceasefire with near-daily
  strikes; deaths 76,000–77,000 with sources); 7 recent wars added (the 2026 Iran war, the 2026 Lebanon war, the
  Afghanistan–Pakistan war, the Twelve-Day War...).
- **N2** History fixes: 159 places changed from buildings and districts to towns (Napoleon: Saint Helena; Washington:
  Popes Creek; Turing: London), the building kept on the card; the map stays still when the keyboard opens; answers
  never zoom in closer than 12°.
- **N3** Airport codes: city and country in the review; an end-of-game answers list that shows each airport on the map.
- **N4** One clear "‹" back button at the top left of every screen with a way back.
- **N5** Famous people: 4 choices, the wrong ones from the answer's group (82 hand-written groups).
- **N6** Earth mode offline: volcano notes in the install; "Download for offline" for the sea ice and drain tiles.
- **N7** Countries of 1914, 1938 and 1960: Find and Name games (56, 72 and 113 states; colonies count as their ruler).
- **N8** Landmark games: Where is it?, Which landmark?, and the photo game (198 landmarks).
- **N9** Wars: 292 (was 123), 203 of 214 battles linked; years cross-checked with the Wikidata API.
- **N10** Tutorial demos for 16 games, tested, **not recorded**: run `python tools/record_tutorials.py` (it needs a local
  server, which I wasn't allowed to start).

**Tests:** full run 3,801 passed, 7 failed, all speed timings (about 1.7× slower across the board while the machine
was busy). On their own the drawing timings pass; startup is slow on main too right now (main 1,634 ms, this branch
1,583 ms, baseline 781 ms). Two real failures found by the full run (taps on the China and Kyrgyzstan maps, caused by
N2's keyboard fix) were fixed: the fix now applies only while an answer box has focus.

**Decisions to check** (details under each item below): the Gaza and other ongoing-war statuses; the place rule
(districts become their city, separate towns stay); Thomas Paine as a Founding Father; the three years' dates and who
counts as a state (no Tibet, Mongolia from 1938, Spain one country in 1938, dominions British in 1914); 226 of the 292
wars marked `check: true`; no built years on the landmark cards yet; "Download for offline" as a button, not in the
install.

**Not checked by eye:** the back buttons' layout and the tutorial demos' taps (no screenshots or recordings allowed).

## Decisions to check

## Waiting for data

- Wikidata's query service (WDQS) still rate-limits to 1 request a minute (an outage rule), so the wars' and
  historical states' Wikidata fetch (`tools/fetch_history_wikidata.py`) hasn't run. Its years were cross-checked through
  the Wikidata API instead (N9).

## Problems

## Log

- **N0 Setup:** 133 GB free on C:. The merged `Geography_Game-evening` worktree and the `evening1` branch removed;
  worktree `../Geography_Game-evening2` on branch `evening2` from main (a8fdf10).
- **N1 Ongoing wars check (searched 12 December 2026):**
  - **Gaza war: still ongoing.** The ceasefire of October 2025 nominally holds, but Israel carries out near-daily
    strikes; at least 1,400 Palestinians had been killed since it began by 20 October 2026 (Wikipedia), over 1,700 by
    the Health Ministry's later count. Israel holds about 65% of the Strip. Phase two of the 20-point plan (formal end of
    the war, reconstruction) is still being negotiated; Israel's new prime minister, Gadi Eisenkot (sworn in 10 December
    2026), says the war's aims are not achieved. **Deaths:** 76,000–77,000 = the Gaza Health Ministry's 74,808
    Palestinians (latest count found, late 2026; 74,016 on 27 September 2026) plus about 2,000 Israelis. Sources:
    [CFR tracker](https://www.cfr.org/global-conflict-tracker/conflict/israeli-palestinian-conflict),
    [Wikipedia: Gaza war](https://en.wikipedia.org/wiki/Gaza_war),
    [Al Jazeera, 6 Dec 2026](https://www.aljazeera.com/news/2026/12/6/israel-kills-fifth-hamas-chief-highlighting-gazas-ceasefire-trap-zone),
    [Times of Israel, 10 Dec 2026](https://timesofisrael.com/liveblog-december-10-2026),
    [Responsible Statecraft](https://responsiblestatecraft.org/international-stabilization-force-gaza),
    [Boston Globe, 27 Sep 2026](https://www.bostonglobe.com/2026/09/27/world/palestinian-death-toll-in-gaza-war-rises-above-74000-since-the-war-began/).
  - **Russo-Ukrainian War: ongoing.** Strikes on 11 December 2026 (25 killed in Zaporizhzhia); a holiday truce and a
    1,702-for-1,702 prisoner swap announced; peace talks continue
    ([Al Jazeera, 11 Dec 2026](https://www.aljazeera.com/news/2026/12/11/kushner-says-considerable-work-left-to-end-ukraine-war),
    [NST](https://www.nst.com.my/world/world/2026/12/1597289/russia-hits-ukraine-buses-killing-25-putin-agrees-holiday-truce)).
  - **Sudanese civil war: ongoing** (RSF raids in South Kordofan, 8 Dec 2026; the army chief rejects a deal)
    ([Al Jazeera](https://www.aljazeera.com/news/2026/12/8/rsf-raids-in-south-kordofan-kill-14-civilians-force-thousands-to-flee),
    [Mada Masr](https://www.madamasr.com/en/2026/12/11/news/u/scaled-back-un-arms-embargo-still-stalls-sudan-folded-into-us-defense-bill-petroleum-minister-out-in-govt-reshuffle-after-leading-china-fuel-push-zalingei-prison-break-underlines-rsf-political-woes/)).
  - **Myanmar civil war: ongoing** (airstrikes killing over 70 civilians in three days;
    [Crisis Group](https://www.crisisgroup.org/sco/global/our-radar)).
  - **Yemeni civil war: kept ongoing.** One report (Democracy Now, 9 Dec 2026) says the Houthis struck a skyscraper in
    Riyadh; not corroborated by a second source, so not used.
  - **Added (all `check: true`):** the **2026 Iran war** (US and Israel vs Iran from 28 February 2026; ceasefire from
    April broke down in July; strikes since; ongoing, sources disagree on how far the ceasefire still holds:
    [Wikipedia](https://en.wikipedia.org/wiki/2026_Iran_war), [CFR](https://www.cfr.org/global-conflict-tracker/conflict/confrontation-between-united-states-and-iran));
    the **2026 Lebanon war** (from 2 March; temporary ceasefire 16 April, strikes since; ongoing:
    [Wikipedia](https://en.wikipedia.org/wiki/2026_Lebanon_war), [CFR](https://www.cfr.org/global-conflict-tracker/conflict/political-instability-lebanon));
    the **Afghanistan–Pakistan war** (from 26–27 February 2026; ongoing per reports of clashes in October and November,
    but I found nothing dated after March from a major outlet: **check**;
    [PBS](https://www.pbs.org/newshour/world/pakistan-defense-minister-says-country-is-in-open-war-with-afghanistan-after-latest-strikes),
    [CSIS](https://www.csis.org/analysis/why-did-pakistan-announce-open-war-against-taliban));
    the **Twelve-Day War** (June 2025, 960–1,100 dead: Iran's government 935–1,060, Israel 28;
    [Times of Israel](https://www.timesofisrael.com/the-israel-iran-war-by-the-numbers-after-12-days-of-fighting/));
    the **Israel–Hezbollah conflict 2023–2024**; the **India–Pakistan conflict** (May 2025); the
    **Cambodia–Thailand border conflict** (July 2025). The last three are from memory of well-reported events, with
    no death toll yet: check them.
  - Not added: renewed fighting in **Tigray** (from January 2026, reported by one source) and **Mexico's** cartel
    violence (an escalation, not a new war). 130 wars now; 8 ongoing; `asOf` stays "December 2026".
- **N2 History mode fixes:**
  - **Places:** `tools/people_towns.py` already walked from a building up to its town, but missed places whose parent
    is an island or a county (Longwood House is directly in Saint Helena; the Washington Birthplace National Monument is
    in Westmoreland County, which the walk skips on purpose), and districts that Wikidata calls settlements (Maida
    Vale). I listed every person's places that aren't plain towns (147), plus every place inside 13 big cities that
    isn't named after the city, and wrote a hand table (`DISTRICT`, `PLACE_FIX`, applied by `by_hand`). **159 places
    changed**; the old name is kept as `bdet`/`ddet` and shown on the card: "Born: London (Maida Vale), 1912".
    - Rule: a district inside a big city becomes the city (Kensington, Chelsea, Marylebone -> London; Manhattan,
      Brooklyn, the Bronx, Queens -> New York City; Passy -> Paris; Shinjuku -> Tokyo; Stockholm's parishes ->
      Stockholm). A building, estate, street, hospital or parish becomes its town (Monticello -> Charlottesville,
      The Hermitage -> Nashville, Balmoral Castle -> Ballater, Greenwich Palace -> Greenwich, Calvary -> Jerusalem).
    - **Left as they are (decisions to check):** separate towns inside a city's area (Beverly Hills, Santa Monica,
      Burbank, Bromley, Twickenham, Enfield, Downe, Neuilly-sur-Seine, Hoboken, Salford); villages known on their own
      (Yasnaya Polyana, Peredelkino, Monroe Hall, Shadwell); forts (Fort Sill, Fort Robinson); islands, seas and rivers
      where people died (Pacific Ocean, Gulf of La Spezia, Kos, Lesbos); and the vague ancient ones with nothing better
      (Babylonia, Roman Empire, Gallia Narbonensis). Mount Vernon became "Mount Vernon, Virginia" (same spot).
    - Battles and shipwrecks have no place names (only positions), so there was nothing to fix there.
  - **The keyboard jump:** `MapView.resize()` now keeps the same place in the middle at the same scale when only the
    height changes (the keyboard opening, the address bar sliding). Before, the globe's size followed the shorter side,
    so a keyboard halving the height zoomed the map out and moved it. This covers every game with typing.
  - **Battle zoom:** the view of an answer (and of the "which battle?" prompt) is never closer than 12° across. It was
    4° for the answer, so a close guess zoomed in until the country around it was lost.
  - Tests (history suite, +7): Napoleon, Washington and Turing's places; no place is a building, street or parish;
    the building kept as a detail; the map keeps its centre and scale when the height shrinks with the box focused;
    a battle shows at least 10° across. Quick set: 406 passed, 0 failed.
  - The full list of changed places:
    Jesus Christ: Calvary -> Jerusalem; Isaac Newton: Kensington -> London; Abraham Lincoln: Sinking Spring Farm -> Hodgenville, Kentucky; Napoleon: Longwood House -> Saint Helena; Mahatma Gandhi: Gandhi Smriti -> New Delhi; Joseph Stalin: Kuntsevo Dacha -> Moscow; George Washington: George Washington Birthplace National Monument -> Popes Creek, Virginia; George Washington: Mount Vernon -> Mount Vernon, Virginia; Winston Churchill: 27 And 28, Hyde Park Gate Sw7 -> London; Charlie Chaplin: Walworth -> London; Elizabeth II: 17 Bruton Street -> London; Elizabeth II: Balmoral Castle -> Ballater; Charles Dickens: Landport -> Portsmouth; Hans Christian Andersen: Rolighed -> Copenhagen; Thomas Jefferson: Monticello -> Charlottesville; Nikola Tesla: Manhattan -> New York City; Lord Byron: City of Westminster -> London; Agatha Christie: Ashfield -> Torquay; Theodore Roosevelt: Manhattan -> New York City; Elizabeth I of England: Greenwich Palace -> Greenwich; Elizabeth I of England: Richmond Palace -> Richmond; Richard Nixon: Manhattan -> New York City; Alfred Nobel: Jakob and Johannes parish -> Stockholm; Alan Turing: Maida Vale -> London; Alfred Hitchcock: Leytonstone -> London; Hugo Chávez: Hospital Militar de Caracas -> Caracas; Michael Faraday: Newington Butts -> London; Andy Warhol: Manhattan -> New York City; Louis Armstrong: Queens -> New York City; Marcus Aurelius: Vindobona -> Vienna; Victoria: Kensington -> London; Katsushika Hokusai: Honjo -> Tokyo; Akira Kurosawa: Ōi -> Tokyo; Akira Kurosawa: Seijō -> Tokyo; James Madison: Montpelier -> Orange, Virginia; Lyndon B. Johnson: LBJ Ranch House -> Stonewall, Texas; Freddie Mercury: Kensington -> London; Gerald Ford: Gerald R. Ford Birthsite and Gardens -> Omaha; Ingmar Bergman: Fårö parish -> Fårö; Andrew Jackson: The Hermitage -> Nashville; Shinzō Abe: Shinjuku -> Tokyo; Herbert Hoover: Manhattan -> New York City; Isaac Asimov: Manhattan -> New York City; George Frideric Handel: Westminster -> London; Alexander Graham Bell: Beinn Bhreagh -> Baddeck; Stanley Kubrick: The Bronx -> New York City; Stanley Kubrick: Childwickbury Manor -> St Albans; T. S. Eliot: Kensington -> London; Richard Feynman: Queens -> New York City; Lewis Carroll: The Chestnuts -> Guildford; John Milton: City of London -> London; John Milton: St Luke's -> London; Guy de Maupassant: Passy -> Paris; Bertolt Brecht: East Berlin -> Berlin; Saint Peter: ancient Roma -> Rome; Selma Lagerlöf: Östra Ämtervik church parish -> Östra Ämtervik; Selma Lagerlöf: Östra Ämtervik church parish -> Östra Ämtervik; Audrey Hepburn: Rue Keyenveld – Keienveldstraat -> Brussels; Judy Garland: Chelsea -> London; John Stuart Mill: Pentonville -> London; Eleanor Roosevelt: Manhattan -> New York City; Eleanor Roosevelt: Manhattan -> New York City; John Steinbeck: Q189074 -> New York City; William Howard Taft: Washington metropolitan area -> Washington, D.C.; Elizabeth Taylor: Hampstead Garden Suburb -> London; Carl Sagan: Brooklyn -> New York City; Sean Connery: Simpson Memorial Maternity Hospital -> Edinburgh; John Keats: City of London -> London; Bhumibol Adulyadej: Mount Auburn Hospital -> Cambridge, Massachusetts; James Buchanan: Stony Batter -> Mercersburg, Pennsylvania; Daniel Defoe: City of London -> London; William Wordsworth: Rydal Mount -> Rydal; Leonid Brezhnev: Zarechye -> Moscow; Walter Scott: Abbotsford House -> Melrose; Mary Shelley: Somers Town -> London; David Bowie: Brixton -> London; David Bowie: Manhattan -> New York City; Jimi Hendrix: Kensington -> London; Tupac Shakur: Manhattan -> New York City; Milton Friedman: Brooklyn -> New York City; Toni Morrison: The Bronx -> New York City; Thomas Paine: Manhattan -> New York City; Ada Lovelace: Marylebone -> London; Malcolm X: Manhattan -> New York City; Thomas More: Tower Hill -> London; Mary Wollstonecraft: Spitalfields -> London; Herman Melville: Manhattan -> New York City; Caligula: Palatine Hill -> Rome; Emily Brontë: The Brontë Birthplace -> Thornton; Amy Winehouse: London Borough of Camden -> London; J. Robert Oppenheimer: Manhattan -> New York City; Hannah Arendt: Manhattan -> New York City; Ayn Rand: Manhattan -> New York City; Joseph Brodsky: Brooklyn -> New York City; Ingrid Bergman: Hedvig Eleonora parish -> Stockholm; William James: Manhattan -> New York City; Jane Goodall: Hampstead -> London; Tycho Brahe: Knutstorp Castle -> Svalöv; John Wayne: Westwood -> Los Angeles; Saul Bellow: Lachine -> Montreal; George VI: York Cottage -> Sandringham; Henry VIII of England: Greenwich Palace -> Greenwich; Edvard Munch: Ekely -> Oslo; Joseph John Thomson: Cheetham Hill -> Manchester; Astrid Lindgren: Vimmerby Parish -> Vimmerby; Astrid Lindgren: Gustav Vasa parish -> Stockholm; Greta Garbo: Katarina church parish -> Stockholm; G. K. Chesterton: Kensington -> London; J. D. Salinger: Manhattan -> New York City; Ivan the Terrible: Kolomenskoye -> Moscow; Rosalind Franklin: Notting Hill -> London; Rosalind Franklin: Chelsea -> London; Robert Boyle: Lismore Castle -> Lismore; Arthur Miller: Q189074 -> New York City; Charles Babbage: Walworth -> London; Charles Babbage: Marylebone -> London; Fridtjof Nansen: Vestre Aker -> Oslo; Fridtjof Nansen: Polhøgda -> Lysaker; Christopher Lee: Belgravia -> London; George Berkeley: Dysart Castle -> Thomastown; Charles I of England: Dunfermline Palace -> Dunfermline; Mae West: Brooklyn -> New York City; Richard I of England: Beaumont Palace -> Oxford; Frank Zappa: Laurel Canyon -> Los Angeles; Mary, Queen of Scots: Linlithgow Palace -> Linlithgow; Thomas Henry Huxley: Ealing -> London; Heath Ledger: Manhattan -> New York City; Al Capone: Brooklyn -> New York City; Edward VIII: White Lodge -> Richmond; Pierre-Joseph Proudhon: Passy -> Paris; Gioachino Rossini: Passy -> Paris; Roald Dahl: Llandaff -> Cardiff; Nelly Sachs: Högalid Parish -> Stockholm; Harald V of Norway: Rikshospitalet -> Oslo; Clement Attlee: Putney -> London; Ian Fleming: Mayfair -> London; Jeremy Bentham: City of London -> London; Charles Bukowski: San Pedro -> Los Angeles; Alexander Hamilton: Manhattan -> New York City; Nancy Reagan: Manhattan -> New York City; Robert Baden-Powell, 1st Baron Baden-Powell: Paddington -> London; Edward Gibbon: Putney -> London; George Michael: East Finchley -> London; Svante August Arrhenius: Wik Castle -> Uppsala; Lauren Bacall: The Bronx -> New York City; Lauren Bacall: Manhattan -> New York City; Robert E. Lee: Stratford Hall -> Montross, Virginia; Mary I: Greenwich Palace -> Greenwich; Christopher Marlowe: Deptford -> London; Henry James: Chelsea -> London; Buster Keaton: Woodland Hills -> Los Angeles; J. M. Barrie: Marylebone -> London; Dale Carnegie: Queens -> New York City; Emmeline Pankhurst: Moss Side -> Manchester; Emmeline Pankhurst: Hampstead -> London; Marcus Garvey: West Kensington -> London; Don Bradman: Kensington Park -> Adelaide; Kamehameha I: Kohala Historical Sites State Monument -> Kohala, Hawaii; Kamehameha I: Kamakahonu -> Kailua-Kona
- **N3 Airport codes review:** the review label is now "LHR: Heathrow Airport · London, United Kingdom" (city and
  country added). At the end of a game the results sheet lists every airport in the game: wrong first (with what was
  tapped or typed instead, or how far away a dot-less tap was), then not answered, then right; each row shows the code,
  airport, city and country, and tapping a row closes the sheet and shows that airport on the map in review mode. The
  Review button works as before. New test suite `tests/suites/airports.js` (10 checks; added to the quick set).
- **N4 Back buttons:** one look everywhere: a filled accent-coloured "‹" pill at the **top left** of the map
  (`.backbtn`), only one showing at a time:
  - Learning mode's country maps: "‹ World map" (or "‹ UK & Ireland"), moved out of the right-hand column of chips.
  - Reviewing a finished game: "‹ Back to menu", moved from the bottom middle to the top left.
  - The time machine: "‹ Back" (was "✕ Leave" among the bar's chips at the bottom).
  - Earth mode: a new "‹ Back" that opens the menu on the Earth tab (there was no way back but the menu button).
  - Rewind to Pangea: "‹ Back" at the left of its header (was ✕ at the right).
  - The menu's own back links ("‹ Back", "‹ Countries", "‹ Region") are now outlined buttons instead of plain text.
  - What sat at the top left moves down while a back button shows there (the History score, Earth mode's month bar).
  - The phone's back gesture works as before (same order, same buttons).
  - **Not checked by eye:** I wasn't allowed to start a local web server for screenshots (the tests start their own),
    so the layout is checked by the tests' measurements only: the button is at the top left, clear of the chips, and
    the month bar sits below it. Worth a look on the phone.
  - Tests: +4 (menu, earth, time machine). Quick set: 420 passed, 0 failed.
- **N5 Famous people multiple choice:** it had **2** choices (the answer and one other of the same kind and era); now
  **4**. The 3 wrong ones come, in order, from: a group the answer is in (one of its groups at random, from every person
  in the topic, not only this game's pick), then the same kind and era born within about 2,500 km, the same kind and
  era, the same kind, then anyone; never two with one name. The same 4 choices for battles and shipwrecks (no groups:
  by era and nearness).
  - `tools/people_groups.py`: **82 hand-written groups**, 723 of the 1,074 people in at least one (Ancient Greek
    philosophers, Founding Fathers of the United States, US presidents, Roman emperors, popes, Tudors, Russian tsars,
    Soviet leaders, Renaissance artists, Impressionists, Romantic composers, rock and pop stars, Hollywood stars, Victorian
    writers, Russian writers, explorers of the Age of Discovery, atomic and quantum physicists, African independence
    leaders...), written from Wikipedia's lists; stored as `grp` on each person. **Decisions to check:** Thomas Paine is
    counted a Founding Father (often listed, not a signer of the Constitution); group names are mine.
  - Tests (+5): 4 different choices; Socrates, Jefferson, Monet and Nero's wrong choices come from their groups.
- **N6 Earth mode offline:** what didn't work offline: files that were cached only once viewed online, i.e. the sea ice
  of every year but 2026 (50 files, 5.3 MB), the drained ocean's sharper tiles (556, 6.4 MB) and the volcano notes
  (19, 0.9 MB). Every other layer's files were already in the install's list.
  - The volcano notes are now in the install's list (small).
  - A **"Download for offline"** button in Earth mode's Layers panel saves the sea-ice years and drain tiles (about
    12 MB) into the app's offline cache, with progress, and says "Saved: every layer works offline ✓" once they're all
    there. Updates keep them (sw.js already carries viewed files across when unchanged). Offline, a sea-ice year that
    isn't saved says so and points to the button. (Decision to check: a button, not in the install, so the first
    install doesn't grow by 12 MB.)
  - The drained ocean already works offline at lower detail (its world image is in the install); the tiles only sharpen it
    zoomed in.
  - The live earthquakes already keep their last good copy and show it offline with its age ("Offline: showing the live
    earthquakes from 3 hours ago"): no change needed.
  - Tests (+4, earth): every layer's files are in the install or the download; the download covers every year and tile;
    it saves them all into a cache. The sw suite's example of a "viewed" file changed from a volcano note to a sea-ice year.
- **N7 Countries of 1914, 1938 and 1960:** More games › History › "Countries of 1914, 1938, 1960": Find the country
  and Name the countries, on the world map, with that year's sovereign states as the parts and a card for each after the
  game (its other names and a note).
  - `tools/sovereign_years.py`: hand-checked lists (checked against Wikipedia's lists of sovereign states by year; COW
    only to check): **56 states in 1914, 72 in 1938, 113 in 1960**, with the names then (Persia, Siam, Austria-Hungary,
    Ottoman Empire, Muscat and Oman, Upper Volta, Dahomey, Ceylon, Malaya...) and today's names accepted too.
  - `tools/build_hist_countries.py` -> `data/hist-countries.json` (1.8 MB raw, 557 KB compressed; in the install).
    Each state is the union of its Cliopatria polities that year (the same borders as the time machine), **with its
    colonies, protectorates and dominions in one part** (decided: a colony counts as its ruler; tapping India in 1914
    answers "United Kingdom (British Empire)"). Where Cliopatria has no shape (Mexico in 1914, New Zealand in 1938, the
    states that became independent in 1960 but are still inside "British Africa" or the "Mali Federation" there, Cyprus,
    Liechtenstein, San Marino, Vatican City), today's borders from Natural Earth, cut out of any colonial shape they
    overlap. Everything clipped to the land, simplified to about 5 km.
  - **Decisions to check:** the dates (1914 = summer, before the war; 1938 = after Austria joined Germany, before
    Munich, so no Austria; 1960 = the end of the year); de facto states left out (Tibet, Mongolia in 1914, Nejd, Jabal
    Shammar, Bhutan, the Imamate of Oman), Mongolia in for 1938 and 1960; Spain in 1938 is one country (both sides of
    the civil war); the Chinese Communists' areas count as China in 1938; Japan in 1938 includes Manchukuo and the parts
    of China it held (as Cliopatria draws it); Ethiopia isn't a state in 1938 (Italy had conquered it); the dominions
    are part of the British Empire in 1914 but states of their own in 1938; Egypt is British in 1914 (it was occupied;
    a protectorate from December 1914); Taiwan in 1960 is "Republic of China (Taiwan)".
  - New test suite `tests/suites/hc.js` (15 checks, in the quick set): every 1914 state found by a tap on it (56/56);
    a tap on India in 1914 is the United Kingdom; the names then accepted; 1960 has both Germanys and Nigeria; 1938 has
    Czechoslovakia and no Austria. Quick set: 444 passed, 0 failed.
- **N8 Landmark games:** More games › World features › **Landmarks**, built as a fourth topic of the History games
  engine (js/history.js), so it shares their scoring (100 points within 20 km), Hint, rounds, bests and review:
  - **Where is it?** (the name; tap the place), **Which landmark?** (the place on the map; type it or 4 choices), and
    **Where is this? (photo)**: the photo without its name; tap the place; then the name, country and facts.
  - Sets: All, the Ancient Seven Wonders, the New Seven Wonders, natural wonders, religious sites, ancient ruins, castles
    and palaces, towers and skyscrapers, monuments and statues, famous buildings, bridges, old towns and sites; and the
    usual continent filter (Region).
  - The card: the photo with its credit and licence, the country (the Old City: "Israel*" with the note), what it is,
    and its set ("One of the New Seven Wonders"). **No built years**: Wikidata's are patchy (the Kaaba 680) and none
    are checked by hand yet, so the card leaves them out; 142 of the 198 have one in the data, to check before showing.
  - **Big areas:** 16 landmarks have a radius (`r`, km, `tools/landmarks_extra.py` BIG) and a tap within it scores as
    spot on: the Great Barrier Reef (1,000 km), the Great Wall (1,200), the Galápagos (200), the Grand Canyon (150)...
  - Photos load when shown and are kept offline once seen (not in the install); `data/landmarks.json` is in the install.
    The 8 landmarks with no free photo are left out of the photo game.
  - The History panel's multiple-choice hint now says "Choose from four answers".
  - New test suite `tests/suites/landmarks.js` (8 checks, in the quick set): all 198 landmarks found by a tap where
    they are; the Old City's card shows Israel* and the note; the photo game shows a photo and not the name; 4 choices.
    Quick set: 451 passed, 1 failed (the perf startup time, 1,027 ms; it passes when run alone, as before).
- **N9 More wars:** **292 wars** (was 123; 130 after N1). Added in three batches, each committed:
  1. The wars of the battles that weren't linked: 28 new wars (the Boeotian War, the Roman campaigns in Germania, the
     Second Fitna, the Hungarian invasions, the Northern Crusades, the Ottoman wars in Europe, the Ottoman–Safavid wars,
     the Jacobite risings, the New Zealand Wars, the Mahdist War, the Bay of Pigs...) and other names for 26 wars already
     in the list (the battles call the Gallic Wars "Gallic War", and so on). **Battles linked to a war: 203 of 214**
     (was 131). Of the 11 left, 9 have no war in the battle data and 2 have a wrong one (Kulikovo, 1380, is filed under
     the Mongol invasion of Rus'; Marengo, 1800, under the Napoleonic Wars).
  2. Africa and the Americas: 57 (the Ethiopian–Adal War, the Moroccan invasion of Songhai, the Anglo-Ashanti wars, the
     Herero and Nama War, the Rif War, the Mau Mau uprising, the Ogaden War, the Angolan and Rwandan civil wars, the
     Tikal–Calakmul wars, the Inca Civil War, the Arauco War, King Philip's War, the Mexican Revolution, the Cuban
     Revolution, the Colombian conflict...).
  3. Asia, the Pacific, Europe and the Middle East: 77 (the An Lushan Rebellion, the Genpei War, the Mongol invasions
     of Japan, the Fourth Crusade, the Hussite Wars, the Livonian War, the Dzungar–Qing wars, the Anglo-Mysore,
     Anglo-Burmese, Anglo-Sikh and Anglo-Afghan wars, the Boshin War, the Boxer Rebellion, the Unification of Hawaii,
     the Musket Wars, the Sri Lankan Civil War, both Chechen and Nagorno-Karabakh wars, the war against the Islamic
     State, the Troubles...).
  - By region: Europe 91, Africa 44, Middle East 35, North America 26, East Asia 24, South Asia 17, Southeast Asia 17,
    South America 17, Central Asia 11, Oceania 4, Caribbean 4. By start: ancient 29, medieval 45, 1500–1800 42,
    1800s 57, 1900–1945 28, after 1945 91.
  - **Every war added tonight is marked `check: true`** (226 of 292 now): written from the standard reference facts,
    with sides, winner and treaty, and death tolls left out where I wasn't sure of a range.
  - **Wikidata:** the query service still answers 429 ("Aggressively rate-limiting to 1 req / min ... during active
    wdqs outage"), so `tools/fetch_history_wikidata.py` still can't run (Waiting for data). Instead the Wikidata API
    (`wbgetentities`, by Wikipedia title) cross-checked the years: 232 of the 292 wars found; 214 agree within a year;
    **18 differ** (mostly where a long conflict is said to start or end; one is a Wikidata error, the Satsuma Rebellion
    "starting" in 2005). Nothing was changed automatically; the 18:
    - Civil wars of the Tetrarchy: start 306 vs Wikidata 308
    - Tikal–Calakmul wars: end 695 vs Wikidata 838
    - Byzantine–Bulgarian wars: end 1018 vs Wikidata 1355
    - Reconquista: start 718 vs Wikidata 722
    - Hungarian invasions of Europe: start 899 vs Wikidata 820
    - Swedish–Novgorodian Wars: start 1142 vs Wikidata 1101, end 1448 vs Wikidata 1300
    - Ottoman wars in Europe: start 1352 vs Wikidata 1354, end 1718 vs Wikidata 1683
    - Arauco War: start 1536 vs Wikidata 1546, end 1818 vs Wikidata 1662
    - Transition from Ming to Qing: start 1618 vs Wikidata 1616
    - King Philip's War: end 1676 vs Wikidata 1678
    - Pueblo Revolt: end 1692 vs Wikidata 1680
    - Musket Wars: end 1845 vs Wikidata 1842
    - Satsuma Rebellion: start 1877 vs Wikidata 2005
    - Rif War: start 1921 vs Wikidata 1911
    - Guatemalan Civil War: start 1960 vs Wikidata 1965
    - The Troubles: start 1968 vs Wikidata 1960
    - Cambodian–Vietnamese War: end 1989 vs Wikidata 1991
    - Nicaraguan Revolution: end 1979 vs Wikidata 1990
- **N10 Tutorial clips (not recorded):** the demos are written and tested, but **not recorded**: recording needs a
  local web server, and starting one myself was refused (the permission system), the same reason the back buttons
  weren't checked by screenshot. Everything is ready for one command:
  - `Tutorial_clips.md`: a storyboard for each of **16 new demos** (Find the country, Name the countries, capitals,
    flags, US states, UK counties, people, battles, shipwrecks, landmarks (photo), airport codes, lakes, Countries of
    1914, the time machine, Earth mode, Rewind to Pangea), plus the existing Learning mode clip.
  - `js/tutorials.js`: the demos, each running only with `?demo=<name>` (nothing in the app links to them).
    `js/tutorial.js` now runs any demo, sharing its fingertip, captions and moves (the Learning demo is unchanged).
  - `tools/record_tutorials.py`: **`python tools/record_tutorials.py`** starts its own server, records every demo
    (dark theme, the Learning clip's size) into `review_clips/` (git-ignored, not in the offline cache) and writes
    `review_clips/index.html`, a page that plays them all with their storyboards.
  - `python tests/run.py demos`: **all 17 demos play to their end** with no errors, each 8–60 seconds. That proves they
    run, not that every tap lands where it should: worth watching once recorded.
- **N11 Last:** CACHE v105, manifest, full tests (above). The keyboard fix narrowed after the full run found the two
  map failures; history, China and Kyrgyzstan re-run and passing.
