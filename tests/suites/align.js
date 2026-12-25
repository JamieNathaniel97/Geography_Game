// The world map's finer levels, the terrain kept to the land, and the disputed areas (jobs/align_disputes.md, 2026-12-14):
// the 1:10m and full-resolution tiles have the 1:50m map's ids and are drawn and tapped when zoomed in; the terrain
// never shades the sea; Antarctica is highlighted whole when zoomed in; a disputed area is tapped as itself (its own
// card, only it highlighted, a link to the land it's on), within a finger's reach, with the Disputed chip on or off.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main, g = GG.debug.geo;
  const drawn = async (fn, ms = 15000) => T.until(() => { m.draw(); return fn(); }, ms, 150);

  // 1. the tiles' ids: every shape of the 1:50m map is in the 1:10m one, and its few extra shapes are known
  const ix = await (await fetch("data/world-10m/index.json")).json();
  const ids = new Set();
  for (let i = 0; i < ix.tiles.length; i += 40) {
    const fcs = await Promise.all(ix.tiles.slice(i, i + 40).map(t => fetch(`data/world-10m/${t[0]}.json`).then(r => r.json())));
    fcs.forEach(fc => fc.features.forEach(f => ids.add(f.id)));
  }
  const ids50 = new Set(g.f50.map(f => f.id));
  const NEW = ["798", "T-Bajo Nuevo Bank", "T-Clipperton I.", "T-Coral Sea Is.", "T-Gibraltar", "T-Scarborough Reef", "T-Serranilla Bank", "T-Spratly Is.", "T-U.S. Minor Outlying Is."];
  const missing = [...ids50].filter(id => !ids.has(id)), extra = [...ids].filter(id => !ids50.has(id) && !NEW.includes(id));
  T.check(`the 1:10m tiles have every shape of the 1:50m map (${ids50.size})`, !missing.length, missing.join(", "));
  T.check("…and no shapes but the known new ones", !extra.length, extra.join(", "));
  T.check("…with the disputes mostly at sea listed", Array.isArray(ix.sea) && ix.sea.includes("D-07"));
  const hd = await fetch("data/world-hd/index.json").then(r => (r.ok ? r.json() : null)).catch(() => null);
  T.check("the full-resolution level's index", !!hd && hd.deg === 3 && hd.tiles.length > 1000 && Array.isArray(hd.sea), hd ? `${hd.tiles.length} tiles` : "missing");

  // the level for this zoom is drawn (not one standing in while its tiles come)
  const fine = () => { const p = m.pxPerDeg(); return !!m.tierOn && m.tierOn.key === (p >= 220 ? "hd" : p >= 42 ? "10m" : "mid"); };
  // 2. drawn and tapped zoomed in: the Cyclades (most of their islands aren't in the 1:50m map), flat and globe
  for (const view of ["flat", "globe"]) {
    await T.start("explore", "world", view, "world"); await W(500);
    m.lookAt(25.4, 37.1, 3, false);
    const t0 = performance.now();
    T.check(`${view}: the 1:10m level is drawn at the Cyclades`, await drawn(() => m.tierOn && m.tierOn.key === "10m"), m.tierOn ? m.tierOn.key : "none");
    const d0 = performance.now(); m.gpc = null; m.draw(); T.info(`${view}: a draw at the 1:10m level took ${(performance.now() - d0).toFixed(1)} ms (tiles in after ${(d0 - t0).toFixed(0)} ms)`);
    const naxos = T.screenOf([25.47, 37.06]); // (and Antiparos, missing from the 1:50m map)
    T.eq(`${view}: a tap on Naxos is Greece`, (m.landAt(naxos[0], naxos[1]) || {}).name, "Greece");
    const anti = T.screenOf([25.05, 36.995]);
    T.eq(`${view}: …and on Antiparos`, (m.landAt(anti[0], anti[1]) || {}).name, "Greece");
    if (hd) {
      m.lookAt(25.37, 37.08, 0.4, false);
      T.check(`${view}: the full-resolution level zoomed right in`, await drawn(() => m.tierOn && m.tierOn.key === "hd"), m.tierOn ? m.tierOn.key : "none");
      const p = T.screenOf([25.4, 37.0]);
      T.eq(`${view}: …a tap on Paros is Greece`, (m.landAt(p[0], p[1]) || {}).name, "Greece");
      if (view === "globe") {
        m.moving = true;
        T.check("globe: …and it stays while the globe turns", await drawn(() => m.tierOn && m.tierOn.key === "hd"), m.tierOn ? m.tierOn.key : "none");
        m.moving = false;
      }
    }
  }
  // a tile that doesn't come (offline, never seen) isn't asked for again at every frame, and the 1:50m map stands in
  const realFetch = window.fetch;
  let asks = 0;
  window.fetch = (u, ...a) => (/world-10m\/(?!index)/.test(String(u)) ? (asks++, Promise.reject(new TypeError("offline"))) : realFetch(u, ...a));
  try {
    m.lookAt(-75, -10, 3, false); // (Peru: none of its tiles asked for yet)
    for (let i = 0; i < 8; i++) { m.draw(); await W(40); }
    const first = asks;
    for (let i = 0; i < 20; i++) { m.draw(); await W(40); }
    T.check(`a tile that doesn't come isn't asked for at every frame (${first} asked, then ${asks - first} more in 20 frames)`, first > 0 && asks === first);
    T.check("…and the level for the middle zooms stands in", !!m.tierOn && m.tierOn.key === "mid", m.tierOn ? m.tierOn.key : "none");
  } finally { window.fetch = realFetch; }

  // 3. the terrain shades the land only: every pixel that's sea with Terrain off is the same with it on (Norway's fjords,
  // where the old terrain spilled out to sea)
  const sea = () => { const c = document.createElement("canvas").getContext("2d"); c.fillStyle = m.col.sea; c.fillRect(0, 0, 1, 1); return [...c.getImageData(0, 0, 1, 1).data]; };
  for (const [view, span] of [["flat", 2.5], ["globe", 2.5], ["flat", 40]]) {
    await T.start("explore", "world", view, "world"); await W(400);
    m.lookAt(6.3, 61.0, span, false); await drawn(() => span > 20 || fine(), 8000);
    m.setTerrain(false); m.draw();
    const off = m.ctx.getImageData(0, 0, m.canvas.width, m.canvas.height).data;
    m.setTerrain(true); await T.until(() => !!m.relief, 15000); await W(2500); m.draw(); await W(300); m.draw();
    const on = m.ctx.getImageData(0, 0, m.canvas.width, m.canvas.height).data, S = sea();
    let n = 0, changed = 0, shaded = 0;
    for (let i = 0; i < off.length; i += 4) {
      const isSea = Math.abs(off[i] - S[0]) <= 1 && Math.abs(off[i + 1] - S[1]) <= 1 && Math.abs(off[i + 2] - S[2]) <= 1;
      const diff = Math.abs(on[i] - off[i]) + Math.abs(on[i + 1] - off[i + 1]) + Math.abs(on[i + 2] - off[i + 2]);
      if (isSea) { n++; if (diff > 6) changed++; } else if (diff > 6) shaded++;
    }
    T.check(`${view} at ${span}°: the terrain leaves the sea alone (${changed} of ${n} sea pixels changed; ${shaded} land pixels shaded)`, n > 1000 && changed <= n * 0.0005 && shaded > 1000);
    m.setTerrain(false);
  }

  // 4. Antarctica highlighted whole when zoomed in (its 1:50m shape is a ring round the pole with its coast as a hole: the
  // zoomed-in globe dropped it as out of view)
  await T.start("explore", "world", "globe", "world"); await W(400);
  for (const span of [50, 12]) {
    m.lookAt(60, -70, span, false); await W(600); await drawn(() => span > 20 || fine(), 8000);
    const p = T.screenOf([60, -70.5]); T.tap(p[0], p[1]); await W(400); m.draw();
    T.eq(`zoomed to ${span}°: a tap on Antarctica opens its card`, T.card(), "Antarctica");
    const sel = (() => { const c = document.createElement("canvas").getContext("2d"); c.fillStyle = m.col.sel; c.fillRect(0, 0, 1, 1); return [...c.getImageData(0, 0, 1, 1).data]; })();
    const at = ll => { const q = T.screenOf(ll); return [...m.ctx.getImageData(Math.round(q[0] * m.dpr), Math.round(q[1] * m.dpr), 1, 1).data]; };
    const pts = [[60, -70], [57, -70.5], [63, -70.5], [60, -71]].filter(ll => { const q = T.screenOf(ll); return q && q[1] > 60 && q[1] < m.h - 230; });
    const lit = pts.filter(ll => at(ll).slice(0, 3).every((v, i) => Math.abs(v - sel[i]) <= 3));
    T.check(`…and it's highlighted all over (${lit.length} of ${pts.length} points)`, pts.length >= 2 && lit.length === pts.length,
      `h ${m.h}, ` + pts.map(ll => (T.screenOf(ll) || []).map(Math.round).join(",")).join(" "));
    if (!$("learnCard").hidden) $("lcClose").click();
  }

  // 5. the disputed areas: the chip, the tap and its card
  await T.start("explore", "world", "flat", "world"); await W(800);
  T.check("the Disputed chip shows in Learning mode", !$("dspBtn").hidden);
  T.check("…off at first on the world map", !m.showDisputes && $("dspBtn").getAttribute("aria-pressed") === "false");
  m.lookAt(76, 34.5, 9, false); await W(500); await drawn(() => fine(), 8000);
  let p = T.screenOf([77.5, 34.2]); T.tap(p[0], p[1]); await W(500);
  T.eq("off, a tap on Kashmir still opens its own card", T.card(), "Jammu and Kashmir");
  T.eq("…as a disputed territory", $("lcSub").textContent, "Disputed territory");
  T.eq("…with a link to India's card", ($("dspUnder") || {}).textContent, "India's card ›");
  T.check("…and only the area highlighted (not India)", m.selDispute && m.selDispute.id === "D-43" && !Object.keys(GG.debug.quiz().state || {}).length);
  $("dspUnder").click(); await W(400);
  T.eq("the link opens India's card", T.card(), "India");
  $("dspBtn").click(); await W(200);
  T.check("the chip turns them on", m.showDisputes && $("dspBtn").getAttribute("aria-pressed") === "true");
  T.check("…remembered for the world map", JSON.parse(localStorage.getItem("gg.prefs.v1") || "{}").dspWorld === true);
  $("dspBtn").click(); await W(200);
  await T.start("explore", "india", "flat", "in"); await W(800);
  T.check("on at first on a country map (India)", m.showDisputes === true);
  // every area is tapped as itself from inside it, at the whole world and zoomed in (its shape as drawn at that level)
  await T.start("explore", "world", "flat", "world"); await W(800);
  const ds = m.disputes.filter(d => !d.ring && d.s50);
  let seed = 7; const rnd = () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646; // (the same points every run)
  for (const span of [null, 6]) {
    let ok = 0, n = 0; const bad = [];
    for (const d of ds) {
      const c = d3.geoCentroid(d.s50);
      if (span) { m.lookAt(c[0], c[1], span, false); await drawn(() => fine(), 6000); } else { m.world(false); m.draw(); }
      const S = m.disputeShapes(d); if (!S) continue;
      // a point inside the shape as drawn: its centre if that's in it, else a point of it
      let ll = d3.geoContains(S.fill, c) ? c : null;
      if (!ll) { const b = d3.geoBounds(S.fill); for (let i = 0; i < 400 && !ll; i++) { const q = [b[0][0] + rnd() * (b[1][0] - b[0][0]), b[0][1] + rnd() * (b[1][1] - b[0][1])]; if (d3.geoContains(S.fill, q)) ll = q; } }
      if (!ll) continue;
      const q = T.screenOf(ll); if (!q || q[0] < 0 || q[0] > m.w || q[1] < 0 || q[1] > m.h) continue;
      n++; const r = m.disputeAt(q[0], q[1]); if (r && r.id === d.id) ok++; else bad.push(d.name + " > " + (r ? r.name : "none"));
    }
    T.check(`${span ? "zoomed in" : "the whole world"}: a tap inside a disputed area finds it (${ok} of ${n})`, ok >= n * 0.95, bad.slice(0, 6).join(", "));
    T.metric(`disputed areas found from inside (${span ? "zoomed in" : "whole world"})`, ok);
  }
  // within a finger's reach: 10 px from a speck's ring or a small area, over the sea, at the whole world and zoomed in
  for (const span of [30, 6]) {
    let ok = 0, n = 0; const bad = [];
    for (const d of m.disputes) {
      const at = d.ring || (d.s50 && d3.geoCentroid(d.s50)); if (!at) continue;
      m.lookAt(at[0], at[1], span, false); await drawn(() => span > 20 || fine(), 6000);
      const r0 = m.disputeRings().get(d); if (!r0) continue;
      const r = r0.slice(), Wk = m.BW * m.t.k; while (r[0] < 0) r[0] += Wk; while (r[0] > m.w) r[0] -= Wk; // (the copy of the world on screen)
      // a ring a finger can't tell from another (Ceuta and Gibraltar at the whole world): only the taps nearer this one
      const others = [...m.disputeRings()].filter(([o]) => o !== d).map(([, q]) => { const p = q.slice(); while (p[0] < 0) p[0] += Wk; while (p[0] > m.w) p[0] -= Wk; return p; });
      for (let a = 0; a < 8; a++) {
        const x = r[0] + 10 * Math.cos(a * Math.PI / 4), y = r[1] + 10 * Math.sin(a * Math.PI / 4);
        if (m.landAt(x, y) || m.greyAt(x, y) || others.some(q => Math.hypot(q[0] - x, q[1] - y) < 10 + 4)) continue;
        n++; const h = m.disputeAt(x, y); if (h && h.id === d.id) ok++; else if (bad.length < 6) { const gr = m.greyAt(x, y); bad.push(d.name + " > " + (h ? h.name : "none") + ` [grey ${gr && gr.id}, tier ${m.tierOn && m.tierOn.key}, ring ${r.map(Math.round)}, sel ${!!m.selDispute}]`); }
      }
    }
    T.check(`${span}° across: a tap 10 px off a ring over the sea finds it (${ok} of ${n})`, n > 20 && ok >= n * 0.9, bad.join(", "));
    T.metric(`dispute rings found 10 px off (${span}°)`, ok);
  }
});
