# Vatican City – Plan

The brief for Vatican City's country map in Gaia Quest ([jobs/overnight_v29.md](jobs/overnight_v29.md)), in the pattern of the other country plans.
Written 2026-12-06 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- **A landmark map** (decided by the user 2026-12-04): **9 places** (St Peter's Basilica, St Peter's Square, the Apostolic Palace, the Sistine Chapel, the Vatican Museums, the Governorate Palace, Casina Pio IV, the railway station, the Pontifical Ethiopian College) and **the Vatican Gardens and grounds** (the rest of the state, so every spot is tappable). English names with the Italian. `unit`: **"Landmarks"**.
- **New in the app:** a map's `landmarks` (the card shows what it is and when it was built, not capital, population, area, coast or borders) and `noCaps` (no capital games). No flags.
- The extraterritorial properties in Rome (the papal basilicas, Castel Gandolfo): a line in the plan, not drawn.

## Wiring

`COUNTRY_MAPS.VAT`; projection: transverse Mercator on 12.452°E; listed in Europe.

## Data

- Shapes: OpenStreetMap (ODbL, credited): the landmarks' outlines (78 downloaded, tools/fetch_osm_landmarks.py) and the **state boundary** (relation 36989, from the OpenStreetMap API: Natural Earth's Vatican is a 1.2 ha placeholder; the state is 49.2 ha), made into one file by tools/va_landmarks.py; overlaps carved (the Sistine Chapel out of the palace).
- **New builder support for tiny maps:** `DECIMALS` 5, the detail level's precision and decimals following it, tap anchors rounded to the map's decimals with a tolerance scaled to the part (ordinary maps' shapes unchanged; their anchors move a few metres on the next rebuild).
- No population or area on the cards.

## Learning card

What it is, when it was built, and the map's own three (in place of the shared 17, which don't fit buildings): what's inside (the Pietà, Michelangelo's ceiling, the Laocoön); who built or designed it (Bramante, Michelangelo, Bernini, Momo); what happens there (audiences, the conclave, Masses). Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-06 with the shared builder: `python tools/build_country.py va` (config, parts and facts in
`tools/va_facts.py`; data in `data/va-states.json`, `data/va-parts.json`, `data/va-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps va`: 10 parts, 10 opening their card, names accepted for another part: none, 0 flags, every landmark tapping right at the start zoom, tap accuracy 100% whole map, 96.7% at ×2.5 (two border samples), 100% zoomed in (detail level: yes).
