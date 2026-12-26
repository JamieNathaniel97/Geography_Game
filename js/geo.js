// Loads the bundled map data and works out everything the map needs about each country:
// its shapes, where to put its marker, how big it is, and the tiny-country shapes from PLAN.md.
// All geometry here is in longitude/latitude, so it works on both the globe and the flat map.
(function () {
  const GG = (window.GG = window.GG || {});

  // ----- tiny-country settings (PLAN.md, "Tiny countries") -----
  const ISLANDS = new Set(("FJI KIR MHL FSM NRU PLW WSM SLB TON TUV VUT " +
    "ATG BHS BRB DMA GRD KNA LCA VCT TTO CPV STP COM MUS SYC MDV MLT SGP BHR").split(" "));
  const RINGS = new Set("VAT SMR MCO LIE AND QAT BRN TLS".split(" "));
  // rings that start at 8 px fully zoomed out and grow smoothly with zoom (2026-11-14)
  const ADAPTIVE_RINGS = new Set("VAT SMR MCO LIE AND BRN TLS QAT".split(" "));
  const MIN_PX = { WSM: 16, NRU: 16, CPV: 16, COM: 16, MUS: 16, SYC: 16, STP: 22, MDV: 30 };
  const DEFAULT_MIN_PX = 8;
  const CLUSTERS = [{ name: "Lesser Antilles", members: "ATG KNA DMA LCA VCT GRD BRB TTO".split(" ") }];
  const PAD = 0.25; // degrees of sea around island shapes
  // Tuvalu is missing from the 1:50m data, so its atolls are listed here
  const TUVALU = [[176.12, -5.68], [176.31, -6.29], [177.15, -7.48], [178.69, -7.47], [177.33, -7.21],
    [178.42, -8.0], [179.2, -8.52], [179.47, -10.78], [179.8, -9.4]];

  // Map files keep their coordinates packed (tools/geopack.py): a geometry {type, q, s} holds each ring or line as whole
  // numbers in steps of 10^-s degrees (s = 3 unless given), each point but the first as the step from the one before.
  // GG.unpack turns them back into {type, coordinates}, in place: q / 10^s is the very same number the plain file held.
  // (Nothing under "properties" is packed; a plain file passes through unchanged.)
  // Shared borders: a file may keep the stretches its rings and lines share once, in its top-level "arcs" ({q, s}: each arc
  // packed as a line is), and a geometry {type, a} lists its rings' and lines' arcs: arc i, or ~i for arc i backwards,
  // joined end to end (each arc starts on the point the one before ended on). The rings come back exactly as they were.
  const GEOMS = { Point: 1, MultiPoint: 1, LineString: 1, MultiLineString: 1, Polygon: 1, MultiPolygon: 1 };
  const POW10 = [1, 10, 100, 1000, 10000, 100000, 1000000];
  function unpackLine(a, d) {
    const out = new Array(a.length >> 1);
    for (let i = 0, j = 0, x = 0, y = 0; i < a.length; i += 2, j++) { x += a[i]; y += a[i + 1]; out[j] = [x / d, y / d]; }
    return out;
  }
  function unpackGeom(g, arcs) {
    if (g.a) return arcGeom(g, arcs);
    const d = POW10[g.s === undefined ? 3 : g.s], q = g.q, t = g.type;
    const c = t === "Point" ? [q[0] / d, q[1] / d] : t === "MultiPoint" || t === "LineString" ? unpackLine(q, d)
      : t === "MultiPolygon" ? q.map(p => p.map(r => unpackLine(r, d))) : q.map(r => unpackLine(r, d));
    const out = {};
    for (const k in g) if (k === "q") out.coordinates = c; else if (k !== "s") out[k] = g[k];
    return out;
  }
  // the file's arcs as whole numbers (each [x0, y0, x1, y1, ...]), and their scale
  function readArcs(A) {
    const list = A.q.map(a => {
      const out = new Array(a.length);
      for (let i = 0, x = 0, y = 0; i < a.length; i += 2) { x += a[i]; y += a[i + 1]; out[i] = x; out[i + 1] = y; }
      return out;
    });
    return { list, d: POW10[A.s === undefined ? 3 : A.s] };
  }
  function joinArcs(refs, arcs) {
    const L = arcs.list, d = arcs.d;
    let n = refs.length ? 1 : 0;
    for (let i = 0; i < refs.length; i++) n += (L[refs[i] < 0 ? ~refs[i] : refs[i]].length >> 1) - 1;
    const out = new Array(n);
    for (let i = 0, j = 0; i < refs.length; i++) {
      const r = refs[i], a = L[r < 0 ? ~r : r], m = a.length >> 1, skip = i ? 1 : 0; // (the point the last arc ended on)
      if (r >= 0) for (let k = skip; k < m; k++) out[j++] = [a[2 * k] / d, a[2 * k + 1] / d];
      else for (let k = m - 1 - skip; k >= 0; k--) out[j++] = [a[2 * k] / d, a[2 * k + 1] / d];
    }
    return out;
  }
  function arcGeom(g, arcs) {
    const a = g.a, t = g.type, join = r => joinArcs(r, arcs);
    const c = t === "LineString" ? join(a) : t === "MultiPolygon" ? a.map(p => p.map(join)) : a.map(join);
    const out = {};
    for (const k in g) if (k === "a") out.coordinates = c; else out[k] = g[k];
    return out;
  }
  function unpackIn(o, arcs) {
    if (Array.isArray(o)) {
      for (let i = 0; i < o.length; i++) { const v = o[i]; if (v && typeof v === "object") { if ((v.q || v.a) && GEOMS[v.type]) o[i] = unpackGeom(v, arcs); else unpackIn(v, arcs); } }
    } else if (o && typeof o === "object") {
      for (const k in o) {
        if (k === "properties" || k === "coordinates") continue;
        const v = o[k];
        if (v && typeof v === "object") { if ((v.q || v.a) && GEOMS[v.type]) o[k] = unpackGeom(v, arcs); else unpackIn(v, arcs); }
      }
    }
    return o;
  }
  // (a whole file: its shared arcs, if it has them, are at its top)
  GG.unpack = function (o) {
    const A = o && o.arcs && Array.isArray(o.arcs.q) ? o.arcs : null;
    if (A) delete o.arcs;
    return unpackIn(o, A && readArcs(A));
  };

  async function getJSON(url) {
    const r = await fetch(url);
    if (!r.ok) throw new Error("Could not load " + url);
    return r.json();
  }

  // country shapes from the topology, with pauses between batches (see `breather` below)
  async function featuresOf(topo, byId, object = "countries") {
    const groups = {};
    topo.objects[object].geometries.forEach(g => (groups[g.id] = groups[g.id] || []).push(g));
    const out = [];
    for (const [id, gs] of Object.entries(groups)) {
      await breather();
      const geometry = gs.length > 1 ? topojson.merge(topo, gs) : topojson.feature(topo, gs[0]).geometry;
      out.push({ type: "Feature", id, geometry, c: byId[id] || null });
    }
    return out;
  }

  // ----- small helpers for shapes in a local flat plane (degrees, x scaled by cos(lat)) -----
  function unwrap(lls) {
    const spans = lls.some(p => p[0] > 90) && lls.some(p => p[0] < -90);
    return spans ? lls.map(([lo, la]) => [lo < 0 ? lo + 360 : lo, la]) : lls.map(p => p.slice());
  }
  function makePlane(lls) {
    const lon0 = d3.mean(lls, p => p[0]), lat0 = d3.mean(lls, p => p[1]), k = Math.cos(lat0 * Math.PI / 180);
    return {
      to: ([lo, la]) => [(lo - lon0) * k, la],
      from: ([x, y]) => { let lo = lon0 + x / k; if (lo > 180) lo -= 360; return [lo, y]; },
    };
  }
  // oval along the islands' main direction (PCA), so chains get a squashed, tilted ellipse
  function ellipseFor(pts, pad) {
    const mx = d3.mean(pts, p => p[0]), my = d3.mean(pts, p => p[1]);
    let sxx = 0, syy = 0, sxy = 0;
    pts.forEach(([x, y]) => { const dx = x - mx, dy = y - my; sxx += dx * dx; syy += dy * dy; sxy += dx * dy; });
    const th = 0.5 * Math.atan2(2 * sxy, sxx - syy), cs = Math.cos(th), sn = Math.sin(th);
    const uv = pts.map(([x, y]) => [(x - mx) * cs + (y - my) * sn, -(x - mx) * sn + (y - my) * cs]);
    const u0 = d3.min(uv, p => p[0]), u1 = d3.max(uv, p => p[0]), v0 = d3.min(uv, p => p[1]), v1 = d3.max(uv, p => p[1]);
    const cu = (u0 + u1) / 2, cv = (v0 + v1) / 2;
    let a = (u1 - u0) / 2 + pad, b = (v1 - v0) / 2 + pad;
    b = Math.max(b, a * 0.3);
    let s = 1; uv.forEach(([u, v]) => { s = Math.max(s, ((u - cu) / a) ** 2 + ((v - cv) / b) ** 2); });
    a *= Math.sqrt(s); b *= Math.sqrt(s);
    return { cx: mx + cu * cs - cv * sn, cy: my + cu * sn + cv * cs, a, b, th };
  }
  function ellipsePts(e, n = 72) {
    const cs = Math.cos(e.th), sn = Math.sin(e.th), out = [];
    for (let i = 0; i < n; i++) {
      const t = i / n * 2 * Math.PI, u = e.a * Math.cos(t), v = e.b * Math.sin(t);
      out.push([e.cx + u * cs - v * sn, e.cy + u * sn + v * cs]);
    }
    return out;
  }
  // Kiribati: a sideways figure 8. West lobe = Gilbert Islands, larger east lobe = Phoenix + Line Islands,
  // joined by a waist that narrows without pinching shut, smoothed into one outline.
  function kiribatiShape(polys, toPlane, splitX) {
    const west = [], east = [];
    polys.forEach(pts => (d3.mean(pts, p => p[0]) < splitX ? west : east).push(...pts.map(toPlane)));
    const w = ellipseFor(west, PAD * 1.3); w.a *= 0.94; w.b *= 0.9;
    // pull the west end in towards Banaba (away from Nauru), keeping every island inside
    const sgn = Math.cos(w.th) >= 0 ? 1 : -1, ux = Math.cos(w.th) * sgn, uy = Math.sin(w.th) * sgn;
    const inside = e => west.every(([x, y]) => {
      const cs = Math.cos(e.th), sn = Math.sin(e.th), u = (x - e.cx) * cs + (y - e.cy) * sn, v = -(x - e.cx) * sn + (y - e.cy) * cs;
      return (u / (e.a - PAD * 0.5)) ** 2 + (v / (e.b - PAD * 0.5)) ** 2 <= 1;
    });
    for (let step = 0.035; step > 0.004; step -= 0.005) {
      const d = w.a * step, e = Object.assign({}, w, { cx: w.cx + ux * d, cy: w.cy + uy * d, a: w.a - d });
      if (inside(e)) { Object.assign(w, e); break; }
    }
    const eastE = ellipseFor(east, PAD * 2);
    const parts = [w, eastE];
    const dx = eastE.cx - w.cx, dy = eastE.cy - w.cy;
    parts.push({ cx: (w.cx + eastE.cx) / 2, cy: (w.cy + eastE.cy) / 2, a: Math.hypot(dx, dy) / 2,
      b: Math.min(w.b / 0.9, eastE.b) * 0.9, th: Math.atan2(dy, dx) });
    // smooth union of the three ovals, traced with d3.contours
    const ext = d3.max(parts, e => Math.max(e.a, e.b));
    const x0 = d3.min(parts, e => e.cx) - ext * 1.3, x1 = d3.max(parts, e => e.cx) + ext * 1.3;
    const y0 = d3.min(parts, e => e.cy) - ext * 1.3, y1 = d3.max(parts, e => e.cy) + ext * 1.3;
    const n = 240, m = Math.max(40, Math.round(n * (y1 - y0) / (x1 - x0))), K = 1.8, vals = new Array(n * m);
    for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) {
      const x = x0 + (i + 0.5) * (x1 - x0) / n, y = y0 + (j + 0.5) * (y1 - y0) / m;
      let s = 0;
      parts.forEach(e => {
        const cs = Math.cos(e.th), sn = Math.sin(e.th), u = (x - e.cx) * cs + (y - e.cy) * sn, v = -(x - e.cx) * sn + (y - e.cy) * cs;
        s += Math.exp(-K * (Math.hypot(u / e.a, v / e.b) - 1));
      });
      vals[j * n + i] = Math.log(s) / K;
    }
    const cont = d3.contours().size([n, m]).thresholds([0])(vals)[0];
    const ring = cont.coordinates.map(p => p[0]).sort((p, q) => q.length - p.length)[0];
    return ring.slice(0, -1).filter((_, i) => i % 2 === 0).map(([gx, gy]) => [x0 + gx * (x1 - x0) / n, y0 + gy * (y1 - y0) / m]);
  }

  function islandShape(c, polys) {
    const all = unwrap(polys.flat());
    const plane = makePlane(all);
    let ringPlane;
    if (c.iso === "KIR") {
      let i = 0;
      const per = polys.map(p => { const s = all.slice(i, i + p.length); i += p.length; return s; });
      try { ringPlane = kiribatiShape(per, plane.to, 180); }
      catch (e) { console.error(e); ringPlane = ellipsePts(ellipseFor(all.map(plane.to), PAD)); }
    } else {
      ringPlane = ellipsePts(ellipseFor(all.map(plane.to), PAD));
    }
    const ring = ringPlane.map(plane.from);
    const cPlane = d3.polygonCentroid(ringPlane);
    return { ring, center: plane.from(cPlane) };
  }

  // Terrain: data/relief.jpg is a 4096x2048 whole-world shaded relief (plate carree) where white = flat.
  // Returns the image; its grey values (`grey`, and `levels`: smaller averaged copies) are worked out only when first asked
  // for, by the old way of drawing the globe (pixel by pixel): reading the picture back takes a good part of a second,
  // which the graphics-card drawing (js/glraster.js) doesn't need. Not started until the splash has gone (GG.afterSplash).
  let reliefPromise = null;
  function reliefLevels(img) {
    const w = img.naturalWidth, h = img.naturalHeight, cv = document.createElement("canvas");
    cv.width = w; cv.height = h;
    const cx = cv.getContext("2d"); cx.drawImage(img, 0, 0);
    const rgba = cx.getImageData(0, 0, w, h).data, grey = new Uint8Array(w * h);
    for (let i = 0, j = 0; i < grey.length; i++, j += 4) grey[i] = rgba[j];
    // smaller, averaged copies (mip levels) so the globe can read the one that suits the zoom
    const levels = [{ w, h, grey }];
    while (levels[levels.length - 1].w > 256) {
      const p = levels[levels.length - 1], nw = p.w >> 1, nh = p.h >> 1, g = new Uint8Array(nw * nh);
      for (let y = 0; y < nh; y++) for (let x = 0; x < nw; x++) {
        const i = 2 * y * p.w + 2 * x;
        g[y * nw + x] = (p.grey[i] + p.grey[i + 1] + p.grey[i + p.w] + p.grey[i + p.w + 1] + 2) >> 2;
      }
      levels.push({ w: nw, h: nh, grey: g });
    }
    return levels;
  }
  GG.loadRelief = function () {
    if (!reliefPromise) reliefPromise = new Promise((resolve, reject) => {
      const img = new Image();
      img.onload = () => {
        const w = img.naturalWidth, h = img.naturalHeight;
        // sharper tiles for the zoomed-in flat map (optional: terrain still works without them)
        fetch("data/relief/index.json").then(r => r.ok ? r.json() : null).catch(() => null).then(ix => {
          // (levels with their own tile size are for the graphics-card drawing only: js/glraster.js)
          const tiles = ix && { size: ix.tile, levels: ix.levels.filter(l => !l.tile).map(l => ({ w: l.w, h: l.h, set: new Set(l.tiles) })),
            gl: ix.levels.map(l => { const set = new Set(l.tiles), size = l.tile || ix.tile;
              return { ppd: l.w / 360, deg: size * 360 / l.w, has: k => set.has(k), url: k => "data/relief/" + l.w + "/" + k + ".jpg" }; }) };
          let lv = null;
          const r = { img, w, h, tiles };
          Object.defineProperty(r, "levels", { get: () => lv || (lv = reliefLevels(img)) });
          Object.defineProperty(r, "grey", { get: () => r.levels[0].grey });
          resolve(r);
        });
      };
      img.onerror = () => { reliefPromise = null; reject(new Error("Could not load terrain")); };
      (GG.afterSplash || (f => f()))(() => { img.src = "data/relief.jpg"; });
    });
    return reliefPromise;
  };

  // Loading is split into small steps with a pause between them, so the splash animation can keep drawing
  // (on a phone, doing it all in one go froze the splash for the best part of a second).
  // (while the splash shows, a pause waits for the next frame to be drawn: a plain setTimeout let the browser run chunk after
  // chunk without drawing a frame, and the splash froze for a third of a second; a frame isn't waited for longer than 50 ms,
  // in case frames have stopped, say with the app in the background)
  const pause = () => new Promise(r => {
    if (!GG.splashShowing) { setTimeout(r, 0); return; }
    let done = false; const go = () => { if (!done) { done = true; setTimeout(r, 0); } };
    requestAnimationFrame(go); setTimeout(go, 50);
  });
  // in a long loop: a pause once about 8 ms of work has gone by since the last one (it was every 12 or 25 shapes), so the
  // splash keeps drawing on a slow phone, and a quick one doesn't stop a hundred times to wait for it
  let lastPause = 0;
  const breather = async () => { if (performance.now() - lastPause > 8) { await pause(); lastPause = performance.now(); } };

  // ----- US states (build 3): the same shape of data as the world map, so the map and games work unchanged -----
  const US_RINGS = new Set(["RI", "DE"]); // small states with an adaptive circle
  GG.loadUS = async function () {
    const [topo, states] = await Promise.all([getJSON("data/us-states.json"), getJSON("data/states.json")]);
    const byId = {}, byIso = {};
    states.forEach(c => { byId[c.id] = c; byIso[c.iso] = c; });
    await pause();
    const feats = await featuresOf(topo, byId, "states");
    prepareParts(feats, US_RINGS, "us/");
    const borders = topojson.feature(topo, topo.objects.borders), coast = topojson.feature(topo, topo.objects.coast);
    return { kind: "us", countries: states, byIso, f50: feats, f110: feats, borders50: borders, borders110: borders,
      coast50: coast, coast110: coast, clusters: [], ringPx: DEFAULT_MIN_PX,
      // borders between just some of the states (the statehood timeline only draws the ones that existed)
      bordersWhere: test => topojson.mesh(topo, topo.objects.states, (a, b) => a !== b && test(byId[a.id], byId[b.id])) };
  };
  // the parts of a country map (states, provinces): tap and label data, like the world map's countries
  // `ringDeg`: parts smaller than this (degrees across) also get a circle, e.g. the City of London or Sark
  function prepareParts(feats, rings, flagDir, ringDeg = 0) {
    for (const f of feats) {
      f.centroid = d3.geoCentroid(f); f.radius = Math.PI;
      const c = f.c; if (!c) continue;
      c.feature = f;
      c.flagKey = c.flagKey || flagDir + c.iso; // data/flags/<flagKey>.webp (the UK data names it: several share a flag)
      c.bounds = d3.geoBounds(f);
      const polys = f.geometry.type === "MultiPolygon" ? f.geometry.coordinates : [f.geometry.coordinates];
      // the main (biggest) polygon; a part of one polygon is its own, with the centre and bounds worked out above
      let best = polys[0], bestA = -1;
      if (polys.length > 1) polys.forEach(p => { const a = d3.geoArea({ type: "Polygon", coordinates: p }); if (a > bestA) { bestA = a; best = p; } });
      const one = polys.length === 1, main = { type: "Polygon", coordinates: best }, mb = one ? c.bounds : d3.geoBounds(main);
      c.anchor = c.anchorLL || (one ? f.centroid : d3.geoCentroid(main)); // (the build gives a point inside when the centre falls outside, e.g. Gansu)
      c.sizeDeg = Math.max((mb[1][0] - mb[0][0]) * Math.cos((mb[0][1] + mb[1][1]) / 2 * Math.PI / 180), mb[1][1] - mb[0][1]);
      c.minPx = DEFAULT_MIN_PX;
      c.ring = c.ringAdaptive = rings.has(c.iso) || c.sizeDeg < ringDeg;
    }
  }
  // the Rivers games' parts: lines, so no circles; the anchor is the build's point half way along
  function prepareLines(feats) {
    for (const f of feats) {
      const c = f.c;
      f.centroid = d3.geoCentroid(f); f.radius = Math.PI;
      c.feature = f; c.flagKey = ""; c.bounds = d3.geoBounds(f); c.anchor = c.anchorLL || f.centroid;
      const b = c.bounds;
      c.sizeDeg = Math.max((b[1][0] - b[0][0]) * Math.cos((b[0][1] + b[1][1]) / 2 * Math.PI / 180), b[1][1] - b[0][1]);
      c.minPx = DEFAULT_MIN_PX; c.ring = c.ringAdaptive = false;
    }
  }
  // a country map stored as plain GeoJSON with its border and coast lines (tools/build_ca.py, tools/build_uk.py)
  async function loadShapes(shapesUrl, itemsUrl, kind, flagDir, rings, lakes, ringDeg) {
    const [fc, items] = await Promise.all([getJSON(shapesUrl), getJSON(itemsUrl)]);
    GG.fixWinding(GG.unpack(fc));
    const byId = {}, byIso = {};
    items.forEach(c => { byId[c.id] = c; byIso[c.iso] = c; });
    await pause();
    const feats = fc.features.map(f => ({ type: "Feature", id: f.id, geometry: f.geometry, c: byId[f.id] || null }));
    prepareParts(feats, rings, flagDir, ringDeg);
    // with each border's two parts recorded (Australia), a timeline can draw only the borders that existed then
    const bordersWhere = fc.pairs ? test => ({ type: "MultiLineString", coordinates: fc.pairs
      .filter(([a, b]) => test(byId[a], byId[b])).flatMap(([, , g]) => g.type === "LineString" ? [g.coordinates] : g.coordinates) }) : null;
    return { kind, countries: items, byIso, f50: feats, f110: feats, borders50: fc.borders, borders110: fc.borders, bordersWhere,
      detail: fc.detail || null, // the detail level's tile index (tools/detail.py), if the map has one
      coast50: fc.coast, coast110: fc.coast, clusters: [], ringPx: DEFAULT_MIN_PX,
      lakes: lakes || null, lakes110: lakes || null,
      nationBorders: fc.nations || null, // UK: between England, Scotland, Wales (and NI and the Republic), drawn bolder
      scaleBars: fc.scaleBars || null, // insets' own fixed scale bars (tools/build_country.py, tools/build_es.py)
      frames: fc.frames || null, // insets' frames, drawn straight (tools/build_es.py: the Canaries)
      labels: fc.labels || null, // names on grey areas (Bir Tawil, unclaimed)
      shaded: fc.shaded || null, // grey areas in a darker grey (Western Sahara's Sahrawi-controlled zone, on Morocco's map)
      disputed: fc.disputed || null }; // India and others: disputed borders, drawn dotted
  }
  // ----- Britain and Ireland's counties (build 4): set = "historic" or "ceremonial"; each includes Ireland's 32
  // counties and the Crown Dependencies, with France as a grey area. Small counties (the City of London, the
  // Channel Islands, Clackmannanshire...) get a circle.
  // the UK and Ireland's five countries (Learning mode's first view; the counties come after "Focus on ...")
  GG.loadUKNations = async lakes => {
    const g = await loadShapes("data/uk-nations.json", "data/uk-nations-info.json", "ukn", "uk/", new Set(), lakes, 0.25);
    g.nationBorders = g.borders50; // every border here is between countries: drawn bold
    return g;
  };
  GG.loadUK = (set, lakes) => loadShapes(`data/uk-${set}.json`, `data/counties-${set}.json`, set === "historic" ? "uk" : "ukc",
    "uk/", new Set(), lakes, 0.25);

  // ----- Canada's provinces and territories: plain GeoJSON with the border and coast lines made by tools/build_ca.py.
  // The US and Greenland are grey areas around them (ids "T-..."). `lakes` = the world map's lakes (Great Lakes etc.).
  const CA_RINGS = new Set(["PE"]); // Prince Edward Island is a sliver at full-Canada zoom
  GG.loadCA = lakes => loadShapes("data/ca-provinces.json", "data/provinces.json", "ca", "ca/", CA_RINGS, lakes);
  // India's 28 states and 8 union territories (tools/build_in.py); the small ones get circles
  const IN_RINGS = new Set(["IN-CH", "IN-DL", "IN-GA", "IN-PY", "IN-DH", "IN-LD"]);
  GG.loadIN = lakes => loadShapes("data/in-states.json", "data/in-parts.json", "in", "in/", IN_RINGS, lakes);
  // China's 33 provincial-level divisions (tools/build_cn.py); Hong Kong and Macau are specks, so they get circles
  const CN_RINGS = new Set(["CN-HK", "CN-MO"]);
  GG.loadCN = lakes => loadShapes("data/cn-provinces.json", "data/cn-parts.json", "cn", "cn/", CN_RINGS, lakes);
  // Russia's 83 federal subjects (tools/build_ru.py; longitudes past 180° in the far east); the two federal cities and the
  // smallest North Caucasus republics get circles
  const RU_RINGS = new Set(["RU-MOW", "RU-SPE", "RU-IN", "RU-SE", "RU-AD", "RU-KB", "RU-KC", "RU-CE"]);
  // Australia's 6 states, 2 mainland territories and Jervis Bay (tools/build_au.py); the ACT and Jervis Bay get circles
  const AU_RINGS = new Set(["AU-ACT", "AU-JBT"]);
  GG.loadAU = lakes => loadShapes("data/au-states.json", "data/au-parts.json", "au", "au/", AU_RINGS, lakes);
  // Mexico's 31 states and Mexico City (tools/build_mx.py), with a detail level; the small central ones get circles
  const MX_RINGS = new Set(["MX-CMX", "MX-TLA", "MX-MOR", "MX-AGU", "MX-COL"]);
  GG.loadMX = lakes => loadShapes("data/mx-states.json", "data/mx-parts.json", "mx", "mx/", MX_RINGS, lakes);
  // Airport codes (Misc_games.md, idea_01): the airports chosen for a game (a random pick from a pot: js/app.js) on the
  // world map. Each airport is a part with no shape, drawn as a dot (c.dot) and tapped like a small country's circle;
  // the countries are a grey background. Airports sharing a city code (LON, NYC) are a cluster: a numbered bubble
  // while their dots overlap, splitting as you zoom in. name = the code; capitals = the city and its other names.
  let airportData = null;
  GG.airportData = async () => (airportData = airportData || await getJSON("data/airport-sets.json"));
  GG.loadAirports = async (world, codes, place = null) => {
    const A = await GG.airportData(), byIso = {};
    const items = codes.map(code => {
      const a = A.airports[code], ll = place ? place(code) : a.l; // (place: where it's drawn, e.g. moved into an inset)
      const c = { iso: "AP-" + code, id: "AP-" + code, code, name: code, names: [code].concat(a.y ? [a.y] : []),
        capitals: [a.c].concat(a.a || []), cont: a.k, car: false, capLL: [], anchor: ll, bounds: [ll, ll], sizeDeg: 0, ring: true, dot: true,
        minPx: DEFAULT_MIN_PX, flagKey: a.i || "",
        info: { kind: "Airport", full: a.n, city: a.c, ciso: a.i, flag: false },
        feature: { type: "Feature", geometry: { type: "Point", coordinates: ll } } };
      byIso[c.iso] = c;
      return c;
    });
    const groups = {};
    items.forEach(c => { const cc = A.airports[c.code].y; if (cc) (groups[cc] = groups[cc] || []).push(c); });
    const ctx = fs => fs.map(f => ({ ...f, c: null })); // the countries, as background (no part of the game)
    return { kind: "ap", countries: items, byIso, f50: ctx(world.f50), f110: ctx(world.f110), borders50: world.borders50,
      borders110: world.borders110, coast50: world.coast50, coast110: world.coast110, lakes: world.lakes, lakes110: world.lakes110,
      clusters: Object.entries(groups).filter(([, m]) => m.length > 1).map(([name, members]) => ({ name, members })), ringPx: DEFAULT_MIN_PX };
  };
  // Lakes (World_features_games.md, F1; tools/build_lakes_game.py): the lakes chosen for a game on the world map. Each
  // lake is a part with its own shape, drawn in a water colour (info.fill "lake") over the countries, which are a grey
  // background; small lakes (under about 0.7° across) get the adaptive circle the small countries have.
  // The other World features (tools/build_features_game.py; F4, F5, F6): the seas, the islands, the deserts and other
  // regions, played the same way. Each family's file has `items` (the lakes' has `lakes`); the seas have no shapes of
  // their own: theirs are Earth mode's (data/earth/seas.json), picked by name. Seas and lakes are drawn in a water colour.
  const FEAT_FILES = { lakes: "data/lakes-game.json", seas: "data/seas-game.json", straits: "data/straits-game.json", islands: "data/islands-game.json", regions: "data/regions-game.json", rivers: "data/rivers-game.json" };
  const featData = {};
  GG.featData = fam => (featData[fam] = featData[fam] || (async () => {
    const D = await getJSON(FEAT_FILES[fam]).then(GG.unpack);
    D.items = D.items || D.lakes;
    if (D.src) { // (the seas: the shapes from Earth mode's file, by name)
      const E = await getJSON(D.src).then(GG.unpack), byName = new Map(E.features.map(f => [f.properties.name, f.geometry]));
      D.features = D.items.map(i => ({ type: "Feature", id: i.id, geometry: byName.get(i.ne) }));
    }
    return D;
  })().catch(e => { delete featData[fam]; throw e; }));
  let isleLand = null;
  GG.islandLandData = () => (isleLand = isleLand || getJSON("data/islands-land.json").catch(e => { isleLand = null; throw e; }));
  GG.lakeData = () => GG.featData("lakes");
  // The Islands game's land. Its shapes in the data (Natural Earth's outlines) aren't what's drawn: a group's is a loose
  // line round it, mostly sea, and a single island's is smoother than the map's coast, so grey showed in its inlets (the
  // user, 2026-12-24). What's drawn is the map's own land, at whichever level of detail is on: data/islands-land.json
  // (tools/build_island_land.py) lists each island's pieces. A group's outline stays for taps and as a dotted line
  // (js/mapview.js, drawGroups), unless its land fills most of it.
  const polysOf = g => (g.type === "MultiPolygon" ? g.coordinates : [g.coordinates]);
  function islandLand(world, feats, L) {
    // a level's polygons, each with its box (one over the date line: all round)
    const pieces = (key, fs) => (world[key] = world[key] || fs.flatMap(f => polysOf(f.geometry).map(p => ({ p, b: d3.geoBounds({ type: "Polygon", coordinates: p }) }))));
    const pick = (key, fs, at) => (at || []).map(ll => pieces(key, fs).find(({ p, b: [[x0, y0], [x1, y1]] }) => ll[1] >= y0 && ll[1] <= y1
      && (x0 <= x1 ? ll[0] >= x0 && ll[0] <= x1 : ll[0] >= x0 || ll[0] <= x1) && d3.geoContains({ type: "Polygon", coordinates: p }, ll))).filter(Boolean).map(o => o.p);
    const shapeOf = (f, ps) => {
      const d = { type: "Feature", id: f.id, geometry: { type: "MultiPolygon", coordinates: ps }, c: f.c };
      d.centroid = f.centroid; d.radius = f.radius;
      return d;
    };
    const outlines = [], f50 = [], f110 = [];
    for (const f of feats) {
      const ps = pick("pieces50", world.f50, L["50m"][f.id]), d = ps.length ? shapeOf(f, ps) : null;
      const group = f.c.info.fk === "Island group" && !(d && d3.geoArea(d) > 0.75 * d3.geoArea(f));
      if (group) outlines.push(f); else if (d) { f.c.feature = d; f.c.bounds = d3.geoBounds(d); } // (a tap on what's drawn)
      const at50 = d || (group ? shapeOf(f, []) : f), lo = pick("pieces110", world.f110, L["110m"][f.id]);
      f50.push(at50); f110.push(lo.length ? shapeOf(f, lo) : at50);
    }
    // a tile of the finer levels with the islands' pieces as shapes of their own, over the countries (kept per tile)
    const order = new Map(feats.map((f, i) => [f.id, i])), made = new WeakMap();
    const tile = (key, e) => {
      const rows = (L[key][e.name] || []).filter(r => order.has(r[1]));
      if (made.has(e)) return made.get(e);
      const by = new Map();
      for (const [fi, id, which] of rows) {
        const all = polysOf(e.fc.features[fi].geometry), ps = which ? which.map(i => all[i]) : all;
        by.set(id, (by.get(id) || []).concat(ps));
      }
      const like = f => ({ type: "Feature", id: f.id, geometry: f.geometry, centroid: f.centroid, radius: f.radius, bounds: f.bounds, c: null });
      const any = e.fc.features[0];
      const isles = [...by].sort((a, b) => order.get(a[0]) - order.get(b[0])).map(([id, ps]) => ({ ...like(any), id, geometry: { type: "MultiPolygon", coordinates: ps } }));
      const out = { name: e.name, cell: e.cell, fc: { ...e.fc, features: e.fc.features.map(like).concat(isles) } };
      made.set(e, out);
      return out;
    };
    return { f50, f110, outlines, tile };
  }
  GG.loadFeatures = async (world, fam, ids) => {
    const L = await GG.featData(fam), byIso = {}, want = new Set(ids);
    const shapes = new Map(L.features.map(f => [f.id, f.geometry]));
    const water = fam === "lakes" || fam === "seas" || fam === "straits";
    const items = L.items.filter(l => want.has(l.id) && shapes.get(l.id)).map(l => {
      const c = { ...l, iso: l.iso || l.id, capitals: [], car: false, capLL: [], flagKey: "",
        info: fam === "lakes"
          ? { kind: "Lake", fill: "lake", area: l.area, depth: l.depth, countries: l.countries, inn: l.inn, out: l.out, fact: l.fact, lk: l.kind, flag: false }
          : fam === "rivers"
            ? { kind: "Feature", fam, fk: "River", line: true, km: l.km, length: l.length, flow: l.flow, basin: l.basin, mouth: l.mouth, fact: l.fact, caps: l.caps, countries: l.countries, flag: false }
            : { kind: "Feature", fam, fk: l.kind, fill: water ? "lake" : undefined, area: l.area, ocean: l.ocean, deepest: l.deepest,
              links: l.links, between: l.between, width: l.width, fact: l.fact, flag: false } };
      byIso[c.iso] = c;
      return c;
    });
    // (smaller first, so a tap finds a small one before a big one round it; the shapes are drawn the other way, big
    // first, so the small one is on top)
    items.sort((a, b) => (a.area || 0) - (b.area || 0));
    const feats = items.slice().reverse().map(c => ({ type: "Feature", id: c.id, geometry: shapes.get(c.id), c }));
    const ctx = fs => fs.map(f => ({ ...f, c: null })); // the countries, as background (no part of the game)
    if (fam === "rivers") { // (lines: drawn and tapped apart from the shapes, js/mapview.js drawLineParts and lineAt)
      prepareLines(feats);
      return { kind: fam, countries: items, byIso, f50: ctx(world.f50), f110: ctx(world.f110), lines: feats,
        borders50: world.borders50, borders110: world.borders110, coast50: world.coast50, coast110: world.coast110,
        lakes: world.lakes, lakes110: world.lakes110, clusters: [], ringPx: DEFAULT_MIN_PX, credit: L.credit };
    }
    prepareParts(feats, new Set(), "", 0.7);
    const land = fam === "islands" ? islandLand(world, feats, await GG.islandLandData()) : null;
    return { kind: fam, countries: items, byIso, f50: ctx(world.f50).concat(land ? land.f50 : feats), f110: ctx(world.f110).concat(land ? land.f110 : feats),
      outlines: land && land.outlines, tiers: !!land, tierTile: land && land.tile, // (the finer levels, as on the world map)
      bright: !water, // (bright: on land, among the grey countries, so in a colour that stands out from them)
      borders50: world.borders50, borders110: world.borders110, coast50: world.coast50, coast110: world.coast110,
      lakes: water ? null : world.lakes, lakes110: water ? null : world.lakes110, // (the world map's own lakes would cover the game's)
      clusters: [], ringPx: DEFAULT_MIN_PX, credit: L.credit };
  };
  GG.loadLakes = (world, ids) => GG.loadFeatures(world, "lakes", ids);
  // the Countries of 1914 / 1938 / 1960 (tools/build_hist_countries.py; Empires_and_wars.md T5f): each sovereign state of
  // that year as one part (its colonies included), over the world map's countries as a grey background
  // (its borders are that year's, the lines the states share)
  let histCountries = null;
  GG.histCountryData = async () => (histCountries = histCountries || await getJSON("data/hist-countries.json").then(GG.unpack));
  GG.loadHistCountries = async (world, year) => {
    const D = (await GG.histCountryData()).years[year], byIso = {};
    const shapes = new Map(D.features.map(f => [f.id, f.geometry]));
    const items = D.states.map(s => {
      const c = { iso: s.id, id: s.id, name: s.name, names: [s.name].concat(s.also || []), cont: s.cont, anchorLL: s.anchorLL,
        capitals: [], car: false, capLL: [], flagKey: "",
        info: { kind: "State of " + year, year, note: s.note, today: s.today, flag: false } };
      byIso[c.iso] = c;
      return c;
    });
    const feats = items.map(c => ({ type: "Feature", id: c.id, geometry: shapes.get(c.id), c }));
    prepareParts(feats, new Set(), "", 1.2);
    const ctx = fs => fs.map(f => ({ ...f, c: null })); // today's countries, as background (no part of the game)
    return { kind: "hc", year, countries: items, byIso, f50: ctx(world.f50).concat(feats), f110: ctx(world.f110).concat(feats),
      borders50: D.borders, borders110: D.borders, coast50: world.coast50, coast110: world.coast110,
      lakes: world.lakes, lakes110: world.lakes110, clusters: [], ringPx: DEFAULT_MIN_PX, credit: (await GG.histCountryData()).credit };
  };
  // Argentina's 23 provinces and the City of Buenos Aires (tools/build_ar.py), with a detail level; the city gets a circle
  GG.loadAR = lakes => loadShapes("data/ar-states.json", "data/ar-parts.json", "ar", "ar/", new Set(["AR-C"]), lakes);
  // Nigeria's 36 states and the FCT (tools/build_ng.py), with a detail level; Lagos (the smallest) gets a circle
  GG.loadNG = lakes => loadShapes("data/ng-states.json", "data/ng-parts.json", "ng", "ng/", new Set(["NG-LA"]), lakes);
  // Spain's two sets (tools/build_es.py): the 17 communities and 2 cities, and the 50 provinces and 2 cities; Ceuta and
  // Melilla get circles; the Canaries are in an inset (their coordinates moved: see tools/build_es.py, SHIFT)
  GG.loadES = lakes => loadShapes("data/es-states.json", "data/es-parts.json", "es", "es/", new Set(["ES-CE", "ES-ML"]), lakes);
  GG.loadESP = lakes => loadShapes("data/esp-states.json", "data/esp-parts.json", "esp", "esp/", new Set(["ESP-CE", "ESP-ML"]), lakes);
  // Italy's 20 regions (tools/build_it.py), with a detail level; Vatican City and San Marino as coloured circles
  const IT_RINGS = new Set(["IT-VA", "IT-SM"]);
  GG.loadIT = lakes => loadShapes("data/it-states.json", "data/it-parts.json", "it", "it/", IT_RINGS, lakes);
  // France's 13 metropolitan regions (tools/build_fr.py), with a detail level; no circles needed
  GG.loadFR = lakes => loadShapes("data/fr-states.json", "data/fr-parts.json", "fr", "fr/", new Set(), lakes);
  // Japan's 47 prefectures (tools/build_jp.py), with a detail level; the smallest (Osaka, Kagawa, Tokyo) get circles
  const JP_RINGS = new Set(["JP-27", "JP-37", "JP-13"]);
  GG.loadJP = lakes => loadShapes("data/jp-states.json", "data/jp-parts.json", "jp", "jp/", JP_RINGS, lakes);
  // The country maps built by tools/build_country.py (jobs/overnight_v2.md): one loader. Rings: the capital cities that
  // sit inside a bigger part (Vienna, Prague, Brussels). `flagDir`: the flags' folder, if not the code (Belgium's regions).
  const C_RINGS = { at: ["AT-9"], cz: ["CZ-PR"], be: ["BE-BRU"], ber: ["BER-BRU"], ch: ["CH-BS", "CH-AI", "CH-ZG"], co: ["CO-DC"], pe: ["PE-CAL", "PE-LMA"], eg: ["EG-LX"],
    my: ["MY-14", "MY-16", "MY-15"] };
  // the world's disputed territories (tools/build_disputes.py), loaded once
  let disputesP = null;
  // (each shape the right way round for d3: an area, not the whole world but it)
  const fixGeoms = gs => gs.forEach(g => g && GG.fixWinding({ features: [{ geometry: g }] }));
  GG.loadDisputes = () => (disputesP = disputesP || getJSON("data/disputes.json").then(GG.unpack)
    .then(ds => { ds.forEach(d => fixGeoms([d.shape, d.s50, d.s110, d.isles])); return ds; }).catch(() => []));
  // a country map's disputes fitted to its own lines (tools/fit_disputes.py): { light: {id: shape}, detail: {id: shape} }
  // (detail: fitted to its detail level, where that covers the area), or null when it has none
  GG.loadDisputeFits = code => getJSON(`data/disputes/${code}.json`).then(GG.unpack)
    .then(f => { [f.light, f.detail].forEach(m => fixGeoms(Object.values(m || {}))); return f; }).catch(() => null);
  GG.loadCountry = (code, lakes, flagDir) => loadShapes(`data/${code}-states.json`, `data/${code}-parts.json`, code,
    (flagDir || code) + "/", new Set(C_RINGS[code] || []), lakes);
  // Germany's 16 states (tools/build_de.py), with a detail level; Berlin and Bremen get circles
  const DE_RINGS = new Set(["DE-BE", "DE-HB"]);
  GG.loadDE = lakes => loadShapes("data/de-states.json", "data/de-parts.json", "de", "de/", DE_RINGS, lakes);
  // Brazil's 26 states and the Federal District (tools/build_br.py), with a detail level; the Federal District gets a circle
  const BR_RINGS = new Set(["BR-DF"]);
  GG.loadBR = lakes => loadShapes("data/br-states.json", "data/br-parts.json", "br", "br/", BR_RINGS, lakes);
  // Russia's expansion timeline (tools/build_ru.py history): approximate pieces with the years Russia held them
  // "held" (Russia's that year), "lost" (held earlier), "annexed" (annexed since, not recognised: until annexed_to, if
  // the annexation ended, East Timor's 1976–1999), or null
  GG.heldIn = (f, y) => {
    const pr = f.properties;
    if (pr.annexed && y >= pr.annexed && !(pr.annexed_to && y >= pr.annexed_to)) return "annexed";
    // (a span ends in the year the land was lost, already not held; one that began and ended in one year covers that year)
    if (pr.held.some(([a, b]) => a <= y && (b === null || y < Math.max(b, a + 1)))) return "held";
    // (gone: land that was only promised it, and isn't shown as lost afterwards: San Stefano's Bulgaria)
    return !pr.gone && pr.held.some(([a]) => a <= y) ? "lost" : null;
  };
  // "held" land the country only claimed then (its card says "Claimed by Peru", until as_to if it was settled in its favour)
  GG.claimedIn = (f, y) => {
    const { as, as_from, as_to } = f.properties;
    return /^Claimed/.test(as || "") && !(as_from && y < as_from) && !(as_to && y >= as_to) && GG.heldIn(f, y) === "held";
  };
  // (the North Caucasus republics have their own circles; no numbered bubble, removed 2026-11-17)
  GG.loadRU = lakes => loadShapes("data/ru-regions.json", "data/ru-parts.json", "ru", "ru/", RU_RINGS, lakes);

  // Fewer points in lines and outlines (Douglas–Peucker, tolerance in degrees), for things redrawn every frame
  GG.simplify = function (g, tol, keepSmall = false) {
    const line = pts => {
      if (pts.length < 3) return pts;
      const keep = new Uint8Array(pts.length); keep[0] = keep[pts.length - 1] = 1;
      const stack = [[0, pts.length - 1]];
      while (stack.length) {
        const [a, b] = stack.pop(), [ax, ay] = pts[a], [bx, by] = pts[b], dx = bx - ax, dy = by - ay, L = dx * dx + dy * dy;
        let best = -1, bd = tol * tol;
        for (let i = a + 1; i < b; i++) {
          const [px, py] = pts[i];
          const u = L ? Math.max(0, Math.min(1, ((px - ax) * dx + (py - ay) * dy) / L)) : 0;
          const ex = ax + u * dx - px, ey = ay + u * dy - py, d = ex * ex + ey * ey;
          if (d > bd) { bd = d; best = i; }
        }
        if (best > 0) { keep[best] = 1; stack.push([a, best], [best, b]); }
      }
      return pts.filter((_, i) => keep[i]);
    };
    const ring = r => { const out = line(r); return out.length >= 4 ? out : keepSmall ? r : null; };
    const geom = gm => {
      const t = gm.type, c = gm.coordinates;
      if (t === "LineString") return { type: t, coordinates: line(c) };
      if (t === "MultiLineString") return { type: t, coordinates: c.map(line) };
      if (t === "Polygon") return { type: t, coordinates: c.map(ring).filter(Boolean) };
      if (t === "MultiPolygon") return { type: t, coordinates: c.map(p => p.map(ring).filter(Boolean)).filter(p => p.length) };
      return gm;
    };
    if (g.type === "FeatureCollection") return { type: g.type, features: g.features.map(f => ({ ...f, geometry: geom(f.geometry) })) };
    if (g.type === "Feature") return { ...g, geometry: geom(g.geometry) };
    return geom(g);
  };

  // d3 wants clockwise outer rings: a polygon wound the other way reads as the whole world except that area.
  // Each part that d3 sees as bigger than half the globe is turned round.
  GG.fixWinding = function (fc) {
    fc.features.forEach(f => {
      const g = f.geometry; if (!g) return;
      const polys = g.type === "Polygon" ? [g.coordinates] : g.type === "MultiPolygon" ? g.coordinates : [];
      polys.forEach(p => { if (d3.geoArea({ type: "Polygon", coordinates: p }) > 2 * Math.PI) p.forEach(r => r.reverse()); });
    });
    return fc;
  };

  // ----- the middle level (jobs/globe_detail.md, 2026-12-13): the 1:50m map simplified to about MID_TOL degrees, drawn
  // while the globe spins on a device too slow to spin the full map (mapview.js, spinLevel). The 1:110m map used before
  // leaves out most small islands, so they flickered on and off with every spin. This one is simplified on the topology's
  // shared arcs, so neighbours still meet, and every arc keeps a few points, so no island or lake drops out.
  const MID_TOL = 0.05;
  async function simplifyTopo(topo, tol) {
    const [sx, sy] = topo.transform.scale, [tx, ty] = topo.transform.translate, R = Math.PI / 180;
    const arcs = [];
    for (const a of topo.arcs) {
      await breather(); // (in short steps: a spin just after the app opens stays smooth)
      arcs.push(simplifyArc(a));
    }
    return { ...topo, arcs };
    function simplifyArc(a) {
      const n = a.length;
      if (n <= 4) return a;
      const qx = new Int32Array(n), qy = new Int32Array(n);
      for (let i = 0, x = 0, y = 0; i < n; i++) { x += a[i][0]; y += a[i][1]; qx[i] = x; qy[i] = y; }
      // measured on the sphere, from the great circle the globe draws between two kept points: on a flat grid of degrees a
      // border along a parallel (the 49th, US-Canada) is a straight line and lost its middle, and the globe bowed it
      // a degree towards the pole while it spun
      const PX = new Float64Array(n), PY = new Float64Array(n), PZ = new Float64Array(n);
      for (let i = 0; i < n; i++) {
        const lo = (qx[i] * sx + tx) * R, la = (qy[i] * sy + ty) * R, c = Math.cos(la);
        PX[i] = c * Math.cos(lo); PY[i] = c * Math.sin(lo); PZ[i] = Math.sin(la);
      }
      const ang = (i, j) => { const dx = PX[i] - PX[j], dy = PY[i] - PY[j], dz = PZ[i] - PZ[j]; return 2 * Math.asin(Math.min(1, Math.sqrt(dx * dx + dy * dy + dz * dz) / 2)) / R; };
      // each point's importance: Douglas-Peucker's distance (in degrees) when it's picked, never more than its parent's
      const imp = new Float64Array(n), stack = [0, n - 1, Infinity];
      while (stack.length) {
        const cap = stack.pop(), b = stack.pop(), a0 = stack.pop();
        if (b - a0 < 2) continue;
        let nx = PY[a0] * PZ[b] - PZ[a0] * PY[b], ny = PZ[a0] * PX[b] - PX[a0] * PZ[b], nz = PX[a0] * PY[b] - PY[a0] * PX[b];
        const nl = Math.hypot(nx, ny, nz); nx /= nl || 1; ny /= nl || 1; nz /= nl || 1;
        let best = -1, bd = -1;
        for (let i = a0 + 1; i < b; i++) {
          let d;
          if (nl < 1e-12) d = ang(a0, i); // (the ends meet: a whole ring)
          else {
            const t = PX[i] * nx + PY[i] * ny + PZ[i] * nz, qx_ = PX[i] - t * nx, qy_ = PY[i] - t * ny, qz_ = PZ[i] - t * nz;
            // within the arc from a0 to b: off it by the angle to its circle; beyond an end: by the angle to that end
            const sa = (PY[a0] * qz_ - PZ[a0] * qy_) * nx + (PZ[a0] * qx_ - PX[a0] * qz_) * ny + (PX[a0] * qy_ - PY[a0] * qx_) * nz;
            const sb = (qy_ * PZ[b] - qz_ * PY[b]) * nx + (qz_ * PX[b] - qx_ * PZ[b]) * ny + (qx_ * PY[b] - qy_ * PX[b]) * nz;
            d = sa >= 0 && sb >= 0 ? Math.asin(Math.min(1, Math.abs(t))) / R : Math.min(ang(a0, i), ang(b, i));
          }
          if (d > bd) { bd = d; best = i; }
        }
        const v = Math.min(cap, bd); imp[best] = v;
        stack.push(a0, best, v, best, b, v);
      }
      // kept: the ends, every point that matters at this tolerance, and the most important few whatever their size
      // (2, or 3 for an arc that is a whole ring: an island), so no ring collapses to a line
      const keep = new Uint8Array(n); keep[0] = keep[n - 1] = 1;
      const closed = qx[0] === qx[n - 1] && qy[0] === qy[n - 1], K = closed ? 3 : 2;
      const top = [];
      for (let i = 1; i < n - 1; i++) {
        if (imp[i] >= tol) keep[i] = 1;
        if (top.length < K || imp[i] > imp[top[top.length - 1]]) {
          top.push(i); top.sort((p, q) => imp[q] - imp[p]); if (top.length > K) top.pop();
        }
      }
      top.forEach(i => { keep[i] = 1; });
      const out = [];
      for (let i = 0, px = 0, py = 0; i < n; i++) if (keep[i]) { out.push([qx[i] - px, qy[i] - py]); px = qx[i]; py = qy[i]; }
      return out;
    }
  }
  // Built once, a moment after the world map loads (in short steps, so the app stays responsive). Until it's ready the
  // globe spins with the 1:110m map, as before. GG.midLevel: { geom: id -> { src: the 1:50m geometry, geometry },
  // coast, borders, lakes, src: { coast, borders, lakes } (the 1:50m ones they stand in for) }.
  GG.midLevel = null;
  let midDone; GG.midReady = new Promise(r => { midDone = r; });
  async function buildMid(t50, byId, f50, coast50, borders50, lakes) {
    const t0 = performance.now(), tm = await simplifyTopo(t50, MID_TOL), took = performance.now() - t0; // (with its pauses)
    await pause();
    const fm = GG.fixWinding({ features: await featuresOf(tm, byId) }).features;
    const src = new Map(f50.map(f => [f.id, f.geometry])), geom = new Map();
    fm.forEach(f => { if (src.has(f.id)) geom.set(f.id, { src: src.get(f.id), geometry: f.geometry }); });
    await pause();
    GG.midLevel = {
      geom, coast: topojson.feature(tm, tm.objects.coast), borders: topojson.feature(tm, tm.objects.borders),
      lakes: lakes && GG.simplify(lakes, MID_TOL / 2, true), src: { coast: coast50, borders: borders50, lakes }, took,
    };
    midDone(GG.midLevel);
    if (GG.loadLevels) GG.loadLevels();
  }

  // The small lakes and islands the 1:50m map leaves out but the finer levels have (tools/even_levels.py): loaded a moment after
  // the map, and drawn with it from the zoom where they can be seen (js/mapview.js, smallNow), so none pops in with a finer
  // level. GG.worldSmall: [{ size (the smallest in this band, degrees across), lakes, isles: the shapes }], biggest first.
  const SMALL_BANDS = [0.6, 0.4, 0.28, 0.2, 0.14, 0.112, 0.07];
  GG.worldSmall = null;
  let smallDone; GG.smallReady = new Promise(r => { smallDone = r; });
  async function loadSmall() {
    const fs = GG.fixWinding(GG.unpack(await getJSON("data/world-small.json"))).features;
    await pause();
    const out = SMALL_BANDS.map(size => ({ size, lakes: [], isles: [] }));
    fs.forEach(f => { const b = out.find(o => f.properties.s >= o.size); if (b) (f.properties.k === "lake" ? b.lakes : b.isles).push(f); });
    smallDone(GG.worldSmall = out);
  }

  GG.loadGeo = async function () {
    const [t50, t110, countries, lakes] = await Promise.all([
      getJSON("data/world-50m.json"), getJSON("data/world-110m.json"), getJSON("data/countries.json"),
      getJSON("data/lakes.json").catch(() => null)]); // the big lakes (optional: the map works without them)
    if (lakes) GG.fixWinding(GG.unpack(lakes));
    const byId = {}, byIso = {};
    countries.forEach(c => { byId[c.id] = c; byIso[c.iso] = c; });
    await pause();
    const f110 = await featuresOf(t110, byId);
    await pause();
    const f50 = await featuresOf(t50, byId);
    await pause();
    // border and coastline lines are prepared in advance by tools/build_data.py
    const borders50 = topojson.feature(t50, t50.objects.borders), borders110 = topojson.feature(t110, t110.objects.borders);
    const coast50 = topojson.feature(t50, t50.objects.coast), coast110 = topojson.feature(t110, t110.objects.coast);
    await pause();

    // per-feature culling data for the globe: centroid and angular radius
    for (const fs of [f110, f50]) for (const f of fs) {
      await breather();
      f.centroid = d3.geoCentroid(f);
      const b = (f.bounds = d3.geoBounds(f)); // (kept: the country's bounds, and the taps' test, use it too)
      f.radius = Math.max(...[[b[0][0], b[0][1]], [b[1][0], b[1][1]], [b[0][0], b[1][1]], [b[1][0], b[0][1]]]
        .map(p => d3.geoDistance(p, f.centroid)));
      if (b[0][0] > b[1][0]) f.radius = Math.PI; // crosses the date line: never cull
    }
    await pause();

    for (const f of f50) {
      await breather();
      const c = f.c; if (!c) continue;
      c.feature = f;
      c.bounds = f.bounds;
      const polys = f.geometry.type === "MultiPolygon" ? f.geometry.coordinates : [f.geometry.coordinates];
      // the main (biggest) polygon; a country of one polygon is its own, with the centre and bounds worked out above
      let best = polys[0], bestA = -1;
      if (polys.length > 1) polys.forEach(p => { const a = d3.geoArea({ type: "Polygon", coordinates: p }); if (a > bestA) { bestA = a; best = p; } });
      const one = polys.length === 1, main = { type: "Polygon", coordinates: best };
      c.anchor = one ? f.centroid : d3.geoCentroid(main);
      const mb = one ? f.bounds : d3.geoBounds(main);
      const latMid = (mb[0][1] + mb[1][1]) / 2;
      c.sizeDeg = Math.max((mb[1][0] - mb[0][0]) * Math.cos(latMid * Math.PI / 180), mb[1][1] - mb[0][1]);
      if (ISLANDS.has(c.iso)) c.shape = islandShape(c, polys.map(p => p[0]));
    }
    f110.forEach(f => { if (f.c) f.c.feature110 = f; });
    setTimeout(() => buildMid(t50, byId, f50, coast50, borders50, lakes).catch(e => console.warn("middle level:", e)), 1500);
    setTimeout(() => loadSmall().catch(e => console.warn("small lakes and islands:", e)), 1500); // (optional: the map works without)

    const tuv = byIso.TUV;
    tuv.shape = islandShape(tuv, TUVALU.map(p => [p]));
    tuv.anchor = tuv.shape.center; tuv.sizeDeg = 0; tuv.bounds = d3.geoBounds({ type: "MultiPoint", coordinates: TUVALU });

    countries.forEach(c => {
      c.minPx = MIN_PX[c.iso] || DEFAULT_MIN_PX;
      c.ring = RINGS.has(c.iso);
      c.ringAdaptive = ADAPTIVE_RINGS.has(c.iso);
    });
    return {
      countries, byIso, f50, f110, borders50, borders110, coast50, coast110, lakes,
      tiers: true, // the world map's finer levels, tiled (js/mapview.js, TIERS)
      lakes110: lakes && GG.simplify(lakes, 0.08), // lighter lakes while the globe spins
      clusters: CLUSTERS.map(cl => ({ name: cl.name, members: cl.members.map(i => byIso[i]) })),
      ringPx: DEFAULT_MIN_PX,
    };
  };
})();
