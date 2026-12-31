// The time machine's games with points, continued (js/tmgames.js; data/quizzes.json): Who ruled here?, Who won?, Order them.
// Their data against the map, a right and a wrong answer in each, dragging and the arrows, the score and the review.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const TM = () => GG.TimeMachine, G = () => GG.TmGames.state, RED = "#d64541", GREEN = "#2e9e5b", BLUE = "#2f6fd6";
  const D = await (await fetch("data/quizzes.json")).json(), idx = await (await fetch("data/history/index.json")).json();
  const page = async k => {
    if (TM().active()) { $("tmExit").click(); await W(400); } else { $("menuBtn").click(); await W(300); $("moreBtn").click(); await W(300); }
    if ($("tabMore").hidden) { $("moreBtn").click(); await W(300); }
    document.querySelector(`#tabMore [data-tq="${k}"]`).click(); await W(400);
  };
  const set = async (id, v) => { $(id).querySelector(`[data-v="${v}"]`).click(); await W(200); };
  const go = async () => { $("tqpStart").click(); return T.until(() => TM().active() && G().q && !G().done, 20000); };
  const next = async () => { const n = G().results.length; $("tqNext").click(); await T.until(() => (G().q && !G().done) || (!G().q && G().results.length === n && $("tqAgain")), 10000); };
  const chips = () => [...document.querySelectorAll("#tqChoices .tqc")];

  // the data
  const era = {}, on = async y => { const e = idx.eras.find(q => y >= q.from && y <= q.to); era[e.file] = era[e.file] || (await (await fetch("data/history/" + e.file)).json()).rows; return new Set(era[e.file].filter(r => r[1] <= y && r[2] >= y).map(r => r[0])); };
  const lost = [];
  for (const q of D.ruler) { const s = await on(q.y); if (!s.has(q.p[0])) lost.push(`${q.n} ${q.y}`); }
  for (const q of [...D.won, ...D.order]) if (q.p) { const s = await on(q.m || q.y); if (!q.p[0].length || !q.p.flat().every(p => s.has(p))) lost.push(`${q.n} ${q.m || q.y}`); }
  T.check(`every state in the ${D.ruler.length} rulers, ${D.won.length} winners and ${D.order.length} things to order is on the map in its year`, !lost.length, lost.join("; "));
  const few = D.ruler.filter(q => q.c.length < 3 || q.c.includes(q.a) || new Set(q.c).size !== q.c.length);
  T.check("a ruler has 3 or more wrong answers beside it, all different and none of them right", !few.length, few.map(q => q.n + q.y).join("; "));
  const odd = D.won.filter(q => q.s.length !== 2 || q.s[0] === q.s[1] || ![0, 1, null].includes(q.w) || !!q.p === !!q.ll || !q.l || !q.r.length);
  T.check("a war or battle has two sides, a winner (or neither), a place on the map and a line for after", !odd.length, odd.map(q => q.n).join("; "));
  T.check("some have no winner, and the first side doesn't always win", D.won.filter(q => q.w === null).length >= 5 && D.won.filter(q => q.w === 1).length >= 30);
  const told = D.won.filter(q => /conquest|Fall of|independence/i.test(q.ask || q.n) && !/Revolution/.test(q.n));
  T.check("no name gives the winner away", !told.length, told.map(q => q.n).join("; "));

  // 1. Who ruled here?
  await page("ruler");
  T.check("Who ruled here? has an era, a region and a number of rounds", $("tqpWhatField").hidden && $("tqpAnswerField").hidden && !$("tqpRegionField").hidden);
  await set("tqpEra", "all"); await set("tqpRegion", "asia"); await set("tqpRounds", "10"); T.check("it starts", await go());
  let q = G().q;
  T.check("...on a place in the region chosen, on the map of its year, with no names", q.r.includes("asia") && TM().year === q.y && !TM().game.names && $("tqPrompt").textContent.includes(q.n) && $("tmBar").hidden);
  T.check("...with 4 different choices, one of them right", new Set(chips().map(b => b.textContent)).size === 4 && chips().filter(b => b.textContent === q.a).length === 1);
  T.check("...and the ruler isn't marked on the map yet", TM().game.fill(q.p[0]) === undefined);
  const at = TM().api.main.project ? TM().api.main.project(q.ll) : null, bar = $("tqBar").getBoundingClientRect(), box = TM().api.main.canvas.getBoundingClientRect();
  if (at) T.check("the pin is in the space above the bar", at[1] > 0 && at[1] + box.top < bar.top && at[0] > 0 && at[0] < box.width, at.join());
  chips().find(b => b.textContent === q.a).click(); await W(200);
  T.check("the right one: 100 points, the ruler goes green, the names come on", G().total === 100 && TM().game.fill(q.p[0]) === GREEN && TM().game.names && $("tqSub").textContent.includes(q.l));
  await next(); q = G().q; chips().find(b => b.textContent !== q.a).click(); await W(200);
  T.check("a wrong one: no points, and the answer is given", G().total === 100 && $("tqSub").textContent.includes(q.a) && document.querySelector("#tqChoices .tqc.right").textContent === q.a && !!document.querySelector("#tqChoices .tqc.wrong"), $("tqSub").textContent);
  while (G().results.length < 10) { await next(); chips()[0].click(); await W(60); }
  T.check("ten rounds, ten different places", new Set(G().results.map(r => r.q.n)).size === 10);

  // 2. Who won?
  await page("won");
  T.check("Who won? asks what: both, wars or battles", !$("tqpWhatField").hidden && $("tqpWhat").children.length === 3);
  await set("tqpEra", "all"); await set("tqpRegion", "world"); await set("tqpWhat", "wars"); await set("tqpRounds", "10"); T.check("it starts", await go());
  q = G().q; const one = q.p[q.flip ? 1 : 0][0], two = q.p[q.flip ? 0 : 1][0];
  T.check("a war: its first side red and its second blue, with three answers", q.t === "wars" && TM().game.fill(one) === RED && TM().game.fill(two) === BLUE && chips().length === 3 && chips()[0].textContent.toLowerCase() === q.s[q.flip ? 1 : 0].toLowerCase());
  const pick = w => chips().find(b => +b.dataset.w === w), won = x => (x.w === null ? -1 : x.w);
  pick(won(q)).click(); await W(200);
  T.check("the winner: 100 points", G().total === 100 && $("tqSub").textContent.includes(q.l));
  await next(); q = G().q; pick(won(q) === 1 ? 0 : 1).click(); await W(200);
  T.check("the loser: none, and who did win", G().total === 100 && +document.querySelector("#tqChoices .tqc.right").dataset.w === won(q) && !!document.querySelector("#tqChoices .tqc.wrong"));
  await page("won"); await set("tqpWhat", "battles"); await go(); q = G().q;
  T.check("a battle: a pin on the map of its year, not two colours", q.t === "battles" && !!q.ll && !q.p && TM().year === q.y && TM().game.fill(TM().rows[0].p) === undefined);
  const flips = new Set(); for (let i = 0; i < 9; i++) { flips.add(G().q.flip); chips()[2].click(); await W(60); await next(); }
  T.check("either side can come first", flips.size === 2);

  // 3. Order them
  await page("order");
  T.check("Order them asks what: a mix, events, wars, battles or empires", $("tqpWhat").children.length === 5 && $("tqpRegionField").hidden);
  await set("tqpEra", "all"); await set("tqpWhat", "all"); await set("tqpRounds", "3"); T.check("it starts", await go());
  q = G().q; const rows = () => [...document.querySelectorAll("#tqOrder > li")], shown = () => rows().map(r => r.querySelector("span").textContent), want = x => x.map(o => o.n).join("|");
  T.check("five things, in the wrong order, with no years given", rows().length === 5 && shown().join("|") !== want(q.right) && !rows().some(r => /\d{3,4}/.test(r.textContent)), shown().join("|"));
  T.check("...far enough apart in time", q.right.every((x, i) => !i || x.y - q.right[i - 1].y >= 3));
  const first = shown()[0]; rows()[0].querySelector('[data-d="1"]').click(); await W(60);
  T.check("▼ moves one down", shown()[1] === first && rows()[4].querySelector('[data-d="1"]').disabled && rows()[0].querySelector('[data-d="-1"]').disabled);
  // drag the second to the bottom
  const drag = async (i, j) => {
    const r = rows()[i].getBoundingClientRect(), to = rows()[j].getBoundingClientRect(), y0 = r.top + r.height / 2, y1 = to.top + to.height / 2, li = rows()[i], ev = (t, y) => li.dispatchEvent(new PointerEvent(t, { bubbles: true, cancelable: true, pointerId: 1, clientX: r.left + 60, clientY: y }));
    ev("pointerdown", y0); for (let k = 1; k <= 4; k++) ev("pointermove", y0 + (y1 - y0) * k / 4); await W(40); ev("pointerup", y1); await W(60);
  };
  const was = shown(); await drag(1, 4);
  T.eq("dragging one to the bottom moves it there", shown().join("|"), [was[0], was[2], was[3], was[4], was[1]].join("|"));
  await drag(4, 0); T.eq("...and to the top", shown().join("|"), [was[1], was[0], was[2], was[3], was[4]].join("|"));
  for (let i = 0; i < 5; i++) { const j = shown().indexOf(q.right[i].n); if (j !== i) await drag(j, i); }
  T.eq("dragged into order", shown().join("|"), want(q.right));
  $("tqCheck").click(); await W(200);
  T.check("all in order: 100 points, with the years shown", G().total === 100 && G().results[0].right && document.querySelectorAll("#tqOrder .tqrow.right").length === 5 && rows().every(r => /\d/.test(r.querySelector("b").textContent)));
  const war = q.right.find(x => x.ll) || q.right[0], i = q.right.indexOf(war); rows()[i].querySelector("button").click(); await T.until(() => TM().year === (war.m || war.y), 8000);
  T.check("a tap on one: the map of its time", TM().year === (war.m || war.y) && rows()[i].querySelector("button").classList.contains("on"), `${war.n} ${TM().year}`);
  rows()[i].querySelector("button").click(); await T.until(() => TM().year === 2024, 8000); T.check("...and again: the world with all five", TM().year === 2024 && !G().q.at);
  await next(); q = G().q; // the wrong way round
  for (let k = 0; k < 5; k++) { const j = shown().indexOf(q.right[4 - k].n); if (j !== k) await drag(j, k); }
  $("tqCheck").click(); await W(200);
  T.check("the wrong way round: no points, and the right order shown", G().total === 100 && shown().join("|") === want(q.right));
  await next(); $("tqCheck").click(); await W(150); $("tqNext").click(); await T.until(() => $("tqReviewBtn"), 5000);
  T.check("the score out of 300, and the best kept", $("tqPrompt").textContent.includes("of 300 points") && JSON.parse(localStorage.getItem("gg.tq.v1"))["order.3"] === G().total, $("tqPrompt").textContent);
  $("tqReviewBtn").click(); await W(150); $("tqReview").querySelectorAll("li button")[1].click(); await T.until(() => $("tqReview").hidden && G().q, 8000); await W(100);
  T.check("the review shows the five again, in the right order", G().q === G().results[1].q && shown().join("|") === want(G().q.right) && !!$("tqRevNext"));
  // an era with too few of a kind
  await page("order"); await set("tqpWhat", "empires");
  T.check("an era with too few empires is greyed out", $("tqpEra").querySelector('[data-v="1900s"]').disabled && !$("tqpEra").querySelector('[data-v="medieval"]').disabled);
  for (const [e, w] of [["ancient", "events"], ["1900s", "battles"], ["medieval", "empires"]]) {
    await set("tqpEra", "all"); await set("tqpWhat", w); if ($("tqpEra").querySelector(`[data-v="${e}"]`).disabled) { T.check(`${e} ${w} can be chosen`, false); continue; }
    await set("tqpEra", e); await go(); const [, , a, b] = GG.TmGames.ERAS.find(x => x[0] === e);
    T.check(`${w} of one era (${e}): three rounds of five`, G().rounds === 3 && G().q.right.every(x => x.t === w && x.y >= a && x.y <= b), `${G().rounds}`);
    await page("order");
  }
  $("tqpEra").closest("#tabMore").querySelector("#moreBack").click(); await W(200);
  T.check("Back: the list of games again", $("tqPanel").hidden);
});
