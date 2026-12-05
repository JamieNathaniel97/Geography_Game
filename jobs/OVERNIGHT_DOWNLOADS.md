# Overnight downloads: batches v21 to v33 (the last 80 countries)

**Started by the user on 2026-12-05** ("approve and begin overnight download"; asked for on 2026-12-04: "download them
overnight when I say"). Start with
`/loop work through jobs/OVERNIGHT_DOWNLOADS.md`. Work down the queue; tick each step when it's done. Whatever isn't
finished stays for the next night: carry on from the first unticked step.

## Summary (2026-12-05, the night's run: done)

**All 80 countries downloaded** (v21 to v33): Wikidata parts, English and local Wikipedia articles, the list and fact
articles, census figures, coasts, geoBoundaries ADM1 and ADM2, flags and coats of arms; OpenStreetMap for 13 countries
and the Vatican's 78 landmarks; fonts Noto Sans Hebrew, Noto Serif Tibetan and Noto Sans Thaana. About 380 MB
(tools/downloads 5,983 -> 6,360 MB). Each batch file's log has the table and "Shapes to use". Committed on main, not
pushed.

**Surprises to check** (in the batch logs):
- **Reforms not drawn anywhere yet:** Burkina Faso's 17 regions, Burundi's 5 provinces, Congo's 15 departments and the
  Central African Republic's 20 prefectures: each builds its old set (the plans' fallback), recorded. Sierra Leone's
  16 districts need its two newest cut by hand (sources have 14); Turkmenistan's Arkadag isn't a region in OSM yet.
- **Full symbol sets the plans didn't expect** (games 5 and 6 possible): Liberia, South Sudan, the Solomon Islands,
  Vanuatu, Comoros and Micronesia (flags); Gabon (coats of arms); Liechtenstein and San Marino (both); Montenegro
  (coats, as planned).
- **Share-alike only on geoBoundaries** (not used; Natural Earth or OSM instead): Mauritania, Gabon, Botswana, Kosovo,
  Jamaica, Grenada, Saint Kitts and Nevis, Samoa. Kosovo's 7 districts are to be dissolved from Natural Earth's 30
  municipalities. Lesotho's ADM2 has a direct-permission licence and Singapore's 55 planning areas the Singapore Open
  Data Licence: check before use.
- **Kosovo and the Vatican** have no ISO subdivision codes, so no Wikidata parts, census or flags were fetched (the census
  step now skips them).
- Malta and Palestine came from geoBoundaries (OSM's query found nothing): Malta's 6 regions to dissolve from its 68
  local councils, Palestine's 16 governorates from PSE ADM2.

## Rules

1. **Downloads only.** Don't build any map and don't change the app. The only code changes allowed are the download
   tools' tables (`tools/fetch_country_data.py`: COUNTRIES, COUNTRY_QID, EXTRAS, FONTS, WD_CLASS;
   `tools/fetch_boundaries.py`: SETS; `tools/fetch_osm_admin.py`: SETS and the name fields it keeps), as for v17 to v20
   (commit b6d2701).
2. **On `main`**, as the v13 to v20 downloads were. Check `git status` is clean first (the `overnight2` branch and the
   Earth branches stay untouched). **Commit at the end, don't push**: the user says "go".
3. **Licences** (the user's rule): public domain, CC0 or CC BY; ODbL (OpenStreetMap) with the "© OpenStreetMap
   contributors" credit. Share-alike, non-commercial or unclear terms: download only if needed for a check, mark the
   file "not to be used without the user's approval" in the log.
4. **Be polite to the servers:** Commons is paced (the image() helper's 2.5 s and Retry-After); Wikidata and Wikipedia
   retry on 429; Overpass (OSM) often gives up when busy: retry later in the night (at most three tries a set, a few
   minutes apart), and if it still fails, write "not fetched yet" with the command to run at build time.
5. **Disk:** within the user's 15 GB allowance (check `tools/downloads` size before and after; Noto Sans TC was 11.7 MB,
   the largest font so far).
6. **Missing data doesn't stop the night:** record it in that batch's log and carry on.
7. **Card facts:** the extra facts in v21 to v33 were approved by the user on 2026-12-05; the downloads' searches follow
   them.
8. Don't add to the disputes layer or change any decided level: write surprises (a count that differs from the plan,
   a share-alike-only source, a full flag set where none was expected) into the batch file's log as "to check".

