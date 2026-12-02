# Overnight review (batches v9 to v12)

What the overnight run did, for the user to check in the morning ([OVERNIGHT.md](OVERNIGHT.md) has the queue and the
rules). Each built country is **its own commit on the `overnight2` branch**, not pushed: keep the ones you like, drop
any you don't. The preview is kept up to date: https://claude.ai/artifact/FozfGxc5xd1StWG7MZaAnf

**How to read it:** each country has what was built, its tests and their results, **decisions to check** (judgement
calls, with the alternative), **waiting for data** (parts ready to drop in) and **problems**.

(The review of the night of 2026-11-29, batches v5 to v8, is in git history.)

## Summary

(Written at the end of the run: the full test run's result, what was built, what's most worth a look first.)

## Countries

### Slovakia (overnight_v9)

**Built and committed.** The 8 self-governing regions (kraje). Names in English and Slovak, with and without accents (and Hungarian names in the south). Games 5 and 6: the regions' coats of arms (8). Population: Statistical Office of the Slovak Republic, 31 December 2025 (via Wikidata), adding up to 5,409,407.

- **Tests:** `--maps sk`: 8 parts, 8 opening their card, names accepted for another part: none, capitals without a dot: none, 8 coats of arms, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Coats of arms (not the flags) for games 5 and 6, as the batch file said; the regional flags are also official and downloaded, if you'd rather have flags.
  - Population: the 31 December 2025 estimate, the latest official figure (the 2021 census is the alternative).
  - Highest point left out where it's on a region border and couldn't be pinned to one region (Trenčín, Nitra, Košice), rather than guess.
- **Waiting for data:** none. **Problems:** none.

### Slovenia (overnight_v9)

**Built and committed.** The 12 statistical regions (Slovenia has no official top-level units), dissolved from Natural Earth's 193 municipalities with the current membership. Names in English and Slovene. No games 5 and 6; the capitals games use each region's main town. Population: Statistical Office, 1 January 2025, adding up to 2,130,850.

- **Tests:** `--maps si`: 12 parts, 12 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes). The quick set passed.
- **Decisions to check:**
  - Region membership from the regions' Wikipedia articles (Wikidata had it for only 5 municipalities); the three municipalities two articles both claimed were settled by the official 2025 areas and populations: Litija in Central Sava (Zasavska's 485 km² and 57,083 only add up with it), Bistrica ob Sotli and Radeče in Lower Sava.
  - The card's capital line reads 'Koper (the main town: statistical regions have no capital)', showing the town as well as the note. (Latvia's card shows only the note: worth the same change?)
  - Mura has no caves or Alps: that fact is left out for it; Carinthia has no wine region.
- **Waiting for data:** none. **Problems:** none.
