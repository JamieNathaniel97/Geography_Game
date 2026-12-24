// Small places' circles (js/mapview.js, outgrown): drawn only round a place smaller than its circle (the user, 2026-12-24:
// West Lothian, Edinburgh and Aberdeen didn't need one); a tap by one with no circle still finds it.
T.run(async () => {
  const { W } = T; await T.ready(); const m = GG.debug.main;
  const ring = n => m.hits.rings.find(h => h.c.name === n), open = async (d, r = d) => { await T.start("find", r, "flat", d); await W(400); };
  const drawn = n => { const h = ring(n); return !!h && !h.bare; };
  await open("ukc");
  const big = ["West Lothian", "City of Edinburgh", "City of Aberdeen", "Rutland"], small = ["City of London", "Bristol", "City of Dundee"];
  T.check("the whole UK: no circle round " + big.join(", "), big.every(n => ring(n) && !drawn(n)), big.filter(drawn).join());
  T.info(`${m.w} x ${m.h}: ` + m.hits.rings.map(h => `${h.c.name} ${h.d.toFixed(1)} / ${(2 * Math.sqrt(h.c.flatArea / Math.PI) * m.t.k).toFixed(1)}`).join(", "));
  T.check("…still one round " + small.join(", "), small.every(drawn), small.filter(n => !drawn(n)).join());
  { const h = ring("City of Edinburgh"), was = m.opts.isOpen; m.opts.isOpen = c => c === h.c; // (its neighbours answered)
    const ok = [0, 1, 2, 3].every(i => m.resolveTap(h.x + 6 * Math.cos(i * Math.PI / 2), h.y + 6 * Math.sin(i * Math.PI / 2)) === h.c); m.opts.isOpen = was;
    T.check("a tap just beside Edinburgh finds it, circle or not", ok); }
  { const h = ring("City of Dundee"); m.lookAt(...h.c.anchor, 1.2, false); await W(400); T.check("zoomed in, Dundee's goes", !drawn("City of Dundee")); }
  await open("us"); T.check("Rhode Island keeps its circle", drawn("Rhode Island"));
  await open("de"); T.check("Berlin has none", !drawn("Berlin"));
  await T.start("find", "europe", "flat", "world"); await W(400);
  T.check("Vatican City, San Marino, Monaco, Liechtenstein, Andorra keep theirs", ["Vatican City", "San Marino", "Monaco", "Liechtenstein", "Andorra"].every(drawn));
  await T.start("find", "world", "globe", "world"); await W(400);
  { const L = m.hits.rings; T.check("the globe: every small country's shows", L.length > 0 && L.every(h => !h.bare), L.filter(h => h.bare).map(h => h.c.name).join()); }
});
