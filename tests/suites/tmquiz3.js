// The time machine's games with points, the last three (js/tmgames.js; data/quizzes.json): Bigger empire?, Free from whom?,
// Empire capitals. Their data against the map, a right and a wrong answer in each, the score and the review.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const TM = () => GG.TimeMachine, G = () => GG.TmGames.state, RED = "#d64541", GREEN = "#2e9e5b", BLUE = "#2f6fd6";
  const D = await (await fetch("data/quizzes.json")).json(), idx = await (await fetch("data/history/index.json")).json(), world = await (await fetch("data/countries.json")).json();
  const page = async k => {
    if (TM().active()) { $("tmExit").click(); await W(400); } else { $("menuBtn").click(); await W(300); $("moreBtn").click(); await W(300); }
    if ($("tabMore").hidden) { $("moreBtn").click(); await W(300); }
    document.querySelector(`#tabMore [data-tq="${k}"]`).click(); await W(400);
  };
  const set = async (id, v) => { $(id).querySelector(`[data-v="${v}"]`).click(); await W(200); };
  const go = async () => { $("tqpStart").click(); return T.until(() => TM().active() && G().q && !G().done, 20000); };
  const next = async () => { const n = G().results.length; $("tqNext").click(); await T.until(() => (G().q && !G().done) || (!G().q && G().results.length === n && $("tqAgain")), 10000); };
  const chips = () => [...document.querySelectorAll("#tqChoices .tqc")], low = s => s.toLowerCase(), slide = y => { const r = $("tqRange"); r.value = y; r.dispatchEvent(new Event("input")); };

  // the data
  const era = {}, on = async y => { const e = idx.eras.find(q => y >= q.from && y <= q.to); era[e.file] = era[e.file] || (await (await fetch("data/history/" + e.file)).json()).rows; return new Set(era[e.file].filter(r => r[1] <= y && r[2] >= y).map(r => r[0])); };
  const lost = [];
  for (const q of [...D.free, ...D.capital, ...D.bigger]) { const s = await on(q.m || q.y); if (!q.p.length || !q.p.every(p => s.has(p))) lost.push(`${q.n} ${q.m || q.y}`); }
  T.check(`every state in the ${D.free.length} countries, ${D.capital.length} capitals and ${D.bigger.length} sizes is on the map in its year`, !lost.length, lost.join("; "));
  const bad = [...D.free, ...D.capital].filter(q => q.c.length < 3 || q.c.includes(q.a) || (q.b || []).some(b => q.c.includes(b)) || new Set(q.c).size !== q.c.length);
  T.check("3 or more wrong answers beside each, all different and none of them right", !bad.length, bad.map(q => q.n).join("; "));
  const card = D.free.filter(q => { const w = world.find(c => c.iso === q.i); return !w || !w.info.ind.startsWith(String(q.y)); });
  T.check("a country's year of independence is the one on its card", !card.length, card.map(q => q.n).join("; "));
  T.check("disputed places aren't asked about", !D.free.some(q => ["ISR", "PSE", "XKX", "TWN"].includes(q.i)));

  // 1. Free from whom?
  await page("free");
  T.check("Free from whom? has an era, a region and a number of rounds", $("tqpAnswerField").hidden && $("tqpWhatField").hidden && !$("tqpRegionField").hidden);
  T.check("...and no ancient era: there was none to leave then", $("tqpEra").querySelector('[data-v="ancient"]').disabled && !$("tqpEra").querySelector('[data-v="1800s"]').disabled);
  await set("tqpEra", "1900s"); await set("tqpRegion", "africa"); await set("tqpRounds", "10"); T.check("it starts", await go());
  let q = G().q;
  T.check("a country of the region, on today's map, all grey, with no names", q.r.includes("africa") && TM().year === 2024 && !TM().game.names && TM().game.fill(q.p[0]) === TM().game.fill(TM().rows[0].p) && $("tqPrompt").textContent.includes(q.n));
  T.check("...4 different choices, one of them right, and no year given", new Set(chips().map(b => b.textContent)).size === 4 && chips().filter(b => low(b.textContent) === low(q.a)).length === 1 && !$("tqBar").textContent.includes(String(q.when)));
  chips().find(b => low(b.textContent) === low(q.a)).click(); await W(150);
  T.check("the right one: 50 points to come, then the year", !G().done && !!$("tqRange") && $("tqSub").textContent.includes("+50") && !$("tqBar").textContent.includes(String(q.when)));
  slide(1000 * (q.when - 1900) / (2015 - 1900)); for (let i = 0; i < 9 && !$("tqSay").textContent.endsWith(String(q.when)); i++) { $(+$("tqSay").textContent.slice(-4) < q.when ? "tqUp" : "tqDown").click(); await W(20); }
  T.eq("the slider and its steps reach the year", $("tqSay").textContent, `In ${q.when}`);
  $("tqSay").click(); await T.until(() => TM().year === q.m, 8000);
  T.check("the right year too: 100 points", G().total === 100 && G().results[0].right && $("tqSub").textContent.includes(String(q.when)), $("tqSub").textContent);
  T.check("...and the map of the year before, its ruler's lands green, with names", TM().year === q.m && q.p.every(p => TM().game.fill(p) === GREEN) && TM().game.names);
  await next(); q = G().q; chips().find(b => low(b.textContent) !== low(q.a)).click(); await W(150); slide(1000 * ((q.when > 1950 ? q.when - 10 : q.when + 10) - 1900) / 115); await W(30);
  const off = Math.min(...[q.when, ...(q.also || [])].map(y => Math.abs(y - +$("tqSay").textContent.slice(-4)))); $("tqSay").click(); await W(200);
  T.check("the wrong ruler and a year ten or so out: the year's points alone", G().results[1].points === Math.max(0, Math.round(50 - 2.5 * off)) && off >= 8 && off <= 12 && low($("tqSub").textContent).includes(low(q.a)), `${off} ${G().results[1].points}`);
  T.check("...the right ruler green and the wrong one red", low(document.querySelector("#tqChoices .tqc.right").textContent) === low(q.a) && !!document.querySelector("#tqChoices .tqc.wrong"));
  while (G().results.length < 10) { await next(); chips()[0].click(); await W(40); $("tqSay").click(); await W(40); }
  T.check("ten rounds, ten different countries", new Set(G().results.map(r => r.q.n)).size === 10);
  await next(); $("tqReviewBtn").click(); await W(150); $("tqReview").querySelectorAll("li button")[2].click(); await T.until(() => $("tqReview").hidden && G().q, 8000); await W(100);
  T.check("the review: each on the map of its time", G().q === G().results[2].q && TM().year === G().q.m && TM().game.fill(G().q.p[0]) === GREEN);

  // 2. Empire capitals
  await page("capital");
  T.check("Empire capitals can be picked, typed or tapped", $("tqpAnswer").children.length === 3 && $("tqpAnswer").querySelector(".on").dataset.v === "pick");
  await set("tqpEra", "all"); await set("tqpRegion", "world"); await set("tqpRounds", "10"); T.check("it starts", await go()); q = G().q;
  T.check("an empire in red on the map of its year, with 4 choices", q.p.every(p => TM().game.fill(p) === RED) && TM().year === q.y && new Set(chips().map(b => b.textContent)).size === 4 && chips().some(b => b.textContent === q.a) && !q.e && !TM().game.names);
  chips().find(b => b.textContent === q.a).click(); await W(150); T.check("the right one: 100 points", G().total === 100 && $("tqSub").textContent.includes(q.l));
  await next(); q = G().q; chips().find(b => b.textContent !== q.a).click(); await W(150); T.check("a wrong one: none, and the answer", G().total === 100 && $("tqSub").textContent.includes(`It was: ${q.a}`));
  await page("capital"); await set("tqpAnswer", "type"); await go(); q = G().q;
  $("tqType").value = q.b[0] || q.a; $("tqType").dispatchEvent(new Event("input")); await W(150); T.check("typed, another of its names counts", G().total === 100, `${q.a} ${q.b[0]}`);
  await page("capital"); await set("tqpAnswer", "tap"); await go(); q = G().q;
  T.check("on the map: nothing to say until it's tapped", $("tqHere").disabled && !chips().length);
  GG.TmGames.tap([q.ll[0], q.ll[1] + 20], []); await W(60); T.check("a tap can be moved before it counts", !$("tqHere").disabled && !G().done);
  GG.TmGames.tap([q.ll[0] + 0.1, q.ll[1]], []); $("tqHere").click(); await W(150); T.check("a tap on the place: 100 points", G().total === 100 && G().results[0].right);
  await next(); q = G().q; GG.TmGames.tap([q.ll[0], q.ll[1] + (q.ll[1] > 40 ? -4 : 4)], []); $("tqHere").click(); await W(150);
  T.check("445 km out: about 40 points, and how far", G().results[1].points >= 36 && G().results[1].points <= 44 && /4[34]0 km|450 km/.test($("tqSub").textContent), `${G().results[1].points} ${$("tqSub").textContent}`);
  await next(); $("tqSkip").click(); await W(100); T.check("don't know: none, and where it was", G().results[2].points === 0 && $("tqSub").textContent.includes(G().q.a));

  // 3. Bigger empire?
  await page("bigger");
  T.check("Bigger empire? has an era and a region, and says its sizes are estimates", $("tqpAnswerField").hidden && !$("tqpRegionField").hidden && /estimates/.test($("tqpHint").textContent));
  await set("tqpEra", "all"); await set("tqpRegion", "world"); await set("tqpRounds", "20"); T.check("it starts", await go()); q = G().q;
  T.check("two empires, no sizes given", chips().length === 2 && q.two.every((x, i) => chips()[i].textContent.includes(x.n)) && !/km/.test($("tqBar").textContent) && TM().rows.every(r => TM().game.fill(r.p) === TM().game.fill(TM().rows[0].p)));
  const big = () => (G().q.two[0].k > G().q.two[1].k ? 0 : 1); let b = big();
  chips()[b].click(); await T.until(() => TM().year === q.two[b].m, 8000); await W(100);
  T.check("the bigger: 100 points, both sizes, and that one on the map at its largest", G().total === 100 && document.querySelectorAll("#tqOrder li").length === 2 && /km²/.test($("tqOrder").textContent) && q.two[b].p.every(p => TM().game.fill(p) === (b ? BLUE : RED)));
  document.querySelectorAll("#tqOrder button")[1 - b].click(); await T.until(() => TM().year === q.two[1 - b].m, 8000); await W(100);
  T.check("a tap on the other shows it", TM().year === q.two[1 - b].m && q.two[1 - b].p.every(p => TM().game.fill(p) === (b ? RED : BLUE)));
  await next(); b = big(); chips()[1 - b].click(); await W(150); T.check("the smaller: none", G().total === 100 && /It was the other one/.test($("tqSub").textContent));
  while (G().results.length < 20) { await next(); chips()[0].click(); await W(50); }
  const two = G().results.map(r => r.q.two.map(x => x.n).sort().join("|")), sizes = G().results.map(r => { const [x, y] = r.q.two; return Math.max(x.k, y.k) / Math.min(x.k, y.k); });
  T.check("twenty pairs, all different, each a quarter bigger at least", new Set(two).size === 20 && sizes.every(s => s >= 1.25), sizes.map(s => s.toFixed(1)).join());
  T.check("...and no empire over and over", Math.max(...Object.values(two.join("|").split("|").reduce((m, n) => ({ ...m, [n]: (m[n] || 0) + 1 }), {}))) <= 2);
  await next(); $("tqReviewBtn").click(); await W(150); $("tqReview").querySelectorAll("li button")[0].click(); await T.until(() => $("tqReview").hidden && G().q && document.querySelectorAll("#tqOrder li").length === 2, 8000);
  T.check("the review shows the two again", G().q === G().results[0].q && !!$("tqRevNext"));
});
