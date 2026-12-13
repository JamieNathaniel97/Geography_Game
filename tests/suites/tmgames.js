// Games on the time machine's map (js/tmgames.js): Find the empire, Who's at war?, Pick the sides. Each opens from
// More games › History, hides the slider and the names, scores a right and a wrong answer, and gives the map back.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main, TM = () => GG.TimeMachine, G = () => GG.TmGames.state;
  const sides = await (await fetch("data/history/war-sides.json")).json();
  T.metric("wars with both sides on the time machine's map", sides.wars.length);
  // a point inside a state on the map now (its centre, or the first point of a grid over its box that's inside)
  const inside = p => {
    const r = TM().rows.find(x => x.p === p); if (!r) return null;
    const c = d3.geoCentroid(r.g); if (d3.geoContains(r.g, c)) return c;
    const [[w, s], [e, n]] = r.b;
    for (let i = 1; i < 12; i++) for (let j = 1; j < 12; j++) { const ll = [w + (e - w) * i / 12, s + (n - s) * j / 12]; if (d3.geoContains(r.g, ll)) return ll; }
    return null;
  };
  const tapAt = ll => GG.TmGames.tap(ll, TM().rowsAt(ll));
  const open = async id => {
    $("menuBtn").click(); await W(300);
    $("moreBtn").click(); await W(300);
    $(id).click();
    return T.until(() => TM().active() && G().q && !$("tqBar").hidden, 20000);
  };

  // 1. Find the empire
  T.check("Find the empire opens on the time machine's map", await open("tgFind"));
  T.check("the slider is hidden and the names are off", $("tmBar").hidden && TM().game && TM().game.names === false);
  let q = G().q;
  T.check("the question's empire is on the map in its year", q.pol.some(p => TM().rows.some(r => r.p === p)), `${q.n} ${q.y}`);
  // a real tap on the map, on the empire
  m.setMode("flat"); await W(400);
  const ll = inside(q.pol.find(p => TM().rows.some(r => r.p === p)));
  m.lookAt(ll[0], ll[1], 40, false); await W(500);
  const pt = m.projection()(ll); T.tap(pt[0], pt[1]); await W(400);
  T.check(`a tap on ${q.n} is right`, G().good === 1 && G().done, JSON.stringify({ good: G().good, bad: G().bad }));
  $("tqNext").click(); await T.until(() => G().q && !G().done, 8000);
  q = G().q;
  const other = TM().rows.filter(r => !q.pol.includes(r.p) && !r.p.toString().startsWith("(")).sort((a, b) => b.a - a.a)
    .find(r => { const x = inside(r.p); return x && !TM().rowsAt(x).some(h => q.pol.includes(h.p)); });
  tapAt(inside(other.p)); await W(200);
  T.check("a tap on another state is wrong, and the empire is shown", G().bad === 1 && G().done && TM().game.fill(q.pol[0]) === "#2e9e5b");

  // 2. Who's at war?
  $("tqQuit").click(); await W(300);
  T.check("✕ ends the game and gives back the slider", !TM().game && !$("tmBar").hidden && $("tqBar").hidden);
  $("tmExit").click(); await W(500);
  T.check("Who's at war? opens", await open("tgWar"));
  q = G().q;
  T.check("its two states are red and blue", TM().game.fill(q.a[0]) === "#d64541" && TM().game.fill(q.b[0]) === "#2f6fd6");
  T.eq("it offers 4 different wars", new Set([...document.querySelectorAll("#tqChoices .tqc")].map(b => b.textContent)).size, 4);
  [...document.querySelectorAll("#tqChoices .tqc")].find(b => b.textContent === q.n).click(); await W(200);
  T.check("the right war scores", G().good === 1 && G().done);
  $("tqNext").click(); await T.until(() => G().q && !G().done, 8000);
  q = G().q;
  [...document.querySelectorAll("#tqChoices .tqc")].find(b => b.textContent !== q.n).click(); await W(200);
  T.check("a wrong war doesn't, and the right one is marked", G().bad === 1 && !!document.querySelector("#tqChoices .tqc.right"));

  // 3. Pick the sides
  $("tmExit").click(); await W(500);
  T.check("Back leaves the game and the time machine", !TM().active() && $("tqBar").hidden);
  T.check("Pick the sides opens", await open("tgSides"));
  q = G().q;
  T.check("one state on each side starts coloured", TM().game.fill(q.a[0]) === "#d64541" && TM().game.fill(q.b[0]) === "#2f6fd6");
  let unreachable = 0;
  for (const [p, n] of [...q.a.slice(1).map(p => [p, 1]), ...q.b.slice(1).map(p => [p, 2])]) {
    const x = inside(p); if (!x) { unreachable++; continue; }
    const top = TM().rowsAt(x)[0]; if (top.p !== p) { unreachable++; continue; } // (a smaller state on top of it)
    for (let i = 0; i < n; i++) tapAt(x);
  }
  $("tqCheck").click(); await W(200);
  T.check(`colouring every state on its side scores (${q.n}, ${q.a.length + q.b.length} states)`, unreachable ? G().done : G().good === 1, $("tqSub").textContent);
  $("tmExit").click(); await W(500);
  T.check("leaving ends it", !TM().active() && $("tqBar").hidden && !m.overlay);
});
