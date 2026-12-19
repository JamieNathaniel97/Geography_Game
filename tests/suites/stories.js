// The stories (js/timelines.js on the time machine's map; data/timelines/, kind "story"): each one opens, every moment
// shows its year and caption, moves the time machine to that year, draws its markers and its states (quickly), and a
// tap on one of its states opens that state's card; ‹ › and Play move through it, ✕ gives the slider back.
T.run(async () => {
  await T.ready();
  const { $ } = T, TL = GG.Timelines;
  const items = (await TL.index()).filter(i => i.kind === "story");
  T.metric("stories: how many", items.length);
  if (!items.length) { T.check("no stories yet (nothing to check)", true); return; }
  $("tmOpen").click();
  await T.until(() => GG.TimeMachine.active() && GG.TimeMachine.rows.length, 20000);
  const main = GG.debug.main;
  // a second of busy work before a timing, so the draw is timed with the CPU at full speed (as the perf suite does)
  const busy = ms => { const end = performance.now() + ms; let x = 0; while (performance.now() < end) x += Math.sqrt(x + 1); return x; };
  let worstAll = 0, frameAll = 0;
  const yr = s => Math.floor(s.y); // (a moment can fall within a year: the time machine shows the whole year)
  for (const it of items) {
    const ok = await TL.story.start(it.id, { play: false });
    if (!T.check(`${it.id}: opens`, ok && !$("stBar").hidden && $("tmBar").hidden)) continue;
    const t = TL.story.data;
    // the story's own layer, timed on its own at every moment (the time machine's map under it is the time machine's)
    const st = GG.TimeMachine.story, drawStory = st.draw;
    let own = 0;
    st.draw = (...a) => { const q = performance.now(); drawStory(...a); own = performance.now() - q; };
    let shown = 0, worst = 0, worstAt = 0, marks = 0, years = 0, flags = 0;
    for (let i = 0; i < t.stops.length; i++) {
      const s = t.stops[i];
      TL.story.go(i);
      await T.until(() => GG.TimeMachine.year === yr(s), 5000);
      await T.W(60);
      if (GG.TimeMachine.year === yr(s)) years++;
      if ($("stCap").textContent.includes(s.t)) shown++;
      flags += $("stCap").querySelectorAll("img").length;
      marks += TL.story.markersNow().length;
      main.draw();
      if (own > worst) { worst = own; worstAt = i; }
    }
    st.draw = drawStory;
    worstAll = Math.max(worstAll, worst);
    T.check(`${it.id}: each of its ${t.stops.length} moments shows its caption and year`, shown === t.stops.length && years === t.stops.length, `${shown}, ${years}`);
    T.check(`${it.id}: its own layer draws in under 20 ms at every moment`, worst < 20, `${worst.toFixed(1)} ms at ${t.stops[worstAt].y}`);
    // the whole frame at its slowest moment (the time machine's map and the story): under 50 ms
    TL.story.go(worstAt);
    await T.until(() => GG.TimeMachine.year === yr(t.stops[worstAt]), 5000);
    await T.W(1500);
    busy(400); main.draw();
    const q = performance.now(); for (let k = 0; k < 5; k++) main.draw();
    const frame = (performance.now() - q) / 5;
    frameAll = Math.max(frameAll, frame);
    T.check(`${it.id}: a whole frame at its slowest moment draws in under 50 ms`, frame < 50, `${frame.toFixed(1)} ms at ${t.stops[worstAt].y}`);
    T.info(`${it.id}: ${t.stops.length} moments, ${marks} markers and ${flags} flags shown; its layer ${worst.toFixed(1)} ms at worst, a whole frame ${frame.toFixed(1)} ms`);
    // a tap on a piece of the story held at the last moment: its holder's card
    const last = t.stops[t.stops.length - 1];
    TL.story.go(t.stops.length - 1);
    await T.until(() => GG.TimeMachine.year === yr(last), 5000);
    const held = t.pieces.filter(p => TL.holderAt(p.f.properties.held, last.y));
    if (held.length) {
      const big = held.sort((a, b) => b.a - a.a)[0];
      main.lookAt(big.c[0], big.c[1], 25, false); await T.W(400);
      if (d3.geoContains(big.f, big.c)) {
        const p = T.screenOf(big.c); T.tap(p[0], p[1]); await T.W(500);
        const k = TL.holderAt(big.f.properties.held, last.y);
        T.eq(`${it.id}: a tap on ${big.f.properties.n} in ${last.y}`, T.card(), t.H[k].n);
        $("lcClose").click();
      }
    }
    // ‹ ›, then ✕
    TL.story.go(0); await T.W(100);
    $("stNext").click(); await T.W(100);
    T.check(`${it.id}: › moves on`, TL.story.index === Math.min(1, t.stops.length - 1));
    $("stQuit").click(); await T.W(200);
    T.check(`${it.id}: ✕ gives the slider back`, $("stBar").hidden && !$("tmBar").hidden && !TL.story.on);
  }
  T.info(`stories: the slowest story layer drew in ${worstAll.toFixed(1)} ms, the slowest whole frame in ${frameAll.toFixed(1)} ms`);
  // China's story: some of its lands' holders, tapped at their moments (the card names the holder)
  if (items.some(i => i.id === "china")) {
    await TL.story.start("china", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y));
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    T.eq("China's story, 1759: Lhasa", await tapAt(1759.5, [91.1, 29.7]), "Tibet under the Qing");
    T.eq("China's story, 1937: Taiwan", await tapAt(1937.95, [121.0, 23.8]), "Japan's colonies");
    T.eq("China's story, 1949: Chongqing", await tapAt(1949.75, [106.5, 29.6]), "Republic of China");
    T.eq("China's story, 1999: Taiwan", await tapAt(1999, [121.0, 23.8]), "Taiwan (the Republic of China)");
    $("stQuit").click(); await T.W(200);
  }
  // South Africa's story: the Boer republics, the British Transvaal, the Nieuwe Republiek and South West Africa
  if (items.some(i => i.id === "southafrica")) {
    await TL.story.start("southafrica", { play: false });
    const tapAt = async (y, ll) => {
      TL.story.go(TL.story.data.stops.findIndex(s => s.y === y));
      await T.until(() => GG.TimeMachine.year === Math.floor(y), 5000); await T.W(300);
      main.lookAt(ll[0], ll[1], 20, false); await T.W(400);
      const p = T.screenOf(ll); T.tap(p[0], p[1]); await T.W(500);
      const c = T.card(); $("lcClose").click(); await T.W(150);
      return c;
    };
    T.eq("South Africa's story, 1854: Bloemfontein", await tapAt(1854.2, [26.2, -29.0]), "Orange Free State");
    T.eq("South Africa's story, 1879: Pretoria", await tapAt(1879.7, [28.2, -25.7]), "British colonies");
    T.eq("South Africa's story, 1884: Vryheid", await tapAt(1884.62, [30.8, -27.75]), "Nieuwe Republiek");
    T.eq("South Africa's story, 1960: Windhoek", await tapAt(1960.22, [17.1, -22.6]), "South West Africa, ruled by South Africa");
    $("stQuit").click(); await T.W(200);
  }
  // Play: the first story moves on by itself
  await TL.story.start(items[0].id);
  const d = TL.story.data;
  if (d.stops.length > 1) {
    await T.until(() => TL.story.index >= 1, 12000);
    T.check("Play moves to the next moment by itself", TL.story.index >= 1, TL.story.index);
  }
  $("stPlay").click(); await T.W(100);
  T.check("Play pauses", !TL.story.playing);
  // Play reaches the end and stops there
  if (d.stops.length > 1) {
    TL.story.go(d.stops.length - 2); await T.W(200);
    TL.story.play(true);
    await T.until(() => TL.story.index === d.stops.length - 1 && !TL.story.playing, 20000);
    await T.W(200);
    T.check("Play reaches the last moment and stops", TL.story.index === d.stops.length - 1 && !TL.story.playing && $("stPlay").textContent === "▶", `${TL.story.index} of ${d.stops.length - 1}`);
  }
  $("stQuit").click();
  // the time machine's own ‹ Back leaves; a story ends with it
  await TL.story.start(items[0].id, { play: false });
  $("tmExit").click(); await T.W(300);
  T.check("leaving the time machine ends a story", !TL.story.on && $("stBar").hidden);
});
