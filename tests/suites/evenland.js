// The Islands game's land (js/geo.js, groupLand; js/mapview.js, drawGroups): the countries behind are one even grey, only the
// islands in play are coloured, and the sea between a group's islands stays sea (the user, 2026-12-24: "patchy").
T.run(async () => {
  const { $, W } = T; await T.ready(); const m = GG.debug.main;
  const open = async set => {
    $("menuBtn").click(); await W(300); $("moreBtn").click(); await W(300); $("islOpen").click(); await W(400);
    $("lkGame").querySelector('[data-v="find"]').click(); await W(150); $("lkSet").querySelector(`[data-v="${set}"]`).click(); await W(250);
    if (!$("lkRegionField").hidden) { $("lkRegion").querySelector('[data-v="world"]').click(); await W(250); }
    $("lkStart").click(); await T.until(() => GG.debug.geo && GG.debug.geo.kind === "islands" && $("setup").hidden, 15000); await W(600);
  };
  const hex = c => d3.color(c).formatHex();
  // the colour drawn at a place, looked at from close by (most of a little square there: a small lake's edge can be at the point)
  const at = async ll => {
    m.lookAt(ll[0], ll[1], 12, false); m.draw(); const p = T.screenOf(ll), d = m.ctx.getImageData(Math.round(p[0] * m.dpr) - 7, Math.round(p[1] * m.dpr) - 7, 15, 15).data, n = new Map();
    for (let i = 0; i < d.length; i += 4) { const c = d3.rgb(d[i], d[i + 1], d[i + 2]).formatHex(); n.set(c, (n.get(c) || 0) + 1); }
    return [...n].sort((a, b) => b[1] - a[1])[0][0];
  };
  const GREY = { France: [2.5, 46.6], Quebec: [-72, 53], Nunavik: [-75.5, 60.5], Malaya: [102.3, 4], Australia: [134, -25] };
  const SEA = { "the Java Sea": [111, -5], "the Irish Sea": [-5.2, 53.8], "Foxe Basin": [-79, 67.5], "by the Bahamas": [-75.5, 25] };
  const LAND = { Borneo: [114, 0], "Great Britain": [-1.5, 52.5], "Baffin Island": [-71, 69.5], Cuba: [-78.5, 21.6] };
  await open("groups");
  for (const mode of ["flat", "globe"]) {
    if (m.mode !== mode) { m.setMode(mode); await W(500); }
    for (const [what, set, want] of [["land not in play is the one grey", GREY, m.col.terr], ["sea between a group's islands is sea", SEA, m.col.sea], ["islands in play are in the play colour", LAND, m.col.play]]) {
      const bad = []; for (const n in set) { const c = await at(set[n]); if (c !== hex(want)) bad.push(`${n} ${c}, not ${hex(want)}`); }
      T.check(`groups, ${mode}: ${what}`, !bad.length, bad.join("; "));
    }
    m.lookAt(111, -5, 30, false); const p = T.screenOf([111, -5]), c = m.resolveTap(p[0], p[1]);
    T.check(`groups, ${mode}: a tap on the sea inside a group still finds it`, c && c.name === "Greater Sunda Islands", c && c.name);
    const was = m.opts.getState, q = GG.debug.geo.countries.find(x => x.name === "Bahamas"); m.opts.getState = x => x === q ? "good" : was(x);
    const got = await at(SEA["by the Bahamas"]); m.opts.getState = was;
    T.check(`groups, ${mode}: an answered group shows its colour over its sea`, got !== hex(m.col.sea) && got !== hex(m.col.good), got);
  }
  const root = document.documentElement, theme = root.getAttribute("data-theme");
  for (const [t, least] of [["light", 8], ["dark", 20]]) { // (dark: they were 6 apart, and looked the same on a phone)
    root.setAttribute("data-theme", t); m.readColours(); const L = d3.lab(m.col.play).l - d3.lab(m.col.terr).l;
    T.check(`${t}: islands in play stand out from the grey`, L >= least, L.toFixed(1));
  }
  if (theme === null) root.removeAttribute("data-theme"); else root.setAttribute("data-theme", theme);
  m.readColours(); m.draw();
  await open("largest"); m.setMode("flat"); await W(500);
  for (const [n, ll, want] of [["Borneo", [114, 0], m.col.play], ["Taiwan, not asked", [121, 23.8], m.col.terr], ["France", [2.5, 46.6], m.col.terr]]) { const c = await at(ll); T.check(`largest: ${n}`, c === hex(want), `${c}, not ${hex(want)}`); }
  // no grey in an island's inlets, at any level of detail (Scotland's west coast): the data's smoother outline of it, all
  // over the screen, is never the grey of the country behind (a few islets apart)
  const shapes = new Map((await GG.featData("islands")).features.map(f => [f.id, f]));
  const grey = c => {
    m.draw(); const b = m.ctx.getImageData(0, 0, m.canvas.width, m.canvas.height), g = d3.rgb(m.col.terr), f = shapes.get(c.id); let n = 0, bad = 0;
    for (let y = 8; y < m.h - 8; y += 9) for (let x = 8; x < m.w - 8; x += 9) {
      const ll = m.lonLatAt(x, y); if (!ll || !d3.geoContains(f, ll)) continue;
      const i = 4 * (Math.round(y * m.dpr) * b.width + Math.round(x * m.dpr)); n++;
      if (b.data[i] === g.r && b.data[i + 1] === g.g && b.data[i + 2] === g.b) bad++;
    }
    return { n, pc: 100 * bad / n };
  };
  for (const mode of ["flat", "globe"]) {
    if (m.mode !== mode) { m.setMode(mode); await W(500); }
    for (const [name, ll, deg, level] of [["Great Britain", [-5, 57], 40, null], ["Great Britain", [-5.3, 57], 6, "10m"], ["Great Britain", [-5.5, 56.7], 1, "hd"], ["Baffin Island", [-72, 69], 10, "10m"]]) {
      const c = GG.debug.geo.countries.find(q => q.name === name); m.lookAt(ll[0], ll[1], deg, false); m.requestDraw();
      if (level) await T.until(() => m.tierOn && m.tierOn.key === level, 15000); await W(300);
      const r = grey(c), on = m.tierOn ? m.tierOn.key : null;
      T.check(`${name}, ${mode}, ${deg} degrees across: the coast is the ${level || "world map's"} one`, on === level, String(on));
      T.check(`${name}, ${mode}, ${deg} degrees across: no grey in its inlets`, r.n > 5 && r.pc <= 1, `${r.pc.toFixed(1)}% of ${r.n} places`);
      const p = T.screenOf(name === "Great Britain" ? [-5.0, 56.85] : [-71, 69.5]), got = m.resolveTap(p[0], p[1]); T.check(`${name}, ${mode}, ${deg} degrees across: a tap finds it`, got === c, got && got.name);
    }
  }
});
