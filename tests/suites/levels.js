// The world map's levels of detail hold the same lakes and islands (the user, 2026-12-25: "when zooming in sometimes
// coastlines and lakes can appear and disappear"; tools/even_levels.py; js/mapview.js, smallNow and tierSet): each comes in
// once, when it's big enough to see, and stays, zooming in, moving or still.
T.run(async () => {
  const { W } = T; await T.ready(); await GG.smallReady; const m = GG.debug.main;
  await T.start("explore", "world", "globe", "world"); await W(400);
  const hex = c => d3.color(c).formatHex();
  const water = ll => { const p = T.screenOf(ll), d = m.ctx.getImageData(Math.round(p[0] * m.dpr), Math.round(p[1] * m.dpr), 1, 1).data; return d3.rgb(d[0], d[1], d[2]).formatHex() === hex(m.col.sea); };
  // at so many pixels a degree, once the level for it is drawn
  const go = async (ll, ppd) => {
    let span = 390 / ppd; for (let i = 0; i < 3; i++) { m.lookAt(ll[0], ll[1], span, false); span *= m.pxPerDeg() / ppd; } // (lookAt takes a span)
    const at = m.pxPerDeg(), want = at >= 220 ? "hd" : at >= 42 ? "10m" : at >= 18 ? "mid" : null;
    m.requestDraw(); await T.until(() => { m.draw(); return (m.tierOn ? m.tierOn.key : null) === want; }, 15000, 100); return (m.tierOn ? m.tierOn.key : null) === want;
  };
  // a point well inside each, the lakes none of the 1:50m map's own; and how far it is across
  const LAKES = { "Lake Manitoba": [-98.35, 50.5, 0.6], "Lake Nipigon": [-88.5, 49.8, 0.6], "Khövsgöl": [100.5, 51.1, 0.45], "Lake Khanka": [132.4, 45.0, 0.55] };
  const LAND = { "the dry bed of the Aral Sea": [60.4, 44.6], "the dry bed of Lake Chad": [13.6, 13.5] };
  for (const mode of ["globe", "flat"]) {
    if (m.mode !== mode) { m.setMode(mode); await W(500); }
    const gone = [], late = [], wet = [];
    for (const n in LAKES) for (const ppd of [14, 17.5, 19, 40, 55, 150, 230]) { const [x, y] = LAKES[n]; if (!await go([x, y], ppd)) late.push(`${n} ${ppd}`); else if (!water([x, y])) gone.push(`${n} at ${ppd}`); }
    for (const n in LAND) for (const ppd of [16, 19, 60, 230]) { if (!await go(LAND[n], ppd)) late.push(`${n} ${ppd}`); else if (water(LAND[n])) wet.push(`${n} at ${ppd}`); }
    T.check(`${mode}: each level loads`, !late.length, late.join("; "));
    T.check(`${mode}: a lake that's there far out is there at every level`, !gone.length, gone.join("; "));
    T.check(`${mode}: today's Aral Sea and Lake Chad at every level`, !wet.length, wet.join("; "));
    // zooming in, never fewer; and no crowd of them at once where the 1:10m tiles take over
    const n = []; for (const ppd of [4, 8, 12, 15, 17.8, 18.8, 27, 40, 80, 120]) { await go([27, 62], ppd); n.push(m.tierOn ? m.tierOn.n : (m.smallNow() || { n: 0 }).n); }
    const far = n.slice(0, 5), near = n.slice(5);
    T.check(`${mode}: more of the small ones come in as you zoom in, never fewer`, [far, near].every(a => a.every((v, i) => !i || v >= a[i - 1])) && far[4] > far[0] && near[4] > near[0], n.join(", "));
    T.check(`${mode}: where the tiled levels take over, only those about 2 px across`, near[0] >= 1 && near[0] <= 2, near[0]);
    // the same ones moving as still
    await go([27, 62], 12); const still = m.landSet(), was = [m.moving, m.spinLevel]; m.moving = true; m.spinLevel = "mid"; const turning = m.landSet(); [m.moving, m.spinLevel] = was;
    T.check(`${mode}: the same ones moving as still`, still.lakes.length > 1 && still.lakes.length === turning.lakes.length && still.coast.length === turning.coast.length, `${still.lakes.length}, ${turning.lakes.length}`);
  }
  // a small island that only these have: drawn, and a tap on it is its country
  const isle = GG.worldSmall.flatMap(b => b.isles).filter(f => GG.debug.geo.countries.some(c => c.id === f.id)).map(f => ({ f, at: d3.geoCentroid(f) })).filter(o => d3.geoContains(o.f, o.at)).slice(0, 12);
  const bad = [];
  for (const { f, at } of isle) {
    await go(at, 17.5); const p = T.screenOf(at), c = m.landAt(p[0], p[1]);
    if (!c || c.id !== f.id) bad.push(`${at.map(v => v.toFixed(1))}: ${c && c.name}`); else if (water(at)) bad.push(`${at.map(v => v.toFixed(1))}: not drawn`);
  }
  T.check("small islands are drawn on the far map, and a tap on one is its country", isle.length > 5 && !bad.length, bad.join("; "));
  // and close up each is its own country's (the closer levels had thousands of them as some other country's, Canada's and Norway's as
  // Russia's: tools/even_levels.py, step ids)
  const OWN = { "off Baffin Island": [-62.18, 65.88, "Canada"], Moneron: [141.22, 46.25, "Russia"], "in a lake in Karelia": [30.06, 61.83, "Finland"], "Værøy": [12.64, 67.66, "Norway"], Hinnøya: [15.5, 68.6, "Norway"], Koster: [11.02, 58.89, "Sweden"],
    // (and a few the map source itself had under a neighbour's flag, or the closest level only; the smallest come in only close up)
    Agathonisi: [26.968, 37.46, "Greece"], Corisco: [9.321, 0.91, "Equatorial Guinea"], "St Martin's Island": [92.327, 20.615, "Bangladesh", 230], Boreumdo: [126.18, 37.676, "South Korea", 230], "Christie Island": [97.974, 9.62, "Myanmar", 230],
    "Pulau Ubin": [103.965, 1.419, "Singapore", 230], "Singapore's north shore": [103.795, 1.46, "Singapore", 230], "Saint-Louis": [-16.505, 16.03, "Senegal", 1500], Farmakonisi: [27.09, 37.288, "Greece", 230] };
  const wrong = [];
  for (const n in OWN) for (const ppd of OWN[n][3] ? [OWN[n][3]] : [60, 230]) {
    const [x, y, name] = OWN[n], there = await go([x, y], ppd), p = T.screenOf([x, y]), c = m.landAt(p[0], p[1]);
    if (!there || !c || c.name !== name) wrong.push(`${n} at ${ppd}: ${c ? c.name : there ? "nothing" : "not loaded"}`);
  }
  T.check("islands close up are their own country's", !wrong.length, wrong.join("; "));
});
