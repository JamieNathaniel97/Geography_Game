# Overnight review (from the night of 2026-11-29)

What the overnight run did, for the user to check in the morning ([OVERNIGHT.md](OVERNIGHT.md) has the queue and the
rules). Each built country is **its own commit on the `overnight` branch**, not pushed: keep the ones you like, drop
any you don't. The preview is kept up to date: https://claude.ai/artifact/FozfGxc5xd1StWG7MZaAnf

**How to read it:** each country has what was built, its tests and their results, **decisions to check** (judgement
calls, with the alternative), **waiting for data** (parts ready to drop in) and **problems**.

(The earlier review, the night of 2026-11-18, is in git history.)

## Summary

Not started yet: the run writes the summary here at the end of the night (the full test run's result first, then
what's most worth a look).

## Countries

(Filled in as each country is built.)

### Estonia (overnight_v5)

**Built and committed.** 15 counties, flag games, Learning cards (Estonia's extra facts: islands or manor, song festival,
tech), the detail level (3 tiles). Population: Statistics Estonia, 1 January 2026, adding up exactly to 1,360,745.

- **Tests:** `--maps ee`: 15 parts, all open their card, no cross-matched names, all capitals dotted, 15 flags, tap accuracy
  100% (whole map, ×2.5, zoomed in). The quick set: 208 passed.
- **Decisions to check:** the 2026 population figures (newer than Wikidata's 2023–2024 mix, fetched from Statistics
  Estonia's API); Natural Earth's old county codes mapped to the current ones (`NE_FIX`); no demonyms on the cards.
- **Waiting for data:** none. **Problems:** none.
