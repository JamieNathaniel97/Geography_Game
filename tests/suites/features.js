// The World features games beyond the lakes (World_features_games.md, F4, F5, F6; tools/build_features_game.py): from
// More games › Seas / Islands / Deserts and regions, the shared panel shows each family's own sets; a whole Find game
// per family where a tap on each one's anchor (or its circle) is right; after the game a card opens; typed names;
// the Lakes panel still has the lakes' sets afterwards.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main;
  const settle = async () => { for (let i = 0, k = ""; i < 40; i++) { await W(60); const n = m.t.x + "," + m.t.y + "," + m.t.k; if (n === k) return; k = n; } };
  // (on the wrapping flat map, the copy of the point that's on screen)
  const pointOf = c => {
    const r = m.hits.rings && m.hits.rings.find(h => h.c === c); if (r) return [r.x, r.y];
    const p = m.projection()(c.anchorLL || c.anchor), dx = m.mode === "flat" ? m.copies().map(d => p[0] + d) : [p[0]];
    return [dx.sort((a, b) => Math.abs(a - m.w / 2) - Math.abs(b - m.w / 2))[0], p[1]];
  };
  const panel = async (btn) => {
    if (!$("results").hidden) { $("reviewBtn").click(); await W(200); } // (a finished game's results, a card: closed first)
    if (!$("learnCard").hidden) { $("lcClose").click(); await W(200); }
    $("menuBtn").click(); await W(300);
    $("moreBtn").click(); await W(300);
    $(btn).click(); await W(400);
  };
  const open = async (btn, fam, set, mode = "find", region = "world") => {
    await panel(btn);
    $("lkGame").querySelector(`[data-v="${mode}"]`).click(); await W(150);
    $("lkSet").querySelector(`[data-v="${set}"]`).click(); await W(250);
    if (!$("lkRegionField").hidden) { $("lkRegion").querySelector(`[data-v="${region}"]`).click(); await W(250); }
    const hint = $("lkSetHint").textContent;
    $("lkStart").click();
    await T.until(() => GG.debug.geo && GG.debug.geo.kind === fam && $("setup").hidden, 15000);
    await W(500);
    return hint;
  };
  // a whole Find game: tap each target at its anchor
  const playAll = async (label) => {
    if (m.mode !== "flat") { $("viewBtn").click(); await W(800); }
    const total = GG.debug.quiz().total;
    let good = 0; const bad = [];
    for (let i = 0; i < total; i++) {
      const t = GG.debug.quiz().target; if (!t) break;
      m.lookAt(t.anchorLL[0], t.anchorLL[1], 25, false);
      await settle();
      const p = pointOf(t); T.tap(p[0], p[1]); await W(120);
      if (GG.debug.quiz().state[t.iso] === "good") good++; else { bad.push(t.name); if (bad.length > 3) break; } // (a miss leaves the target: stop soon)
    }
    T.check(`${label}: every one is found by a tap on it (${good}/${total})`, good === total && total > 0, bad.slice(0, 8).join(", "));
  };
  // 1. the panel: each family's own sets
  await panel("seaOpen");
  T.eq("Seas: the panel's title", $("setupTitle").textContent, "Seas, gulfs and bays");
  T.eq("Seas: its sets", [...$("lkSet").querySelectorAll("button")].map(b => b.dataset.v).join(","), "oceans,big,med,gulfs,all");
  T.check("Seas: no region choice", $("lkRegionField").hidden);
  T.eq("Seas: the game buttons", $("lkGame").textContent, "Find the seaName the seas");
  $("setup").hidden = true; await W(200);
  // 2. the Mediterranean: a whole Find game, then a card
  await open("seaOpen", "seas", "med");
  T.eq("the Mediterranean's seas", GG.debug.geo.countries.length, 12);
  await playAll("The Mediterranean");
  await W(400);
  const adr = GG.debug.geo.countries.find(x => x.name === "Adriatic Sea");
  m.lookAt(adr.anchorLL[0], adr.anchorLL[1], 25, false); await settle();
  { const p = pointOf(adr); T.tap(p[0], p[1]); await W(300); }
  T.eq("after the game, a tap on the Adriatic opens its card", T.card(), "Adriatic Sea");
  // 3. the 30 largest islands, Europe: then all of them on the world map
  const hi = await open("islOpen", "islands", "largest", "find", "europe");
  T.check("Islands in Europe: Great Britain, Ireland, Iceland...", ["Great Britain", "Ireland", "Iceland"].every(n => GG.debug.geo.countries.some(c => c.name === n)), hi);
  await open("islOpen", "islands", "largest");
  T.eq("the 30 largest islands", GG.debug.geo.countries.length, 30);
  await playAll("30 largest islands");
  await open("rgOpen", "regions", "deserts");
  T.check("Deserts: the Sahara and the Gobi", ["Sahara", "Gobi Desert"].every(n => GG.debug.geo.countries.some(c => c.name === n)));
  T.check("Deserts: the Libyan Desert is left out (it's in the Sahara)", !GG.debug.geo.countries.some(c => c.name === "Libyan Desert"));
  await playAll("Deserts");
  // 5. names accepted when typing
  await open("rgOpen", "regions", "peninsulas", "name");
  const ok = (name, typed) => { const x = GG.debug.geo.countries.find(l => l.name === name); return !!(x && GG.nameMatches(x, typed, "names")); };
  for (const [name, typed] of [["Iberian Peninsula", "Iberia"], ["Kamchatka Peninsula", "kamchatka"], ["Yucatán Peninsula", "Yucatan"], ["Anatolia", "Asia Minor"]])
    T.check(`"${typed}" is accepted for ${name}`, ok(name, typed));
  // 6. straits (areas): the famous ones, a whole game
  await open("stOpen", "straits", "famous");
  T.eq("the famous straits", GG.debug.geo.countries.length, 37);
  T.check("the Strait of Hormuz has an area (not a point)", (() => { const c = GG.debug.geo.countries.find(x => x.name === "Strait of Hormuz"); return !!(c && /Polygon/.test(c.feature.geometry.type)); })());
  await playAll("Famous straits");
  // 7. rivers (lines): the great rivers, a whole game where a tap on (or near) each river is right
  await open("rvOpen", "rivers", "great");
  T.check("the great rivers are lines", GG.debug.geo.countries.length >= 30 && GG.debug.geo.countries.every(c => /LineString/.test(c.feature.geometry.type)), GG.debug.geo.countries.length + "");
  T.check("the Nile, the Amazon and the Danube are there", ["Nile", "Amazon", "Danube"].every(n => GG.debug.geo.countries.some(c => c.name === n)));
  // a tap well away from every river counts for none
  { m.lookAt(-140, -40, 25, false); await settle(); const t = GG.debug.quiz().target; const p = pointOf({ anchorLL: [-140, -40] }); T.tap(p[0], p[1]); await W(150);
    T.check("a tap in the open sea counts for no river", GG.debug.quiz().target === t && !Object.values(GG.debug.quiz().state).includes("bad")); }
  await playAll("Great rivers");
  await W(400);
  const nile = GG.debug.geo.countries.find(x => x.name === "Nile");
  m.lookAt(nile.anchorLL[0], nile.anchorLL[1], 25, false); await settle();
  { const p = pointOf(nile); T.tap(p[0] + 6, p[1]); await W(300); }
  T.eq("after the game, a tap beside the Nile opens its card", T.card(), "Nile");
  // 8. back to the lakes: their own sets again
  await panel("lkOpen");
  T.eq("Lakes: the panel's title", $("setupTitle").textContent, "Lakes");
  T.check("Lakes: the Great Lakes set is back", !!$("lkSet").querySelector('[data-v="great"]'));
  $("setup").hidden = true;
});
