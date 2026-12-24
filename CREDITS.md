# Credits and licences

Gaia Quest's data sources, with the statements their licences ask for. Each file's sources are recorded in
`data/sources.json` (written by the builders through `tools/sources.py`), and each layer or game shows its own credit line.

## HydroSHEDS (Earth mode: drainage basins, and the rivers when zoomed in)

Used under the HydroSHEDS version 1 licence agreement (Technical Documentation v1.4, Appendix A), with the user's OK
(2026-12-13). Only simplified shapes derived from HydroBASINS v1c and HydroRIVERS v1.0 are shipped
(`data/earth/basins.json`, `data/earth/hydrorivers.json`, `data/earth/hydrorivers/`), built by `tools/build_hydro.py`.

This product Gaia Quest incorporates data from the HydroSHEDS version 1 database which is © World Wildlife Fund, Inc. (2006-2022) and has been used herein under license. WWF has not evaluated the data as altered and incorporated within Gaia Quest, and therefore gives no warranty regarding its accuracy, completeness, currency or suitability for any particular purpose. Portions of the HydroSHEDS v1 database incorporate data which are the intellectual property rights of © USGS (2006-2008), NASA (2000-2005), ESRI (1992-1998), CIAT (2004-2006), UNEP-WCMC (1993), WWF (2004), Commonwealth of Australia (2007), and Her Royal Majesty and the British Crown and are used under license. The HydroSHEDS v1 database and more information are available at https://www.hydrosheds.org.

Scientific citation: Lehner, B., Verdin, K., Jarvis, A. (2008): New global hydrography derived from spaceborne
elevation data. Eos, Transactions, AGU, 89(10): 93-94.

Clause 2.1.2 asks that end users be bound by terms at least as protective as the licence: `terms.html` (linked
from Earth mode's credits and from each basin and river card) passes them on: no extraction or redistribution of the data,
no warranty, no liability of WWF and the other owners.

## Historical flags (timelines and stories)

The flags beside a story's captions, in its legend and on its cards are from Wikimedia Commons, kept in
`data/flags/hist/` (fetched by `tools/fetch_hist_flags.py`, listed in `tools/hist_flags.py`). Each file's author and
licence (public domain, CC0, CC BY or CC BY-SA) is in `data/flags/hist/credits.json` and shown on the card of the state
that flew it.

They include the flags of regimes such as Nazi Germany (its swastika flag), Imperial Japan (the army's rising-sun war
flag), the Soviet Union, the Confederate States and apartheid South Africa. The user decided on 2026-12-18 that they're
shown for historical accuracy: each one only as the flag in use at the slider's year, dated, in the context of that
history, with a note on the card where it needs one. None is used as decoration: not on the splash screen, the icon, a
menu or a button. Germany's §86a StGB restricts the symbols of banned organisations, but it allows their use for civic
education, science, research or teaching, and for reporting on history (§86a(3) with §86(4)). This history map shows
them only in that way. *(A note on intent, not legal advice.)*

## Share-alike images

- Andorra la Vella's coat of arms (Andorra's map, its card and games 5 and 6): "Emblem of Andorra la Vella" by Heralder,
  Wikimedia Commons, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/), shown as a smaller WebP. Credited
  on the map; approved by the user on 2026-12-20.
- Ngiwal's state flag (Palau's map, its card and games 5 and 6): "Flag of Ngiwal" by Meeepmep, Wikimedia Commons,
  CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/), drawn from the Palau government's Ngiwal page; shown as a
  smaller WebP. Credited on the map; approved by the user on 2026-12-20 (as for Andorra).

## Others

See `tools/sources.py` for the full list (Natural Earth, NOAA IBTrACS, Cliopatria, Wikidata, geoBoundaries, OpenStreetMap
and the rest), each with its licence and credit line.
