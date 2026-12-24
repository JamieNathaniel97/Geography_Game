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
  // the colour drawn at a place, looked at from close by
  const at = async ll => {
    m.lookAt(ll[0], ll[1], 12, false); m.draw(); const p = T.screenOf(ll), d = m.ctx.getImageData(Math.round(p[0] * m.dpr), Math.round(p[1] * m.dpr), 1, 1).data;
    return d3.rgb(d[0], d[1], d[2]).formatHex();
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
});
