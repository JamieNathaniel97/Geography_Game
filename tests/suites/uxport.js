// The UX port (jobs/UX_PORT.md): the map's colours are exactly as before (light and dark); Pause; the Hint (once a
// question, counted: a game with a hint can't set a personal best); the completion card; the top row after a game;
// zoom; History's Pause and Give up.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main, Q = () => GG.debug.quiz();
  // 1. the map's colours, as at main 61a5159c (before the port)
  const WANT = {"light":{"bg":"#e4ebed","sea":"#cfe3ea","land":"#f6f3ea","border":"#8d9a96","coast":"#7f9aa1","terr":"#d5d8d6","good":"#2f9e55","bad":"#d64541","goodSel":"#17633a","badSel":"#8f1f1c","flash":"#e3a21a","marker":"#1f6f8b","panel":"#ffffff","fg":"#17262b","halo":"#9db8c1","off":"#e1e4e1","sel":"#7cc4dc","capital":"#1d5e33","unformed":"#ddd3bb","reserve":"#b5532e","hist":"#b8432d","lakepart":"#6aa9c8"},"dark":{"bg":"#0b1417","sea":"#14303a","land":"#2b3a36","border":"#6f817c","coast":"#4f6a70","terr":"#222c2b","good":"#3fbf6a","bad":"#ef5e5a","goodSel":"#1d7a40","badSel":"#a32622","flash":"#f0b43a","marker":"#7fd0ea","panel":"#16252a","fg":"#e4ecee","halo":"#2f5561","off":"#1d2726","sel":"#2f7f99","capital":"#0f4a24","unformed":"#3a3a2c","reserve":"#e0875f","hist":"#e07a5f","lakepart":"#3f86a8"}};
  for (const th of ["light", "dark"]) {
    document.documentElement.dataset.theme = th; m.readColours();
    const bad = Object.entries(WANT[th]).filter(([k, v]) => String(m.col[k]).toLowerCase() !== v);
    T.check(`the map's colours are unchanged (${th})`, !bad.length, bad.map(([k, v]) => `${k} ${m.col[k]} (was ${v})`).join("; "));
  }
  delete document.documentElement.dataset.theme; m.readColours();
  // 2. a Find game: Pause stops the clock and blurs the map; Resume carries on
  const BIG = ["AUS", "PNG", "NZL"];
  const toBig = async () => { for (let i = 0; i < 20 && !BIG.includes((Q().target || {}).iso); i++) { $("fwd").click(); await W(60); } return Q().target; };
  const tapOn = async c => { m.lookAt(c.anchor[0], c.anchor[1], 14, false); await W(500); const p = T.screenOf(c.anchor); T.tap(p[0], p[1]); await W(500); };
  const giveUp = async () => { $("pauseBtn").click(); await W(200); $("giveup").click(); await T.until(() => !$("results").hidden, 4000); await W(200); };
  await T.start("find", "oceania", "flat", "world"); await W(400);
  T.check("in a game: Pause at the top left, no ‹ Menu", !$("pauseBtn").hidden && $("menuBtn").hidden && $("againBtn").hidden);
  T.eq("the game's title", $("eyebrow").textContent, "Find the country · Oceania");
  T.check("Hint and zoom are shown", !$("hintBtn").hidden && !$("zoomCtl").hidden);
  const k0 = m.t.k; $("zoomIn").click(); await W(500);
  T.check("+ zooms in", m.t.k > k0 * 1.2, `${k0} -> ${m.t.k}`);
  await W(1200);
  $("pauseBtn").click(); await W(200);
  const c1 = $("clock").textContent;
  T.check("Pause shows its card and blurs the game", !$("paused").hidden && $("app").classList.contains("paused"));
  T.eq("…titled like the game", $("pauseTitle").textContent, $("eyebrow").textContent);
  T.check("…with what's left", /^\d+ countries to go/.test($("pauseLeft").textContent), $("pauseLeft").textContent);
  await W(2300);
  T.eq("the clock stops while paused", $("clock").textContent, c1);
  $("resumeBtn").click(); await W(1300);
  T.check("Resume: the card goes and the clock goes on", $("paused").hidden && !$("app").classList.contains("paused") && $("clock").textContent !== c1);
  // 3. Give up: the completion card (a first game: no personal best line yet)
  const total = Q().total;
  await giveUp();
  T.eq("Give up: Game over", $("resultsTitle").textContent, "Game over");
  T.eq("…the card's title", $("resultsEyebrow").textContent, "Find the country · Oceania");
  T.eq("…the score", $("resultsScore").textContent, `0 / ${total}`);
  T.eq("…no hints", $("resultsHints").textContent, "No hints used");
  // Review: the top row has ‹ Menu and Play again; a tapped country shows dark red (missed)
  $("reviewBtn").click(); await W(300);
  T.check("Review: ‹ Menu and Play again at the top, no Pause", !$("menuBtn").hidden && !$("againBtn").hidden && $("pauseBtn").hidden);
  const aus = GG.debug.geo.byIso.AUS; await tapOn(aus);
  T.eq("Review: a missed country is dark red", m.opts.getState(aus), "badSel");
  // 4. one right: a new personal best (there's one to beat now)
  $("againBtn").click(); await W(500);
  T.check("Play again starts the game again", !Q().order.length === false && Q().order.length === total && $("results").hidden);
  const t1 = await toBig(); await tapOn(t1);
  T.eq("a tap on the answer is right", Q().state[t1.iso], "good");
  await giveUp();
  T.check("one right beats none: a new personal best", !$("resultsBest").hidden && $("resultsNoBest").hidden, $("resultsDetail").textContent);
  // 5. with a hint: once a question, counted, and no personal best
  $("replayBtn").click(); await W(500);
  const t2 = await toBig();
  $("hintBtn").click(); await W(200);
  T.check("the hint says where it is", /^💡 It's in (Australasia|Melanesia)$/.test($("toast").textContent), $("toast").textContent);
  T.check("…once a question (greyed after)", $("hintBtn").disabled);
  await tapOn(t2); const t3 = await toBig(); if (t3) await tapOn(t3);
  T.check("…and the next question can have one", !$("hintBtn").disabled);
  await giveUp();
  T.eq("the card counts the hint", $("resultsHints").textContent, "💡 1 hint used");
  T.check("a better score with a hint: no new personal best", $("resultsBest").hidden && !$("resultsNoBest").hidden);
  T.check("…and it shows the best to beat", !$("resultsPB").hidden && /^Personal best: 1 \/ \d+ · \d+:\d\d$/.test($("resultsPB").textContent), $("resultsPB").textContent);
  T.check("Menu on the card opens the menu", ($("listBtn").click(), !$("setup").hidden));
  $("setupClose").click(); await W(200);
  // 6. a country map's hint: its own region (Turkey); one with a region nearly every part (Hungary): a direction
  const regOf = d => (GG.debug.datasets().find(x => x[0] === d) || [])[1];
  for (const [d, re] of [["tr", /^💡 It's in the [A-Z][a-zA-Z ]+ region$/], ["hu", /^💡 It's in the (north|south|east|west|centre|north-east|north-west|south-east|south-west)$/]]) {
    await T.start("find", regOf(d), "flat", d); await W(300);
    $("hintBtn").click(); await W(200);
    T.check(`${d}: the hint`, re.test($("toast").textContent), $("toast").textContent);
  }
  // 7. Learning mode: no Pause, Hint or zoom; ‹ Menu
  await T.start("explore", "world", "flat", "world");
  T.check("Learning mode: ‹ Menu, no Pause, Hint or zoom", !$("menuBtn").hidden && $("pauseBtn").hidden && $("hintBtn").hidden && $("zoomCtl").hidden);
  // 8. History: Pause shows the round; Give up ends the game (its own end card); no "Don't know" in a Where game
  $("menuBtn").click(); await W(300); $("moreBtn").click(); await W(300);
  document.querySelector('#tabMore [data-topic="battles"]').click(); await W(600);
  for (const [seg, v] of [["hGame", "where"], ["hRegion", "world"], ["hLength", "10"]]) { const b = $(seg).querySelector(`[data-v="${v}"]`); if (b && !b.disabled) { b.click(); await W(200); } }
  $("hStart").click();
  await T.until(() => GG.History.active() && GG.History.current(), 8000); await W(500);
  T.check("History: Pause at the top left", !$("pauseBtn").hidden && $("menuBtn").hidden);
  T.check("…no Don't know in a Where game", $("histSkip").hidden);
  $("pauseBtn").click(); await W(200);
  T.check("…Pause shows the round", /^Round 1 of 10/.test($("pauseScore").textContent), $("pauseScore").textContent);
  $("giveup").click(); await W(400);
  T.check("…Give up ends it: its end card, and ‹ Menu", !$("histEnd").hidden && $("paused").hidden && !$("menuBtn").hidden && $("pauseBtn").hidden);
});
