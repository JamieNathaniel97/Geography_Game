// The lakes games (World_features_games.md, F1): from More games › Lakes, every set loads; a whole Find the lake game
// (every natural lake) where a tap on each lake's own anchor (or its circle) is right; after the game a lake's card opens;
// the names accepted when typing (other names, no accents); the African Great Lakes start on Africa's map.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main;
  const settle = async () => { for (let i = 0, k = ""; i < 40; i++) { await W(60); const n = m.t.x + "," + m.t.y + "," + m.t.k; if (n === k) return; k = n; } };
  const pointOf = c => { const r = m.hits.rings && m.hits.rings.find(h => h.c === c); if (r) return [r.x, r.y]; return m.projection()(c.anchor); };
  const open = async (set, mode = "find", region = "world") => {
    $("menuBtn").click(); await W(300);
    $("moreBtn").click(); await W(300);
    $("lkOpen").click(); await W(400);
    $("lkGame").querySelector(`[data-v="${mode}"]`).click(); await W(150);
    $("lkSet").querySelector(`[data-v="${set}"]`).click(); await W(250);
    if (!$("lkRegionField").hidden) { $("lkRegion").querySelector(`[data-v="${region}"]`).click(); await W(250); }
    const hint = $("lkSetHint").textContent;
    $("lkStart").click();
    await T.until(() => GG.debug.geo && GG.debug.geo.kind === "lakes" && $("setup").hidden, 15000);
    await W(500);
    return hint;
  };
  // 1. the sets' sizes (shown in the panel)
  const L = await (await fetch("data/lakes-game.json")).json();
  for (const [set, n] of [["great", 5], ["african", 7], ["largest", 50]])
    T.eq(`set "${set}" has ${n} lakes`, L.lakes.filter(l => l.sets.includes(set)).length, n);
  // 2. the African Great Lakes: Africa's map (a region game), 7 lakes
  const h = await open("african");
  T.eq("the lakes map loads", GG.debug.geo.kind, "lakes");
  T.eq("the African Great Lakes start on Africa's map", GG.debug.geo.countries.length, 7);
  T.check("the Africa region is cropped", !!m.crop);
  // 3. a whole Find the lake game over every natural lake, on the flat world map: tap each target where it is
  await open("all");
  if (m.mode !== "flat") { $("viewBtn").click(); await W(800); }
  const total = GG.debug.quiz().total;
  let good = 0; const bad = [];
  for (let i = 0; i < total; i++) {
    const t = GG.debug.quiz().target; if (!t) break;
    const b = t.bounds; m.lookAt ? m.lookAt((b[0][0] + b[1][0]) / 2, (b[0][1] + b[1][1]) / 2, Math.max(8, 6 * Math.max(b[1][0] - b[0][0], b[1][1] - b[0][1])), false) : null;
    await settle();
    const p = pointOf(t); T.tap(p[0], p[1]); await W(120);
    if (GG.debug.quiz().state[t.iso] === "good") good++; else bad.push(t.name);
  }
  T.metric("lakes found by a tap on their anchor", good);
  T.check(`every lake is found by a tap on it (${good}/${total})`, good === total, bad.slice(0, 8).join(", "));
  // 4. after the game: a lake's card
  await W(400);
  const c = GG.debug.geo.countries.find(x => x.name === "Lake Baikal");
  if (c) { m.lookAt && m.lookAt(108, 53.5, 20, false); await settle(); const p = pointOf(c); T.tap(p[0], p[1]); await W(300);
    T.eq("after the game, a tap on Lake Baikal opens its card", T.card(), "Lake Baikal"); }
  // 5. names accepted when typing
  const ok = (name, typed) => { const x = GG.debug.geo.countries.find(l => l.name === name); return !!(x && GG.nameMatches(x, typed, "names")); };
  for (const [name, typed] of [["Lake Malawi", "Lake Nyasa"], ["Lake Malawi", "malawi"], ["Vänern", "Vanern"], ["Lake Turkana", "Lake Rudolf"],
    ["Caspian Sea", "caspian"], ["Lake Titicaca", "Titicaca"], ["Lake Geneva", "Lac Leman"]])
    T.check(`"${typed}" is accepted for ${name}`, ok(name, typed));
  T.check(`"Lake Victoria" isn't accepted for Lake Malawi`, !ok("Lake Malawi", "Lake Victoria"));
});
