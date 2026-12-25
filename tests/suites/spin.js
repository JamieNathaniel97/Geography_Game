// The globe's detail while it turns, on a slow device (jobs/globe_detail.md, 2026-12-22): real gestures (the zoom
// behaviour's own events) with the draws made slow. The coast must not change as it starts or stops.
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
  // the world map draws the same level turning as still, at every zoom, however slow the device (it changed as the globe
  // started and stopped, and the coast flickered; the user, 2026-12-25)
  const now = () => m.drawLevel() + (m.tierOn ? "/" + m.tierOn.key : "");
  for (const [span, want] of [[120, "mid"], [40, "mid"], [16, "full/mid"], [13, "full/mid"], [4, "full/10m"]]) {
    m.lookAt(-68, 18, span, false); await T.until(() => { m.draw(); return now() === want; }, 15000);
    const still = now(), ppd = m.pxPerDeg().toFixed(0), used = await turn(-68, 18, span, 60); m.draw();
    T.check(`${ppd} px a degree, a slow device: the same coast turning, still, and after`, still === want && used === want && now() === want, `${still} | ${used} | ${now()}`);
  }
  // tiles that take their time: the level may drop once as the map moves onto them, never come and go, and is back once it stops
  const real = window.fetch; window.fetch = (u, ...a) => (/world-10m\/(?!index)/.test(String(u)) ? W(400).then(() => real(u, ...a)) : real(u, ...a));
  try {
    for (const mode of ["globe", "flat"]) {
      if (m.mode !== mode) { m.setMode(mode); await W(400); }
      const at = () => (m.tierOn ? m.tierOn.key : "none"), y = mode === "globe" ? 47 : -8; m.lookAt(20, y, 5, false); await T.until(() => { m.draw(); return at() === "10m"; }, 15000);
      const seen = [], t0 = m.t; m.moving = true;
      for (let i = 1; i <= 50; i++) { m.sel.call(m.zoom.transform, d3.zoomIdentity.translate(t0.x - m.w * 5 * i / 50, t0.y).scale(t0.k)); m.moving = true; m.draw(); seen.push(at()); await W(40); }
      const turns = seen.filter((k, i) => i && k !== seen[i - 1]).length;
      T.check(`${mode}: a long drag onto tiles still to come changes the coast once at most`, turns <= 1 && !seen.includes("none"), seen.filter((k, i) => !i || k !== seen[i - 1]).join(" > "));
      m.moving = false; T.check(`${mode}: …and the finer one is back once it stops`, await T.until(() => { m.draw(); return at() === "10m"; }, 15000));
    }
  } finally { window.fetch = real; m.moving = false; }
});
