// The Countries of 1914, 1938 and 1960 (Empires_and_wars.md, T5f; tools/build_hist_countries.py): from More games ›
// History; each year loads its states; a whole Find the country game where a tap on each state's anchor is right;
// a colony counts as its ruler (a tap on India in 1914 is the United Kingdom); after the game a state's card opens; the
// names then are accepted (Persia, Siam, Austria-Hungary...).
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main;
  const settle = async () => { for (let i = 0, k = ""; i < 40; i++) { await W(60); const n = m.t.x + "," + m.t.y + "," + m.t.k; if (n === k) return; k = n; } };
  const pointOf = c => { const r = m.hits.rings && m.hits.rings.find(h => h.c === c); if (r) return [r.x, r.y]; return m.projection()(c.anchorLL || c.anchor); };
  const open = async (year, mode = "find") => {
    $("menuBtn").click(); await W(300);
    $("moreBtn").click(); await W(300);
    $("hcOpen").click(); await W(400);
    $("hcGame").querySelector(`[data-v="${mode}"]`).click(); await W(150);
    $("hcYear").querySelector(`[data-v="${year}"]`).click(); await W(250);
    $("hcStart").click();
    await T.until(() => GG.debug.geo && GG.debug.geo.kind === "hc" && GG.debug.geo.year === year && $("setup").hidden, 15000);
    await W(500);
  };
  const D = await (await fetch("data/hist-countries.json")).json();
  for (const [y, lo, hi] of [[1914, 50, 65], [1938, 65, 80], [1960, 100, 125]])
    T.check(`${y} has a fair number of sovereign states (${D.years[y].states.length})`, D.years[y].states.length >= lo && D.years[y].states.length <= hi);
  // each year's own borders, and every shape the right way round (a reversed one is the whole world but itself)
  for (const y of [1914, 1938, 1960]) {
    const L = await GG.loadHistCountries(GG.debug.geo, y), bad = L.countries.filter(c => { const f = L.f50.find(q => q.id === c.id && q.c === c); return !f || d3.geoArea(f) > 3; });
    T.check(`${y} has its borders (${L.borders50.coordinates.length} lines)`, L.borders50.coordinates.length > 200 && L.borders110 === L.borders50);
    T.check(`${y}: every state's shape is the right way round`, !bad.length, bad.map(c => c.name).slice(0, 6).join(", "));
  }
  // 1914: a whole Find game, a tap on each state's anchor
  await open(1914);
  T.check("there's no Borders button here, and the borders show", $("bordersBtn").hidden && m.borders);
  T.eq("the 1914 map loads", GG.debug.geo.countries.length, D.years[1914].states.length);
  if (m.mode !== "flat") { $("viewBtn").click(); await W(800); }
  const total = GG.debug.quiz().total;
  let good = 0; const bad = [];
  for (let i = 0; i < total; i++) {
    const t = GG.debug.quiz().target; if (!t) break;
    const a = t.anchorLL || t.anchor;
    m.lookAt(a[0], a[1], t.ring ? 6 : 20, false); await settle();
    const p = pointOf(t); T.tap(p[0], p[1]); await W(120);
    if (GG.debug.quiz().state[t.iso] === "good") good++; else bad.push(t.name);
  }
  T.metric("countries of 1914 found by a tap", good);
  T.check(`every state of 1914 is found by a tap on it (${good}/${total})`, good === total, bad.slice(0, 8).join(", "));
  // after the game: a tap on India is the United Kingdom (colonies count as their ruler), with its card
  await W(400);
  m.lookAt(78, 22, 30, false); await settle();
  const pi = m.projection()([78, 22]); T.tap(pi[0], pi[1]); await W(400);
  T.eq("a tap on India in 1914 is the United Kingdom (British Empire)", T.card(), "United Kingdom (British Empire)");
  // names then
  const ok = (name, typed) => { const x = GG.debug.geo.countries.find(c => c.name === name); return !!(x && GG.nameMatches(x, typed, "names")); };
  for (const [name, typed] of [["Persia", "Persia"], ["Persia", "Iran"], ["Siam", "Siam"], ["Austria-Hungary", "Austria Hungary"], ["Ottoman Empire", "Ottomans"],
    ["German Empire", "Germany"], ["United Kingdom (British Empire)", "British Empire"]])
    T.check(`"${typed}" is accepted for ${name}`, ok(name, typed));
  // 1960: West and East Germany, and Nigeria on its own (not in British Africa)
  await open(1960);
  const names = GG.debug.geo.countries.map(c => c.name);
  T.check("1960 has West Germany, East Germany and Nigeria", ["West Germany", "East Germany", "Nigeria"].every(n => names.includes(n)));
  await open(1938);
  T.check("1938 has Czechoslovakia and no Austria", GG.debug.geo.countries.some(c => c.name === "Czechoslovakia") && !GG.debug.geo.countries.some(c => c.name === "Austria"));
  // the player's own Borders setting: off elsewhere, not here, and back as it was afterwards
  await T.start("find", "world", "flat", "world");
  T.check("another game has the Borders button", !$("bordersBtn").hidden && m.borders);
  $("bordersBtn").click(); await W(200);
  T.check("it switches the borders off", !m.borders);
  await T.start("find", "world", "flat", "hc");
  T.check("the borders show here with that setting off", m.borders && $("bordersBtn").hidden);
  await T.start("find", "world", "flat", "world");
  T.check("the setting is still off in the next game", !m.borders && !$("bordersBtn").hidden);
  $("bordersBtn").click();
});
