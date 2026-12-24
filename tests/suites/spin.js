// The globe's detail while it turns, on a slow device (jobs/globe_detail.md, 2026-12-22): real gestures (the zoom
// behaviour's own events) with the draws made slow, then quick again. A slow spell must not take the islands away, nor
// leave the detail low once it has passed.
T.run(async () => {
  const { W } = T;
  await T.ready();
  const m = GG.debug.main;
  await GG.midReady;
  await T.start("find", "world", "globe", "world");
  const turn = async (lon, lat, span, slow) => { // several short turns; returns what each moving draw used
    m.lookAt(lon, lat, span, false); await W(300);
    const used = new Set(), land = m.drawGlobe;
    m.drawGlobe = function () { land.call(this); if (this.moving) used.add(this.drawLevel() + (this.tierOn ? "/" + this.tierOn.key : "")); const t = performance.now(); while (performance.now() - t < slow) { /* busy */ } };
    for (let i = 0; i < 12; i++) { m.lookAt(lon + (i % 2 ? 0.2 : -0.2) * span / 10, lat, span, false); await W(200); }
    delete m.drawGlobe; return [...used].join(", ");
  };
  const s1 = await turn(-68, 18, 120, 60);
  T.check("a slow spell, zoomed out: every island stays while it turns", s1 && !s1.includes("light"), s1);
  T.eq("and the next spin draws the middle level", GG.spinTimes().level, "mid");
  m.lookAt(-68, 18, 12, false); await T.until(() => { m.draw(); return m.tierOn && m.tierOn.key === "10m"; });
  T.check("zoomed in a little (18 to 40 px a degree)", m.pxPerDeg() > 18 && m.pxPerDeg() < 40, m.pxPerDeg().toFixed(1));
  await turn(-68, 18, 12, 60);
  T.eq("zoomed in a little, a slow spell: the 1:10m tiles rest while it turns", GG.spinTimes().nearOn, false);
  await turn(-68, 18, 12, 0);
  m.moving = true; m.spinNear = true; const W1 = m.tierReady();
  T.check("quick enough: the 1:10m coastlines stay while it turns", W1 && W1.key === "10m");
  m.spinNear = false; T.eq("too slow: the 1:50m map until it stops", m.tierReady(), null);
  m.moving = false; T.check("and the 1:10m ones once it has", (m.tierReady() || {}).key === "10m");
  T.info("near times after the slow spell: " + GG.spinTimes().near.map(v => v.toFixed(0)).join(", "));
  T.check("a slow spell passes: timed again each time it stops", GG.spinTimes().nearOn === true);
  // the full map, zoomed out, the same way: timed as the globe stops after a turn with the middle level
  await turn(-68, 18, 120, 60);
  const f0 = GG.spinTimes().full;
  await turn(-68, 18, 120, 0);
  const f1 = GG.spinTimes().full;
  T.check("zoomed out, the full map is timed again as it stops", Math.min(...f0) > 50 && Math.max(...f1) < 50, [f0, f1].map(a => a.map(v => v.toFixed(0)).join(" ")).join(" | "));
});
