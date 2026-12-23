// Rewind to Pangea (jobs/geoscience.md, stage 5): its own screen from Learn › The Earth. The plate model's data (every piece
// has a rotation, today is today, Pangaea closes), the time bar (the slider, the moments' ticks, the period band,
// previous / next, play to today, the speed), the age, era and card, the options, the draw time, and closing (the X and
// the back button).
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const Pg = GG.Pangea, P = Pg.state;
  $("menuBtn").click(); await W(300);
  $("setupTabs").querySelector('[data-v="learn"]').click(); await W(150); $("learnTiles").querySelector('[data-v="earth"]').click(); await W(200);
  T.check("Learn › The Earth has the Rewind to Pangea button", !!$("pangeaBtn") && !$("pangeaBtn").hidden);
  $("pangeaBtn").click();
  await T.until(() => !!P.D && !$("pgLoading").hidden === false, 15000);
  await W(300);
  T.check("Rewind to Pangea opens its own screen", !$("pangea").hidden && Pg.isOpen());
  T.check("…with the plate model loaded", !!P.D);
  // the data
  const D = P.D, km = (a, b) => d3.geoDistance(a, b) * 6371;
  const norot = [...new Set([...D.land, ...D.shelf].map(f => f.p))].filter(p => D.rot[p] === undefined && +p !== 0);
  T.check("every land and shelf piece's plate has a rotation", !norot.length, norot.join(","));
  T.metric("land pieces", D.land.length);
  const now = Pg.where(701, 20, 0, 0);
  T.check("today, Africa is where it is", km(now, [20, 0]) < 5, now);
  // Pangaea: Brazil's bulge (South America plate) against Cameroon (Africa plate), Florida against West Africa
  const gap = (t, a, b) => km(Pg.where(a[0], a[1], a[2], t), Pg.where(b[0], b[1], b[2], t));
  const br = [201, -35, -6], cm = [701, 9.5, 3], fl = [101, -80, 27], wa = [701, -13, 20];
  T.check("230 million years ago, Brazil touches Cameroon", gap(230, br, cm) < 900, Math.round(gap(230, br, cm)) + " km");
  T.check("…and today they're an ocean apart", gap(0, br, cm) > 4000, Math.round(gap(0, br, cm)) + " km");
  T.check("230 million years ago, Florida is next to West Africa", gap(230, fl, wa) < 1500, Math.round(gap(230, fl, wa)) + " km");
  T.check("India moves north from Gondwana to Asia", Pg.where(501, 78, 20, 120)[1] < -20 && Pg.where(501, 78, 20, 0)[1] > 15);
  // the age, era and card
  T.eq("it opens at 230 million years ago", $("pgAge").textContent, "230");
  T.eq("…the epoch and era", $("pgEra").textContent, "Late Triassic · Mesozoic");
  T.eq("…and the first moment's card", $("pgTitle").textContent, "Pangaea");
  // the slider (left: 230 million years ago; right: today)
  const sl = $("pgSlider");
  sl.value = "130"; sl.dispatchEvent(new Event("input")); await W(200);
  T.eq("the slider sets the time", $("pgAge").textContent, "100");
  T.eq("…and the card of a moment near it", $("pgTitle").textContent, "India sets off");
  T.eq("…in the Cretaceous", $("pgEra").textContent, "Late Cretaceous · Mesozoic");
  T.check("…whose band is lit", $("pgBand").querySelector('[data-p="Cretaceous"]').classList.contains("on"));
  sl.value = "120"; sl.dispatchEvent(new Event("input")); await W(200);
  T.eq("between moments, the card names the period", $("pgTitle").textContent, "Cretaceous");
  // a moment's tick: the globe glides there
  $("pgTicks").querySelector('[data-t="66"]').click();
  await W(400);
  T.check("a tick glides (not a jump)", P.T > 66.5 && P.T < 110, P.T);
  await T.until(() => Math.abs(P.T - 66) < 0.01, 4000);
  T.eq("…to the moment", $("pgTitle").textContent, "The dinosaurs die out");
  T.check("…its tick lit", $("pgTicks").querySelector('[data-t="66"]').classList.contains("on"));
  $("pgNext").click(); await T.until(() => Math.abs(P.T - 50) < 0.01, 4000);
  T.eq("next goes to the next moment", $("pgTitle").textContent, "India hits Asia");
  $("pgPrev").click(); await T.until(() => Math.abs(P.T - 66) < 0.01, 4000);
  T.check("previous goes back", Math.abs(P.T - 66) < 0.01, P.T);
  $("pgBand").querySelector('[data-p="Jurassic"]').click(); await T.until(() => !P.anim || Math.abs(P.T - 173.2) < 0.1, 4000); await W(200);
  T.eq("a period in the band goes there", Pg.periodAt(P.T).name, "Jurassic");
  // the speed and play
  T.eq("the speed starts at 1×", $("pgSpeed").textContent, "1×");
  $("pgSpeed").click(); T.eq("…and steps to 2×", $("pgSpeed").textContent, "2×");
  $("pgSpeed").click(); $("pgSpeed").click(); T.eq("…round to 1× again", $("pgSpeed").textContent, "1×");
  Pg.setT(6);
  $("pgPlay").click(); await W(600);
  T.check("play runs time forward to today", P.playing && P.T < 6, P.T);
  T.eq("…the button turns to pause", $("pgPlay").getAttribute("aria-label"), "Pause");
  await T.until(() => !P.playing, 6000);
  T.eq("…and stops at today", $("pgAge").textContent, "Today");
  T.eq("…the button back to play", $("pgPlay").getAttribute("aria-label"), "Play");
  $("pgPlay").click(); await W(400);
  T.check("play at today starts again from 230", P.playing && P.T > 220, P.T);
  sl.value = "100"; sl.dispatchEvent(new Event("input")); await W(150);
  T.check("the slider stops play", !P.playing);
  // the options and the view
  const opt = k => $("pgOpts").querySelector(`[data-k="${k}"]`);
  opt("names").click(); T.check("the Names box hides the names", !P.show.names);
  opt("names").click();
  opt("today").click(); T.check("the Today's coasts box shows them", P.show.today);
  opt("today").click();
  $("pgView").click(); await W(300);
  T.check("the view button turns it into a flat map", P.view === "flat" && $("pgView").textContent === "Globe");
  $("pgView").click(); await W(300);
  T.check("…and back to the globe", P.view === "globe");
  // the draw time on the globe (the slider's frames): fast enough to play smoothly
  const ms = [];
  for (let i = 0; i < 12; i++) { Pg.setT(200 - i * 7); await W(60); ms.push(P.ms); }
  ms.sort((a, b) => a - b);
  const med = ms[6];
  T.check("the globe draws in under 40 ms (the median of 12 frames)", med < 40, Math.round(med) + " ms");
  // 2026-12-06: the continental crust fills Pangaea's gaps; the wheel (or a pinch) zooms
  T.check("the continental crust is loaded", (D.crust || []).length > 300, (D.crust || []).length);
  const cvz = $("pgCanvas"), z0 = P.zoom;
  cvz.dispatchEvent(new WheelEvent("wheel", { deltaY: -600, bubbles: true, cancelable: true })); await W(200);
  T.check("the mouse wheel zooms in", P.zoom > z0 * 1.5, P.zoom);
  Pg.setT(P.T - 1); await W(120); // (the first frame at a new zoom redraws the belts' image once: time the next one)
  T.check("…and the globe still draws in under 40 ms", P.ms < 40, Math.round(P.ms) + " ms");
  cvz.dispatchEvent(new WheelEvent("wheel", { deltaY: 3000, bubbles: true, cancelable: true })); await W(200);
  T.eq("…and back out to the whole globe", P.zoom, 1);
  // drag to turn, double-tap to follow Africa again
  const cv = $("pgCanvas"), r = cv.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
  const ev = (type, dx) => cv.dispatchEvent(new PointerEvent(type, { bubbles: true, clientX: x + dx, clientY: y, pointerId: 1 }));
  ev("pointerdown", 0); ev("pointermove", 40); ev("pointermove", 80); ev("pointerup", 80); await W(400);
  T.check("dragging turns the globe and stops following Africa", !P.follow);
  ev("pointerdown", 0); ev("pointerup", 0); await W(50); ev("pointerdown", 0); ev("pointerup", 0); await W(200);
  T.check("a double tap follows Africa again", P.follow);
  // closing
  $("pgClose").click(); await W(300);
  T.check("the X closes it", $("pangea").hidden && !Pg.isOpen());
  T.check("…back to the menu", !$("setup").hidden);
  $("pangeaBtn").click(); await W(400);
  T.check("it opens again", !$("pangea").hidden);
  if (GG.testBack) {
    GG.testBack(); await W(400);
    T.check("the back button closes it", $("pangea").hidden && !$("setup").hidden);
  }
});
