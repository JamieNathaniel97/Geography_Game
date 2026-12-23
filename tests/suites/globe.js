// The globe's fast paths (js/mapview.js, gpWrite) against d3.geoPath itself: for every shape drawn on the globe (the
// countries at both levels of detail, coasts, borders, lakes, the disputed areas, the region boxes, Earth mode's layers),
// in 60 views (fixed ones and random ones, from the whole globe down to a deep zoom), each piece's path commands must be
// the same as d3's, and each point within a millionth of a pixel.
T.run(async () => {
  const { W } = T;
  await T.ready();
  const m = GG.debug.main, g = GG.debug.geo;
  await T.start("find", "world", "globe", "world");
  const E = GG.Earth, all = ["plates", "boundaries", "features", "volcanoes", "hotspots", "ring", "seas"];
  await Promise.all(all.map(id => E.need(id)));
  const disputes = await GG.loadDisputes();
  const D = E.state.data;
  const sets = {
    "countries (1:50m)": g.f50, "countries (1:110m)": g.f110, coasts: [g.coast50, g.coast110], borders: [g.borders50, g.borders110],
    lakes: [g.lakes, g.lakes110], "disputed areas": disputes.flatMap(d => [d.shape, d.s50, d.s110]).filter(Boolean),
    "Earth: plates": D.plates.features, "Earth: boundaries": D.boundaries.features, "Earth: ridges and trenches": D.features.features,
    "Earth: Ring of Fire": [D.ring], "Earth: seas": D.seas.features, "Earth: hotspot trails": D.hotspots.filter(h => h.line).map(h => h.line),
  };
  // one polygon or line at a time (d3 clips each polygon on its own, so its commands for it don't depend on the rest)
  const pieces = list => {
    const out = [];
    const walk = gm => { if (!gm) return;
      if (gm.type === "FeatureCollection") gm.features.forEach(f => walk(f.geometry));
      else if (gm.type === "Feature") walk(gm.geometry);
      else if (gm.type === "MultiPolygon") gm.coordinates.forEach(c => out.push({ type: "Polygon", coordinates: c }));
      else if (gm.type === "MultiLineString") gm.coordinates.forEach(c => out.push({ type: "LineString", coordinates: c }));
      else if (gm.type === "GeometryCollection") gm.geometries.forEach(walk);
      else out.push(gm); };
    list.forEach(walk);
    return out;
  };
  const rec = () => { const a = []; return { a, moveTo(x, y) { a.push("M", x, y); }, lineTo(x, y) { a.push("L", x, y); }, closePath() { a.push("Z"); }, arc(x, y, r) { a.push("A", x, y, r); } }; };
  const compare = (A, B) => {
    if (A.length !== B.length) return `${A.filter(x => typeof x === "string").length} commands, d3 has ${B.filter(x => typeof x === "string").length}`;
    let worst = 0;
    for (let i = 0; i < A.length; i++) {
      if (typeof A[i] === "string" || typeof B[i] === "string") { if (A[i] !== B[i]) return `command ${i}: ${A[i]}, d3 ${B[i]}`; continue; }
      worst = Math.max(worst, Math.abs(A[i] - B[i]));
    }
    return worst;
  };
  // the views: the whole globe from many sides, then zoomed in, then random ones (the same each run)
  let seed = 7; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
  const views = [[15, 25, 120], [-100, 40, 120], [100, 10, 120], [0, 89, 120], [-60, -70, 110], [170, -20, 120], [180, 0, 120],
    [10, 50, 30], [10, 46, 6], [12.4, 43.9, 0.4], [-150, 60, 2], [178, -17, 3], [0, 0, 0.05]];
  while (views.length < 60) views.push([rnd() * 360 - 180, rnd() * 170 - 85, Math.pow(10, rnd() * 3.5 - 1.3)]);
  const P = {}; for (const [k, list] of Object.entries(sets)) P[k] = pieces(list);
  // the regions' boxes (the globe's crop mask)
  m.setCrop([[-26, 33], [50, 72]]); P["region box"] = [m.crop.polygon]; m.setCrop(null);
  const worst = {}, bad = [];
  let n = 0;
  for (const [lo, la, span] of views) {
    m.lookAt(lo, la, span, false);
    const V = m.gpView(), proj = m.projection();
    for (const [k, list] of Object.entries(P)) for (const piece of list) {
      const A = rec(), B = rec();
      GG.gpWrite(V, piece, A); d3.geoPath(proj, B)(piece); n++;
      const r = compare(A.a, B.a);
      if (typeof r === "string") { if (bad.length < 6) bad.push(`${k} at ${lo.toFixed(1)},${la.toFixed(1)} span ${span.toFixed(2)}: ${r}`); }
      else worst[k] = Math.max(worst[k] || 0, r);
    }
    await W(0);
  }
  T.check(`the fast globe paths match d3's commands (${n} pieces in ${views.length} views)`, !bad.length, bad.join(" | "));
  const far = Object.entries(worst).filter(([, v]) => v > 1e-6);
  T.check("and their points, to a millionth of a pixel", !far.length, far.map(([k, v]) => `${k}: ${v.toExponential(1)} px`).join(", "));
  T.info("largest differences (px): " + Object.entries(worst).map(([k, v]) => `${k} ${v.toExponential(1)}`).join(", "));
  // the splash's globe (js/splash.js): d3.geoOrthographic()'s own settings (clipAngle 90 + 1e-6, precision 0.71), its
  // 1:110m countries and the graticule, as it turns and at other sizes and angles
  const t110 = await (await fetch("data/world-110m.json")).json();
  const splash = pieces([...topojson.feature(t110, t110.objects.countries).features, d3.geoGraticule10()]);
  let sbad = [], sworst = 0, sn = 0;
  for (let i = 0; i < 40; i++) {
    const rot = i < 20 ? [-(4 + 14 * i / 19), -22] : [rnd() * 360 - 180, rnd() * 180 - 90], R = i < 20 ? 150 : 40 + rnd() * 400;
    const proj = d3.geoOrthographic().rotate(rot).scale(R).translate([195, 300]), fast = GG.gpOrtho(rot, R, [195, 300], 90 + 1e-6, 0.5, proj);
    for (const piece of splash) {
      const A = rec(), B = rec();
      fast(piece, A); d3.geoPath(proj, B)(piece); sn++;
      const r = compare(A.a, B.a);
      if (typeof r === "string") { if (sbad.length < 4) sbad.push(`rotate ${rot.map(v => v.toFixed(1))}, scale ${R.toFixed(0)}: ${r}`); } else sworst = Math.max(sworst, r);
    }
  }
  T.check(`the splash's globe too (${sn} pieces in 40 views)`, !sbad.length && sworst < 1e-6, sbad.join(" | ") || `largest difference ${sworst.toExponential(1)} px`);
  // flat maps leave out a disputed area wholly off screen (mapview.js, flatOffscreen): never one whose path, as d3 draws
  // it, reaches the screen (random views, from the whole map to the deepest zoom, on the world map and country maps; on
  // every copy of the world on the world's wrapping flat map)
  const shapes = disputes.filter(d => d.shape).map(d => d.shape);
  let left = 0, kept = 0, wrong = [];
  for (const [d, region] of [["world", "world"], ["in", "india"], ["eg", "egypt"], ["cl", "chile"], ["us", "usa"], ["ru", "russia"]]) {
    await T.start("explore", region, "flat", d);
    for (let i = 0; i < 25; i++) {
      const c = shapes[Math.floor(rnd() * shapes.length)], cen = d3.geoCentroid(c);
      m.lookAt(cen[0] + (rnd() - 0.5) * 20, cen[1] + (rnd() - 0.5) * 10, Math.pow(10, rnd() * 3 - 1), false);
      const off = m.flatOffscreen(), P = m.projection(), path = d3.geoPath(P);
      for (const s of shapes) for (const dx of m.copies()) {
        const b = path.bounds(s), shows = isFinite(b[0][0]) && b[1][0] + dx > -2 && b[0][0] + dx < m.w + 2 && b[1][1] > -2 && b[0][1] < m.h + 2;
        if (off(s, dx)) { left++; if (shows && wrong.length < 4) wrong.push(`${d} (copy at ${Math.round(dx)}): ${JSON.stringify(b.map(p => p.map(Math.round)))}`); } else kept++;
      }
    }
  }
  T.check(`flat maps leave out only disputed areas wholly off screen (${left} left out, ${kept} drawn, in 150 views)`, !wrong.length, wrong.join(" | "));
  // the world's wrapping flat map: the disputed areas show on every copy of the world, and a tap finds one there too (the
  // same place one world's width to the left or right draws the same outlines and rings)
  await T.start("explore", "world", "flat", "world");
  m.showDisputes = true; // (the Disputed chip: off at first on the world map)
  const strokes = () => { let n = 0; const ctx = m.ctx; ctx.stroke = function (...a) { n++; return CanvasRenderingContext2D.prototype.stroke.apply(this, a); }; m.drawDisputes(); delete ctx.stroke; return n; };
  const across = (lon, lat, deg, fn) => {
    m.lookAt(lon, lat, deg, false);
    const t0 = m.t, Wk = m.BW * t0.k, out = [];
    for (const k of [0, -1, 1]) { m.t = d3.zoomIdentity.translate(t0.x + k * Wk, t0.y).scale(t0.k); out.push(fn()); }
    m.t = t0;
    return out;
  };
  const drawn = across(76, 33, 25, strokes);
  T.check(`disputed areas on every copy of the world (Kashmir: ${drawn.join(", ")} drawn)`, drawn[0] > 0 && drawn.every(n => n === drawn[0]));
  const ring = m.disputes.find(d => d.ring && !d.shape);
  if (T.check("a disputed speck with a ring", !!ring)) {
    const hit = across(ring.ring[0], ring.ring[1], 12, () => { const r = m.disputeAt(m.w / 2, m.h / 2); return r ? r.name : "none"; });
    T.check(`a tap finds ${ring.name}'s ring on every copy of the world (${hit.join(", ")})`, hit.every(h => h === ring.name));
  }
  // and the overlays (the History games' marks, the airports' insets): a mark at the middle of the view is on screen once
  const onScreen = across(76, 33, 25, () => {
    const xs = [];
    m.overlay = (ctx, pt) => { const p = pt([76, 33]); if (p) xs.push(ctx.getTransform().e / m.dpr + p[0]); };
    m.drawOverlays(); m.overlay = null;
    return xs.filter(x => x > 0 && x < m.w).length;
  });
  T.check(`the History games' marks on every copy of the world (${onScreen.join(", ")} on screen)`, onScreen.every(n => n === 1));

  // What the globe draws while it spins (jobs/globe_detail.md): the middle level keeps every island of the full map
  // (the 1:110m map lost most, so they flickered), with far fewer points, and no shape turned inside out
  const M = GG.midLevel || await GG.midReady;
  const count = g => { let pts = 0, polys = 0; (g.type === "MultiPolygon" ? g.coordinates : [g.coordinates]).forEach(P => { polys++; P.forEach(r => { pts += r.length; }); }); return [pts, polys]; };
  let pts = 0, ptsF = 0, polys = 0, polysF = 0, inside = 0;
  M.geom.forEach(({ src, geometry }) => {
    const a = count(geometry), b = count(src); pts += a[0]; ptsF += b[0]; polys += a[1]; polysF += b[1];
    (geometry.type === "MultiPolygon" ? geometry.coordinates : [geometry.coordinates]).forEach(P => { if (d3.geoArea({ type: "Polygon", coordinates: P }) > 2 * Math.PI) inside++; });
  });
  T.check(`the middle level has every island and piece of land (${polys} of ${polysF})`, polys === polysF && polys > 1000);
  T.check(`with under 40% of the points (${pts} of ${ptsF})`, pts < 0.4 * ptsF);
  T.eq("no shape of it is turned inside out (it would cover the globe)", inside, 0);
  T.check(`built in short steps, soon after the map (${M.took.toFixed(0)} ms)`, M.took < 3000);
  T.metric("middle level: points", pts);
  // and its borders and coastlines follow the full map's as the globe draws them (great circles between points): every
  // point left out lies within the tolerance of them. A border along a parallel (US-Canada, the 49th) used to lose its
  // middle and bow a degree north while the globe spun.
  const lines = g => (g.features || [g]).flatMap(f => f.geometry.type === "MultiLineString" ? f.geometry.coordinates : [f.geometry.coordinates]);
  const vec = ([lo, la]) => { const r = Math.PI / 180, c = Math.cos(la * r); return [c * Math.cos(lo * r), c * Math.sin(lo * r), Math.sin(la * r)]; };
  const off = (p, a, b) => { // degrees from point p to the great-circle arc a-b
    const P = vec(p), A = vec(a), B = vec(b), X = (u, v) => [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
    const dot = (u, v) => u[0] * v[0] + u[1] * v[1] + u[2] * v[2], N = X(A, B), l = Math.hypot(...N), ad = (u, v) => d3.geoDistance(u, v) * 180 / Math.PI;
    if (l < 1e-12) return ad(p, a);
    const t = dot(P, N) / l, Q = P.map((v, i) => v - t * N[i] / l);
    return dot(X(A, Q), N) >= 0 && dot(X(Q, B), N) >= 0 ? Math.asin(Math.min(1, Math.abs(t))) * 180 / Math.PI : Math.min(ad(p, a), ad(p, b));
  };
  for (const [what, mid, full] of [["borders", M.borders, M.src.borders], ["coastlines", M.coast, M.src.coast]]) {
    const lm = lines(mid), lf = lines(full);
    let worst = 0, where = null, matched = lm.length === lf.length;
    lm.forEach((L, k) => {
      const F = lf[k]; let j = 0;
      for (let i = 1; i < L.length && matched; i++) {
        const a = L[i - 1], b = L[i];
        while (j < F.length && (F[j][0] !== a[0] || F[j][1] !== a[1])) j++;
        for (j++; j < F.length && (F[j][0] !== b[0] || F[j][1] !== b[1]); j++) { const d = off(F[j], a, b); if (d > worst) { worst = d; where = F[j]; } }
        if (j >= F.length) matched = false;
      }
    });
    T.check(`its ${what} stay within ${0.05}° of the full map's on the globe (at most ${worst.toFixed(3)}°${where ? " at " + where.map(v => v.toFixed(1)).join(",") : ""})`, matched && worst <= 0.05 * 1.2);
  }
  // which level a draw uses
  const was = { moving: m.moving, level: m.spinLevel, t: m.t };
  await T.start("find", "world", "globe", "world"); await W(300);
  m.moving = true; m.spinLevel = "mid";
  T.eq("spinning, zoomed out: the level picked for the spin", m.drawLevel(), "mid");
  const L = m.landSet();
  T.check("its shapes are the middle level's (the world's countries)", L.feats.some(f => f.c && M.geom.get(f.id) && f.geometry === M.geom.get(f.id).geometry));
  m.draw(); // (each shape's prepared points are cached on it: a middle-level copy must have its own, not the full shape's)
  T.check("drawn from its own points, not the full shape's cached ones", L.feats.every((f, i) => f === m.geo.f50[i] || !f._gp || f._gp !== m.geo.f50[i]._gp)
    && L.feats.some((f, i) => f !== m.geo.f50[i] && f._gp));
  T.check("its coastlines and borders too", L.coast === M.coast && L.borders === M.borders);
  m.spinLevel = "full"; T.eq("on a fast device: the full map", m.landSet().feats, m.geo.f50);
  // a slow device, or a slow spell: never the 1:110m map, which leaves out most islands (it used to stick there for good)
  m.spinLevel = "light"; T.eq("never less than the middle level", m.drawLevel(), "mid");
  m.spinLevel = "mid"; m.t = d3.zoomIdentity.scale(5);
  T.eq("zoomed in (only a part drawn): always the full map", m.drawLevel(), "full");
  m.moving = false; m.t = was.t;
  T.eq("standing still: the full map", m.drawLevel(), "full");
  m.t = d3.zoomIdentity; m.draw(); // (zoomed out: only those draws count, mapview.js draw)
  const n0 = GG.spinTimes().full.length;
  m.t = d3.zoomIdentity.translate(m.t.x + 5, m.t.y).scale(m.t.k); m.draw();
  T.check("a draw at a new view is timed (to pick the next spin's level)", GG.spinTimes().full.length === Math.min(9, n0 + 1));
  m.moving = was.moving; m.spinLevel = was.level;
});
