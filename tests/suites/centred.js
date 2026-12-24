// A map opens where it stays (js/mapview.js, lookAt and resize): the first touch must not move it. England, Scotland, Wales
// and Ireland on their own opened to one side and jumped to the middle when touched (the user, 2026-12-24). Every continent,
// the countries' own regions, and the four of Britain and Ireland, which must also be in the middle of the screen.
T.run(async () => {
  const { $, W } = T; await T.ready(); const m = GG.debug.main;
  const off = () => { const c = m.constrain(m.t, [[0, 0], [m.w, m.h]], m.zoom.translateExtent()); return [m.t.x - c.x, m.t.y - c.y]; };
  // where the parts in play are on the screen: how far their middle is from its middle, as a share of the screen
  const middle = () => {
    const P = d3.geoPath(m.projection()), b = [1e9, 1e9, -1e9, -1e9];
    for (const c of GG.debug.geo.countries) { if (!m.active(c) || !c.feature) continue; const q = P.bounds(c.feature); b[0] = Math.min(b[0], q[0][0]); b[1] = Math.min(b[1], q[0][1]); b[2] = Math.max(b[2], q[1][0]); b[3] = Math.max(b[3], q[1][1]); }
    return { x: (b[0] + b[2]) / 2 / m.w - 0.5, y: (b[1] + b[3]) / 2 / m.h - 0.5, in: b[0] >= -2 && b[2] <= m.w + 2 && b[1] >= -2 && b[3] <= m.h + 2, box: b.map(Math.round) };
  };
  const bad = []; let n = 0;
  for (const [d, r] of [["ukc", "ukc-eng"], ["ukc", "ukc-sco"], ["ukc", "ukc-wal"], ["ukc", "ukc-ire"], ["ukc", "ukc"], ["kz", "kz"], ["cl", "cl"],
    ...["europe", "asia", "africa", "namerica", "carib", "samerica", "oceania"].map(q => ["world", q])]) {
    await T.start("find", r, "flat", d); await W(350); n++;
    const o = off(); if (Math.abs(o[0]) > 1 || Math.abs(o[1]) > 1) bad.push(`${r} ${o.map(Math.round)}`);
    if (/^ukc-/.test(r)) { const q = middle(); T.check(`${r}: in the middle of the screen, all of it`, Math.abs(q.x) < 0.06 && Math.abs(q.y) < 0.08 && q.in, `${(100 * q.x).toFixed(1)}% across, ${(100 * q.y).toFixed(1)}% down; ${q.box} of ${m.w} x ${m.h}`); }
  }
  T.check(`no map moves at the first touch (${n} opened)`, !bad.length, bad.join("; "));
});
