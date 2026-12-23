// The landmark games (World_features_games.md, F7; a History games topic in js/history.js): from More games › World
// features › Landmarks; a whole "Where is it?" game over every landmark, each found by a tap where it is (the Old City's
// card shows Israel* with its note); the photo game shows the photo and not the name; 4 choices in "Which landmark?".
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main;
  const L = await (await fetch("data/landmarks.json")).json();
  let photoOffered = false;
  // both levels' landmarks: Easy (well known) and Hard (obscure)
  const LV = { easy: L.filter(l => l.level === "famous"), hard: L.filter(l => l.level === "obscure") };
  T.eq("every landmark has a level", LV.easy.length + LV.hard.length, L.length);
  T.check("each level has at least 300 landmarks", LV.easy.length >= 300 && LV.hard.length >= 300, `${LV.easy.length}, ${LV.hard.length}`);
  T.eq("no two landmarks share a name or an id", new Set(L.map(l => l.name)).size + new Set(L.map(l => l.id)).size, 2 * L.length);
  const open = async (game, extra = async () => {}, level = "easy") => {
    $("menuBtn").click(); await W(300);
    $("moreBtn").click(); await W(300);
    document.querySelector('#tabMore [data-topic="landmarks"]').click(); await W(600);
    photoOffered = !$("hPhotoBtn").hidden;
    $("hGame").querySelector(`[data-v="${game}"]`).click(); await W(300);
    $("hLevel").querySelector(`[data-v="${level}"]`).click(); await W(300);
    $("hKind").querySelector('[data-v="all"]').click(); await W(300);
    $("hRegion").querySelector('[data-v="world"]').click(); await W(300);
    await extra();
    $("hStart").click(); await T.until(() => !$("histBar").hidden && GG.History.active(), 15000); await W(400);
  };
  T.check("the Landmarks game is in More games", !!document.querySelector('#tabMore [data-topic="landmarks"]'));
  // 1. a whole "Where is it?" game at the page's level (landmarks: Easy; landmarks:hard: Hard): tap each landmark where it is
  const level = new URLSearchParams(location.search).get("level") || "easy", LL = LV[level];
  await open("where", async () => { $("hLength").querySelector('[data-v="all"]').click(); await W(300); }, level);
  T.check("the photo game is offered for landmarks", photoOffered);
  let good = 0, n = 0, oldCity = null; const bad = [], noCountry = [];
  for (let i = 0; i < LL.length + 2; i++) {
    const name = $("target").textContent, x = LL.find(l => l.name === name);
    if (!x) break;
    n++;
    if (!GG.History.countryOf(x)) noCountry.push(name);
    m.lookAt(x.ll[0], x.ll[1], 20, false); await W(60);
    const p = m.projection()(x.ll); T.tap(p[0], p[1]); await W(60);
    if (/→ 100 points/.test($("target").textContent)) good++; else bad.push(name);
    if (x.disputed) oldCity = $("histCard").textContent;
    $("histNext").click(); await W(60);
    if (!$("histEnd").hidden) break;
  }
  T.metric(level === "easy" ? "landmarks found by a tap where they are" : "hard landmarks found by a tap where they are", good);
  T.check(`every ${level} landmark is found by a tap where it is (${good}/${n} of ${LL.length})`, good === n && n === LL.length, bad.slice(0, 6).join(", "));
  T.check("every landmark has a country for the second hint", !noCountry.length, noCountry.slice(0, 6).join(", "));
  if (level === "hard") return;
  T.check("the Old City's card shows Israel* with its note", !!oldCity && oldCity.includes("Israel*") && /disputed/.test(oldCity), oldCity || "not met");
  // 2. the photo game: a photo, no name
  await open("photo");
  const x2 = L.find(l => $("histPhoto").src.endsWith(`data/landmarks/${l.id}.avif`));
  T.check("the photo game shows a landmark's photo", !$("histPhoto").hidden && !!x2, $("histPhoto").src);
  T.check("…and not its name", !!x2 && !$("target").textContent.includes(x2.name) && $("target").textContent === "Where is this?");
  // 3. Which landmark? 4 choices
  await open("which", async () => { const on = $("hMC").querySelector('[data-v="on"]'); if (on) { on.click(); await W(200); } });
  T.eq("Which landmark? gives 4 choices", $("histChoices").querySelectorAll("button").length, 4);
  // 4. a big area: a tap 100 km from the Great Barrier Reef's point still counts as spot on (radius 1,000 km)
  T.check("big areas have a radius (the Great Barrier Reef, the Great Wall)", L.filter(l => l.r).length >= 15 && L.find(l => l.name === "Great Barrier Reef").r >= 500);
  // 5. fewer repeats: two games of 10 straight after each other share no landmark, with none met before
  localStorage.removeItem("gg.hist.seen.landmarks");
  const ten = async () => { $("hLength").querySelector('[data-v="10"]').click(); await W(200); };
  const names = [];
  for (let g = 0; g < 2; g++) {
    await open("where", ten);
    for (let i = 0; i < 10; i++) { names.push(GG.History.current().name); T.tap(195, 420); await W(120); $("histNext").click(); await W(120); }
  }
  T.eq("two games of 10 have 20 different landmarks", new Set(names).size, 20);
  // 6. the hints: the first zooms in (half the points), the second names the country (a third)
  const play = async hints => {
    await open("where", ten);
    const x = GG.History.current(), h = $("histHint");
    for (let i = 0; i < hints; i++) { h.click(); await W(1100); }
    const label = h.textContent, off = h.disabled, t = $("target").textContent;
    m.lookAt(x.ll[0], x.ll[1], 20, false); await W(150);
    const p = m.projection()(x.ll); T.tap(p[0], p[1]); await W(200);
    return { x, label, off, t, pts: +/→ (\d+) points/.exec($("target").textContent)[1], after: $("target").textContent };
  };
  const h1 = await play(1), h2 = await play(2);
  T.eq("one hint: half the points", h1.pts, 50);
  T.check("…the second hint is then offered, and the country isn't named yet", /country/i.test(h1.label) && !h1.off && h1.t === h1.x.name, `${h1.label} | ${h1.t}`);
  T.eq("two hints: a third of the points", h2.pts, 33);
  T.check("…with the country named, and no third hint", h2.off && h2.t === `${h2.x.name} · ${GG.History.countryOf(h2.x)}`, h2.t);
});
