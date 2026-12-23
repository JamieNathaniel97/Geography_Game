// The full-resolution coast (TIERS "hd") stays while the map moves (the user, 2026-12-23: it flickered on and off): on the
// globe its paths are made once and moved (MapView.hdView), which must match paths made afresh; a drag never drops to a
// coarser level, even with tiles slow to come; and a pinch about the point where it comes in doesn't flip it.
T.run(async () => {
  const { W } = T;
  await T.ready();
  const m = GG.debug.main, flush = () => m.ctx.getImageData(0, 0, 1, 1);
  const until = (fn, ms = 15000) => T.until(() => { m.draw(); return fn(); }, ms, 100), isHd = () => !!m.tierOn && m.tierOn.key === "hd";
  const median = a => a.slice().sort((p, q) => p - q)[a.length >> 1];
  const real = window.fetch, at = (lon, lat, ppd) => { // (lookAt takes a span: put right by the zoom it gave)
    let span = 390 / ppd; for (let i = 0; i < 3; i++) { m.lookAt(lon, lat, span, false); span *= m.pxPerDeg() / ppd; }
  };
  await T.start("explore", "world", "globe", "world"); await W(400);

  // 1. moved paths against fresh ones. The points: every tile's coast on screen, through both
  for (const [name, lon, lat] of [["Finland's islands", 21.5, 60.2], ["the Cyclades", 25.3, 37], ["Svalbard", 16, 78.5]]) {
    for (const ppd of [230, 900]) {
      at(lon, lat, ppd);
      T.check(`${name}, ${ppd} px a degree: full resolution`, await until(isHd), m.tierOn ? m.tierOn.key : "none");
      let worst = 0;
      const step = 0.3 * 230 / ppd;
      m.moving = true;
      for (let i = 1; i <= 24; i++) {
        m.t = m.globeTransform(lon + i * step, lat + i * step / 2, m.t.k); m.gpc = null;
        const { A, m: X } = m.hdView(), P = m.projection(), I = X.inverse();
        for (let y = 0; y <= 4; y++) for (let x = 0; x <= 4; x++) { // (a grid over the screen: the ground there, by both ways)
          const s = [m.w * x / 4, m.h * y / 4], ll = P.invert(s), q = A.V.proj(ll), r = X.transformPoint({ x: q[0], y: q[1] });
          worst = Math.max(worst, Math.hypot(r.x - s[0], r.y - s[1]));
        }
      }
      m.moving = false;
      T.check(`${name}, ${ppd}: moved paths within 1.6 px anywhere on screen while it turns`, worst < 1.6, worst.toFixed(3) + " px");
    }
  }

  // 2. what a frame costs at the heaviest coast there is, the paths made afresh and moved
  at(21.5, 60.2, 230); await until(isHd); await W(1500);
  const cost = fresh => { const a = []; for (let i = 0; i < 9; i++) { m.t = m.globeTransform(21.5 + i * 0.02, 60.2, m.t.k); if (fresh) m.hdAnchor = null; const t = performance.now(); m.draw(); flush(); a.push(performance.now() - t); } return median(a); };
  m.moving = true; m.draw();
  const slow = cost(true), quick = cost(false);
  // (and the 1:10m level at the same place, which stood in before)
  m.tierReady = function () { this.tierLast = null; this.pxPerDeg = () => 180; try { return Object.getPrototypeOf(this).tierReady.call(this); } finally { delete this.pxPerDeg; } };
  await until(() => m.tierOn && m.tierOn.key === "10m"); const coarse = cost(false);
  delete m.tierReady; m.moving = false;
  T.info(`the 1:10m level there: ${coarse.toFixed(1)} ms`);
  T.info(`a frame over Finland's islands: ${slow.toFixed(1)} ms made afresh, ${quick.toFixed(1)} ms moved`);
  T.check("moving the paths is much quicker than making them", quick < slow * 0.6, `${quick.toFixed(1)} / ${slow.toFixed(1)} ms`);

  // the picture itself: the groups off screen left out, and the paths moved, against the tiles drawn whole and afresh
  m.t = m.globeTransform(21.9, 60.4, m.t.k); m.moving = true; m.draw();
  const W2 = m.tierOn, all = new Path2D(), some = m.hdPath(W2.coast, W2.coast), P2 = d3.geoPath(m.projection());
  W2.coast.forEach(l => all.addPath(new Path2D(P2(l) || "")));
  const ink = p => { const o = document.createElement("canvas"); o.width = m.w; o.height = m.h; const x = o.getContext("2d"); x.lineWidth = 2; x.stroke(p); return x.getImageData(0, 0, o.width, o.height).data; };
  const i1 = ink(all), i2 = ink(some); let inked = 0, off2 = 0;
  for (let i = 3; i < i1.length; i += 4) { if (i1[i] > 128) inked++; if (Math.abs(i1[i] - i2[i]) > 160) off2++; }
  m.moving = false;
  T.check("the moved coast is the same picture as one made afresh", inked > 1000 && off2 < inked * 0.005, `${off2} of ${inked} pixels differ`);

  // 3. a drag of three screens with tiles that take 300 ms to come: which levels were drawn
  window.fetch = (u, ...a) => (/world-hd\/(?!index)/.test(String(u)) ? W(300).then(() => real(u, ...a)) : real(u, ...a));
  try {
    for (const [view, lon, lat] of [["globe", -5.5, 56.5], ["flat", 15, 43.5]]) {
      if (view === "flat") { await T.start("explore", "world", "flat", "world"); await W(400); }
      at(lon, lat, 260); T.check(`${view}: full resolution before the drag`, await until(isHd)); await W(1200);
      const seen = [], t0 = m.t, w = m.w;
      for (let i = 1; i <= 60; i++) { m.sel.call(m.zoom.transform, d3.zoomIdentity.translate(t0.x - w * 3 * i / 60, t0.y).scale(t0.k)); m.moving = true; m.draw(); seen.push(m.tierOn ? m.tierOn.key : "50m"); await W(50); }
      const off = seen.filter(k => k !== "hd").length;
      T.check(`${view}: the coast keeps its full detail all through a drag`, off === 0, `${off} of ${seen.length} frames coarser`);
      m.moving = false; await W(300);
      T.check(`${view}: …and once it stops`, await until(isHd));
    }
  } finally { window.fetch = real; }

  // 4. a pinch about the point where it comes in (220 px a degree)
  at(25.3, 37, 240); await until(isHd); await W(500);
  const keys = [];
  for (const p of [225, 215, 222, 210, 224, 200, 221]) { at(25.3, 37, p); m.draw(); keys.push(m.tierOn ? m.tierOn.key : "50m"); }
  T.check("a pinch about 220 px a degree doesn't flip the level", keys.every(k => k === "hd"), keys.join(" "));
  at(25.3, 37, 150); m.draw(); T.check("…and well below it, the 1:10m level", await until(() => m.tierOn && m.tierOn.key === "10m"));
});
