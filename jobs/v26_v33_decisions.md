# The v26–v33 decisions (the user, 2026-12-20)

The open decisions from the v26–v33 country maps (built 2026-12-06/07 on `overnight5`; notes in each
`jobs/overnight_v26.md` … `overnight_v33.md` under "Results"), and what the user decided.

| # | Map | Decision to check | The user's answer | Status |
|---|-----|-------------------|-------------------|--------|
| 1 | Andorra | Games 5 and 6 off: Andorra la Vella's coat of arms on Commons is CC BY-SA 4.0 | Use it, with its credit | **Done** (branch `v26-decisions`): the emblem by Heralder, credited on the map and in CREDITS.md; games 5 and 6 on |
| 2 | Bhutan | Doklam not grey (the disputes layer and Natural Earth: governed by Bhutan, claimed by China) | Keep | No change |
| 3 | Cyprus | Kyrenia has no part (wholly in the north): 5 tappable districts | Keep | No change |
| 4 | Turkmenistan | Arkadag not drawn (no OpenStreetMap outline yet) | Search for another outline source | **Checked**: OSM has an outline now (relation 15654588), but Arkadag is a city of Ahal province, not a first-level unit, so the map stays at 6 parts (see below). Ahal's seat date corrected to 2022 |
| 5 | Bahamas, Monaco | 19 census islands, not 31 districts; 8 census wards, not 9 | Keep | No change |
| 6 | Samoa, Dominica, St Kitts, Antigua, St Lucia, Suriname | Older census figures where newer ones weren't found by area | A fresh search for newer official figures | **Done in part**: St Lucia and St Kitts & Nevis now use the 2022 census; the other four stay as they are (see below) |
| 7 | St Vincent | Which census divisions make up St George and Charlotte (Marriaqua put in Charlotte) | Search to check | **Checked**: Marriaqua, Kingstown's suburbs and Layou straddle parishes, so four parish totals are now marked "2023 estimate" (see below). Marriaqua stays in Charlotte unless the user says otherwise |
| 8a | Palau | No flag games: Ngiwal's flag isn't on Commons | Search for a flag to use | **Done**: Commons now has "Flag of Ngiwal.png" (Meeepmep, 2025, CC BY-SA 4.0), credited like Andorra's; games 5 and 6 on |
| 8b | Kiribati | Only Kanton and the northern Line Islands drawn (geoBoundaries lacks the uninhabited others) | Add the missing islands | **Done**: 7 Phoenix and 5 Line islands added from GSHHG (see below) |
| 9 | 7 maps | No capital games on Monaco, Vatican, St Kitts & Nevis, Nauru, Tuvalu, Palau, Marshall Islands; parts without a seat sit out elsewhere | Keep | No change |

Also confirmed as they are: Malta's Xgħajra/Xagħra swap (corrected), the Maldives' cities inside their atolls, the
Vatican's 9 places, Bahrain's flag games.

## 4: Arkadag

OpenStreetMap has had an admin boundary for Arkadag since 2026 (relation 15654588, about 48 km², ODbL). But Wikipedia's
"Regions of Turkmenistan" lists 5 provinces and Ashgabat, and its "Arkadag" article calls it Ahal's capital (from
20 December 2022) and a "city of national importance". So it is a city inside Ahal, not a seventh part: the map keeps 6.
Ahal's card said it became the seat "in 2023"; corrected to 2022. Option for the user: draw Arkadag's outline inside Ahal
as a city marker (not a tappable part).

## 6: Populations

- St Lucia: 2022 census, provisional report Table A.2 (household population, 171,834; the districts add up to 171,835).
- St Kitts & Nevis: 2022 census, SKN Census Report 2021-2022 Table 2 "Population Movement by Parish 2001 - 2022"
  (CARICOM statistics portal), 51,320 in all.
- Samoa stays on 2016: the 2021 census reports by 51 constituencies, which don't match the 11 districts (Aiga-i-le-Tai's
  constituencies add up to 5,895 against the district's 5,029 in 2016).
- Dominica (2022 census held; no parish results found), Antigua and Barbuda (no 2021 parish results found) and
  Suriname (2024 census; no district figures from the statistics office found) stay as they are.

## 7: St Vincent's parishes

The 2023 census reports (stats.gov.vc) give census divisions, not parishes. Statoids (from the 2001 census report): Marriaqua
straddles Charlotte and St George, Kingstown's suburbs straddle St George and St Andrew, and Layou straddles St Patrick and
St Andrew; only the Grenadines and St David are exact. On our map, Mesopotamia, Evesham, Belmont, Richland Park and
Peruvian Vale fall in St George, Lowmans and Greggs in Charlotte. Marriaqua (7,360 in 2023) stays in Charlotte, and
St George, Charlotte, St Andrew and St Patrick show "2023 estimate". Moving it would give St George 60,315 and Charlotte 22,859.

## 8a: Ngiwal's flag

The Fandom file (`https://vexillology.fandom.com/wiki/File:Flag_of_Ngiwal.png`, uploaded 2024-10-05) has no licence or
source, so it wasn't used. Commons' "Flags of states of Palau" now has "File:Flag of Ngiwal.png" (uploaded 2025-11-23 by
Meeepmep, own work, based on the Palau government's Ngiwal page, CC BY-SA 4.0). It is used with a credit on the map and in
CREDITS.md, as for Andorra; Palau's games 5 and 6 are on.

## 8b: Kiribati's islands

Added from GSHHG coastlines (tools/ki_groups.py): Enderbury, Rawaki, Birnie, Manra, Orona, Nikumaroro and McKean
(Phoenix); Malden, Starbuck, Vostok, Caroline and Flint (Line). Not added: Palmyra, Jarvis, Howland and Baker (US), Penrhyn,
Manihiki and Rakahanga (Cook Islands). The map window, the island ovals and the projection's centre were widened to fit.
