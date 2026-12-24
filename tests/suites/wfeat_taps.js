// Taps near a lake or a strait (js/mapview.js, waterAt): zoomed out, a finger that lands a little off still finds it; a tap
// on one's own water is always that one; the nearest wins where they crowd; far from any, nothing.
T.run(async () => {
  const { $, W } = T; await T.ready(); const m = GG.debug.main;
  const open = async (btn, fam, set) => {
    if (!$("results").hidden) { $("reviewBtn").click(); await W(200); }
    $("menuBtn").click(); await W(300); $("moreBtn").click(); await W(300); $(btn).click(); await W(400);
    $("lkGame").querySelector('[data-v="find"]').click(); await W(150); $("lkSet").querySelector(`[data-v="${set}"]`).click(); await W(250);
    if (!$("lkRegionField").hidden) { $("lkRegion").querySelector('[data-v="world"]').click(); await W(250); }
    $("lkStart").click(); await T.until(() => GG.debug.geo && GG.debug.geo.kind === fam && $("setup").hidden, 15000); await W(600);
  };
  // taps `off` px from each one's anchor, in eight directions: how many (%) find it, find another, find nothing
  const spread = off => {
    let ok = 0, wrong = 0, n = 0, ms = 0;
    for (const c of GG.debug.geo.countries) {
      const p = m.visible(c.anchor) && T.screenOf(c.anchor); if (!p || p[0] < 0 || p[1] < 0 || p[0] > m.w || p[1] > m.h) continue;
      for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, t = performance.now(), got = m.resolveTap(p[0] + off * Math.cos(a), p[1] + off * Math.sin(a)); ms = Math.max(ms, performance.now() - t); n++; if (got === c) ok++; else if (got) wrong++; }
    }
    return { ok: Math.round(100 * ok / n), wrong: Math.round(100 * wrong / n), n, ms: Math.round(ms) };
  };
  // the one asked for, tapped a little off: right, unless the tap is on another one's own water
  const asked = off => {
    const was = m.opts.isTarget; let ok = 0, n = 0, on = 0;
    for (const c of GG.debug.geo.countries) {
      const p = m.visible(c.anchor) && T.screenOf(c.anchor); if (!p || p[0] < 0 || p[1] < 0 || p[0] > m.w || p[1] > m.h) continue;
      m.opts.isTarget = q => q === c;
      for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, x = p[0] + off * Math.cos(a), y = p[1] + off * Math.sin(a), l = m.landAt(x, y); if (l && l !== c) { on++; continue; } n++; if (m.resolveTap(x, y) === c) ok++; }
    }
    m.opts.isTarget = was; return { ok: 100 * ok / n, on, n };
  };
  for (const [btn, fam, sets] of [["lkOpen", "lakes", ["great", "african", "largest", "all"]], ["stOpen", "straits", ["famous", "all"]]]) for (const set of sets) {
    await open(btn, fam, set);
    for (const mode of ["flat", "globe"]) {
      if (m.mode !== mode) { if (m.crop) continue; m.setMode(mode); await W(700); }
      const r = [0, 6, 12, 18].map(spread), line = r.map((q, i) => `${[0, 6, 12, 18][i]} px: ${q.ok}% (another ${q.wrong}%)`).join("; ");
      T.info(`${set} ${fam}, ${mode}, ${m.pxPerDeg().toFixed(1)} px a degree: ${line}; slowest ${Math.max(...r.map(q => q.ms))} ms`);
      {
        T.check(`${set} ${fam}, ${mode}: right on one finds it`, r[0].ok >= 97, line);
        T.check(`${set} ${fam}, ${mode}: 12 px off finds it, or its nearer neighbour`, r[2].ok + r[2].wrong >= 97 && r[2].ok >= 50, line);
        const q = asked(18); T.check(`${set} ${fam}, ${mode}: the one asked for, 18 px off, is right`, q.ok >= 95, `${q.ok.toFixed(1)}% of ${q.n}; ${q.on} more were on another's own water`);
      }
    }
    { // far from all of them: nothing (a tap in the middle of an ocean)
      m.setMode("flat"); await W(500); const p = T.screenOf([-130, -45]); if (p[0] > 0 && p[0] < m.w && p[1] > 0 && p[1] < m.h) T.check(`${set} ${fam}: a tap in the South Pacific is nothing`, m.resolveTap(p[0], p[1]) === null); }
  }
});
