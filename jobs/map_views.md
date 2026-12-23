# Country maps' views (2026-12-22, v116)

Asked for: the Marshall Islands' view a little further out (Wake Island was cut off at the top); Temotu's box shorter
(it covered the foot of Makira); a card open over the map must not hide places for good; the same faults looked for on
every country map.

- **The starting view** (js/mapview.js, buildFlat) fits the insets' boxes as well as the land (nine maps' ran off the
  screen: ec, cr, sb, pt, gq, mu, pw, sc, my), and a style's `also` points (Wake Island).
- **Centred from the start** (resize): maps were placed before the bars had their final size, so they opened about 40 px
  too high and jumped at the first touch.
- **A card over the map** (setCover, constrain): the map can be moved up until its foot is clear of the card, at any zoom,
  and goes back to its limits when the card closes.
- **Disputed areas** the country claims or governs, up to 0.4 of the map's width beyond its edge, can be moved into view
  (reachBox): northern Cyprus's tip, Abkhazia, Western Sahara. Farther ones (the Falklands' neighbours, Mayotte...) can't.
- **Upside down**: Costa Rica, the Dominican Republic, Guatemala, Honduras and Panama had a longitude of the wrong sign.
- **Boxes moved** (tools/*_facts.py): Temotu, Bornholm (it covered Anholt and part of Læsø), Annobón (so that map keeps
  its size, and Corisco stays clear of Mbanié's ring). Scale bars stay inside their box; `bar_at` places them.

Tests: tests/suites/maps.js checks all of this on every map. Baseline: Italy's taps at x2.5 are 99.2% (was 100): the
view is centred now, so another point on San Marino's border is sampled; v115 gives the same answer there.
