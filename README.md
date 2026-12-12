# Gaia Quest

*Learn your world.* Map games for learning every country, capital and flag. It runs offline on an Android phone as an installable web app (PWA). The full brief is in [PLAN.md](PLAN.md).

## Status

Build 1 foundation:

- spinnable 3D globe and flat world map, with pinch zoom
- game 1, Find the country, for all 197 countries
- tiny-country handling (island ovals, rings, the Lesser Antilles bubble, magnifier)
- jump bar, borders toggle, Give up, back and forward arrows

## Install on a phone

Open the GitHub Pages link in Chrome, then use the menu and choose **Add to Home screen** (or **Install app**). After the first visit it works with no signal.

## Layout

| Path | What it is |
| --- | --- |
| `index.html`, `css/`, `js/` | the app (`geo.js` data and tiny-country shapes, `mapview.js` globe and flat map, `app.js` game and screens) |
| `data/` | bundled map and country data, built by the scripts in `tools/`. The map files' coordinates are packed small, with each border shared by two areas kept once (`tools/geopack.py`); the app unpacks them to the same numbers (`GG.unpack` in `geo.js`) |
| `vendor/` | d3 and topojson-client, stored locally so the app works offline |
| `fonts/` | the fonts, stored locally too (so the app also starts without waiting on Google): Barlow and Barlow Semi Condensed (licence `OFL-Barlow.txt`), and small Noto subsets for the scripts on the Learning cards (`tools/build_fonts.py`; licence `OFL-Noto.txt`) |
| `sw.js`, `sw-manifest.json`, `manifest.webmanifest`, `icons/` | offline support and install details. **On every release, bump `CACHE` in `sw.js`** (or installed phones keep the old version) **and run `python tools/make_manifest.py`** (the files' fingerprints, so an update downloads only what changed; the tests check they're up to date). |
| `tools/` | `build_data.py` (map data) and a builder per country map, `geopack.py` (packed coordinates), `make_manifest.py` (the offline cache's fingerprints), `make_icons.py` (icons), `make_preview.py` (single-page test build) |
| `prototype/` | the tiny-country test page used to settle the design |

Map data: [Natural Earth](https://www.naturalearthdata.com/) (public domain), via [world-atlas](https://github.com/topojson/world-atlas). Country facts: [mledoze/countries](https://github.com/mledoze/countries) (ODbL).

Fonts: [Barlow](https://github.com/jpt/barlow) and Barlow Semi Condensed (The Barlow Project Authors), served from fonts/, under the SIL Open Font License 1.1 (fonts/OFL-Barlow.txt). The scripts on the Learning cards: subsets of [Noto](https://notofonts.github.io) fonts (The Noto Project Authors; Adobe for Chinese, Japanese and Korean), also under the SIL Open Font License 1.1 (fonts/OFL-Noto.txt).

Britain and Ireland's counties: this app made use of data provided by the [Historic County Borders Project](https://www.county-borders.co.uk) (historic counties); contains OS data © Crown copyright and database right 2026 ([Boundary-Line](https://www.ordnancesurvey.co.uk/products/boundary-line), Open Government Licence; ceremonial counties); Ireland's counties © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors via [townlands.ie](https://www.townlands.ie) (ODbL); Great Britain's coastline from [GSHHG](https://www.soest.hawaii.edu/pwessel/gshhg/) (Wessel and Smith, LGPL); town positions from [GeoNames](https://www.geonames.org) (CC BY 4.0); county flags from the [UK Flag Registry](https://www.flaginstitute.org/wp/uk-flags/) (Flag Institute), images via the [Historic Counties Trust](https://historiccountiestrust.co.uk/countyflags). Canada: Natural Earth; reserves from Natural Resources Canada (Open Government Licence – Canada); flags from Wikimedia Commons. US reservations: US Census Bureau.