## Queue

For each batch, the countries' entries and their numbers are in the batch file (Part 1: downloads). The steps per
batch, as for v17 to v20:

- (a) add the countries to the three tools' tables (codes, ISO prefixes, local Wikipedia languages, list articles, coast
  windows, QIDs checked against Wikidata, the EXTRAS searches from the batch file, fonts);
- (b) `python tools/fetch_country_data.py --extras --no-images <codes>`, then `--census <codes>`;
- (c) `python tools/fetch_boundaries.py <ISO3s>` (ADM1, and ADM2 where the batch file names a second level or a dissolve);
- (d) `python tools/fetch_osm_admin.py <sets>` where Natural Earth and geoBoundaries are old or lack a unit;
- (e) the flags and coats of arms: the same `fetch_country_data.py` command without `--no-images`;
- (f) check every count against the plan (Natural Earth admin-1, geoBoundaries, OSM, Wikidata current), then write the
  batch file's **Download log** (the table as in [overnight_v17.md](overnight_v17.md)) and **Shapes to use**.

1. [x] [overnight_v21.md](overnight_v21.md): Libya, Chad, Niger, Burkina Faso, Mauritania
2. [x] [overnight_v22.md](overnight_v22.md): Guinea, Sierra Leone, Liberia, Benin, Togo, the Gambia, Guinea-Bissau
3. [x] [overnight_v23.md](overnight_v23.md): Central African Republic, Republic of the Congo, Gabon, Equatorial Guinea, Burundi
4. [x] [overnight_v24.md](overnight_v24.md): South Sudan, Somalia, Eritrea, Djibouti, Malawi
5. [x] [overnight_v25.md](overnight_v25.md): Botswana, Lesotho, Eswatini, Cabo Verde, São Tomé and Príncipe, Comoros, Mauritius, Seychelles
6. [x] [overnight_v26.md](overnight_v26.md): Syria, Lebanon, Israel, Palestine, Yemen, Kuwait (font: Noto Sans Hebrew)
7. [x] [overnight_v27.md](overnight_v27.md): Turkmenistan, Tajikistan, North Korea, Bhutan, Timor-Leste (font: Noto Serif Tibetan)
8. [x] [overnight_v28.md](overnight_v28.md): Montenegro, Kosovo, Cyprus, Luxembourg, Malta (check Greek is in the subsets)
9. [x] [overnight_v29.md](overnight_v29.md): Andorra, Liechtenstein, San Marino, Monaco, Vatican City, Qatar, Bahrain, Singapore, Brunei, Maldives
   (font: Noto Sans Thaana; **Vatican City:** OSM's outlines of its buildings and spaces (`building`, `leisure=garden`,
   `place=square`, `tourism=museum` with names) inside the city-state, saved as tools/downloads/va/osm/landmarks.geojson;
   Monaco's 9 wards from OSM if no other source)
10. [x] [overnight_v30.md](overnight_v30.md): Jamaica, the Bahamas, Trinidad and Tobago, Belize, Guyana, Suriname
11. [x] [overnight_v31.md](overnight_v31.md): the seven Eastern Caribbean nations
12. [x] [overnight_v32.md](overnight_v32.md): Fiji, Solomon Islands, Vanuatu, Samoa, Tonga (Fiji's and Tonga's coast windows cross 180°: split them in two)
13. [x] [overnight_v33.md](overnight_v33.md): Kiribati, Marshall Islands, Micronesia, Nauru, Palau, Tuvalu (Kiribati's windows cross 180° too)
14. [x] **At the end of the night:** retry any OSM sets that failed; update [README.md](README.md)'s line for v21 to v33
    ("downloads done", with the date); one commit on `main` ("Download the data for batches v21 to v33"), **not pushed**;
    add a short summary at the top of this file (what's done, surprises to check, what's still missing); stop the loop.
