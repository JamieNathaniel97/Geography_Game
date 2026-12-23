// The terrain shows, in every kind of game and in both themes (the user, 2026-12-23: "the terrain not displaying in any
// game"): on the land with Terrain on, the darkest slopes stand out from the flat ground. And it still shows when the
// graphics card never gets round to drawing it (js/glraster.js, PATIENCE) or its picture doesn't load at first.
T.run(async () => {
  const { $, W } = T;
  await T.ready();
  const m = GG.debug.main, root = document.documentElement;
  const theme = async t => { if (t) root.dataset.theme = t; else delete root.dataset.theme; m.readColours(); m.requestDraw(); await W(60); };
  const Y = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
  const light = (d, i) => { const y = 0.2126 * Y(d[i]) + 0.7152 * Y(d[i + 1]) + 0.0722 * Y(d[i + 2]); return y > 0.008856 ? 116 * Math.cbrt(y) - 16 : 903.3 * y; };
  const px = () => { m.draw(); return m.canvas.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, m.canvas.width, m.canvas.height).data; };
  // how far the steepest 2% of the plain land is in lightness from its flat ground (the 90th percentile), Terrain on
  let plain = null;
  const relief = () => {
    const d = px(), L = [];
    plain.forEach(i => L.push(light(d, i)));
    L.sort((a, b) => a - b);
    return L.length > 500 ? L[Math.floor(L.length * 0.9)] - L[Math.floor(L.length * 0.02)] : 0;
  };
  const off = () => { // the pixels that are plain land with Terrain off
    if (m.terrain) $("terrainBtn").click();
    const d = px(), c = d3.color(m.col.land), out = [];
    for (let i = 0; i < d.length; i += 8) if (d[i] === c.r && d[i + 1] === c.g && d[i + 2] === c.b) out.push(i);
    plain = out;
  };
  const shows = async (ms = 5000) => { // switched on by its button: how much it shows, once it does
    $("terrainBtn").click();
    let v = 0; await T.until(() => (v = relief()) >= 7, ms);
    return v;
  };
  // 1. every kind of game
  const GAMES = [["Find, the globe", "find", "world", "globe", "world"], ["Find, the flat world", "find", "world", "flat", "world"], ["Find, Asia", "find", "asia", "flat", "world"],
    ["Name, South America", "name", "samerica", "flat", "world"], ["Learning, the globe", "explore", "world", "globe", "world"], ["Find, France", "find", "fr", "flat", "fr"], ["Find, the US states", "find", "us", "flat", "us"]];
  for (const t of ["light", "dark"]) {
    await theme(t);
    for (const [name, mode, region, view, data] of GAMES) {
      await T.start(mode, region, view, data); await W(350);
      T.check(`${name}: the Terrain button is there (${t})`, $("terrainBtn").offsetWidth > 0);
      off(); const v = await shows();
      T.check(`${name}: the terrain shows (${t})`, v >= 7, `slopes ${v.toFixed(1)} darker than flat ground`);
    }
  }
  await theme("light");
  // 2. one country map opened straight after another, while the first's terrain is still being made: its own shows too,
  // without a touch
  $("terrainBtn").classList.contains("on") || $("terrainBtn").click();
  await T.start("find", "it", "flat", "it"); await W(30); await T.start("find", "es", "flat", "es");
  T.check("a country map opened while another's terrain is being made gets its own", await T.until(() => m.usRelief && m.usRelief.geo === m.geo, 9000));

  // 3. a graphics card that never delivers, and never says so: js/glraster.js started afresh with that part of the browser
  // changed, on the globe and the flat world
  const real = GG.glRaster, src = await (await fetch("js/glraster.js")).text(), P = WebGL2RenderingContext.prototype;
  const FAULTS = {
    "its shaders never say they're ready": () => { const g = P.getProgramParameter; P.getProgramParameter = function (p, n) { return n === 0x91B1 ? false : g.call(this, p, n); }; return () => { P.getProgramParameter = g; }; },
    "the picture is never decoded": () => { const c = window.createImageBitmap; window.createImageBitmap = () => new Promise(() => {}); return () => { window.createImageBitmap = c; }; },
    "the picture is decoded blank": () => { const c = window.createImageBitmap; window.createImageBitmap = (b, x, y, w, h) => c(new ImageData(w, h)); return () => { window.createImageBitmap = c; }; },
    "it draws nothing": () => { const g = P.drawArrays; P.drawArrays = function () {}; return () => { P.drawArrays = g; }; },
    "there isn't one": () => { const g = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (t, o) { return /webgl/.test(t) ? null : g.call(this, t, o); }; return () => { HTMLCanvasElement.prototype.getContext = g; }; },
  };
  for (const [name, fault] of Object.entries(FAULTS)) {
    const undo = fault();
    try {
      (0, eval)(src); m.relief.pic = null; // (the card's drawing, from the start)
      await T.start("find", "world", "globe", "world"); await W(300); off();
      const g = await shows();
      await T.start("find", "world", "flat", "world"); await W(300); off();
      const f = await shows();
      T.check(`the graphics card fails (${name}): the terrain still shows`, g >= 7 && f >= 7, `globe ${g.toFixed(1)}, flat ${f.toFixed(1)}`);
    } finally { undo(); }
  }
  GG.glRaster = real; m.relief.pic = null;
  await T.start("find", "world", "globe", "world"); await W(300); off();
  const back = await shows();
  T.check("a working card draws it itself", back >= 7 && !!GG.glRaster.render(m, m.reliefPic()), back.toFixed(1));

  // 4. the terrain's picture doesn't load at first: tried again, and the button tells the truth meanwhile
  off(); const load = GG.loadRelief, had = m.relief; let asked = 0;
  m.relief = null; GG.loadRelief = () => (++asked < 2 ? Promise.reject(new Error("offline")) : Promise.resolve(had));
  try {
    const v = await shows();
    T.check("a picture that didn't load is tried again", v >= 7 && asked === 2 && m.terrain && $("terrainBtn").classList.contains("on"), `${asked} tries, ${v.toFixed(1)}`);
  } finally { GG.loadRelief = load; m.relief = m.relief || had; }
  if (m.terrain) $("terrainBtn").click();
  await theme(null);
});
