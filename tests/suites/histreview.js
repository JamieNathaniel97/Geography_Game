// The History games' extras of 2026-12-22 (js/history.js, js/photoview.js), on a landmarks photo game: the photo is there
// without a touch, and opens full screen to zoom; the points pop up; the review lists every answer, then maps them.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main;
  HTMLImageElement.prototype.decode = () => new Promise(() => {}); // (as on a phone whose decoding hangs: the photos must still come up)
  $("menuBtn").click(); await W(300); $("moreBtn").click(); await W(300);
  document.querySelector('#tabMore [data-topic="landmarks"]').click(); await W(600);
  for (const [id, v] of [["hGame", "photo"], ["hLevel", "easy"], ["hKind", "all"], ["hRegion", "world"], ["hLength", "10"]]) { $(id).querySelector(`[data-v="${v}"]`).click(); await W(250); }
  // photos for offline: the button is there, and saving puts them in the cache (a test cache, three photos)
  T.check("Landmarks offers the photos for offline", !$("hOffline").hidden && /MB|saved/i.test($("hOfflineSub").textContent), $("hOfflineSub").textContent);
  const files = await GG.History.photoFiles(), three = files.slice(0, 3); await caches.delete("test-photos");
  T.check("...every photo is on its list", files.length > 600 && new Set(files).size === files.length, files.length);
  const was = await GG.Earth.offlineStatus("test-photos", three), did = await GG.Earth.saveOffline(null, "test-photos", three), now = await GG.Earth.offlineStatus("test-photos", three);
  T.eq("...and saving keeps them", [was.have, did.failed, now.have].join(), "0,0,3"); await caches.delete("test-photos");
  $("hStart").click(); await T.until(() => GG.History.active() && !$("histBar").hidden, 15000);
  const H = GG.History, want = [];
  let late = 0, lazy = 0, pops = 0, longest = 0; const slow = [];
  for (let i = 0; i < 10; i++) {
    const x = H.current(), img = $("histPhoto");
    const t0 = performance.now(), up = await T.until(() => !img.hidden && img.complete && img.naturalWidth > 0 && img.src.endsWith(`/${x.id}.avif`), 4000).catch(() => false);
    if (!up) { late++; slow.push(`round ${i + 1} ${x.id}: ${$("histPhotoNote").textContent} ${img.hidden} ${img.complete} ${img.naturalWidth} ${img.src.split("/").pop()}`); }
    longest = Math.max(longest, performance.now() - t0);
    if (i === 0) {
      $("histPhotoBox").click(); await W(150);
      T.check("a tap opens the photo full screen", GG.Photo.isOpen());
      T.check("...without the landmark's name", !$("photoView").textContent.includes(x.name));
      $("photoView").dispatchEvent(new WheelEvent("wheel", { deltaY: -500, clientX: 200, clientY: 400, bubbles: true, cancelable: true }));
      T.check("...and it zooms", GG.Photo.zoom() > 2, GG.Photo.zoom());
      const ev = (t, id, cx) => $("photoView").dispatchEvent(new PointerEvent(t, { pointerId: id, pointerType: "touch", clientX: cx, clientY: 400, bubbles: true }));
      for (let k = 0; k < 40; k++) $("photoView").dispatchEvent(new WheelEvent("wheel", { deltaY: 500, bubbles: true, cancelable: true }));
      ev("pointerdown", 1, 180); ev("pointerdown", 2, 220); ev("pointermove", 1, 140); ev("pointermove", 2, 260); ev("pointerup", 1, 140); ev("pointerup", 2, 260);
      T.check("...with a pinch too (3 times)", Math.abs(GG.Photo.zoom() - 3) < 0.1, GG.Photo.zoom());
      document.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape" })); await W(100);
      T.check("Escape closes it, and the game is where it was", !GG.Photo.isOpen() && H.current() === x && H.active());
    }
    if (i === 1) { // the photo folds to a strip, and the map stays put
      await W(900); // (the map has stopped moving into place)
      const box = id => $(id).getBoundingClientRect(), c0 = m.centre(), h0 = m.h, mw = box("mapwrap");
      const mid = (box("map").top + m.h / 2 - mw.top) / mw.height;
      T.check("the middle of the map is about 2/5 of the way down", mid > 0.37 && mid < 0.45, mid.toFixed(3));
      const ev = (t, x, y) => $("map").dispatchEvent(new PointerEvent(t, { pointerId: 5, buttons: 1, clientX: x, clientY: y, bubbles: true }));
      ev("pointerdown", 200, 300); ev("pointermove", 230, 300); await T.until(() => box("histPhotoBox").height <= 61, 4000);
      T.check("dragging the map folds the photo to a strip", box("histPhotoBox").height <= 61 && Math.abs(box("histPhotoBox").bottom - mw.bottom) < 1, box("histPhotoBox").height);
      T.check("...which covers none of the map", box("map").bottom <= box("histBar").top, `${box("map").bottom} ${box("histBar").top}`);
      T.check("...and the map doesn't jump", m.h === h0 && d3.geoDistance(c0, m.centre()) < 0.02);
      $("histPhotoBox").click(); await T.until(() => box("histPhotoBox").height > 100, 4000);
      T.check("...a tap on the strip brings it back, without opening it", box("histPhotoBox").height > 100 && !GG.Photo.isOpen(), box("histPhotoBox").height);
      $("histFold").click(); await T.until(() => box("histPhotoBox").height <= 61, 4000); // (this round is played folded)
    }
    const off = i % 2 ? 10 : 0; // (every other guess 10 degrees north or south of the place)
    const at = [x.ll[0], x.ll[1] + (x.ll[1] > 0 ? -off : off)];
    m.lookAt(at[0], at[1], 20, false); await W(120);
    const p = m.projection()(at); T.tap(p[0], p[1]); await W(120);
    const s = +/\u2192 (\d+) points/.exec($("target").textContent)[1];
    if (!$("histPop").hidden && $("histPop").textContent.startsWith("+" + s)) pops++;
    if ($("histCard").querySelector('img[loading="lazy"]')) lazy++;
    if (i < 3) T.check(`the answer's card doesn't cover the map (round ${i + 1})`, $("map").getBoundingClientRect().bottom <= $("histBar").getBoundingClientRect().top);
    want.push({ x, s });
    if (i === 0) {
      const mw = $("mapwrap").getBoundingClientRect(), r = $("histPop").getBoundingClientRect();
      T.check("the points are in the middle of the map", Math.abs((r.left + r.right - mw.left - mw.right) / 2) < 12 && Math.abs((r.top + r.bottom - mw.top - mw.bottom) / 2) < mw.height * 0.12);
      if ($("histCard").querySelector(".hcphoto")) { $("histCard").querySelector(".hcphoto").click(); await W(100); T.check("the card's photo opens too, with its name", GG.Photo.isOpen() && $("photoView").textContent.includes(x.name)); GG.Photo.close(); }
    }
    $("histNext").click(); await W(150);
  }
  T.check("every photo came up without a touch", !late, `${slow.join(" | ")} (longest wait ${Math.round(longest)} ms)`);
  T.eq("no photo on a card waits to be loaded", lazy, 0);
  T.eq("rounds whose points popped up", pops, 10);
  T.check("the summary is up", !$("histEnd").hidden && !!$("histReviewBtn"));
  T.check("each round scored as far off as its tap was", want.every((r, i) => (i % 2 ? r.s < 90 : r.s === 100)), want.map(r => r.s).join());
  $("histReviewBtn").click(); await W(200);
  const rows = [...$("histReview").querySelectorAll("li")];
  T.eq("the review has every answer", rows.length, 10);
  T.check("...with its name, score, country and distance", rows.every((r, i) => r.textContent.includes(want[i].x.name) && r.querySelector("strong").textContent === String(want[i].s) &&
    r.textContent.includes(H.countryOf(want[i].x)) && /km away|spot on/.test(r.textContent)), rows.map(r => r.textContent).join(" | ").slice(0, 300));
  // the map: count the dotted lines and marks as they're drawn
  const drawn = async () => {
    const P = CanvasRenderingContext2D.prototype, dash = P.setLineDash; let n = 0;
    P.setLineDash = function (a) { if (a.length === 2 && a[0] < 1) n++; return dash.call(this, a); };
    m.requestDraw(); await W(500); P.setLineDash = dash; return n;
  };
  $("histRevMap").click(); await W(900);
  T.check("Map shows the map", $("histReview").hidden && $("histEnd").hidden && !$("histRevRow").hidden);
  const n = await drawn(); T.check("...with a dotted line for each guess", n >= 10 && n % 10 === 0, n);
  const before = m.projection()([0, 0]).join(); m.lookAt(40, 20, 60, false); await W(200);
  T.check("...which can be moved about", m.projection()([0, 0]).join() !== before && !$("histRevRow").hidden);
  const w = want[1]; m.lookAt(w.x.ll[0], w.x.ll[1], 6, false); await W(250);
  const q = m.projection()(w.x.ll); T.tap(q[0], q[1]); await W(250);
  T.check("a tap on a landmark there says how you did", $("target").textContent.includes(`\u2192 ${w.s} points`) && !$("histCard").hidden, $("target").textContent);
  $("histRevNext").click(); await W(200);
  T.check("the arrow goes to another answer", !$("target").textContent.startsWith(w.x.name + ":"));
  T.check("back: the list, then the summary", H.back() && !$("histReview").hidden && H.back() && $("histReview").hidden && !$("histEnd").hidden);
  $("histAgain").click(); await W(1500);
  T.check("Play again starts afresh", H.progress().done === 0 && $("histReview").hidden && $("histRevRow").hidden && !$("histBar").hidden);
});
