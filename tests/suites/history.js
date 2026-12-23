// The History games (js/history.js): a "Which person?" game from the menu: no keyboard until the box is tapped, no
// disputed areas' dotted lines; and the names accepted (single names, common misspellings; not a bare number or epithet).
// Fixes of 2026-12-12: places are towns, not buildings or districts (the building stays on the card); the keyboard
// opening (a height-only resize with the box focused) doesn't move the map; a battle's view isn't zoomed in too far;
// multiple choice has 4 choices, the wrong ones from a group the answer is in (Greek philosophers, Roman emperors...).
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main, H = GG.History;
  $("menuBtn").click(); await W(300);
  document.querySelector('#tabMore [data-topic="people"]').click(); await W(600);
  $("hGame").querySelector('[data-v="which"]').click(); await W(400);
  const mc = $("hMC").querySelector('[data-v="off"]'); if (mc) { mc.click(); await W(300); }
  $("hStart").click();
  await T.until(() => !$("histInput").hidden, 15000);
  T.check("the game asks for a typed name", !$("histInput").hidden);
  await W(300);
  T.check("the keyboard doesn't open by itself (the box isn't focused)", document.activeElement !== $("histInput"));
  T.check("no disputed areas' dotted lines in the History games", !m.disputes);
  // the names accepted
  const people = await (await fetch("data/people.json")).json();
  const ok = (name, typed) => { const x = people.find(p => p.name === name); return !!GG.nameMatches({ names: H.namesOf("people", x), name: x.name }, typed, "names"); };
  for (const [name, typed] of [["Jesus Christ", "Jesus"], ["Jesus Christ", "jesus christ"], ["Napoleon", "Napolean"], ["Mahatma Gandhi", "Ghandi"],
    ["Albert Einstein", "Einstein"], ["Galileo Galilei", "Galileo"], ["Elvis Presley", "Elvis"], ["Mao Zedong", "Mao"],
    ["Henry VIII of England", "Henry VIII"], ["Diana, Princess of Wales", "Diana"], ["Alexander the Great", "Alexander"],
    ["Leonardo da Vinci", "da Vinci"], ["Martin Luther King Jr.", "Martin Luther King"]])
    T.check(`"${typed}" is accepted for ${name}`, ok(name, typed));
  for (const [name, typed] of [["Henry VIII of England", "VIII"], ["Alexander the Great", "Great"], ["Malcolm X", "X"], ["Joan of Arc", "Arc"]])
    T.check(`"${typed}" isn't accepted for ${name}`, !ok(name, typed));
  // multiple choice: 4 choices, the wrong ones from the answer's group (the user, 2026-12-12)
  $("menuBtn").click(); await W(300);
  document.querySelector('#tabMore [data-topic="people"]').click(); await W(600);
  $("hGame").querySelector('[data-v="which"]').click(); await W(300);
  { const on = $("hMC").querySelector('[data-v="on"]'); if (on) { on.click(); await W(200); } }
  $("hStart").click(); await T.until(() => !$("histChoices").hidden, 15000); await W(300);
  const btns = [...$("histChoices").querySelectorAll("button")].map(b => b.textContent);
  T.check("4 choices, all different", btns.length === 4 && new Set(btns).size === 4, btns.join(" / "));
  const inGroup = (name, g) => (people.find(p => p.name === name).grp || []).includes(g);
  for (const [name, g] of [["Socrates", "Ancient Greek philosophers"], ["Thomas Jefferson", null], ["Claude Monet", "Impressionists and Post-Impressionists"], ["Nero", "Roman emperors"]]) {
    const ch = H.choicesFor(name), groups = people.find(p => p.name === name).grp;
    const ok = ch && ch.length === 3 && !ch.includes(name) && ch.every(n => groups.some(gg => inGroup(n, gg)) && (!g || groups.length > 1 || inGroup(n, g)));
    T.check(`${name}'s wrong choices are from a group of theirs`, ok, (ch || []).join(", "));
  }
  // places: towns, not buildings or districts (the user, 2026-12-12)
  const P = n => people.find(p => p.name === n);
  T.eq("Napoleon died on Saint Helena (not Longwood House)", P("Napoleon").dp, "Saint Helena");
  T.eq("George Washington was born at Popes Creek (not his memorial)", P("George Washington").bp, "Popes Creek, Virginia");
  T.eq("Alan Turing was born in London (not Maida Vale)", P("Alan Turing").bp, "London");
  T.eq("the building stays as a detail", P("Napoleon").ddet, "Longwood House");
  const bad = people.flatMap(p => [p.bp, p.dp]).filter(v => /(House|Palace|Castle|Hospital|Farm|Manor|Lodge|Cottage|Street|Birthplace|Monument|Ranch|parish|Parish)/.test(v || ""));
  T.check("no birth or death place is a building, street or parish", !bad.length, bad.slice(0, 5).join(", "));
  // the keyboard: a height-only resize with the answer box focused keeps the map where it is
  m.lookAt(10, 50, 20, false); await W(300);
  const c0 = m.centre(), k0 = m.pxPerDeg(), h0 = m.canvas.clientHeight;
  const wasHidden = $("histInput").hidden; $("histInput").hidden = false; $("histInput").focus(); // (an answer box with focus, as when typing)
  m.canvas.style.height = Math.round(h0 * 0.55) + "px"; m.resize(); await W(300);
  const c1 = m.centre(), k1 = m.pxPerDeg();
  m.canvas.style.height = ""; m.resize(); $("histInput").blur(); $("histInput").hidden = wasHidden; await W(300);
  T.check("the keyboard opening doesn't move the map (same centre, same scale)",
    Math.abs(c1[0] - c0[0]) < 0.5 && Math.abs(c1[1] - c0[1]) < 0.5 && Math.abs(k1 / k0 - 1) < 0.02, `${c0.map(v => v.toFixed(1))} -> ${c1.map(v => v.toFixed(1))}, x${(k1 / k0).toFixed(2)}`);
  // battles: the view is never closer than about 12 degrees across
  $("menuBtn").click(); await W(300);
  document.querySelector('#tabMore [data-topic="battles"]').click(); await W(600);
  $("hGame").querySelector('[data-v="which"]').click(); await W(400);
  $("hStart").click(); await W(1500);
  const across = Math.min(m.w, m.h) / m.pxPerDeg();
  T.check("a battle is shown with the land around it (at least 10 degrees across)", across >= 10, across.toFixed(1) + " degrees");
  // the points (the user's curve, 2026-12-22): 100 to 25 km, 99 just past it, never rising, 0 from 12,500 km
  const sc = GG.History.score;
  T.eq("points by distance (0, 25, 26, 100, 1,000, 5,000, 12,500, 20,000 km)", [0, 25, 26, 100, 1000, 5000, 12500, 20000].map(sc).join(" "), "100 100 99 96 70 28 0 0");
  let falls = true; for (let d = 10; d < 20100; d += 10) if (sc(d) > sc(d - 10) || sc(d) < 0) falls = false;
  T.check("…never more points further away, and never below 0", falls);
});
