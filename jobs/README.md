# Jobs

Work queued for Gaia Quest, one file per job, in the order to do them. Each file says what's done and what's next.

1. [download_new_countries.md](download_new_countries.md): the data for the new country maps (main downloads done; the extra fact sources and census totals still to fetch).
2. [build_countries.md](build_countries.md): building Mexico and Brazil (ready), then Germany, Japan, France, Italy, Spain, Nigeria and Argentina; the checklist every build follows, each country's decisions, and its card facts.
3. [history_games.md](history_games.md): the History games H1 (historical figures), H2 (famous battles, including drawing the big-area shapes) and H3 (famous shipwrecks); their plan is answered.
4. [misc_games.md](misc_games.md): the airport codes games (idea_01). **Built 2026-11-18** and in the app (More games → Misc → Airport codes).
5. [geoscience.md](geoscience.md): **Earth mode**, a geoscience side like Learning mode (plates, volcanoes, seas, animated currents and winds, draining the ocean, the ice age, climate zones, rewinding to Pangea...). Planned 2026-11-28 in five stages, its questions answered (its own "Earth" tab; plates and volcanoes separate checkboxes); the live-earthquake code (js/quakes-live.js) written, not wired in yet; games later. **Stage 1 done and live** (the Earth tab; plates, boundaries, 42 named ridges and trenches, volcanoes, hotspots, the Ring of Fire, seas). **Stage 2 (moving currents and winds, seasons) parked 2026-11-29 on the `earth-stage2` branch** (not pushed); its notes for improvements are in geoscience.md on that branch.

Push only when the user says so, or as an overnight job list explicitly allows. **When releasing:** bump `CACHE` in `sw.js` and run `python tools/make_manifest.py` (the offline cache's fingerprints: an update then downloads only the files that changed; the tests fail while it's out of date). Map files are written with their coordinates packed (`tools/geopack.py`, which the builders use).

**Tests:** `python tests/run.py` (the quick set, about 2 minutes) after every change; `--full` (every country map) before handing work back. See [tests/README.md](../tests/README.md).

**Done 2026-11-26:** [overnight_v2.md](overnight_v2.md) (Austria, Czechia, Poland, the Netherlands, Belgium), with its decisions to check at the end (reviewed with the user and pushed 2026-11-27, 27fce79). **Also done 2026-11-26:** [overnight_v3.md](overnight_v3.md). **Done 2026-11-27:** [overnight_v4.md](overnight_v4.md) (Chile, Peru, South Korea, Malaysia, Egypt), with decisions to check at the end; not committed until the user says so.

**Planned 2026-11-27 (start each only when the user says so):** [overnight_v5.md](overnight_v5.md) (Norway, Denmark, Finland, Iceland, Estonia, Latvia, Lithuania), [overnight_v6.md](overnight_v6.md) (Greece, Turkey, Ukraine, Romania, Hungary), [overnight_v7.md](overnight_v7.md) (Vietnam, Thailand, the Philippines, Indonesia, Pakistan), [overnight_v8.md](overnight_v8.md) (Morocco, Kenya, Ethiopia, Saudi Arabia, Iran). Card facts approved by the user; Latvia builds 5 regions (43 municipalities downloaded), the Philippines 18 regions (82 provinces downloaded), Turkey 81 provinces (12 statistical regions downloaded); Western Sahara disputed grey in its two controlled areas.

**Planned 2026-11-28 (start each only when the user says so):** [overnight_v9.md](overnight_v9.md) (Croatia, Serbia, Bulgaria, Slovakia, Slovenia), [overnight_v10.md](overnight_v10.md) (Venezuela, Ecuador, Bolivia, Uruguay, Cuba), [overnight_v11.md](overnight_v11.md) (Bangladesh, Sri Lanka, Nepal, Kazakhstan, Uzbekistan), [overnight_v12.md](overnight_v12.md) (Algeria, Tunisia, Ghana, Tanzania, DR Congo). Decided by the user: Kosovo disputed grey (not a Serbian part); Guayana Esequiba a dotted dispute only (not a Venezuelan part); Bangladesh builds 8 divisions (64 districts downloaded for later), Sri Lanka 9 provinces (25 districts for later). Card facts approved by the user (2026-11-28). **Downloads done 2026-11-28** (logs at the end of each file); Algeria has 69 wilayas since a 2025 law (OpenStreetMap shapes).

