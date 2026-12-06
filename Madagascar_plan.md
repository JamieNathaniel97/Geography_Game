# Madagascar – Plan

The brief for Madagascar's country map in Gaia Quest ([jobs/overnight_v17.md](jobs/overnight_v13.md)), in the pattern of the other country plans.
Written 2026-12-05 from the batch file's decisions. **No open questions** (the judgement calls made while building are
marked as such).

## What's on the map

- The 24 regions (decided by the user 2026-12-04 as the 23; 24 since Ambatosoa was cut from Analanjirofo): 24 parts. Malagasy names, with 'Faritra' and English where used (Upper Matsiatra). `unit`: **"Regions"**.
- **A region filter:** the 6 former provinces (Antananarivo, Antsiranana, Mahajanga, Toamasina, Fianarantsoa, Toliara; abolished 2009), on the card fact `province`.
- The Glorioso Islands (claimed from France, on the disputes layer) aren't parts.

## Wiring

`COUNTRY_MAPS.MDG`; projection: transverse Mercator on 47°E; listed in Africa.

## Data

- Shapes: geoBoundaries MDG ADM2's 119 districts (CC BY 3.0 IGO, credited on the map), each placed in its region by its centre in geoBoundaries' 22 older regions, then the newer regions' districts moved by name (Ambatosoa: Maroantsetra, Mananara-Avaratra; Vatovavy: Mananjary, Nosy-Varika, Ifanadiana; Fitovinany: Manakara, Vohipeno, Ikongo), and dissolved.
- Population and areas: INSTAT, the 2018 census by region (the regions' table, the newer regions included); they add up to 25,767,958, the provisional results (the final national total is 25,674,196).
- **No games 5 and 6** (the regions have no flags).

## Learning card

Name, kind, capital, population, area and rank, and the flag or coat of arms where there is one. **More facts (approved
by the user):** the 17 shared ones (local name; demonym; dialect; dish; drink; festival; football club; river; highest
point; natural wonder; historic region; landmark; UNESCO; famous person; known for; company; largest city if not the
capital) and Madagascar's three: wildlife found only there (lemurs, chameleons, baobabs); main ethnic group (Merina, Betsileo...); vanilla, cloves or other crop. Facts not found are left out.

## Layers and timeline

None for now (timelines come after all the countries).

## Build

Built 2026-12-05 with the shared builder: `python tools/build_country.py mg` (config, parts and facts in
`tools/mg_facts.py`; data in `data/mg-states.json`, `data/mg-parts.json`, `data/mg-detail/`). App: one row in `NEW_MAPS`
(js/app.js), its projection style (js/mapview.js), the stats tab, the offline cache list. Tests: `--maps mg`: 24 parts, 24 opening their card, names accepted for another part: none, capitals without a dot: none, 0 flags, tap accuracy 100% whole map, 100% at ×2.5, 100% zoomed in (detail level: yes); each of the 6 province filters shows its own regions (4, 2, 4, 4, 6, 4).
