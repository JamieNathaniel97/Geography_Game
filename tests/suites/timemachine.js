// The time machine (Empires_and_wars.md, T1; js/timemachine.js): opens from More games › History; every era's file
// loads and has states; Rome in AD 117 is the Roman Empire under a tap; ‹ › move to the next change; a typed year
// ("44 BC") is read; the shapes are rebuilt from the shared arcs; Leave ends it (no bar, no overlay).
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main, TM = () => GG.TimeMachine;
  $("menuBtn").click(); await W(300);
  $("moreBtn").click(); await W(300);
  $("tmOpen").click();
  T.check("the time machine opens", await T.until(() => TM().active() && !$("tmBar").hidden && TM().rows.length > 0, 15000));
  T.check("its overlay is on the map", !!m.overlay);
  T.check("the credit shows", !$("tmCredit").hidden);
  { const b = $("tmExit").getBoundingClientRect(), mw = $("mapwrap").getBoundingClientRect();
    T.check("its back button shows at the top left", !$("tmExit").hidden && b.left - mw.left < 30 && b.top - mw.top < 30); }
  T.eq("it starts in 1914", TM().year, 1914);
  // every era loads, with states in it
  const idx = await (await fetch("data/history/index.json")).json();
  let eras = 0; const empty = [];
  for (const e of idx.eras) { await TM().setYear(e.from); if (TM().rows.length) eras++; else empty.push(e.from); }
  T.check(`every era has states (${eras}/${idx.eras.length})`, eras === idx.eras.length, empty.join(", "));
  T.metric("time machine polities", idx.polities.length);
  // the shapes are rebuilt from the shared border arcs (data/history/arcs.json): every ring closed, every point a number
  await TM().setYear(1914);
  const bad = TM().rows.filter(r => !r.g.coordinates.every(poly => poly.every(ring => ring.length >= 4 &&
    ring[0][0] === ring[ring.length - 1][0] && ring[0][1] === ring[ring.length - 1][1] && ring.every(pt => isFinite(pt[0]) && isFinite(pt[1])))));
  T.check("1914's shapes are rebuilt from the shared arcs (closed rings)", TM().rows.length > 50 && !bad.length, bad.length + " bad");
  // Rome in AD 117
  await TM().setYear(117);
  const r = TM().rowAt([12.5, 41.9]);
  T.eq("Rome in AD 117 is in the Roman Empire", r && idx.polities[r.p].n, "Roman Empire");
  m.setMode("flat"); await W(500);
  m.lookAt(12.5, 41.9, 30, false); await W(600);
  const p = m.projection()([12.5, 41.9]); T.tap(p[0], p[1]); await W(400);
  T.eq("a tap on Rome in AD 117 opens the Roman Empire's card", T.card(), "Roman Empire");
  T.check("the card has the featured empire's facts (capital Rome, how it rose)", /Rome/.test($("lcMain").textContent) && /How it rose/.test($("lcMore").textContent));
  // ‹ › move to the next and previous change
  await TM().setYear(1914);
  $("tmNext").click(); await W(600);
  const after = TM().year;
  T.check("› moves to a later year where the map changes", after > 1914 && idx.changes.includes(after), String(after));
  $("tmPrev").click(); await W(600);
  T.check("‹ moves back", TM().year < after, String(TM().year));
  // typing a year
  $("tmYear").click(); await W(100);
  $("tmYearInput").value = "44 BC";
  $("tmYearInput").dispatchEvent(new KeyboardEvent("keydown", { key: "Enter" })); await W(800);
  T.eq('"44 BC" is read as -44', TM().year, -44);
  // the slider's scale goes both ways
  T.check("the slider's scale goes both ways", [-3000, -44, 117, 1066, 1648, 1914, 2024].every(y => Math.abs(TM().yearOf(TM().valueOf(y)) - y) <= 3));
  // leaving
  $("tmExit").click(); await W(500);
  T.check("Back ends it (no bar, no back button, no overlay)", !TM().active() && $("tmBar").hidden && $("tmExit").hidden && !m.overlay);
});
