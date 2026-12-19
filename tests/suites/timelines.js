// The timelines (js/timelines.js, data/timelines/; Timelines.md): every file is sound (its stops in order and inside
// its years, each part on its map, each holder and marker known), and each timeline on a country's own map works: its
// bar shows, every stop draws (quickly) and says its year, parts not yet formed can't be tapped, ‹ › and Play move.
// The US statehood timeline's and Russia's wording are checked word for word (they were ported from the old code).
T.run(async () => {
  await T.ready();
  const { $ } = T, TL = GG.Timelines;
  const items = await TL.index();
  T.check("the index lists the timelines and stories", items.length >= 4, items.length);
  T.metric("timelines: how many", items.length);
  const regs = Object.fromEntries(GG.debug.datasets());
  const MARKS = new Set(["battle", "capital", "city", "whiteflag", "radiation", "treaty", "crown", "ship", "label", "flag", "star", "wall"]);
  const world = new Set(GG.debug.geo.countries.map(c => c.iso));
  const empires = new Set((await fetch("data/empires.json").then(r => r.json())).map(e => e.id));
  let kb = 0;
  for (const it of items) {
    let t;
    try { t = await TL.load(it.id); } catch (e) { T.check(`${it.id}: loads`, false, e.message); continue; }
    kb += it.kb;
    const ys = t.stops.map(s => s.y);
    const bad = [];
    if (!ys.every((y, i) => !i || y >= ys[i - 1])) bad.push("stops out of order");
    if (!ys.every(y => y >= t.min && y <= t.max)) bad.push("a stop outside its years");
    if (!t.stops.every(s => typeof s.t === "string" && s.t.length && s.t.length <= 200)) bad.push("a stop with no caption, or a caption over 200 letters");
    if (it.kind !== "story" && !regs[t.map]) bad.push(`no map ${t.map}`);
    if (t.kind === "parts") {
      const geo = await GG.debug.preload(t.map);
      const missing = Object.keys(t.parts).filter(id => !geo.byIso[id]);
      if (missing.length) bad.push("no parts " + missing.join(", "));
      Object.entries(t.parts).forEach(([id, ch]) => ch.forEach(([, u]) => {
        if (u && u !== "@" && u !== "#sea" && !(t.units || {})[u.replace(/^~/, "")]) bad.push(`${id}: no unit ${u}`);
      }));
    } else {
      const H = t.holders || {};
      (t.pieces ? t.pieces.features : []).forEach(f => f.properties.held.forEach(h => { if (h[2] !== undefined && !H[h[2]]) bad.push(`${f.id}: no holder ${h[2]}`); }));
      (t.pol || []).forEach(p => { if (!H[p[1]]) bad.push(`polity ${p[0]}: no holder ${p[1]}`); });
      t.stops.forEach(s => (s.m || []).forEach(m => { if (!MARKS.has(m[0])) bad.push(`${s.y}: marker ${m[0]}`); if (m[0] !== "label" && m[0] !== "flag" && (Math.abs(m[1]) > 180 || Math.abs(m[2]) > 90)) bad.push(`${s.y}: marker off the map`); }));
      t.stops.forEach(s => { if (s.v && (s.v.length !== 3 || !(s.v[2] > 0))) bad.push(`${s.y}: a bad view`); });
    }
    const unknown = (t.subjects || []).filter(x => !world.has(x) && !empires.has(x) && !/^[a-z0-9-]+$/.test(x));
    if (unknown.length) bad.push("unknown subjects " + unknown.join(", "));
    T.check(`${it.id}: a sound file (${it.kind}, ${t.stops.length} stops, ${it.kb} KB)`, !bad.length, bad.slice(0, 5).join("; "));
  }
  T.info(`timelines and stories: ${items.length}, ${kb} KB in all`);

  // ---------- each timeline on its map ----------
  for (const it of items.filter(i => i.kind !== "story")) {
    const t = await TL.load(it.id);
    await T.start("explore", regs[it.map], "flat", it.map);
    await T.until(() => !$("timeline").hidden && TL.bar.on, 8000);
    if (!T.check(`${it.id}: its bar shows on its map`, !$("timeline").hidden && TL.bar.data && TL.bar.data.id === it.id)) continue;
    const years = TL.bar.stepYears();
    let said = 0, worst = 0, worstY = years[0];
    for (const y of years) {
      TL.bar.setYear(y);
      const a = performance.now(); GG.debug.main.draw(); const ms = performance.now() - a;
      if (ms > worst) { worst = ms; worstY = y; }
      if ($("tlLabel").textContent.includes(t.kind === "land" && y >= t.max ? "Today" : String(y))) said++;
    }
    // the slowest stop timed again, best of 3 (one slow frame can be the machine, not the map: the quick set runs three
    // pages at a time, and Russia's slowest stop took 38 ms alone but up to 119 ms beside two other pages)
    TL.bar.setYear(worstY);
    for (let k = 0; k < 3; k++) { const a = performance.now(); GG.debug.main.draw(); worst = Math.min(worst, performance.now() - a); }
    T.check(`${it.id}: each of its ${years.length} stops draws and says its year`, said === years.length, `${said} of ${years.length}`);
    T.check(`${it.id}: no stop takes 50 ms to draw`, worst < 50, `${worst.toFixed(1)} ms at ${worstY}, best of 3`);
    if (t.parts) { // (a parts timeline, or a land timeline with its parts forming too: Mexico's)
      const geo = GG.debug.geo;
      TL.bar.setYear(t.min);
      const notYet = geo.countries.filter(c => TL.bar.hides(c));
      T.check(`${it.id}: at ${t.min} the parts not formed yet can't be tapped`, notYet.length > 0 && notYet.every(c => !GG.debug.main.opts.isOpen(c)), notYet.length);
      TL.bar.setYear(t.max);
      T.check(`${it.id}: at ${t.max} every part is open again`, geo.countries.every(c => !TL.bar.hides(c)));
    }
    // ‹ › and Play
    TL.bar.setYear(t.min);
    $("tlNext").click(); await T.W(150);
    const y1 = +$("tlRange").value;
    $("tlPrev").click(); await T.W(150);
    T.check(`${it.id}: › and ‹ step to the next and back`, y1 > t.min && +$("tlRange").value === t.min, `${y1}, ${$("tlRange").value}`);
    $("tlPlay").click(); await T.W((t.speed || 700) * 2 + 400);
    const played = +$("tlRange").value;
    $("tlPlay").click(); await T.W(150);
    T.check(`${it.id}: Play moves on and pauses`, played > y1 && $("tlPlay").textContent === "▶", `${played}`);
    TL.bar.setYear(t.max);
  }

  // ---------- word for word: the US statehood timeline and Russia's ----------
  const label = async (d, y) => { await T.start("explore", regs[d], "flat", d); await T.until(() => TL.bar.on, 8000); TL.bar.setYear(y); return $("tlLabel").textContent; };
  T.eq("US 1787", await label("us", 1787), "1787 3 states · Delaware, Pennsylvania, New Jersey joined");
  TL.bar.setYear(1959); T.eq("US 1959", $("tlLabel").textContent, "1959 All 50 states · Alaska, Hawaii joined");
  T.eq("US arrows", $("tlPrev").getAttribute("aria-label"), "Previous state to join");
  T.eq("Russia today", await label("ru", 2023), "Today Drag back through Russia's history");
  TL.bar.setYear(1795);
  T.eq("Russia 1795", $("tlLabel").textContent, "1795 Third partition of Poland: Lithuania");
  T.check("Russia's legend shows", !$("tlLegend").hidden && $("tlLegend").textContent === "Russia thenLost earlierToday", $("tlLegend").textContent);
  await T.W(500);
  const p = T.screenOf([24.0, 55.3]); T.tap(p[0], p[1]); await T.W(600);
  T.eq("Russia 1795: a tap on Lithuania", `${T.card()} | ${$("lcSub").textContent}`, "Lithuania | Part of Russia in 1795");
  $("lcClose").click();
  // Mexico's: a land timeline with its states forming as well
  T.eq("Mexico 1836", await label("mx", 1836), "1836 Texas wins its independence");
  T.check("Mexico's legend shows", !$("tlLegend").hidden && $("tlLegend").textContent === "Mexico thenLost earlierNot yet a stateToday", $("tlLegend").textContent);
  TL.bar.setYear(1840); await T.W(500);
  let q = T.screenOf([-99.0, 31.0]); T.tap(q[0], q[1]); await T.W(600);
  T.eq("Mexico 1840: a tap on Texas", `${T.card()} | ${$("lcSub").textContent}`, "Texas | No longer Mexico's in 1840");
  $("lcClose").click();
  TL.bar.setYear(1826); await T.W(500);
  q = T.screenOf([-110.5, 29.5]); T.tap(q[0], q[1]); await T.W(600);
  const note = document.querySelector("#learnCard .tlnote");
  T.eq("Mexico 1826: a tap on Sonora", `${T.card()} | ${note ? note.textContent : "(no note)"}`, "Sonora | In 1826: part of Sonora and Sinaloa (the State of the West)");
  $("lcClose").click();
  TL.bar.setYear(1845); await T.W(300);
  T.check("Mexico 1845: Yucatán (a republic then) can't be tapped", !GG.debug.main.opts.isOpen(GG.debug.geo.byIso["MX-YUC"]));
  TL.bar.setYear(2024);
  // leaving Learning mode closes the bar
  await T.start("find", "world", "flat", "world");
  T.check("a game has no timeline bar", $("timeline").hidden && !TL.bar.on);
});