**Overnight run (planned 2026-11-29):** [OVERNIGHT.md](OVERNIGHT.md): the batches v5 to v12 in order (41 countries; it carries on over as many nights as it takes), one commit per country on the `overnight` branch (never pushed), the preview updated after each, a full test run at the end of each night; judgement calls allowed, missing data doesn't block a build. The report for the morning: [OVERNIGHT_REVIEW.md](OVERNIGHT_REVIEW.md).

**Next overnight run (planned 2026-12-02, start only when the user says so):** [OVERNIGHT.md](OVERNIGHT.md) now queues batches v9 to v12 (20 countries, all decided and downloaded), on a new `overnight2` branch, never pushed; the preview needs room first (rule 3). **Decided 2026-12-02 (levels and card facts approved), downloads done 2026-12-02 (logs at the end of each file):** [overnight_v13.md](overnight_v13.md) (Bosnia and Herzegovina, North Macedonia, Albania, Moldova, Belarus), [overnight_v14.md](overnight_v14.md) (Georgia, Armenia, Azerbaijan, Iraq, Jordan; spares the UAE then Oman), [overnight_v15.md](overnight_v15.md) (Guatemala, Honduras, Costa Rica, Panama, the Dominican Republic), [overnight_v16.md](overnight_v16.md) (Uganda, Mozambique, Côte d'Ivoire, Myanmar, Mongolia).

**Done 2026-11-17 (in the preview):** a New game menu change, plus a **"?" help button** next to the cog (a placeholder: "Help is coming soon"; the help function comes later). The Globe / Flat map choice becomes a **small switch toggle on the left**; on the right, a **"More games"** button opens a menu with two columns: **History** (the History games H1 people, H2 battles, H3 shipwrecks, each marked "soon" for now; [History_games.md](../History_games.md)) and **Misc** (the airport codes game, "soon"; [Misc_games.md](../Misc_games.md)). Also add the **upcoming countries** to the Countries list as "soon" (Germany, Japan, France, Italy, Spain, Nigeria, Argentina, next to Mexico and Brazil).

## Future improvements (not scheduled)

- ~~Shrink Mexico's coats of arms~~: done in the optimise job (4.4 -> 2.2 MB, fitted into 960 x 640 like the other flags, which were already within it).
- **A whole-code efficiency review:** the brief is [optimise.md](optimise.md) (2026-11-28). **Done 2026-11-28, and merged into `main` and pushed after the user's review:** the results, the questions and the user's answers are at the end of optimise.md.
- **Timelines: after all the countries are built** (the user, 2026-11-29: keep it in mind). History animations on the country maps, like the US statehood timeline: Germany (unification, Nazi expansion and collapse, East/West and reunification), Japan (the empire, Hiroshima and Nagasaki, the surrender, the tech boom), Mexico (1821–1974, decided in its plan), Spain, Nigeria and Argentina to discuss; France and Italy shelved. The ideas are under "Morning agenda (2026-11-18)" below.

## Morning agenda (2026-11-18): items 1 and 4 done; timelines wait until all the countries are built

1. **Review the overnight work** ([OVERNIGHT_REVIEW.md](OVERNIGHT_REVIEW.md)), then commit and push what's approved.
2. **Timelines** (next on the list after the review):
   - **Germany:** the unification of the German-speaking states (Prussia and the others, to the German Empire in 1871); then **zoom out** for Nazi Germany's expansion and collapse; then the division (**East red, West blue**) and reunification in 1990.
   - **Japan:** **zoom out** for the empire's expansion and collapse, ending with **the atomic bombs** (a radioactive symbol on Hiroshima and Nagasaki) and **the surrender** (a white flag), then the post-war **tech boom**.
   - **Spain, Nigeria, Argentina:** to discuss (Nigeria's state splits 1967–1996 is the idea).
   - France (Napoleonic) and Italy: shelved for now.
3. **Italy:** the 107 provinces as a second set, yes or no?
4. **Airport codes game** (shelved until then; [misc_games.md](misc_games.md)): which airport sets; Name games one prompt at a time, Sporcle-style or both; city codes (LON, NYC, TYO); Learning mode for airports now or later; close airports as numbered bubbles or separating circles.
