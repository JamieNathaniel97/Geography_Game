// A map's credit (js/app.js, "credits"): it shows for five seconds the first time its map opens, then folds away to the ⓘ,
// which opens it again; every map that has one has the ⓘ, and no other map does.
T.run(async () => {
  const { $, W } = T; await T.ready();
  const seen = id => $(id).offsetHeight > 0, i = () => $("creditBtn").offsetHeight > 0;
  await T.start("explore", "world", "globe", "world"); await W(300);
  T.check("the world map has no credit, so no ⓘ", !i() && !seen("mapCredit"));
  await T.start("find", "ukc", "flat", "ukc"); await T.until(() => seen("mapCredit"), 5000, 50);
  T.check("the UK's credit shows when its map opens", seen("mapCredit") && /Crown copyright/.test($("mapCredit").textContent) && i());
  { const c = $("mapCredit").getBoundingClientRect(), h = $("hintBtn").getBoundingClientRect(), w = $("mapwrap").getBoundingClientRect();
    T.check("…clear of Hint, inside the map", c.bottom <= h.top + 1 && c.left >= w.left && c.right <= w.right, `${Math.round(c.bottom)} / ${Math.round(h.top)}`); }
  await W(3500); T.check("…still there after three and a half seconds", seen("mapCredit"));
  T.check("…and folds away after five", await T.until(() => !seen("mapCredit"), 4000) && i());
  { const b = $("creditBtn").getBoundingClientRect(), over = [...document.querySelectorAll(".mapctl .chip, #zoomCtl, #hintBtn")].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.left < b.right - 3 && r.right > b.left + 3 && r.top < b.bottom - 3 && r.bottom > b.top + 3; });
    T.check("the ⓘ covers no other button", !over.length && b.width >= 34, over.map(e => e.id).join()); }
  $("creditBtn").click(); await W(100);
  T.check("the ⓘ opens it, with its links", seen("mapCredit") && !!$("mapCredit").querySelector('a[href*="openstreetmap.org/copyright"]') && !!$("mapCredit").querySelector('a[href*="open-government-licence"]') && $("creditBtn").getAttribute("aria-expanded") === "true");
  await W(5600); T.check("asked for, it stays", seen("mapCredit"));
  $("mapCredit").click(); T.check("a tap on it puts it away", !seen("mapCredit"));
  await T.start("name", "ukc", "flat", "ukc"); await W(400);
  T.check("the same map again: not shown again, only the ⓘ", !seen("mapCredit") && i());
  // every country map: the ⓘ just where there's a credit
  const page = await (await fetch("credits.html")).text(); let n = 0; const bad = [];
  for (const [d, r] of GG.debug.datasets().filter(q => ["kz", "tn", "ad", "ps", "fr", "jp", "us", "uk", "ukn", "sl"].includes(q[0]))) {
    await T.start("explore", r, "flat", d); await W(500); const has = !$("mapCredit").hidden || !$("resCredit").hidden;
    if (has) n++; if (i() !== has) bad.push(d);
    if (has && !/^uk/.test(d) && !$("mapCredit").hidden && !page.replace(/<[^>]+>/g, "").includes($("mapCredit").textContent.replace(/&/g, "&amp;"))) bad.push(d + " isn't on the credits page");
  }
  T.check(`country maps: the ⓘ where there's a credit (${n} of these)`, n >= 5 && !bad.length, bad.join(", "));
  // the time machine's
  $("menuBtn").click(); await W(300); $("setupTabs").querySelector('[data-v="learn"]').click(); await W(150); $("learnTiles").querySelector('[data-v="history"]').click(); await W(300); $("tmStart").click();
  T.check("the time machine's credit shows, above its bar", await T.until(() => GG.TimeMachine.active() && seen("tmCredit"), 9000) && $("tmCredit").getBoundingClientRect().bottom <= $("tmBar").getBoundingClientRect().top);
  T.check("…then folds away too", await T.until(() => !seen("tmCredit"), 8000) && i());
  T.check("Help links to all the credits", !!$("tabHelp").querySelector('a[href="credits.html"]'));
});
