// The list of timelines and stories (Learn › History; js/app.js, "stories") and the ways in and out of what it opens:
// ‹ Menu and the phone's back button go back to the same place in the list, the end of a story to the time machine; an empire's
// own chip and a country's card open its story too. What a story or a timeline shows: the stories and timelines suites.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const TM = GG.TimeMachine, TL = GG.Timelines, main = GG.debug.main, items = await TL.index();
  const seen = id => $(id).offsetHeight > 0, col = document.querySelector("#setup .mcol"), box = id => $(id).getBoundingClientRect();
  const press = () => { document.body.dispatchEvent(new PointerEvent("pointerdown", { bubbles: true })); return GG.testBack(); };
  const row = id => $("storyList").querySelector(`[data-id="${id}"]`), title = () => $("learnTitle").textContent;
  const inList = () => seen("storyPanel") && title() === "Timelines and stories" && !TM.active(), inHistory = () => seen("tmPanel") && title() === "History" && !TM.active();

  // Learn › History › Timelines and stories, and back
  if ($("setup").hidden) { $("menuBtn").click(); await W(300); }
  $("setupTabs").querySelector('[data-v="learn"]').click(); await W(150);
  T.check("not on Learn's first page", !seen("storyOpen") && !seen("storyPanel"));
  $("learnTiles").querySelector('[data-v="history"]').click(); await W(400);
  T.check("History: the list's button, above the time machine", seen("storyOpen") && !seen("storyPanel") && box("storyOpen").bottom <= box("tmPanel").top);
  T.check("…inside the page's margins", box("storyOpen").left >= 12 && box("storyOpen").right <= innerWidth - 12, `${box("storyOpen").left}–${box("storyOpen").right}`);
  $("storyOpen").click();
  T.check("it opens the list, on a page of its own", await T.until(() => inList() && row("germany"), 5000) && !seen("tmPanel") && !seen("storyOpen"));
  const rows = [...$("storyList").querySelectorAll(".mrow")], ids = rows.map(b => b.dataset.id);
  T.check("every one is in it, once", ids.length === items.length && new Set(ids).size === ids.length && items.every(i => ids.includes(i.id)), `${ids.length} of ${items.length}`);
  T.check("each row can be tapped", rows.every(b => b.offsetHeight >= 48 && b.querySelector("b").textContent && b.querySelector("small").textContent));
  const lists = [...$("storyList").querySelectorAll(".mlist")], kinds = lists.map(l => [...l.children].map(b => items.find(i => i.id === b.dataset.id).kind === "story"));
  T.check("stories first, then the timelines on countries' own maps", kinds.every(k => new Set(k).size === 1) && kinds[0][0] && !kinds[kinds.length - 1][0] && lists.length === $("storyList").querySelectorAll(".sectionlabel").length);
  T.eq("no line runs off its row", rows.filter(b => [...b.querySelectorAll("b, small")].some(e => e.scrollWidth > e.clientWidth + 1 && e.clientWidth)).map(b => b.dataset.id).join(), "");
  $("learnBack").click(); await W(200); T.check("‹ Back: History", inHistory());
  $("storyOpen").click(); await W(300); press(); await W(300); T.check("the phone's back button too", inHistory());

  // a story, from part of the way down
  const open = async id => { col.scrollTop = Math.max(0, row(id).offsetTop - 200); await W(80); const at = col.scrollTop; row(id).click(); return at; };
  const story = async id => { const at = await open(id); await T.until(() => TL.story.on && !$("stBar").hidden, 15000); await W(300); return at; };
  $("storyOpen").click(); await W(300);
  let at = await story("turkey");
  const ty = items.find(i => i.id === "turkey");
  T.check("a story opens at its start, playing, in the slider's place", TL.story.index === 0 && TL.story.playing && TM.year === ty.min && $("tmBar").hidden, `${TL.story.index}, ${TM.year}`);
  T.eq("…with its name at the top", $("target").textContent, ty.title);
  T.check("…and its own sources in the credit, above its bar", $("tmCredit").textContent === TL.story.data.credit && seen("tmCredit") && box("tmCredit").bottom <= box("stBar").top, $("tmCredit").textContent);
  $("stPlay").click(); await W(200);
  main.lookAt(33, 39, 40, false); await W(400);
  T.tap(...T.screenOf([33, 39])); await W(500);
  T.check("a tap on a state: its card, above the bar, with nothing to follow", T.card() === "Ottoman Empire" && box("lcWrap").bottom <= box("stBar").top + 1 && !$("lcFollow").children.length, `${T.card()}, ${Math.round(box("lcWrap").bottom)}, ${Math.round(box("stBar").top)}`);
  press(); await W(300); T.check("the back button closes the card first", T.card() === "(no card)" && TL.story.on);
  press(); await W(500);
  T.check("…then goes back to the list, at the same place", inList() && !TL.story.on && Math.abs(col.scrollTop - at) < 2, `${title()}, ${col.scrollTop} of ${at}`);
  at = await story("vietnam"); $("menuBtn").click(); await W(500);
  T.check("so does ‹ Menu", inList() && !TL.story.on && Math.abs(col.scrollTop - at) < 2, `${title()}, ${col.scrollTop} of ${at}`);
  await story("italy"); TL.story.stop(); await W(500);
  T.check("a story over: the time machine, with its slider, its name and its credit", TM.active() && !TL.story.on && seen("tmBar") && $("target").textContent === "Time machine" && $("tmCredit").textContent.includes("Cliopatria, Seshat"), $("tmCredit").textContent);
  $("menuBtn").click(); await W(500); T.check("‹ Menu from there: History", inHistory());

  // a timeline on a country's own map
  $("storyOpen").click(); await W(300);
  at = await open("paraguay");
  T.check("a timeline opens on its country's own map", await T.until(() => $("setup").hidden && /Paraguay/i.test($("eyebrow").textContent) && seen("timeline"), 15000), $("eyebrow").textContent); await W(600);
  TL.bar.setYear(1870); await W(400);
  T.check("the scale bar is just above its bar", main.foot > box("timeline").height && main.foot < box("timeline").height + 24, `${main.foot}, ${Math.round(box("timeline").height)}`);
  T.tap(...T.screenOf([-56.5, -25])); await W(500);
  T.check("a card is above it too, on a caption of two lines", T.card() !== "(no card)" && box("lcWrap").bottom <= box("timeline").top + 1, `${T.card()}, ${Math.round(box("lcWrap").bottom)}, ${Math.round(box("timeline").top)}`);
  $("menuBtn").click(); await W(500);
  T.check("‹ Menu: the list, at the same place", inList() && Math.abs(col.scrollTop - at) < 2, `${title()}, ${col.scrollTop} of ${at}`);
  $("learnBack").click(); await W(200);

  // an empire's own chip, in the time machine
  GG.tmMenu.start({ year: 1914 });
  await T.until(() => TM.active() && TM.year === 1914 && TM.rows.length, 15000); await W(500);
  T.check("no scale bar behind the slider; the map's own again after", main.opts.noScaleBar === true && !main.foot);
  main.lookAt(33, 39, 40, false); await W(400);
  const chip = async () => { T.tap(...T.screenOf([33, 39])); await T.until(() => $("lcFollow").querySelector(".stplaybtn"), 3000); return $("lcFollow").querySelector(".stplaybtn"); };
  let c = await chip();
  T.check("the Ottoman Empire's card offers its story", !!c, T.card());
  if (c) {
    c.click(); await T.until(() => TL.story.on, 8000); await W(300);
    T.check("…which plays, the card away", TL.story.on && T.card() === "(no card)");
    press(); await W(500); T.check("the back button: the time machine", TM.active() && !TL.story.on && seen("tmBar"));
    c = await chip(); if (c) c.click(); await T.until(() => TL.story.on, 8000);
    $("menuBtn").click(); await W(500); T.check("‹ Menu: History, not the list", inHistory());
  }
  T.check("the scale bar is back", !main.opts.noScaleBar);

  // a country's card in Learning mode: its story, and the back button comes back to where you were
  $("learnBack").click(); await W(200); $("learnTiles").querySelector('[data-v="countries"]').click(); await W(200); $("startBtn").click();
  await T.until(() => $("setup").hidden && seen("map"), 8000); await W(900);
  for (const [how, out] of [["the story over", () => TL.story.stop()], ["the back button", press]]) {
    main.lookAt(35, 39, 40, false); await W(500);
    T.tap(...T.screenOf([33, 39])); await T.until(() => !$("storyBtn").hidden, 4000);
    if (!T.check(`Türkiye's card offers its story (${how})`, T.card() === "Türkiye" && seen("storyBtn"), T.card())) break;
    const t0 = { ...main.t }, mode = main.mode;
    $("storyBtn").click(); await T.until(() => TL.story.on, 15000); await W(400);
    out(); await T.until(() => !TM.active() && $("setup").hidden && $("eyebrow").textContent.startsWith("Learning"), 8000); await W(600);
    T.check(`${how}: back to Learning mode, where the map was`, !TM.active() && !GG.tmOn && $("setup").hidden && main.mode === mode && Math.abs(main.t.k - t0.k) < 0.01 && Math.abs(main.t.x - t0.x) < 1, `${main.mode}, ${main.t.k.toFixed(2)} of ${t0.k.toFixed(2)}`);
  }
  main.lookAt(35, 39, 40, false); await W(500); T.tap(...T.screenOf([33, 39])); await T.until(() => !$("storyBtn").hidden, 4000);
  $("storyBtn").click(); await T.until(() => TL.story.on, 15000); await W(400); $("menuBtn").click(); await W(500);
  T.check("‹ Menu in it: Learn's page for the map it came from", !TM.active() && title() === "Countries today" && seen("learnPanel"), title());

  // a country's timeline from the list, then the story on its map, and back: ‹ Menu still knows the list
  $("learnBack").click(); await W(200); $("learnTiles").querySelector('[data-v="history"]').click(); await W(300); $("storyOpen").click(); await W(400);
  await open("ph"); await T.until(() => $("setup").hidden && seen("timeline") && seen("storyBtn"), 15000); await W(400);
  $("storyBtn").click(); T.check("the Philippines' map has its story too", await T.until(() => TL.story.on && TL.story.data.id === "philippines", 15000)); await W(300);
  TL.story.stop(); await T.until(() => !TM.active() && seen("timeline"), 10000); await W(500);
  $("menuBtn").click(); await W(500); T.check("…and after both, ‹ Menu goes to the list", inList(), title());
});
