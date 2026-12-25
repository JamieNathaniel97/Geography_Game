// The time machine (Empires_and_wars.md, T1; js/timemachine.js): opens from Learn › History; every era's file
// loads and has states; Rome in AD 117 is the Roman Empire under a tap; ‹ › move to the next change; a typed year
// ("44 BC") is read; the shapes are rebuilt from the shared arcs; Leave ends it (no bar, no overlay).
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main, TM = () => GG.TimeMachine;
  $("menuBtn").click(); await W(300);
  $("setupTabs").querySelector('[data-v="learn"]').click(); await W(150); $("learnTiles").querySelector('[data-v="history"]').click(); await W(300);
  // its page comes first: all empires (from a year), just one, or several
  const which = async v => { $("tmWhich").querySelector(`[data-v="${v}"]`).click(); await W(150); };
  const picks = () => [...$("tmList").querySelectorAll("button b")].map(b => b.textContent);
  const tick = async n => { [...$("tmList").querySelectorAll(".tmpick")].find(b => b.dataset.name === n).click(); await W(120); };
  T.check("a page comes before the map", !$("setup").hidden && !$("tmPanel").hidden && !TM().active() && $("learnTitle").textContent === "History");
  T.check("…on All empires, from 1914", $("tmWhich").querySelector(".on").dataset.v === "all" && $("tmYears").querySelector(".on").dataset.v === "1914" && $("tmFind").hidden && $("tmStart").offsetHeight > 0);
  await which("one");
  T.check("Just one: a list to tap, no Start", await T.until(() => picks().length > 35, 8000) && $("tmFrom").hidden && $("tmStart").hidden && !$("tmList").querySelector("[aria-pressed]"));
  await which("some");
  T.check("Several: nothing to show until one is ticked", $("tmStart").disabled && !$("tmStart").hidden && $("tmChosen").hidden);
  await tick("Roman Empire"); await tick("Han dynasty");
  T.check("two ticked", $("tmStart").textContent === "Show 2 empires" && $("tmChosen").children.length === 2 && $("tmList").querySelectorAll('[aria-pressed="true"]').length === 2);
  await tick("Roman Empire"); $("tmChosen").firstElementChild.click(); await W(120);
  T.check("ticked again, or tapped at the top, they come off", $("tmStart").disabled && !$("tmList").querySelector('[aria-pressed="true"]'));
  for (const n of picks().slice(0, 9)) await tick(n);
  T.check("eight at most", $("tmChosen").children.length === 8 && /most at once/.test($("tmWhichHint").textContent));
  while ($("tmChosen").children.length) $("tmChosen").firstElementChild.click();
  await which("all");
  $("tmFromYear").value = "44 BC"; $("tmFromYear").dispatchEvent(new Event("input")); await W(100);
  T.check("a typed year unticks the ready ones", !$("tmYears").querySelector(".on"));
  $("tmYears").querySelector('[data-v="1914"]').click(); $("tmStart").click();
  T.check("the time machine opens", await T.until(() => TM().active() && !$("tmBar").hidden && TM().rows.length > 0, 15000));
  T.check("its overlay is on the map", !!m.overlay);
  await T.until(() => $("mapwrap").offsetWidth > 0 && $("viewBtn").offsetWidth > 0, 3000);
  T.check("no Borders or Disputed buttons over it (Terrain and the globe stay)", !$("bordersBtn").offsetWidth && !$("dspBtn").offsetWidth && $("terrainBtn").offsetWidth > 0 && $("viewBtn").offsetWidth > 0);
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
  T.check("…More facts, and Follow in the menu button's colour", !$("lcMoreBtn").hidden && [...$("lcFollow").children].some(b => /^Follow/.test(b.textContent) && getComputedStyle(b).backgroundColor === getComputedStyle($("menuBtn")).backgroundColor));
  const plain = TM().rows.filter(q => !GG.TimeMachine.featured(q.p)).sort((a, b) => b.a - a.a)[0], at0 = plain && d3.geoCentroid(plain.g);
  if (plain && TM().rowAt(at0) === plain) {
    m.lookAt(at0[0], at0[1], 30, false); await W(600); const q = m.projection()(at0); T.tap(q[0], q[1]); await W(400);
    T.check("a state with no facts of its own has no More facts", !$("learnCard").hidden && $("lcMoreBtn").hidden && $("lcLess").hidden && !$("lcMore").textContent, T.card());
  }
  $("lcClose").click();
  // the coasts (tools/coast.py): held land runs all the way to the sea as drawn, at every zoom, on the headlands and islands
  // too; land nobody held stays empty, and no state's shape crosses a strait
  const holder = ll => { const q = TM().rowAt(ll); return q ? idx.polities[q.p].n : null; };
  const PLACES = [
    [117, [[24.27, 40.2, "Mount Athos"], [23.45, 39.97, "Kassandra"], [22.48, 36.45, "Cape Matapan"], [19.85, 39.6, "Corfu"], [16.65, 43.32, "Brač"], [26.2, 35.2, "Crete's east end"],
      [15.6, 38.25, "Messina"], [18.35, 39.82, "Italy's heel"], [15.67, 37.95, "Italy's toe"], [-5.6, 50.1, "Land's End"], [25.4, 36.4, "Santorini"], [13.9, 40.73, "Ischia"], [14.24, 40.55, "Capri"]], n => n === "Roman Empire"],
    [1300, [[-5.65, 50.08, "Land's End"], [1.4, 51.35, "Kent"]], n => /Kingdom of England/.test(n)],
    [1914, [[8.2, 40.6, "Sardinia's west"], [12.45, 37.8, "Marsala"]], n => n === "Kingdom of Italy"],
    [1914, [[-82.5, 41.4, "Lake Erie's south shore"], [-87.3, 41.7, "Chicago"], [-81.1, 25.2, "Florida's tip"], [-70.0, 41.7, "Cape Cod"]], n => /United States/.test(n)],
    [1700, [[19.85, 39.6, "Corfu"]], n => n === "Republic of Venice"],
    [1700, [[12.6, 56.03, "Helsingør (Sweden's rough coast poked over the strait)"], [11, 57.27, "Læsø"]], n => n === "Denmark-Norway"],
    // (and what must stay empty, or another's)
    [117, [[-8, 53, "Ireland"], [18.5, 57.5, "Gotland"], [10, 56, "Jutland"]], n => n === null],
    [1700, [[14.4, 35.88, "Malta (its Knights aren't in the data)"]], n => n === null],
    [1300, [[1.75, 50.9, "Calais, across the strait from Kent"]], n => !/Kingdom of England/.test(n)],
  ];
  for (const [y, list, ok] of PLACES) {
    await TM().setYear(y);
    const off = list.filter(([lon, lat]) => !ok(holder([lon, lat])));
    T.check(`${y}: ${list.map(q => q[2]).join(", ")}: held as they should be`, !off.length, off.map(([a, c, n]) => `${n}: ${holder([a, c])}`).join("; "));
  }
  // how much of the land on screen has no state on it (%), where all of it was held
  const bare = async (y, lon, lat, span) => {
    await TM().setYear(y); m.lookAt(lon, lat, span, false); await W(300); await T.until(() => !m.tierOn || m.tierReady(), 4000); await W(900);
    const read = c => c.getContext("2d").getImageData(0, 0, c.width, c.height).data, a = read(TM().mask), b = read(TM().layer);
    let land = 0, none = 0; for (let i = 3; i < a.length; i += 4) if (a[i] > 250) { land++; if (b[i] < 200) none++; }
    return land > 2000 ? 100 * none / land : 100;
  };
  for (const mode of ["flat", "globe"]) {
    m.setMode(mode); await W(500);
    for (const [name, ...v] of [["Italy and Greece", 117, 18, 39.5, 9], ["Crete", 117, 24.9, 35.2, 3], ["southern Britain", 1914, -2, 52, 8], ["the Great Lakes", 1914, -84, 44, 12], ["Japan", 1914, 134, 34, 7], ["the bay of Naples", 117, 14.3, 40.7, 0.9]]) {
      const x = await bare(...v);
      T.check(`${mode}: the states reach the sea round ${name}, ${v[0]}`, x < 0.5, x.toFixed(2) + "% of the land is bare");
    }
  }
  // a tap on the sea is a tap on the sea, though the shapes run on past the coast
  m.setMode("flat"); await TM().setYear(117); m.lookAt(12.2, 41.6, 2, false); await W(900);
  { const s = T.screenOf([12.15, 41.6]), l = T.screenOf([12.5, 41.75]);
    const land = p => TM().mask.getContext("2d").getImageData(Math.round(p[0] * m.dpr), Math.round(p[1] * m.dpr), 1, 1).data[3] > 127;
    T.check("(the map there is drawn: sea, then land)", await T.until(() => land(l) && !land(s), 8000), JSON.stringify({ sea: s, land: l, size: [m.w, m.h] }));
    T.tap(s[0], s[1]); await W(300); T.check("a tap on the sea just off Rome opens no card", $("learnCard").hidden, T.card());
    T.tap(l[0], l[1]); await W(300); T.eq("a tap on the land beside it does", T.card(), "Roman Empire"); $("lcClose").click(); }
  // near the date line the flat map shows two copies of the world: a tap on either finds its states
  await TM().setYear(1914); m.lookAt(-170, 40, 110, false); await W(900);
  { const two = await T.until(() => m.landNow && m.landNow.copies.size === 2, 5000), got = [];
    for (const [ll, want] of [[[138.5, 36.3], /Japan/], [[160, 56], /Russian/], [[-152, 65], /United States/], [[-120.5, 44], /United States/]]) {
      const q = T.screenOf(ll); 
      T.tap(q[0], q[1]); await W(200); if (!want.test(T.card())) got.push(`${want}: ${T.card()}`); if (!$("learnCard").hidden) $("lcClose").click(); }
    T.check("both copies of the world by the date line take taps", two && !got.length, `${two ? "" : "one copy; "}${got.join("; ")}`); }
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
  // an empire's own name in Arabic script doesn't turn its years round: the first year is left of the last on screen
  const yearsAt = () => { const n = $("lcSub").firstChild; return [...n.data.matchAll(/\d+/g)].map(q => { const r = document.createRange(); r.setStart(n, q.index); r.setEnd(n, q.index + q[0].length); return [q[0], r.getBoundingClientRect().left]; }); };
  for (const [name, y, ll] of [["Ottoman Empire", 1600, [29.06, 40.18]], ["Mughal Empire", 1690, [77.2, 28.6]], ["Umayyad Caliphate", 720, [36.5, 33.5]], ["Abbasid Caliphate", 800, [44.4, 33.3]],
    ["Great Seljuk Empire", 1080, [51.7, 32.65]], ["Timurid Empire", 1400, [66.97, 39.65]], ["Safavid Dynasty", 1600, [51.7, 32.65]]]) {
    await TM().setYear(y); await tapAt(ll); const at = yearsAt();
    T.check(`${name}'s card: its years in order`, T.card() === name && at.length === 2 && at[0][1] < at[1][1], `${T.card()}: ${at.map(q => q[0] + " at " + Math.round(q[1])).join(", ")}`);
  }
  await TM().setYear(1000); await tapAt([32, 39.5]);
  T.check("the open card is above the bar", !over());
  T.check("paused, the state whose card is open is outlined", await T.until(() => TM().marked, 3000));
  $("tmPlay").click(); { let n = 0, on = 0; const y0 = TM().year; while (TM().year < y0 + 12 && n < 400) { await W(25); n++; if (TM().marked) on++; }
    T.check("while time runs it isn't, not even for a moment (it flashed)", on === 0 && n > 5, `${on} of ${n} looks`); }
  T.check("the card stays open and up to date while time runs", !$("learnCard").hidden && /Area in 10[0-9][0-9]/i.test($("lcMain").textContent));
  $("lcFold").click(); await yearsOn(8);
  T.check("folded, it stays folded while time runs", $("lcWrap").classList.contains("folded") && !$("learnCard").hidden && $("lcMain").offsetHeight === 0);
  $("lcFold").click(); await yearsOn(4);
  T.check("opened again, it stays open", !$("lcWrap").classList.contains("folded") && $("lcMain").offsetHeight > 0);
  $("lcClose").click(); await yearsOn(20);
  T.check("closed, it stays closed while time runs", TM().playing && $("learnCard").hidden);
  $("tmPlay").click();
  T.check("Pause stops it", !TM().playing);
  await TM().follow("British Empire"); TM().play(false); await TM().setYear(1800); await tapAt([-1.5, 52.5]); await W(300);
  T.check("one empire alone isn't outlined, with its card open", !$("learnCard").hidden && TM().rows.length > 0 && !TM().marked, T.card());
  $("lcClose").click(); await TM().unfollow(); await W(300);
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
  // Play's pace: a quiet year as long as the speed gives it, a busy one longer; following, only its own changes count
  T.check("how much changes each year is in", await T.until(() => TM().ready, 8000));
  m.setMode("flat"); m.world(false); await W(500);
  const all1294 = TM().dwell(1294), quiet = TM().dwell(1301);
  T.check("the whole map: the year the Mongol Empire splits up lasts, a quiet one doesn't", all1294 > 0.5 && Math.abs(quiet - 1 / 25) < 0.01, `${all1294.toFixed(2)} s, ${quiet.toFixed(3)} s`);
  m.lookAt(-70, -15, 40, false); await W(500);
  T.check("…but not with only South America in view", TM().dwell(1294) < 0.1, TM().dwell(1294).toFixed(2));
  await TM().follow("Inca Empire"); TM().play(false); await W(900);
  T.check("following the Incas, the Mongols don't count, and 1540 does", TM().hold(1294) === 0 && TM().dwell(1540) > 0.7, `${TM().hold(1294)}, ${TM().dwell(1540).toFixed(2)}`);
  await TM().follow("Mongol Empire"); TM().play(false); await W(900);
  T.check("following the Mongols, 1294 lasts longer still", TM().dwell(1294) > all1294 && TM().dwell(1294) <= 2.4, TM().dwell(1294).toFixed(2));
  { const slow = TM().dwell(1294); TM().speed = 10; const fast = TM().dwell(1294), run = TM().dwell(1301); TM().speed = 1;
    T.check("10×: quiet years ten times quicker, busy ones about three", Math.abs(run - 1 / 250) < 0.002 && fast > slow / 4 && fast < slow / 2.5, `${slow.toFixed(2)} s, ${fast.toFixed(2)} s`); }
  await TM().setYear(1293); { const t = performance.now(), need = TM().dwell(1294) * 1000; TM().play(true);
    await T.until(() => TM().year > 1294, 9000); const took = performance.now() - t; TM().play(false);
    T.check("Play does stay on it that long", took > need * 0.9 && took < need + 1500, `${Math.round(took)} ms of ${Math.round(need)}`); }
  await TM().unfollow(); await W(300);
  // several at once: only they are on the map, each in its own colour, with a key
  await TM().follow("Roman Empire", "Han dynasty", "Inca Empire"); TM().play(false);
  { const F3 = TM().following; await TM().setYear(100); await W(300);
    const keys = [...$("tmKey").children], on = keys.map(b => !b.classList.contains("off"));
    T.check("three empires: only they are on the map", F3.parts.length === 3 && TM().rows.length >= 2 && TM().rows.every(q => F3.pols.has(q.p)));
    T.check("the key names them, the Incas faint in AD 100", !$("tmKey").hidden && keys.map(b => b.textContent).join() === "Roman Empire,Han dynasty,Inca Empire" && on.join() === "true,true,false", on.join());
    T.check("the bar says how many are there", /2 of 3 on the map/.test($("tmEra").textContent), $("tmEra").textContent);
    T.check("each has its own colour", new Set(F3.parts.map(q => q.col)).size === 3 && new Set(TM().rows.map(q => F3.cols.get(q.p))).size === 2);
    keys[1].click(); await W(300); T.eq("a tap on the key opens that one's card", T.card(), "Han Dynasty"); $("lcClose").click();
    T.check("it runs from the first's birth to the last's end", F3.from === -500 && F3.to >= 1532);
    const gap = F3.empty.find(([a, b]) => a < 1000 && b > 1000);
    T.check("the centuries with none of them go by in a second or so", !!gap && (gap[1] - gap[0]) * TM().dwell(1000) < 1.5, JSON.stringify(F3.empty));
    $("tmFollow").click(); await W(200);
    T.check("Change opens the chooser on them", !$("tmPicker").hidden && $("tmPicker").contains($("tmPanel")) && $("tmChosen").children.length === 3 && $("tmStart").textContent === "Show 3 empires");
    { const l = $("tmList").getBoundingClientRect(), g = $("tmStart").getBoundingClientRect(), mw = $("mapwrap").getBoundingClientRect(); T.check("…with room for its list, inside the map", l.height > 90 && l.bottom <= g.top + 1 && g.bottom <= mw.bottom, `${Math.round(l.height)} px`); }
    $("tmChosen").children[2].click(); await W(100); $("tmStart").click();
    T.check("one taken off: two are followed", await T.until(() => TM().following && TM().following.parts.length === 2 && TM().playing, 8000) && $("tmPicker").hidden);
    TM().play(false); $("tmFollow").click(); await W(200); await which("all"); $("tmYears").querySelector('[data-v="800"]').click(); $("tmStart").click(); await W(600);
    T.check("All empires from the chooser: everything, in the year picked", !TM().following && TM().year === 800 && TM().rows.length > 30 && $("tmKey").hidden && $("tmPicker").hidden); }
  // names keep still: the British Empire's is on Britain, with others on its lands elsewhere, and a border that changes
  // doesn't move a name off a spot its state still holds
  { const named = (re, c) => TM().names.filter(q => q.on && re.test(q.text) && (!c || q.cont === c)), spotOf = q => q.next || q.ll;
    const near = (q, ll) => q && d3.geoDistance(spotOf(q), ll) < 0.06;
    m.setMode("flat"); m.lookAt(40, 30, 150, false); await TM().setYear(1914); await W(1500);
    T.check("1914: the British Empire is named on Britain", near(named(/^British Empire$/)[0], [-1.8, 52.8]));
    T.check("…and in Asia and Africa", named(/^British/, "AS").length > 0 && named(/^British/, "AF").length > 0, TM().names.filter(q => q.on).map(q => q.text).join(", "));
    T.check("the names have faded in, and the map is still again", await T.until(() => TM().names.filter(q => q.on).every(q => q.a === 1 && !q.from), 4000));
    m.lookAt(-75, 0, 120, false); await TM().setYear(1750); await W(1000);
    T.check("1750: the Spanish Empire has its name in the Americas too", named(/^Spanish Empire$/).some(q => /A$/.test(q.cont)));
    m.lookAt(15, 48, 50, false); await TM().setYear(1000); await W(600);
    let was = new Map(), moved = 0, off = 0, n = 0; const who = {};
    for (const y of idx.changes.filter(v => v > 1000 && v <= 1400)) {
      await TM().setYear(y); await W(60);
      const cur = new Map(TM().names.filter(q => q.on).map(q => [q, spotOf(q)]));
      for (const [q, ll] of cur) { n++; if (was.has(q) && d3.geoDistance(was.get(q), ll) > 0.005) { moved++; who[q.text] = (who[q.text] || 0) + 1; } if (!TM().rowsAt(ll).some(r => r.p === q.p)) off++; }
      was = cur;
    }
    T.check("1000 to 1400: hardly a name moves", n > 500 && moved < n * 0.02, `${moved} moves in ${n} names shown: ${Object.entries(who).map(e => e.join(" ")).join(", ")}`);
    T.check("…and each is on its own state's land", off === 0, `${off} off it`); }
  // the list and its search (accents and capitals don't matter), and the card's button
  $("tmFollow").click(); await W(200);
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
  [...$("lcFollow").children].find(b => b.textContent === "Follow British Raj").click(); // (by name: the empire's story has a button here too)
  T.check("the card's button follows it", await T.until(() => TM().following && TM().following.name === "British Raj" && TM().playing, 8000) && TM().rows.every(q => TM().index.polities[q.p].n === "British Raj"));
  // leaving
  $("tmExit").click(); await W(500);
  T.check("Back ends it (no bar, no back button, no overlay)", !TM().active() && $("tmBar").hidden && $("tmExit").hidden && !m.overlay);
  T.check("…at the page it was opened from, as it was left", !$("setup").hidden && !$("tmPanel").hidden && $("pgLearn").contains($("tmPanel")) && $("tmPanel").offsetHeight > 0 && $("tmWhich").querySelector(".on").dataset.v === "all" && $("tmYears").querySelector(".on").dataset.v === "1914");
  await which("one"); [...$("tmList").querySelectorAll(".tmpick")].find(b => b.dataset.name === "Mongol Empire").click();
  T.check("Just one, from the menu: straight to its birth, playing", await T.until(() => TM().active() && TM().following && TM().playing, 10000) && $("setup").hidden && TM().following.name === "Mongol Empire" && TM().year < 1260);
  T.check("…and no other state was on the map first", TM().rows.every(q => TM().following.pols.has(q.p)));
  // the phone's back button: the map, its page, Learn's tiles
  document.body.dispatchEvent(new PointerEvent("pointerdown", { bubbles: true })); await W(100);
  GG.testBack(); await W(500); T.check("the phone's back button: its page", !TM().active() && !$("setup").hidden && !$("tmPanel").hidden);
  GG.testBack(); await W(300); T.check("again: Learn's tiles", $("tmPanel").hidden && $("learnTiles").offsetHeight > 0);
  await T.start("explore", "world", "flat", "world"); await W(400);
  T.check("the Borders button is back in Learning mode", $("bordersBtn").offsetWidth > 0);
});
