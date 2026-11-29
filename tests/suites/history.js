// The History games (js/history.js): a "Which person?" game from the menu: no keyboard until the box is tapped, no
// disputed areas' dotted lines; and the names accepted (single names, common misspellings; not a bare number or epithet).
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
});
