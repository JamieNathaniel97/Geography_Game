// Earth mode's newer water layers: the Hurricanes layer (tools/build_storms.py, NOAA IBTrACS) and the detailed rivers
// (tools/build_rivers.py) that come in when zoomed in on the Rivers layer.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main, E = GG.Earth;
  const until = async (f, ms = 8000) => { for (let t = 0; t < ms && !f(); t += 100) await W(100); return f(); };
  const start = async layers => {
    $("menuBtn").click(); await W(300);
    $("setupTabs").querySelector('[data-v="learn"]').click(); await W(150); $("learnTiles").querySelector('[data-v="earth"]').click(); await W(200);
    E.state.on.clear(); layers.forEach(l => E.state.on.add(l)); E.sync();
    $("startBtn").click(); await W(500);
    if (m.mode !== "flat") { $("viewBtn").click(); await W(800); }
  };
  // 1. Hurricanes: the data, the month bar, a famous storm's card
  await start(["storms"]);
  T.check("the Hurricanes layer loads", await until(() => E.state.data.storms));
  const S = E.state.data.storms;
  T.check("over 1,000 storms, 31 famous", S.storms.length > 1000 && S.storms.filter(s => s.famous).length === 31, S.storms.length + "");
  T.check("the month bar shows with the layer", !$("monthBar").hidden);
  if (E.state.playing) $("monthPlay").click();
  const kat = S.storms.find(s => s.n === "Hurricane Katrina");
  const i = kat.t.length / 3 >> 1, ll = [kat.t[3 * i], kat.t[3 * i + 1]];
  m.lookAt(ll[0], ll[1], 40, false); await W(600);
  { const p = T.screenOf(ll); T.tap(p[0], p[1]); await W(400); }
  T.eq("a tap on Katrina's track opens its card", T.card(), "Hurricane Katrina");
  T.check("its card gives the winds and the category", /km\/h \(category 5\)/.test($("lcMain").textContent), $("lcMain").textContent);
  // 2. the rivers' detail: not loaded at world zoom, loaded zoomed in on Europe
  $("lcClose").click(); await W(200);
  await start(["rivers"]);
  m.lookAt(10, 50, 70, false); await W(1000);
  T.check("zoomed out: HydroSHEDS' rivers aren't loaded", !E.state.data.hydro || m.pxPerDeg() > 8);
  m.lookAt(10, 50, 20, false);
  T.check("zoomed in: HydroSHEDS' rivers load", await until(() => E.state.data.hydro), "ppd " + m.pxPerDeg());
  T.check("thousands of them", E.state.data.hydro && E.state.data.hydro.features.length > 1000, E.state.data.hydro && E.state.data.hydro.features.length + "");
  m.lookAt(8, 48, 3, false); await W(300);
  T.check("zoomed in further: a tile of the finer rivers loads", await until(() => Object.keys(E.state.data).some(k => k.startsWith("hydro:"))), "ppd " + m.pxPerDeg());
  // 3. drainage basins: the Danube's, and land draining to the Atlantic
  $("lcClose").click(); await W(200);
  await start(["basins"]);
  T.check("the basins load", await until(() => E.state.data.basins));
  const tapLL = async ll => { m.lookAt(ll[0], ll[1], 40, false); await W(500); const p = T.screenOf(ll); T.tap(p[0], p[1]); await W(400); return T.card(); };
  T.eq("a tap in Hungary: the Danube basin", await tapLL([19.5, 47]), "Danube basin");
  T.check("it drains to the Atlantic (by the Black Sea)", /Atlantic/.test($("lcMain").textContent) || /Atlantic/.test($("lcSub").textContent), $("lcSub").textContent);
  T.eq("a tap in the Amazon", await tapLL([-62, -4]), "Amazon basin");
  T.check("the card carries HydroSHEDS' statement", /World Wildlife Fund/.test($("learnCard").textContent));
  T.check("and links to the terms of use", !!$("learnCard").querySelector('a[href="terms.html"]'));
  T.check("the terms page is served", (await fetch("terms.html")).ok);
});
