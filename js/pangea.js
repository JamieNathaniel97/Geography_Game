// Rewind to Pangea: its own screen, opened from the Earth tab (jobs/geoscience.md, stage 5; decided with the user
// 2026-12-06: its own screen, back to 230 million years ago, natural colours). The continents drift with the Müller et
// al. (2016) plate model: data/earth/pangea.json (tools/build_pangea.py) holds each plate's rotation every 2.5 million
// years, blended here (quaternion slerp) for every frame, so the motion is smooth at any speed.
//   - a time bar: play / pause, a slider from 230 million years ago to today, the geological periods as a coloured band
//     (tap one to go there), the key moments as ticks (tap one: the globe glides there), the speed
//   - the age, the period, epoch and era, and the moment's card (what was happening, on land and in life)
//   - the land in natural colours by the climate belts of its own time (wet tropics, dry subtropics, temperate, cold;
//     ice at the poles only once it formed: Antarctica's from 34 Ma, the Arctic's from 3 Ma), pale continental shelves
//   - options: globe or flat map, the fossils that prove the drift (they line up as the continents close), names of the
//     continents and oceans, today's coastlines for comparison
//   - the globe follows Pangea's heart (Africa) until you turn it; drag to turn, double-tap to centre again; pinch or the
//     mouse wheel to zoom (2026-12-06)
//   - the continental crust between today's coasts is land while the continents were joined (2026-12-06)
(() => {
  const GG = (window.GG = window.GG || {});
  const $ = id => document.getElementById(id);
  const MAX = 230;

  // the geological periods and epochs (International Chronostratigraphic Chart, 2023; colours as on the chart)
  const PERIODS = [
    { name: "Triassic", era: "Mesozoic", from: 252, to: 201.4, col: "#812b92", fg: "#fff", what: "The first dinosaurs and mammals; all the land is one supercontinent, mostly hot and dry inside." },
    { name: "Jurassic", era: "Mesozoic", from: 201.4, to: 145, col: "#34b2c9", fg: "#062a31", what: "Giant dinosaurs; Pangaea splits into Laurasia and Gondwana, and the Atlantic starts to open." },
    { name: "Cretaceous", era: "Mesozoic", from: 145, to: 66, col: "#7fc64e", fg: "#13300a", what: "Flowering plants spread; seas are high and the climate warm; it ends with the asteroid that killed the dinosaurs." },
    { name: "Paleogene", era: "Cenozoic", from: 66, to: 23.03, col: "#fd9a52", fg: "#3d1a00", what: "Mammals take over; India hits Asia; Antarctica drifts alone over the South Pole and freezes." },
    { name: "Neogene", era: "Cenozoic", from: 23.03, to: 2.58, col: "#ffe619", fg: "#3b3300", what: "Grasslands spread; the Alps and Himalayas rise; the first human ancestors in Africa." },
    { name: "Quaternary", era: "Cenozoic", from: 2.58, to: 0, col: "#f9f97f", fg: "#3b3b00", what: "The ice ages, and modern humans." },
  ];
  const EPOCHS = [[252, 247.2, "Early Triassic"], [247.2, 237, "Middle Triassic"], [237, 201.4, "Late Triassic"],
    [201.4, 174.7, "Early Jurassic"], [174.7, 161.5, "Middle Jurassic"], [161.5, 145, "Late Jurassic"],
    [145, 100.5, "Early Cretaceous"], [100.5, 66, "Late Cretaceous"],
    [66, 56, "Paleocene"], [56, 33.9, "Eocene"], [33.9, 23.03, "Oligocene"], [23.03, 5.333, "Miocene"], [5.333, 2.58, "Pliocene"],
    [2.58, 0.0117, "Pleistocene"], [0.0117, 0, "Holocene"]];
  // the key moments: [Ma, title, what happened]
  const MOMENTS = [
    [230, "Pangaea", "All the land is one supercontinent, Pangaea, from pole to pole, wrapped in a single ocean, Panthalassa. The Tethys Ocean bites into it from the east. The first dinosaurs appear."],
    [201, "The end-Triassic extinction", "Huge volcanic eruptions as the central Atlantic starts to tear open wipe out about three-quarters of species, and the dinosaurs take over."],
    [180, "Pangaea splits in two", "A long sea opens between North America and Africa: Laurasia in the north begins to part from Gondwana in the south."],
    [150, "The age of giants", "The Atlantic is a narrow sea. Brachiosaurus and Diplodocus roam, and the first birds (Archaeopteryx) appear."],
    [130, "The South Atlantic opens", "Africa and South America start to pull apart, like the halves of a jigsaw; flowering plants appear."],
    [100, "India sets off", "India, with Madagascar, has broken from Africa and Antarctica; India soon races north across the Tethys, the fastest drift of any continent."],
    [66, "The dinosaurs die out", "An asteroid strikes Mexico (Chicxulub) while India, passing over a hotspot, pours out the Deccan lava: the dinosaurs (all but the birds) die out."],
    [50, "India hits Asia", "India crashes into Asia and starts to push up the Himalayas and Tibet. Australia pulls away from Antarctica."],
    [34, "Antarctica freezes", "Antarctica is left alone over the South Pole, ringed by a cold ocean current, and its ice sheet grows."],
    [20, "The Alps and the Himalayas rise", "Africa and Arabia push into Europe and Asia; the Red Sea opens, and grasslands spread."],
    [3, "The Americas join", "The Isthmus of Panama closes, joining North and South America; ice ages begin in the north."],
    [0, "Today", "The Atlantic is still widening by a few centimetres a year, about as fast as fingernails grow, and the Pacific is shrinking."]];
  const SPEEDS = [[12, "1×"], [24, "2×"], [48, "4×"]];   // millions of years a second

  const P = { D: null, loading: null, T: MAX, anim: null, playing: false, speed: 0, last: 0, view: "globe",
    rot: [-15, -12], zoom: 1, flatY: 0, follow: true, show: { fossils: true, names: true, today: false }, rafId: 0, open: false };

  // ---------- the data ----------
  const toV = (lo, la) => { const a = la * Math.PI / 180, b = lo * Math.PI / 180, c = Math.cos(a); return [c * Math.cos(b), c * Math.sin(b), Math.sin(a)]; };
  const toLL = (x, y, z) => [Math.atan2(y, x) * 180 / Math.PI, Math.asin(Math.max(-1, Math.min(1, z))) * 180 / Math.PI];
  function prepGeom(g) {
    const polys = g.type === "Polygon" ? [g.coordinates] : g.coordinates;
    return polys.map(poly => {
      // (d3 wants the outer ring clockwise: a ring the other way round reads as the whole world but itself)
      if (d3.geoArea({ type: "Polygon", coordinates: poly }) > 2 * Math.PI) poly.forEach(r => r.reverse());
      return poly.map(ring => { const a = new Float64Array(ring.length * 3); ring.forEach(([lo, la], i) => a.set(toV(lo, la), i * 3)); return a; });
    });
  }
  // a polygon's bounding cap: its centre and the sine of its angular radius (2 when it's over a hemisphere: never culled)
  function capOf(v) {
    let x = 0, y = 0, z = 0;
    for (const poly of v) for (let i = 0, a = poly[0]; i < a.length; i += 3) { x += a[i]; y += a[i + 1]; z += a[i + 2]; }
    const n = Math.hypot(x, y, z) || 1; x /= n; y /= n; z /= n;
    let lo = 1;
    for (const poly of v) for (let i = 0, a = poly[0]; i < a.length; i += 3) lo = Math.min(lo, x * a[i] + y * a[i + 1] + z * a[i + 2]);
    return [x, y, z, lo <= 0.02 ? 2 : Math.sqrt(1 - lo * lo) + 0.01];
  }
  function load() {
    if (P.loading) return P.loading;
    P.loading = fetch("data/earth/pangea.json").then(r => r.json()).then(d => {
      GG.unpack(d);
      const sc = d.qscale || 1;
      d.seqs = d.seqs.map(s => s.map(q => (q ? q.map(c => c / sc) : null)));
      ["land", "shelf", "crust", "fossils"].forEach(k => (d[k] || []).forEach(f => { f.v = prepGeom(f.g); f.caps = f.v.map(poly => capOf([poly])); delete f.g; }));
      d.labels.forEach(l => { l.v = toV(l.ll[0], l.ll[1]); });
      P.D = d;
      return d;
    });
    return P.loading;
  }
  // a plate's rotation at time t (blended between the 2.5-million-year steps); null where the model has none
  const slerp = (a, b, f) => {
    let d = a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3];
    if (d < 0) { b = [-b[0], -b[1], -b[2], -b[3]]; d = -d; }
    let r;
    if (d > 0.9995) r = a.map((x, i) => x + (b[i] - x) * f);
    else { const th = Math.acos(d), s = Math.sin(th), k0 = Math.sin((1 - f) * th) / s, k1 = Math.sin(f * th) / s; r = a.map((x, i) => k0 * x + k1 * b[i]); }
    const n = Math.hypot(r[0], r[1], r[2], r[3]);
    return [r[0] / n, r[1] / n, r[2] / n, r[3] / n];
  };
  function rotAt(p, t, cache) {
    if (cache.has(p)) return cache.get(p);
    const D = P.D, idx = D.rot[p];
    let q = null;
    if (p === 0 || p === "0") q = [1, 0, 0, 0];
    else if (idx !== undefined) {
      const s = D.seqs[idx], st = D.steps, i = Math.min(st.length - 2, Math.max(0, Math.floor(t / 2.5))), f = Math.min(1, Math.max(0, (t - st[i]) / 2.5));
      const a = s[i], b = s[i + 1];
      q = a && b ? slerp(a, b, f) : a || b;
    }
    cache.set(p, q);
    return q;
  }
  // a point turned by quaternion q
  function turnPoint(q, v) {
    const [w, x, y, z] = q, vx = v[0], vy = v[1], vz = v[2];
    const tx = 2 * (y * vz - z * vy), ty = 2 * (z * vx - x * vz), tz = 2 * (x * vy - y * vx);
    return toLL(vx + w * tx + (y * tz - z * ty), vy + w * ty + (z * tx - x * tz), vz + w * tz + (x * ty - y * tx));
  }
  // polygons' rings turned by quaternion q, fed point by point into a d3 projection stream (no arrays built: this is the
  // drawing's hot path, some 130,000 points a frame)
  const DEG = 180 / Math.PI;
  function streamPolys(stream, q, polys) {
    const [w, x, y, z] = q;
    for (const poly of polys) {
      stream.polygonStart();
      for (const a of poly) {
        stream.lineStart();
        for (let i = 0, n = a.length - 3; i < n; i += 3) { // (a ring's last point repeats its first: d3 closes it)
          const vx = a[i], vy = a[i + 1], vz = a[i + 2];
          const tx = 2 * (y * vz - z * vy), ty = 2 * (z * vx - x * vz), tz = 2 * (x * vy - y * vx);
          const px = vx + w * tx + (y * tz - z * ty), py = vy + w * ty + (z * tx - x * tz), pz = vz + w * tz + (x * ty - y * tx);
          stream.point(Math.atan2(py, px) * DEG, Math.asin(pz > 1 ? 1 : pz < -1 ? -1 : pz) * DEG);
        }
        stream.lineEnd();
      }
      stream.polygonEnd();
    }
  }
  // the end of a projection stream: a canvas path (rings closed by a line back to their start: closePath is slow in Chrome,
  // and a ring's last point already repeats its first)
  function canvasSink(ctx) {
    let first = false, poly = false, x0 = 0, y0 = 0;
    return {
      polygonStart() { poly = true; }, polygonEnd() { poly = false; },
      lineStart() { first = true; }, lineEnd() { if (poly && !first) ctx.lineTo(x0, y0); },
      point(px, py) { if (first) { ctx.moveTo(x0 = px, y0 = py); first = false; } else ctx.lineTo(px, py); },
      sphere() {},
    };
  }
  // a rotation matrix (row by row) from a unit quaternion, and the product of two
  const qMat = ([w, x, y, z]) => [1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y),
    2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x),
    2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)];
  const mMul = (A, B) => [0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => { const r = i - (i % 3), c = i % 3; return A[r] * B[c] + A[r + 1] * B[c + 3] + A[r + 2] * B[c + 6]; });
  // the globe's view as a matrix: d3's rotate([lon, tilt]) (turn the longitude, then tip about the y axis), and its screen
  // placing (an orthographic point is the turned vector's y and z, scaled, y upwards)
  function viewOf(lon, tilt, k, x, y) {
    const l = lon * Math.PI / 180, f = tilt * Math.PI / 180, cl = Math.cos(l), sl = Math.sin(l), cf = Math.cos(f), sf = Math.sin(f);
    const Rz = [cl, -sl, 0, sl, cl, 0, 0, 0, 1], Ry = [cf, 0, -sf, 0, 1, 0, sf, 0, cf];
    return { R: mMul(Ry, Rz), k, x, y };
  }
  // a polygon wholly on the globe's near side, straight onto the screen (no clipping needed, no trigonometry; each ring's
  // last point repeats its first, which closes it: closePath is slow in Chrome)
  function directPoly(ctx, M, poly, V) {
    const m3 = M[3], m4 = M[4], m5 = M[5], m6 = M[6], m7 = M[7], m8 = M[8], k = V.k, X = V.x, Y = V.y;
    for (const a of poly) {
      ctx.moveTo(X + k * (m3 * a[0] + m4 * a[1] + m5 * a[2]), Y - k * (m6 * a[0] + m7 * a[1] + m8 * a[2]));
      for (let i = 3, n = a.length; i < n; i += 3) ctx.lineTo(X + k * (m3 * a[i] + m4 * a[i + 1] + m5 * a[i + 2]), Y - k * (m6 * a[i] + m7 * a[i + 1] + m8 * a[i + 2]));
    }
  }
  // a layer's pieces as they are at time t, added to a path. On the globe (V), a piece wholly on the
  // far side is skipped and one wholly on the near side drawn directly; only those across the edge go through d3's clipping
  function tracePieces(ctx, stream, list, t, cache, V) {
    for (const f of list) {
      if (f.a !== undefined && f.a < t) continue; // (its crust doesn't exist yet: Iceland, young volcanic islands)
      const q = rotAt(f.p, t, cache);
      if (!q) continue;
      if (!V) { streamPolys(stream, q, f.v); continue; }
      const M = mMul(V.R, qMat(q));
      for (let j = 0; j < f.v.length; j++) {
        const c = f.caps[j], cx = M[0] * c[0] + M[1] * c[1] + M[2] * c[2];
        if (cx < -c[3]) continue;
        if (cx > c[3]) directPoly(ctx, M, f.v[j], V);
        else streamPolys(stream, q, [f.v[j]]);
      }
    }
  }

  // ---------- the names of the time ----------
  const periodAt = t => PERIODS.find(p => t <= p.from && t >= p.to) || PERIODS[0];
  const epochAt = t => (EPOCHS.find(([a, b]) => t <= a && t >= b) || EPOCHS[0])[2];
  const momentAt = t => MOMENTS.reduce((a, b) => (Math.abs(b[0] - t) < Math.abs(a[0] - t) ? b : a));
  const ageText = t => (t < 0.05 ? "Today" : t < 10 ? t.toFixed(1) : String(Math.round(t)));

  // ---------- drawing ----------
  const css = v => getComputedStyle(document.documentElement).getPropertyValue(v).trim();
  // the land's colour by its own latitude (the climate belts of the time, as today's: wet tropics, dry subtropics,
  // temperate forest, cold forest, tundra)
  const BELTS = [[0, "#4d8a3c"], [8, "#5a9142"], [14, "#8f9a55"], [19, "#c4ab6c"], [26, "#d2b678"], [32, "#b3a466"], [38, "#77994f"],
    [48, "#5f8c4a"], [58, "#5d7f4f"], [66, "#7d8a68"], [74, "#a3a796"], [90, "#c2c6bb"]];
  function beltColour(lat) {
    const a = Math.abs(lat);
    for (let i = 1; i < BELTS.length; i++) if (a <= BELTS[i][0]) {
      const [l0, c0] = BELTS[i - 1], [l1, c1] = BELTS[i];
      return d3.interpolateRgb(c0, c1)((a - l0) / (l1 - l0));
    }
    return BELTS[BELTS.length - 1][1];
  }
  // the layers drawn off screen: the land (filled with the belts), and the belts themselves, which depend only on latitude,
  // so they're drawn once for each tilt of the globe (turning it east or west, or the flat map's centre, doesn't change them)
  const L = { land: null, belt: null, beltKey: "" };
  const layer = (c, w, h) => { c = c || document.createElement("canvas"); if (c.width !== w || c.height !== h) { c.width = w; c.height = h; } return c; };
  function beltImage(proj, key, w, h, dpr) {
    L.belt = layer(L.belt, w, h);
    if (L.beltKey === key) return L.belt;
    L.beltKey = key;
    const c = L.belt.getContext("2d");
    c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, w, h); c.setTransform(dpr, 0, 0, dpr, 0, 0);
    const path = d3.geoPath(proj, c);
    for (let lat = -90; lat < 90; lat += 1.5) { c.beginPath(); path(bandPoly(lat, lat + 1.5)); c.fillStyle = beltColour(lat + 0.75); c.fill(); }
    return L.belt;
  }
  function draw() {
    const cv = $("pgCanvas");
    if (!cv || !P.D || !P.open) return;
    const t0 = performance.now();
    const box = cv.parentElement, W = box.clientWidth, H = box.clientHeight, dpr = Math.min(2, window.devicePixelRatio || 1);
    if (!W || !H) return;
    const cw = Math.round(W * dpr), ch = Math.round(H * dpr);
    if (cv.width !== cw || cv.height !== ch) { cv.width = cw; cv.height = ch; }
    const ctx = cv.getContext("2d");
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, cw, ch); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const t = P.T, cache = new Map();
    // follow Pangaea's heart (Africa) until the globe is turned by hand
    if (P.follow) {
      const qa = rotAt(701, t, cache), c = qa ? turnPoint(qa, toV(18, 4)) : [18, 4];
      P.rot = [-c[0], -10]; // (a fixed tilt: Africa stays near the equator, and the belts are redrawn only when the tilt changes)
    }
    const globe = P.view === "globe";
    const tilt = globe ? Math.round(P.rot[1] * 4) / 4 : 0; // (in quarter degrees: the belts' image is redrawn only when it changes)
    // zoomed in (pinch, or the mouse wheel): the globe or the map grows round the middle; the flat map can be dragged up and down
    const Z = P.zoom;
    const mk = lon => {
      if (globe) return d3.geoOrthographic().rotate([lon, tilt]).translate([W / 2, H / 2]).scale(Math.min(W, H) * 0.46 * Z).clipAngle(90);
      const pr = d3.geoEqualEarth().rotate([lon, 0]).fitExtent([[8, 8], [W - 8, H - 8]], { type: "Sphere" });
      const tr = pr.translate(), half = (pr([0, 90])[1] - tr[1]) * Z, room = Math.max(0, Math.abs(half) - H / 2);
      P.flatY = Math.max(-room, Math.min(room, P.flatY));
      return pr.scale(pr.scale() * Z).translate([tr[0], tr[1] + P.flatY]);
    };
    const proj = mk(P.rot[0]).precision(0.5), fast = mk(P.rot[0]).precision(0); // (the land's points are close: no resampling)
    P.proj = proj;
    const V = globe ? viewOf(P.rot[0], tilt, proj.scale(), W / 2, H / 2) : null;
    const path = d3.geoPath(proj, ctx);
    // the ocean: deep blue
    ctx.beginPath(); path({ type: "Sphere" }); ctx.fillStyle = "#1b5584"; ctx.fill();
    ctx.beginPath(); path(d3.geoGraticule10()); ctx.strokeStyle = "rgba(220,235,245,.09)"; ctx.lineWidth = 0.7; ctx.stroke();
    // the shelves: the shallow seas round the land (a stroke of the same colour closes the hairline cracks between plates)
    // (each layer's outline is built as a Path2D, then filled: much quicker than building it on the canvas)
    const trace = (list, tt, p2 = new Path2D()) => { tracePieces(p2, fast.stream(canvasSink(p2)), list, tt, cache, V); return p2; };
    const shelf = trace(P.D.shelf, t);
    ctx.fillStyle = "#3f86b3"; ctx.fill(shelf); ctx.lineWidth = 1; ctx.strokeStyle = "#3f86b3"; ctx.stroke(shelf);
    // the land, off screen: its shape, then the belts' colours painted into it, then the ice
    L.land = layer(L.land, cw, ch);
    const lc = L.land.getContext("2d");
    lc.globalCompositeOperation = "source-over"; lc.globalAlpha = 1;
    lc.setTransform(1, 0, 0, 1, 0, 0); lc.clearRect(0, 0, cw, ch); lc.setTransform(dpr, 0, 0, dpr, 0, 0);
    // the continental crust round today's coasts (the shelves and the stretched margins between them): land while the continents
    // were joined, fading to sea as the oceans opened, so Pangaea is one mass, not today's coastlines side by side
    const crustA = P.D.crust ? Math.max(0, Math.min(1, (t - 60) / 120)) : 0;
    if (crustA > 0.01) {
      const crust = trace(P.D.crust, t);
      lc.globalAlpha = crustA; lc.fillStyle = "#000"; lc.fill(crust); lc.lineWidth = 1; lc.strokeStyle = "#000"; lc.stroke(crust); lc.globalAlpha = 1;
    }
    const land = trace(P.D.land, t);
    lc.fillStyle = "#000"; lc.fill(land); lc.lineWidth = 0.8; lc.strokeStyle = "#000"; lc.stroke(land);
    lc.globalCompositeOperation = "source-in";
    lc.setTransform(1, 0, 0, 1, 0, 0);
    lc.drawImage(beltImage(mk(0).precision(0.5), `${P.view}|${cw}x${ch}|${tilt}|${Z}|${globe ? 0 : Math.round(P.flatY)}`, cw, ch, dpr), 0, 0);
    lc.setTransform(dpr, 0, 0, dpr, 0, 0);
    // ice: Antarctica's sheet from about 34 million years ago, the Arctic's from about 3 (growing in as they formed; soft edged)
    const iceS = t < 34 ? Math.min(1, (34 - t) / 6) : 0, iceN = t < 3 ? Math.min(1, (3 - t) / 1.2) : 0;
    lc.globalCompositeOperation = "source-atop";
    const lpath = d3.geoPath(proj, lc);
    for (const [on, bands] of [[iceS, [[-90, -70, 1], [-70, -67, 0.6], [-67, -64, 0.3]]], [iceN, [[74, 90, 0.95], [70, 74, 0.6], [66, 70, 0.3]]]]) {
      if (!on) continue;
      for (const [a, b, k] of bands) { lc.globalAlpha = on * k; lc.beginPath(); lpath(bandPoly(a, b)); lc.fillStyle = "#f1f5f7"; lc.fill(); }
    }
    lc.globalAlpha = 1; lc.globalCompositeOperation = "source-over";
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(L.land, 0, 0); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    // today's coastlines, for comparison (where the land is now)
    if (P.show.today) {
      const now = trace(P.D.land.map(f => ({ p: 0, v: f.v, caps: f.caps })), 0);
      ctx.setLineDash([3, 3]); ctx.strokeStyle = "rgba(255,255,255,.6)"; ctx.lineWidth = 0.8; ctx.stroke(now); ctx.setLineDash([]);
    }
    // the fossils that prove the drift
    if (P.show.fossils) {
      const by = {};
      for (const f of P.D.fossils) (by[f.id] = by[f.id] || []).push(f);
      for (const [id, list] of Object.entries(by)) {
        ctx.globalAlpha = 0.75; ctx.fillStyle = css("--e-f-" + id) || "#c44"; ctx.fill(trace(list, t)); ctx.globalAlpha = 1;
      }
    }
    // the globe's light: bright to the top left, darker to the edge (so it reads as a ball)
    if (globe) {
      const r = Math.min(W, H) * 0.46 * Z, g = ctx.createRadialGradient(W / 2 - r * 0.35, H / 2 - r * 0.4, r * 0.05, W / 2, H / 2, r);
      g.addColorStop(0, "rgba(255,255,255,.14)"); g.addColorStop(0.45, "rgba(255,255,255,0)"); g.addColorStop(0.85, "rgba(0,12,30,.12)"); g.addColorStop(1, "rgba(0,12,30,.42)");
      ctx.beginPath(); path({ type: "Sphere" }); ctx.fillStyle = g; ctx.fill();
      ctx.strokeStyle = "rgba(140,180,220,.45)"; ctx.lineWidth = 1.2; ctx.stroke();
    }
    // names of the continents and oceans of the time (fading in and out at the ends of their span)
    if (P.show.names) {
      ctx.textAlign = "center"; ctx.textBaseline = "middle";
      for (const l of P.D.labels) {
        if (t > l.from || t < l.to) continue;
        const fade = Math.min(1, (l.from - t) / 4 + (l.from === MAX ? 1 : 0), (t - l.to) / 4 + (l.to === 0 ? 1 : 0));
        const q = rotAt(l.p, t, cache);
        if (!q) continue;
        const ll = turnPoint(q, l.v);
        if (globe && d3.geoDistance(ll, [-P.rot[0], -tilt]) > 1.35) continue;
        const xy = proj(ll);
        if (!xy) continue;
        const ocean = l.kind === "ocean", big = l.kind === "supercontinent";
        ctx.font = `${ocean ? "italic 500" : "700"} ${big ? 18 : ocean ? 12 : 13}px Barlow, system-ui, sans-serif`;
        ctx.globalAlpha = Math.max(0, fade);
        ctx.lineWidth = 3; ctx.lineJoin = "round"; ctx.strokeStyle = ocean ? "rgba(10,40,70,.65)" : "rgba(25,30,15,.6)"; ctx.strokeText(l.name, xy[0], xy[1]);
        ctx.fillStyle = ocean ? "#cfe6f5" : "#fffdf3"; ctx.fillText(l.name, xy[0], xy[1]);
        ctx.globalAlpha = 1;
      }
    }
    P.ms = performance.now() - t0; // (read by the tests)
  }
  // a band between two parallels as a polygon (the climate belts, the ice caps): points every 3° along the parallels, so
  // d3's great-circle edges follow them, wound the way d3 wants (cached: the same bands every frame)
  const bands = new Map();
  function bandPoly(a, b) {
    const k = a + "," + b;
    if (bands.has(k)) return bands.get(k);
    const ring = [];
    for (let lo = -180; lo <= 180; lo += 3) ring.push([lo, Math.max(-89.99, a)]);
    for (let lo = 180; lo >= -180; lo -= 3) ring.push([lo, Math.min(89.99, b)]);
    ring.push(ring[0]);
    let g = { type: "Polygon", coordinates: [ring] };
    if (d3.geoArea(g) > 2 * Math.PI) g = { type: "Polygon", coordinates: [ring.slice().reverse()] };
    bands.set(k, g);
    return g;
  }

  // ---------- the time ----------
  function setT(t, from) {
    P.T = Math.max(0, Math.min(MAX, t));
    const s = $("pgSlider");
    if (s && from !== "slider") s.value = String(MAX - P.T);
    const per = periodAt(P.T), m = momentAt(P.T);
    $("pgAge").textContent = ageText(P.T);
    $("pgAgeUnit").hidden = P.T < 0.05;
    $("pgEra").textContent = `${epochAt(P.T)} · ${per.era}`;
    $("pgEra").style.setProperty("--pc", per.col);
    const near = Math.abs(m[0] - P.T) <= 6;
    $("pgTitle").textContent = near ? m[1] : per.name;
    $("pgText").textContent = near ? m[2] : per.what;
    document.querySelectorAll("#pgTicks button").forEach(b => b.classList.toggle("on", near && +b.dataset.t === m[0]));
    document.querySelectorAll("#pgBand button").forEach(b => b.classList.toggle("on", b.dataset.p === per.name));
    requestDraw();
  }
  let drawQueued = false;
  function requestDraw() {
    if (drawQueued) return;
    drawQueued = true;
    requestAnimationFrame(() => { drawQueued = false; draw(); });
  }
  // glide to a time (a moment, a period): eased, quicker for short hops
  function glideTo(t) {
    stopPlay();
    const from = P.T, dist = Math.abs(t - from), dur = Math.min(2600, 500 + dist * 12), t0 = performance.now();
    const ease = x => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
    P.anim = { stop: false };
    const a = P.anim;
    const step = now => {
      if (a.stop || !P.open) return;
      const k = Math.min(1, (now - t0) / dur);
      setT(from + (t - from) * ease(k));
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }
  function stopGlide() { if (P.anim) P.anim.stop = true; P.anim = null; }
  function play(on) {
    if (on === undefined) on = !P.playing;
    stopGlide();
    P.playing = on;
    const b = $("pgPlay");
    b.textContent = on ? "❚❚" : "▶";
    b.setAttribute("aria-label", on ? "Pause" : "Play");
    b.setAttribute("aria-pressed", String(on));
    if (!on) return;
    if (P.T <= 0.05) setT(MAX);
    P.last = performance.now();
    let spun = 0;
    const tick = now => {
      if (!P.playing || !P.open) return;
      const dt = Math.min(80, now - P.last); P.last = now;
      spun = Math.min(1, spun + dt / 600); // (eases in over the first half-second)
      // (a little slower round the key moments, so their cards can be read)
      const m = momentAt(P.T), slow = Math.abs(m[0] - P.T) < 3 ? 0.45 : 1;
      setT(P.T - (dt / 1000) * SPEEDS[P.speed][0] * spun * slow);
      if (P.T <= 0) { play(false); return; }
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }
  const stopPlay = () => { if (P.playing) play(false); };

  // ---------- the screen ----------
  function build() {
    // the period band and the moments' ticks, placed along the slider (left: 230 million years ago; right: today)
    const pct = t => `${((MAX - t) / MAX) * 100}%`;
    $("pgBand").innerHTML = PERIODS.filter(p => p.to < MAX).map(p => {
      const a = Math.min(MAX, p.from), w = ((a - p.to) / MAX) * 100;
      return `<button type="button" data-p="${p.name}" data-t="${Math.min(MAX, (a + p.to) / 2)}" style="left:${pct(a)};width:${w}%;background:${p.col};color:${p.fg}"`
        + ` aria-label="${p.name}, ${Math.round(a)} to ${p.to < 3 ? "today" : Math.round(p.to) + " million years ago"}">${w > 9 ? p.name : p.name.slice(0, w > 4 ? 3 : 1)}</button>`;
    }).join("");
    $("pgTicks").innerHTML = MOMENTS.map(([t, n]) => `<button type="button" data-t="${t}" style="left:${pct(t)}" aria-label="${n}, ${t ? t + " million years ago" : "today"}"><i></i></button>`).join("");
    $("pgSlider").max = String(MAX);
    $("pgBand").onclick = e => { const b = e.target.closest("button"); if (b) glideTo(+b.dataset.t); };
    $("pgTicks").onclick = e => { const b = e.target.closest("button"); if (b) glideTo(+b.dataset.t); };
    $("pgSlider").oninput = () => { stopPlay(); stopGlide(); setT(MAX - +$("pgSlider").value, "slider"); };
    $("pgPlay").onclick = () => play();
    $("pgSpeed").onclick = () => { P.speed = (P.speed + 1) % SPEEDS.length; $("pgSpeed").textContent = SPEEDS[P.speed][1]; };
    $("pgPrev").onclick = () => { const m = MOMENTS.slice().reverse().find(([t]) => t > P.T + 0.5); glideTo(m ? m[0] : MAX); };
    $("pgNext").onclick = () => { const m = MOMENTS.find(([t]) => t < P.T - 0.5); glideTo(m ? m[0] : 0); };
    $("pgClose").onclick = close;
    $("pgView").onclick = () => { P.view = P.view === "globe" ? "flat" : "globe"; $("pgView").textContent = P.view === "globe" ? "Flat map" : "Globe"; requestDraw(); };
    document.querySelectorAll("#pgOpts input").forEach(i => { i.checked = P.show[i.dataset.k]; i.onchange = () => { P.show[i.dataset.k] = i.checked; requestDraw(); }; });
    // turn the globe by dragging (and stop following Africa); double-tap to follow again
    const cv = $("pgCanvas");
    // pinch (two fingers) or the mouse wheel to zoom, 1 to 8 times
    let drag = null, lastTap = 0, pinch = null;
    const pts = new Map(), ZMAX = 8;
    const setZoom = z => { P.zoom = Math.max(1, Math.min(ZMAX, z)); requestDraw(); };
    const spread = () => { const [a, b] = [...pts.values()]; return Math.hypot(a.x - b.x, a.y - b.y) || 1; };
    cv.addEventListener("pointerdown", e => {
      pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
      cv.setPointerCapture(e.pointerId);
      if (pts.size === 2) { pinch = { d: spread(), z: P.zoom }; drag = null; return; }
      const now = performance.now();
      if (now - lastTap < 320) { P.follow = true; requestDraw(); }
      lastTap = now;
      drag = { x: e.clientX, y: e.clientY, rot: P.rot.slice(), flatY: P.flatY, moved: false };
    });
    cv.addEventListener("pointermove", e => {
      if (pts.has(e.pointerId)) pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
      if (pinch && pts.size === 2) { setZoom(pinch.z * spread() / pinch.d); return; }
      if (!drag) return;
      const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
      if (!drag.moved && Math.hypot(dx, dy) < 4) return;
      drag.moved = true; P.follow = false;
      const k = 180 / Math.max(240, cv.clientWidth) / P.zoom; // (zoomed in: the same finger movement turns it less)
      if (P.view === "globe") P.rot = [drag.rot[0] + dx * k, Math.max(-80, Math.min(80, drag.rot[1] - dy * k))];
      else { P.rot = [drag.rot[0] + dx * k, 0]; P.flatY = drag.flatY + dy; }
      requestDraw();
    });
    const end = e => { pts.delete(e.pointerId); if (pts.size < 2) pinch = null; if (!pts.size) drag = null; };
    cv.addEventListener("pointerup", end); cv.addEventListener("pointercancel", end);
    cv.addEventListener("wheel", e => { e.preventDefault(); setZoom(P.zoom * Math.exp(-e.deltaY * 0.0015)); }, { passive: false });
    new ResizeObserver(requestDraw).observe(cv.parentElement);
  }
  let built = false;
  function open() {
    if (!built) { build(); built = true; }
    $("pangea").hidden = false;
    P.open = true;
    $("pgLoading").hidden = !!P.D;
    load().then(() => { $("pgLoading").hidden = true; setT(P.T); }).catch(() => { $("pgLoading").textContent = "Couldn't load the plate model. Check the connection and try again."; });
    if (P.D) setT(P.T);
  }
  function close() {
    stopPlay(); stopGlide();
    P.open = false;
    $("pangea").hidden = true;
  }
  // where a present-day place on a plate was at time t ([lon, lat]; null where the model has no rotation)
  const where = (p, lon, lat, t) => { const q = P.D && rotAt(p, t, new Map()); return q ? turnPoint(q, toV(lon, lat)) : null; };
  GG.Pangea = { open, close, isOpen: () => P.open, state: P, setT, glideTo, play, where, periodAt, epochAt, PERIODS, MOMENTS };
  document.addEventListener("DOMContentLoaded", () => {
    const b = $("pangeaBtn"); if (b) b.onclick = open;
    const b2 = $("pangeaBtn2"); if (b2) b2.onclick = () => { if (GG.Earth && GG.Earth.closePanel) GG.Earth.closePanel(); open(); };
  });
})();
