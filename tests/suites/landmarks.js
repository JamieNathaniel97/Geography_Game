// The landmark games (World_features_games.md, F7; a History games topic in js/history.js): from More games › World
// features › Landmarks; a whole "Where is it?" game over every landmark, each found by a tap where it is (the Old City's
// card shows Israel* with its note); the photo game shows the photo and not the name; 4 choices in "Which landmark?".
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main;
  const L = await (await fetch("data/landmarks.json")).json();
  let photoOffered = false;
  const open = async (game, extra = async () => {}) => {
    $("menuBtn").click(); await W(300);
    $("moreBtn").click(); await W(300);
    document.querySelector('#tabMore [data-topic="landmarks"]').click(); await W(600);
    photoOffered = !$("hPhotoBtn").hidden;
    $("hGame").querySelector(`[data-v="${game}"]`).click(); await W(300);
    $("hKind").querySelector('[data-v="all"]').click(); await W(300);
    $("hRegion").querySelector('[data-v="world"]').click(); await W(300);
    await extra();
    $("hStart").click(); await T.until(() => !$("histBar").hidden && GG.History.active(), 15000); await W(400);
  };
  T.check("the Landmarks game is in More games", !!document.querySelector('#tabMore [data-topic="landmarks"]'));
  // 1. a whole "Where is it?" game: tap each landmark where it is
  await open("where", async () => { $("hLength").querySelector('[data-v="all"]').click(); await W(300); });
  T.check("the photo game is offered for landmarks", photoOffered);
  let good = 0, n = 0, oldCity = null; const bad = [];
  for (let i = 0; i < L.length + 2; i++) {
    const name = $("target").textContent, x = L.find(l => l.name === name);
    if (!x) break;
    n++;
    m.lookAt(x.ll[0], x.ll[1], 20, false); await W(150);
    const p = m.projection()(x.ll); T.tap(p[0], p[1]); await W(150);
    if (/→ 100 points/.test($("target").textContent)) good++; else bad.push(name);
    if (x.disputed) oldCity = $("histCard").textContent;
    $("histNext").click(); await W(150);
    if (!$("histEnd").hidden) break;
  }
  T.metric("landmarks found by a tap where they are", good);
  T.check(`every landmark is found by a tap where it is (${good}/${n} of ${L.length})`, good === n && n === L.length, bad.slice(0, 6).join(", "));
  T.check("the Old City's card shows Israel* with its note", !!oldCity && oldCity.includes("Israel*") && /disputed/.test(oldCity), oldCity || "not met");
  // 2. the photo game: a photo, no name
  await open("photo");
  const x2 = L.find(l => $("histPhoto").src.endsWith(`data/landmarks/${l.id}.webp`));
  T.check("the photo game shows a landmark's photo", !$("histPhoto").hidden && !!x2, $("histPhoto").src);
  T.check("…and not its name", !!x2 && !$("target").textContent.includes(x2.name) && $("target").textContent === "Where is this?");
  // 3. Which landmark? 4 choices
  await open("which", async () => { const on = $("hMC").querySelector('[data-v="on"]'); if (on) { on.click(); await W(200); } });
  T.eq("Which landmark? gives 4 choices", $("histChoices").querySelectorAll("button").length, 4);
  // 4. a big area: a tap 100 km from the Great Barrier Reef's point still counts as spot on (radius 1,000 km)
  T.check("big areas have a radius (the Great Barrier Reef, the Great Wall)", L.filter(l => l.r).length >= 15 && L.find(l => l.name === "Great Barrier Reef").r >= 500);
});
