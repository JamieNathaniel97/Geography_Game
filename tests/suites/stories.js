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
  let worstAll = 0;
  for (const it of items) {
    const ok = await TL.story.start(it.id, { play: false });
    if (!T.check(`${it.id}: opens`, ok && !$("stBar").hidden && $("tmBar").hidden)) continue;
    const t = TL.story.data;
    let shown = 0, worst = 0, marks = 0, years = 0;
    for (let i = 0; i < t.stops.length; i++) {
      const s = t.stops[i];
      TL.story.go(i);
      await T.until(() => GG.TimeMachine.year === s.y, 5000);
      await T.W(60);
      if (GG.TimeMachine.year === s.y) years++;
      if ($("stCap").textContent.includes(s.t)) shown++;
      marks += TL.story.markersNow().length;
      const a = performance.now(); main.draw(); worst = Math.max(worst, performance.now() - a);
    }
    worstAll = Math.max(worstAll, worst);
    T.check(`${it.id}: each of its ${t.stops.length} moments shows its caption and year`, shown === t.stops.length && years === t.stops.length, `${shown}, ${years}`);
    T.check(`${it.id}: no moment takes 50 ms to draw`, worst < 50, `${worst.toFixed(1)} ms`);
    T.info(`${it.id}: ${t.stops.length} moments, ${marks} markers shown, ${worst.toFixed(1)} ms at worst`);
    // a tap on a piece of the story held at the last moment: its holder's card
    const last = t.stops[t.stops.length - 1];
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
  T.info(`stories: the slowest moment drew in ${worstAll.toFixed(1)} ms`);
  // Play: the first story moves on by itself
  await TL.story.start(items[0].id);
  const d = TL.story.data;
  if (d.stops.length > 1) {
    await T.until(() => TL.story.index >= 1, 12000);
    T.check("Play moves to the next moment by itself", TL.story.index >= 1, TL.story.index);
  }
  $("stPlay").click(); await T.W(100);
  T.check("Play pauses", !TL.story.playing);
  $("stQuit").click();
  // the time machine's own ‹ Back leaves; a story ends with it
  await TL.story.start(items[0].id, { play: false });
  $("tmExit").click(); await T.W(300);
  T.check("leaving the time machine ends a story", !TL.story.on && $("stBar").hidden);
});
