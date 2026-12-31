// The time machine's games with points and settings (js/tmgames.js; data/quizzes.json): Enemies of..., Name the empire,
// Which year is it? Their data against the map, the settings page, a right and a wrong answer, the score, and the review.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main, TM = () => GG.TimeMachine, G = () => GG.TmGames.state, RED = "#d64541", GREEN = "#2e9e5b", BLUE = "#2f6fd6", AMBER = "#e3a21a";
  const D = await (await fetch("data/quizzes.json")).json(), idx = await (await fetch("data/history/index.json")).json();
  const chip = t => [...document.querySelectorAll("#tqChoices .chip")].find(b => b.textContent === t);
  const inside = p => {
    const r = TM().rows.find(x => x.p === p); if (!r) return null;
    const c = d3.geoCentroid(r.g), top = ll => { const h = TM().rowsAt(ll)[0]; return h && h.p === p; }; if (top(c)) return c;
    const [[w, s], [e, n]] = r.b;
    for (let i = 1; i < 16; i++) for (let j = 1; j < 16; j++) { const ll = [w + (e - w) * i / 16, s + (n - s) * j / 16]; if (top(ll)) return ll; }
    return null;
  };
  const tapAt = ll => GG.TmGames.tap(ll, TM().rowsAt(ll));
  const page = async k => {
    if (TM().active()) { $("tmExit").click(); await W(400); } else { $("menuBtn").click(); await W(300); $("moreBtn").click(); await W(300); }
    if ($("tabMore").hidden) { $("moreBtn").click(); await W(300); }
    document.querySelector(`#tabMore [data-tq="${k}"]`).click(); await W(400);
  };
  const set = async (id, v) => { $(id).querySelector(`[data-v="${v}"]`).click(); await W(200); };
  const go = async () => { $("tqpStart").click(); return T.until(() => TM().active() && G().q && !G().done, 20000); };
  const next = async () => { const n = G().results.length; $("tqNext").click(); await T.until(() => (G().q && !G().done) || (!G().q && G().results.length === n && $("tqAgain")), 10000); };

  // the data: every state asked about is on the map in its year
  const era = {}, on = async y => { const e = idx.eras.find(q => y >= q.from && y <= q.to); era[e.file] = era[e.file] || (await (await fetch("data/history/" + e.file)).json()).rows; return new Set(era[e.file].filter(r => r[1] <= y && r[2] >= y).map(r => r[0])); };
  const lost = [], twice = [];
  for (const q of D.name) { const s = await on(q.y); if (!q.p.length || !q.p.every(p => s.has(p))) lost.push(q.n); }
  for (const q of D.foes) {
    const s = await on(q.y), all = [q.p, ...q.f].flat(); if (![...all, ...q.a].every(p => s.has(p))) lost.push(`${q.n} ${q.y}`);
    if (new Set([...all, ...q.a]).size !== all.length + q.a.length || q.f.length < 2) twice.push(`${q.n} ${q.y}`);
  }
  T.check(`every state in the ${D.name.length} empires and ${D.foes.length} enemies questions is on the map in its year`, !lost.length, lost.join("; "));
  T.check("an enemies question has two or more to find, none of them twice", !twice.length, twice.join("; "));
  T.check("each has a region and a line for after", [...D.name, ...D.foes].every(q => q.r.length && q.l.length > 10));
  T.check("the stretches of years with the same map cover every year once", D.years[0][0] === idx.start && D.years[D.years.length - 1][1] === idx.end && D.years.every(([a, b], i) => a <= b && (!i || a === D.years[i - 1][1] + 1)));
  const P = GG.TmGames.yearPoints;
  T.check("points for a year: 100 right, about 70 ten years out, 10 five hundred years out, never below 0", P(0) === 100 && Math.abs(P(10) - 70) < 3 && Math.abs(P(500) - 10) < 3 && P(4000) === 0, [0, 10, 500, 4000].map(P).join());

  // 1. Name the empire: its settings, 4 choices
  await page("name");
  T.check("a game's settings come first", !$("tqPanel").hidden && $("moreTitle").textContent === "Name the empire" && !$("tqpRegionField").hidden && !$("tqpAnswerField").hidden);
  await set("tqpEra", "medieval"); await set("tqpRounds", "10"); await set("tqpAnswer", "pick");
  T.check("...a choice with too few is greyed out", $("tqpRegion").querySelector('[data-v="oceania"]').disabled && !$("tqpRegion").querySelector('[data-v="asia"]').disabled);
  await set("tqpRegion", "asia");
  T.check("Name the empire starts", await go());
  let q = G().q;
  T.check("...on an empire of the era and region chosen", q.y >= 500 && q.y < 1500 && q.r.includes("asia"), `${q.n} ${q.y}`);
  T.check("...coloured in, the rest grey, with no names and no slider", TM().game.fill(q.p[0]) === RED && TM().game.fill(TM().rows.find(r => !q.p.includes(r.p)).p) !== RED && !TM().game.names && $("tmBar").hidden);
  const four = [...document.querySelectorAll("#tqChoices .tqc")];
  T.check("...with 4 different choices, one of them right", new Set(four.map(b => b.textContent)).size === 4 && four.filter(b => b.textContent === q.n).length === 1);
  four.find(b => b.textContent === q.n).click(); await W(200);
  T.check("the right one: 100 points, and the names come on", G().total === 100 && G().done && TM().game.fill(q.p[0]) === GREEN && TM().game.names);
  T.check("...the choices are still there, marked", document.querySelector("#tqChoices .tqc.right").textContent === q.n && document.querySelectorAll("#tqChoices .tqc").length === 4);
  await next(); q = G().q;
  T.check("the next one has its names off again", !TM().game.names);
  [...document.querySelectorAll("#tqChoices .tqc")].find(b => b.textContent !== q.n).click(); await W(200);
  T.check("a wrong one: no points, and the answer is given", G().total === 100 && $("tqSub").textContent.includes(q.n) && !!document.querySelector("#tqChoices .tqc.wrong"), $("tqSub").textContent);

  // typing
  await page("name"); await set("tqpEra", "all"); await set("tqpRegion", "world"); await set("tqpAnswer", "type"); await go(); q = G().q;
  const type = t => { $("tqType").value = t; $("tqType").dispatchEvent(new Event("input", { bubbles: true })); };
  type("Zzz"); T.check("typing: a wrong name isn't taken", !G().done); type((q.a[0] || q.n).toLowerCase()); await W(200);
  T.check(`...another name for it is (${q.a[0]} for ${q.n})`, G().done && G().total === 100);
  const accepts = (n, t) => { const x = D.name.find(z => z.n === n); return !!GG.nameMatches({ name: x.n, names: [x.n, ...x.a] }, t); };
  const no = [["Roman Empire", "Rome"], ["Byzantine Empire", "Byzantium"], ["Ottoman Empire", "ottomans"], ["Mali Empire", "mali"], ["Mongol Empire", "Mongols"], ["Soviet Union", "USSR"], ["Haudenosaunee Confederacy", "Iroquois"], ["Tang dynasty", "tang"], ["Sasanian Empire", "sassanid empire"]].filter(([n, t]) => !accepts(n, t));
  T.check("...so are the names people use", !no.length, no.join("; "));
  await next(); $("tqSkip").click(); await W(150);
  T.check("Don't know gives the answer", G().done && G().total === 100 && $("tqSub").textContent.includes(G().q.n));

  // 2. Enemies of...
  await page("foes");
  T.check("Enemies of… has no way of answering to choose", $("tqpAnswerField").hidden && !$("tqpRegionField").hidden);
  await set("tqpEra", "all"); await set("tqpRegion", "world"); await set("tqpRounds", "5"); T.check("it starts", await go());
  q = G().q;
  T.check("the state asked about is blue", TM().game.fill(q.p[0]) === BLUE && TM().game.fill(q.f[0][0]) !== RED);
  let first = q.f.findIndex(f => inside(f[0]));
  tapAt(inside(q.f[first][0])); await W(100);
  T.check("an enemy tapped goes red", TM().game.fill(q.f[first][0]) === RED && G().q.got.size === 1);
  if (!G().done) {
    const known = new Set([q.p, ...q.f, q.a].flat()), other = TM().rows.find(r => !known.has(r.p) && inside(r.p) && TM().rowsAt(inside(r.p)).every(h => !known.has(h.p)));
    tapAt(inside(other.p)); await W(100);
    T.check("another state is wrong, and the game goes on", G().q.wrong.size === 1 && !G().done);
    $("tqGive").click(); await W(200);
    T.eq("Show the rest: the share found, 10 off for the wrong one", G().total, Math.max(0, Math.round(100 / q.f.length) - 10));
    T.check("...and those missed go yellow", q.f.every((f, i) => TM().game.fill(f[0]) === (i === first ? RED : AMBER)));
  }
  // every enemy found ends the question by itself; to the end, all right
  while (G().results.length < G().rounds) {
    await next(); q = G().q; const before = G().total;
    q.f.forEach(f => GG.TmGames.tap([0, 0], [{ p: f[f.length - 1] }])); await W(100); // (a tap on a colony counts as its ruler)
    if (!G().done || G().total !== before + 100) { T.check(`finding them all gives 100 (${q.n})`, false, G().total); break; }
  }
  T.check("finding them all ends the question, with 100 points", G().results.length === 5 && G().results.slice(1).every(r => r.points === 100));
  $("tqNext").click(); await T.until(() => $("tqReviewBtn"), 5000);
  T.check("the score at the end, and a best score kept", $("tqPrompt").textContent.includes("of 500 points") && JSON.parse(localStorage.getItem("gg.tq.v1"))["foes.5"] === G().total, $("tqPrompt").textContent);

  // the review: the list, an answer on the map again, and Back all the way
  $("tqReviewBtn").click(); await W(150);
  T.eq("the review lists every answer", $("tqReview").querySelectorAll("li").length, 5);
  $("tqReview").querySelectorAll("li button")[2].click(); await T.until(() => $("tqReview").hidden && G().q, 5000); q = G().results[2].q;
  T.check("one of them on the map again: its year, its colours, what was said", TM().year === q.y && TM().game.fill(q.p[0]) === BLUE && TM().game.fill(q.f[0][0]) === RED && $("tqPrompt").textContent.includes(String(Math.abs(q.y))));
  $("tqRevNext").click(); await T.until(() => G().reviewing === 3 && G().q === G().results[3].q, 5000);
  T.check("‹ › go through them", TM().year === G().results[3].q.y);
  GG.TmGames.back(); await W(100); T.check("the phone's Back: the list again", !$("tqReview").hidden);
  GG.TmGames.back(); await W(100); T.check("...then the score", $("tqReview").hidden && !!$("tqAgain") && !GG.TmGames.back());

  // 3. Which year is it?
  await page("year");
  T.check("Which year is it? has an era and a number of rounds", $("tqpAnswerField").hidden && $("tqpRegionField").hidden && $("tqpEra").children.length === 6);
  await set("tqpEra", "early"); await set("tqpRounds", "5"); T.check("it starts", await go());
  q = G().q;
  T.check("...in the era chosen, with the year nowhere to be seen", q.y >= 1500 && q.y < 1800 && !$("tqBar").textContent.includes(String(q.y)) && $("tmBar").hidden && !TM().game.names);
  const slide = y => { const v0 = TM().valueOf(1500), v1 = TM().valueOf(1799); $("tqRange").value = 1000 * (TM().valueOf(y) - v0) / (v1 - v0); $("tqRange").dispatchEvent(new Event("input", { bubbles: true })); while (G().q.guess < y) $("tqUp").click(); while (G().q.guess > y) $("tqDown").click(); };
  slide(q.y); T.check("the slider and ‹ › reach any year", G().q.guess === q.y && $("tqSay").textContent === `It's ${q.y}`, $("tqSay").textContent);
  $("tqSay").click(); await W(200);
  T.check("the right year: 100 points, and the names come on", G().total === 100 && TM().game.names && $("tqSub").textContent.includes(String(q.y)));
  await next(); q = G().q; const far = q.same[1] + 40 < 1800 ? q.same[1] + 40 : q.same[0] - 40; slide(far); $("tqSay").click(); await W(200);
  T.eq("40 years out: the points for 40 years", G().total, 100 + P(40));
  await next(); q = G().q; $("tqHint").click(); await W(100);
  T.check("the hint names the largest state", /largest state: /.test($("tqSub").textContent) && TM().game.fill(G().q.hint) === RED); slide(q.y); const had = G().total; $("tqSay").click(); await W(200);
  T.eq("...for half the points", G().total, had + 50);
  $("tmExit").click(); await W(500);
  T.check("leaving puts it all away", !TM().active() && $("tqBar").hidden && $("tqReview").hidden && !m.overlay);
});
