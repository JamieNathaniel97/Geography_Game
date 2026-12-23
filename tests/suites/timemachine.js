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
  // the card while time runs: closed it stays closed, folded it stays folded, and Pause is never under it
  const over = () => { const a = $("lcWrap").getBoundingClientRect(), b = $("tmBar").getBoundingClientRect(); return a.bottom > b.top + 1; };
  const tapAt = async ll => { m.lookAt(ll[0], ll[1], 40, false); await W(500); const q = T.screenOf(ll); T.tap(q[0], q[1]); await W(300); };
  const yearsOn = async n => { const y = TM().year; return T.until(() => TM().year >= y + n, 15000); };
  await TM().setYear(1000); await tapAt([32, 39.5]);
  T.eq("a card opens in 1000", T.card(), "Byzantine Empire");
  T.check("the open card is above the bar", !over());
  $("tmPlay").click(); await yearsOn(8);
  T.check("the card stays open and up to date while time runs", !$("learnCard").hidden && /Area in 10[0-9][0-9]/i.test($("lcMain").textContent));
  $("lcFold").click(); await yearsOn(8);
  T.check("folded, it stays folded while time runs", $("lcWrap").classList.contains("folded") && !$("learnCard").hidden && $("lcMain").offsetHeight === 0);
  $("lcFold").click(); await yearsOn(4);
  T.check("opened again, it stays open", !$("lcWrap").classList.contains("folded") && $("lcMain").offsetHeight > 0);
  $("lcClose").click(); await yearsOn(20);
  T.check("closed, it stays closed while time runs", TM().playing && $("learnCard").hidden);
  $("tmPlay").click();
  T.check("Pause stops it", !TM().playing);
  // the borders move between years: part-way, the empire drawn is between its two shapes; at the end, exactly the new one
  const clock = performance.now.bind(performance), inked = () => { const c = TM().layer, d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i] > 128) n++; return n; };
  const at = async (from, to, f) => { // the picture a fraction f of the way from one year's borders to the other's
    await TM().setYear(from); await W(150); const t = clock(); performance.now = () => t; await TM().setYear(to, false, true);
    performance.now = () => t + 700 * f; m.requestDraw(); await W(250); const n = inked(); performance.now = clock; await W(1000); return n; };
  TM().follow("Mongol Empire"); await T.until(() => TM().playing, 8000); TM().play(false);
  m.lookAt(85, 45, 130, false); await W(400);
  const still = async y => { await TM().setYear(y); await W(200); return inked(); };
  const a0 = await still(1219), a1 = await still(1220), b0 = await still(1292), b1 = await still(1294);
  const grow = [await at(1219, 1220, 0.3), await at(1219, 1220, 0.7)];
  T.check("a growing empire's land fills in step by step", a0 < grow[0] && grow[0] < grow[1] && grow[1] <= a1 * 1.01, [a0, ...grow, a1].join(" < "));
  await TM().setYear(1219); await TM().setYear(1220, false, true); T.check("it's moving", TM().moving > 0); await W(1300);
  T.check("then it stops, at exactly the new shape", TM().moving === 0 && Math.abs(inked() - a1) <= a1 * 0.002, `${inked()} / ${a1}`);
  T.check("dragging the slider doesn't animate", (await TM().setYear(1279), TM().moving === 0));
  // following one empire: only it, from its birth to its end, then Replay or everything back
  const F = TM().following, only = () => TM().rows.every(q => F.pols.has(q.p));
  T.check("only the followed empire is on the map", F.name === "Mongol Empire" && TM().rows.length > 0 && only());
  T.check("it starts and ends with the empire", F.from === 1206 && F.to >= 1368);
  TM().play(false); await TM().setYear(F.to - 1); T.check("still there near its end", TM().rows.length > 0);
  $("tmPlay").click();
  T.check("time stops at its end, with nothing left", await T.until(() => !TM().playing && TM().rows.length === 0 && TM().moving === 0, 8000) && TM().year === F.to + 1);
  T.check("Replay and Show all empires are offered", !$("tmReplay").hidden && !$("tmAll").hidden && /Show all/.test($("tmAll").textContent));
  $("tmReplay").click(); await W(700);
  T.check("Replay starts from its birth", TM().playing && TM().year >= F.from && TM().year < F.from + 60 && only());
  $("tmAll").click(); await W(500);
  T.check("All empires brings the others back at the same year", !TM().following && TM().rows.length > 50 && TM().year >= 1206 && TM().year < 1300);
  TM().play(false);
  // the list and its search (accents and capitals don't matter), and the card's button
  $("tmFollow").click(); await W(200);
  const picks = () => [...$("tmList").querySelectorAll("button b")].map(b => b.textContent);
  T.check("the list has the featured empires", picks().length > 35 && picks().includes("Inca Empire") && !picks().includes("Kingdom of Benin"), picks().length);
  const search = async q => { $("tmSearch").value = q; $("tmSearch").dispatchEvent(new Event("input")); await W(100); return picks(); };
  T.check("the search finds any state", (await search("BURGUND")).length > 0 && (await search("roman emp"))[0] === "Roman Empire");
  T.check("a name that isn't there says so", (await search("zzzz")).length === 0 && /No state/.test($("tmList").textContent));
  await search("inca"); [...$("tmList").querySelectorAll("button")].find(b => /Inca Empire/.test(b.textContent)).click();
  T.check("choosing one follows it", await T.until(() => TM().following && TM().following.name === "Inca Empire" && TM().playing, 8000) && $("tmPicker").hidden);
  TM().play(false); $("tmAll").click(); await W(400);
  await TM().setYear(1900); await tapAt([78, 22]);
  const offers = [...$("lcFollow").children].map(b => b.textContent);
  T.check("India's card in 1900 offers the British Empire and the Raj", offers.includes("Follow British Empire") && offers.includes("Follow British Raj"), offers.join(", "));
  $("lcFollow").children[1].click();
  T.check("the card's button follows it", await T.until(() => TM().following && TM().following.name === "British Raj" && TM().playing, 8000) && TM().rows.every(q => TM().index.polities[q.p].n === "British Raj"));
  // leaving
  $("tmExit").click(); await W(500);
  T.check("Back ends it (no bar, no back button, no overlay)", !TM().active() && $("tmBar").hidden && $("tmExit").hidden && !m.overlay);
});
