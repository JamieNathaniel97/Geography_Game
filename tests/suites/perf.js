// Speed: how long the app takes to start, and how long one draw of the map takes in each main view (the average of
// 30 draws, called directly). Metrics ending "(ms)" are lower-is-better: tests/run.py fails one that's more than 30%
// and a millisecond slower than its baseline (timings vary from run to run). The runner runs this suite on its own,
// after the others.
T.run(async () => {
  const { W } = T;
  await T.ready();
  T.metric("startup (ms)", Math.round(T.startedMs));
  const m = GG.debug.main;
  // a second of busy work just before each timing, so every draw is timed with the CPU at full speed: a quick draw timed
  // after other quick work ran at a low clock, and after heavy work at full speed (so light views' timings depended on
  // what ran before them)
  const busy = ms => { const end = performance.now() + ms; let x = 0; while (performance.now() < end) x += Math.sqrt(x + 1); return x; };
  const time = async (label, setup, moving = false) => {
    await setup(); await W(800);
    m.moving = moving; m.draw(); m.draw(); // (warm up: paths built, tiles loaded)
    busy(1000);
    const n = 30, t0 = performance.now();
    for (let i = 0; i < n; i++) m.draw();
    T.metric(`draw: ${label} (ms)`, +((performance.now() - t0) / n).toFixed(2));
  };
  await time("world globe, Find", () => T.start("find", "world", "globe", "world"));
  await time("world flat, Find", () => T.start("find", "world", "flat", "world"));
  await time("world flat zoomed in (Europe)", async () => { await T.start("explore", "world", "flat", "world"); m.lookAt(10, 50, 25, false); });
  await time("world globe, Learning mode", () => T.start("explore", "world", "globe", "world"));
  const E = GG.Earth, all = ["plates", "boundaries", "features", "volcanoes", "hotspots", "ring", "seas"];
  await time("Earth mode, globe, every layer", async () => { await T.start("earth", "world", "globe", "world"); E.state.on = new Set(all); await Promise.all(all.map(id => E.need(id))); });
  await time("Earth mode, flat, every layer", async () => { m.setMode("flat"); m.lookAt(0, 20, 300, false); });
  await time("Russia's map (85 regions)", () => T.start("explore", "russia", "flat", "ru"));
  await time("the UK's historic counties", () => T.start("explore", "uk", "flat", "uk"));
  // a spin on the globe: draws while moving (the lighter outlines)
  await time("world globe while spinning", () => T.start("find", "world", "globe", "world"), true);
  // the globe turned a little before every draw, so no draw can reuse the last one's paths: what each frame of a spin
  // costs, and the first draw once the globe stops
  const turning = async (label, setup, moving = false, level = "light") => {
    await setup(); await W(800);
    m.moving = moving; m.spinLevel = level; m.draw();
    busy(1000);
    const n = 20, t0 = performance.now();
    for (let i = 0; i < n; i++) { m.t = d3.zoomIdentity.translate(m.t.x + 3, m.t.y).scale(m.t.k); m.draw(); }
    T.metric(`draw at a new view: ${label} (ms)`, +((performance.now() - t0) / n).toFixed(2));
  };
  await turning("world globe, Find", () => T.start("find", "world", "globe", "world"));
  await turning("world globe while spinning", () => T.start("find", "world", "globe", "world"), true);
  // the levels a spin can draw (jobs/globe_detail.md): the middle level, and the full map (a fast device's choice)
  await GG.midReady;
  await turning("world globe spinning, middle level", () => T.start("find", "world", "globe", "world"), true, "mid");
  await turning("world globe spinning, full map", () => T.start("find", "world", "globe", "world"), true, "full");
  await turning("world globe, Learning mode", () => T.start("explore", "world", "globe", "world"));
  await turning("Earth mode, globe, every layer", async () => { await T.start("earth", "world", "globe", "world"); E.state.on = new Set(all); await Promise.all(all.map(id => E.need(id))); });
  m.moving = false;
});
