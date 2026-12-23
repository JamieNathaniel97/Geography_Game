/* Gaia Quest: whole-world pictures drawn on the graphics card (WebGL 2): the terrain, and Earth mode's drained ocean,
   seafloor age, climate zones and sea level.

   A picture is a plate carrée image of the whole world (north at the top, from 180°W), with optional sharper tiles. The
   graphics card reads it with mipmaps (smaller, averaged copies) and blends neighbouring pixels, so fine detail stays
   smooth instead of flickering as the map moves, at full resolution even while the globe turns.

   - The globe: each screen pixel is turned back into longitude and latitude (inverse orthographic) in the shader.
   - The flat map (the world's wrapping maps, cylindrical: each row one latitude): the picture is laid on a mesh of thin
     strips, one per 0.1° of latitude, placed with the map's own projection.
   - Zoomed in: a "detail" picture of the area on screen, put together from the sharper tiles (loaded as they come on
     screen), drawn over the world picture where it has them.

   GG.glRaster.render(view, R, alpha) draws picture R for the view onto a canvas the size of the map's canvas and returns
   it (draw it straight away: the canvas is shared), or null when WebGL 2 isn't available (the callers then draw it the
   old way). R is the caller's: { src: image or canvas, ver: bump when src changes, tiles: { levels: [{ ppd, deg, has(key),
   url(key) }] }, ink: a colour laid on instead of the picture itself, the thicker the darker the picture is there, [r, g, b, how strongly], or null; gain: the picture made this much brighter first }, keys "x_y" from 180°W and 90°N. ?nogl=1 turns it off (for comparisons). */
(function () {
  "use strict";
  const GG = (window.GG = window.GG || {});
  const RAD = Math.PI / 180, DEG = 180 / Math.PI;
  const VS = `#version 300 es
in vec2 aPos; in vec2 aUV;
uniform vec2 uScale, uOff;
out vec2 vUV;
void main() { vUV = aUV; gl_Position = vec4(aPos * uScale + uOff, 0.0, 1.0); }`;
  const FS = `#version 300 es
precision highp float;
uniform sampler2D uWorld, uDetail;
uniform int uGlobe, uHasDetail, uMode, uRise;
uniform sampler2D uLut; uniform float uCut;
uniform vec2 uC; uniform float uR, uH, uLon0, uSp, uCp, uAlpha;
uniform vec4 uInk; // the terrain: its colour (js/mapview.js INKS) and how strongly (0: the picture as it is)
uniform float uGain;
uniform vec4 uDet; // the detail picture: west longitude, north latitude, width and height in degrees
in vec2 vUV; out vec4 o;
const float DEG = 57.29577951308232;
void main() {
  vec2 uv = vUV; float edge = 1.0;
  if (uGlobe == 1) {
    float x = (gl_FragCoord.x - uC.x) / uR, y = (uC.y - (uH - gl_FragCoord.y)) / uR;
    float rho = sqrt(x * x + y * y);
    edge = clamp((1.0 - rho) * uR + 0.5, 0.0, 1.0); // (a smooth rim)
    if (rho > 0.999999) { float s = 0.999999 / rho; x *= s; y *= s; }
    float cc = sqrt(max(0.0, 1.0 - x * x - y * y));
    float lat = asin(clamp(cc * uSp + y * uCp, -1.0, 1.0)) * DEG;
    float lon = uLon0 + atan(x, cc * uCp - y * uSp) * DEG;
    uv = vec2(fract((lon + 180.0) / 360.0), (90.0 - lat) / 180.0);
  }
  // how fast the picture moves across the screen (for the mipmap), without the jump where 180° wraps round
  vec2 gx = dFdx(uv), gy = dFdy(uv);
  vec2 uw = vec2(fract(uv.x + 0.5), uv.y), gx2 = dFdx(uw), gy2 = dFdy(uw);
  if (abs(gx2.x) + abs(gy2.x) < abs(gx.x) + abs(gy.x)) { gx.x = gx2.x; gy.x = gy2.x; }
  if (uMode == 1) { // (the sea level: the picture is the heights' steps; the water's edge drawn where they cross uCut)
    float h = textureGrad(uWorld, uv, gx, gy).r * 255.0, w = max(fwidth(h), 0.02);
    float a = uRise == 1 ? clamp((uCut - 0.5 - h) / w + 0.5, 0.0, 1.0) : clamp((h - uCut + 0.5) / w + 0.5, 0.0, 1.0);
    vec4 l = texture(uLut, vec2(((uRise == 1 ? min(h, uCut - 1.0) : max(h, uCut)) + 0.5) / 256.0, 0.5));
    float al = l.a * a * uAlpha * edge;
    o = vec4(l.rgb * al, al);
    return;
  }
  vec4 c = textureGrad(uWorld, uv, gx, gy);
  if (uHasDetail == 1) {
    float lon = uv.x * 360.0 - 180.0, lat = 90.0 - uv.y * 180.0;
    vec2 d = vec2(mod(lon - uDet.x + 720.0, 360.0) / uDet.z, (uDet.y - lat) / uDet.w);
    if (d.x >= 0.0 && d.x <= 1.0 && d.y >= 0.0 && d.y <= 1.0) {
      vec2 s = vec2(360.0 / uDet.z, 180.0 / uDet.w);
      vec4 dc = textureGrad(uDetail, d, gx * s, gy * s);
      c = dc + c * (1.0 - dc.a);
    }
  }
  if (uInk.a > 0.0) { // (white, flat, is clear)
    float a = c.a > 0.0 ? (1.0 - pow(clamp(dot(c.rgb, vec3(0.2126, 0.7152, 0.0722)) / c.a * uGain, 0.0, 1.0), uInk.a)) * uAlpha * edge : 0.0;
    o = vec4(uInk.rgb * a, a);
    return;
  }
  o = c * (uAlpha * edge);
}`;
  let cv = null, gl = null, prog = null, U = null, quad = null, aniso = null, maxTex = 4096, broken = false, par = null, linked = false;
  const live = new Set(); // the pictures with textures on the card
  const off = /[?&]nogl=1/.test(location.search);

  function init() {
    if (gl) return true;
    if (broken || off) return false;
    try {
      cv = document.createElement("canvas");
      gl = cv.getContext("webgl2", { alpha: true, premultipliedAlpha: true, antialias: false, depth: false, stencil: false, preserveDrawingBuffer: false });
      if (!gl) throw new Error("no webgl2");
      const sh = (type, src) => {
        const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
        if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
        return s;
      };
      prog = gl.createProgram();
      gl.attachShader(prog, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FS));
      gl.bindAttribLocation(prog, 0, "aPos"); gl.bindAttribLocation(prog, 1, "aUV");
      par = gl.getExtension("KHR_parallel_shader_compile");
      gl.linkProgram(prog); linked = false;
      return true;
    } catch (e) {
      broken = true; gl = null;
      return false;
    }
  }
  // the shaders ready (compiled in the background where the driver can): false while they're still compiling
  function ready() {
    if (linked) return true;
    if (par && !gl.getProgramParameter(prog, par.COMPLETION_STATUS_KHR)) return false;
    try {
      if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog));
      U = {};
      ["uWorld", "uDetail", "uGlobe", "uHasDetail", "uMode", "uRise", "uLut", "uCut", "uC", "uR", "uH", "uLon0", "uSp", "uCp", "uAlpha", "uInk", "uGain", "uDet", "uScale", "uOff"]
        .forEach(n => { U[n] = gl.getUniformLocation(prog, n); });
      quad = mesh(new Float32Array([-1, -1, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 1, 1, 0, 0]));
      aniso = gl.getExtension("EXT_texture_filter_anisotropic");
      maxTex = Math.min(4096, gl.getParameter(gl.MAX_TEXTURE_SIZE));
      gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
      gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
      cv.addEventListener("webglcontextlost", e => { e.preventDefault(); gl = null; live.forEach(R => { R._gl = null; R.shown = false; R.since = 0; }); live.clear(); flatFor = null; });
      linked = true;
      return true;
    } catch (e) {
      broken = true; gl = null;
      return false;
    }
  }
  // A picture that's an <img> (the terrain): its file decoded again in the background as four strips (ImageBitmaps from the
  // file's bytes: decoding the <img> itself, or sending it as it is, held up the page for a fifth of a second), sent to the
  // graphics card one strip a frame, then its mipmaps made. Its texture once it's all there, null until then.
  const isImg = im => typeof HTMLImageElement !== "undefined" && im instanceof HTMLImageElement;
  function imageTex(R, view) {
    const im = R.src, s = R._gl;
    let u = s.up;
    if (u && u.im !== im) { if (u.tex && u.tex !== s.tex) gl.deleteTexture(u.tex); u = s.up = null; }
    if (!u) {
      u = s.up = { im, strips: null, next: 0, tex: null, done: false };
      const W = im.naturalWidth, H = im.naturalHeight, h = Math.ceil(H / 4), opts = { premultiplyAlpha: "premultiply", colorSpaceConversion: "none" };
      u.h = h;
      if (typeof createImageBitmap !== "function") u.strips = "img";
      else fetch(im.src).then(r => r.blob())
        .then(b => Promise.all([0, 1, 2, 3].map(i => createImageBitmap(b, 0, i * h, W, Math.min(h, H - i * h), opts))))
        .then(bs => { if (s.up === u && !u.strips && !u.done) { u.strips = bs; view.requestDraw(); } else bs.forEach(b => b.close && b.close()); })
        .catch(() => { if (s.up === u && !u.strips) { u.strips = "img"; view.requestDraw(); } });
      if (u.strips !== "img") return null;
    }
    if (u.done) return u.tex;
    if (!u.strips && late(R)) u.strips = "img"; // (they never came: the <img> itself, in one go)
    if (!u.strips) return null;
    if (u.strips === "img") { u.tex = texture(im, gl.REPEAT); u.done = u.whole = true; return u.tex; }
    const W = im.naturalWidth, H = im.naturalHeight;
    if (!u.tex) {
      u.tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, u.tex);
      gl.texStorage2D(gl.TEXTURE_2D, Math.floor(Math.log2(Math.max(W, H))) + 1, gl.RGBA8, W, H);
      params(gl.REPEAT);
    }
    gl.bindTexture(gl.TEXTURE_2D, u.tex);
    const b = u.strips[u.next];
    gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, u.next * u.h, gl.RGBA, gl.UNSIGNED_BYTE, b);
    if (b.close) b.close();
    if (++u.next < u.strips.length) { view.requestDraw(); return null; }
    gl.generateMipmap(gl.TEXTURE_2D); u.done = true; u.strips = null;
    return u.tex;
  }
  function mesh(data) {
    const vao = gl.createVertexArray(), buf = gl.createBuffer();
    gl.bindVertexArray(vao); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 16, 0);
    gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 2, gl.FLOAT, false, 16, 8);
    gl.bindVertexArray(null);
    return { vao, buf, n: data.length / 4 };
  }
  function texture(src, wrapS) {
    const t = gl.createTexture();
    gl.bindTexture(gl.TEXTURE_2D, t);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, src);
    gl.generateMipmap(gl.TEXTURE_2D);
    params(wrapS);
    return t;
  }
  function params(wrapS) { // (the bound texture's filtering: mipmapped, blended, and sharper at a slant where it can be)
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, wrapS);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    if (aniso) gl.texParameterf(gl.TEXTURE_2D, aniso.TEXTURE_MAX_ANISOTROPY_EXT, Math.min(8, gl.getParameter(aniso.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
  }
  function drop(R) {
    const s = R._gl; if (!s) return;
    if (gl) { if (s.tex) gl.deleteTexture(s.tex); if (s.lut) gl.deleteTexture(s.lut); s.dets.forEach(d => { if (d.tex) gl.deleteTexture(d.tex); }); }
    R._gl = null; R.shown = false; R.since = 0; live.delete(R);
  }

  // the flat map's strips: one per 0.1° of latitude between the map's top and bottom, in its zoom-1 coordinates
  let flatFor = null, flatMesh = null;
  function strips(view) {
    if (flatFor === view.flat && flatMesh) return flatMesh;
    const f = view.flat, BW = view.BW, top = f.invert([BW / 2, 0])[1], bot = f.invert([BW / 2, view.BH])[1];
    const n = Math.ceil((top - bot) / 0.1), d = new Float32Array((n + 1) * 8);
    for (let i = 0; i <= n; i++) {
      const lat = Math.max(bot, top - i * 0.1), y = i === 0 ? 0 : i === n ? view.BH : f([0, lat])[1], v = (90 - lat) / 180;
      d.set([0, y, 0, v, BW, y, 1, v], i * 8);
    }
    if (flatMesh) { gl.deleteBuffer(flatMesh.buf); gl.deleteVertexArray(flatMesh.vao); }
    flatMesh = mesh(d); flatFor = f;
    return flatMesh;
  }

  // ----- the detail picture: the area on screen (and a margin), from the sharpest tiles it needs -----
  const imgs = new Map(); // url -> Image (the most recently used last)
  function tileImg(url, done) {
    let im = imgs.get(url);
    if (im) { imgs.delete(url); imgs.set(url, im); if (im.complete && im.naturalWidth) return im; }
    else {
      im = new Image(); im._wait = [];
      im.onload = () => { const w = im._wait; im._wait = []; w.forEach(f => f(im)); };
      im.onerror = () => { imgs.delete(url); };
      im.src = url; imgs.set(url, im);
      while (imgs.size > 120) imgs.delete(imgs.keys().next().value);
    }
    im._wait.push(done);
    return null;
  }
  // what's on screen: longitudes (unwrapped, w < e) and latitudes, and the screen's pixels per degree
  function onScreen(view) {
    const dpr = view.dpr, w = view.w, h = view.h;
    if (view.mode === "flat") {
      const t = view.t, BW = view.BW, BH = view.BH, k = t.k;
      const lw = -t.x / k / BW * 360 - 180, le = (w - t.x) / k / BW * 360 - 180;
      const y0 = Math.max(0, -t.y / k), y1 = Math.min(BH, (h - t.y) / k);
      if (y1 <= y0) return null;
      return { w: lw, e: le, n: view.flat.invert([BW / 2, y0])[1], s: view.flat.invert([BW / 2, y1])[1], ppd: k * BW / 360 * dpr };
    }
    const g = view.globeState(), R = g.scale, c = [-g.rotate[0], -g.rotate[1]], half = Math.hypot(w, h) / 2;
    const ang = half >= R ? 90 : Math.asin(half / R) * DEG, n = c[1] + ang, s = c[1] - ang;
    let dl = 180;
    if (n < 90 && s > -90) dl = Math.min(180, Math.asin(Math.min(1, Math.sin(ang * RAD) / Math.cos(c[1] * RAD))) * DEG);
    return { w: c[0] - dl, e: c[0] + dl, n: Math.min(90, n), s: Math.max(-90, s), ppd: R * RAD * dpr };
  }
  function covers(det, b) {
    const dw = (((b.w - det.w) % 360) + 360) % 360;
    return dw + (b.e - b.w) <= det.dl + 1e-6 && b.n <= det.n + 1e-6 && b.s >= det.n - det.dh - 1e-6;
  }
  function plan(R, b) {
    const levels = R.tiles.levels, base = R.src.width / 360;
    if (b.ppd <= base * 1.2) return null;
    let i = levels.findIndex(l => l.ppd >= b.ppd * 0.75); if (i < 0) i = levels.length - 1;
    const mw = (b.e - b.w) * 0.2, mh = (b.n - b.s) * 0.2;
    for (; i >= 0; i--) {
      const L = levels[i]; if (L.ppd <= base * 1.2) return null;
      let w = b.w - mw, e = b.e + mw, n = Math.min(90, b.n + mh), s = Math.max(-90, b.s - mh);
      if (e - w > 360) { w = -180; e = 180; }
      w = -180 + Math.floor((w + 180) * L.ppd) / L.ppd; n = 90 - Math.floor((90 - n) * L.ppd) / L.ppd;
      const cw = Math.ceil((e - w) * L.ppd), ch = Math.ceil((n - s) * L.ppd);
      if (cw <= maxTex && ch <= maxTex) return { L, w, n, dl: cw / L.ppd, dh: ch / L.ppd, cw, ch };
    }
    return null;
  }
  function build(view, R, p) {
    const s = R._gl, old = s.dets.get(view), c = document.createElement("canvas"); c.width = p.cw; c.height = p.ch;
    const cx = c.getContext("2d"), det = Object.assign(p, { cv: c, tex: null, dirty: true, up: 0 });
    // what the last detail picture had of this area, until the tiles come
    if (old) {
      const sc = p.L.ppd / old.L.ppd, dx = ((((old.w - p.w) % 360) + 540) % 360 - 180) * p.L.ppd, dy = (p.n - old.n) * p.L.ppd;
      cx.imageSmoothingEnabled = true; cx.drawImage(old.cv, dx, dy, old.cw * sc, old.ch * sc);
    }
    const L = p.L, nx = Math.round(360 / L.deg), e = p.w + p.dl, sLat = p.n - p.dh;
    const done = () => { if (s.dets.get(view) === det) { det.dirty = true; view.requestDraw(); } };
    // a place the sharp level has no tile for (no detail there at that size, or a level left out): the level below's
    const lower = R.tiles.levels[R.tiles.levels.indexOf(L) - 1];
    const fill = (lon0, latT) => {
      if (!lower || lower.ppd <= R.src.width / 360 * 1.2) return;
      const D = lower.deg, mx = Math.round(360 / D);
      for (let ly = Math.floor((90 - latT) / D); ly <= Math.floor((90 - (latT - L.deg) - 1e-9) / D); ly++) {
        for (let lu = Math.floor((lon0 + 180) / D); lu <= Math.floor((lon0 + L.deg + 180 - 1e-9) / D); lu++) {
          const k = (((lu % mx) + mx) % mx) + "_" + ly; if (!lower.has(k)) continue;
          const tw = -180 + lu * D, tn = 90 - ly * D; // (the overlap of the two tiles, in degrees)
          const w0 = Math.max(lon0, tw), e0 = Math.min(lon0 + L.deg, tw + D), n0 = Math.min(latT, tn), s0 = Math.max(latT - L.deg, tn - D);
          if (e0 <= w0 || n0 <= s0) continue;
          const put = im => {
            const sp = im.naturalWidth / D, dx = (w0 - p.w) * L.ppd, dy = (p.n - n0) * L.ppd, dw = (e0 - w0) * L.ppd, dh = (n0 - s0) * L.ppd;
            cx.clearRect(dx, dy, dw, dh); cx.imageSmoothingEnabled = true;
            cx.drawImage(im, (w0 - tw) * sp, (tn - n0) * sp, (e0 - w0) * sp, (n0 - s0) * sp, dx, dy, dw, dh);
            done();
          };
          const im = tileImg(lower.url(k), put); if (im) put(im);
        }
      }
    };
    for (let ty = Math.floor((90 - p.n) / L.deg); ty <= Math.floor((90 - sLat - 1e-9) / L.deg); ty++) {
      for (let tu = Math.floor((p.w + 180) / L.deg); tu <= Math.floor((e + 180 - 1e-9) / L.deg); tu++) {
        const key = (((tu % nx) + nx) % nx) + "_" + ty; if (!L.has(key)) { fill(-180 + tu * L.deg, 90 - ty * L.deg); continue; }
        const x = Math.round((-180 + tu * L.deg - p.w) * L.ppd), y = Math.round((p.n - (90 - ty * L.deg)) * L.ppd);
        const put = im => {
          cx.clearRect(x, y, im.naturalWidth, im.naturalHeight); cx.drawImage(im, x, y);
          done();
        };
        const im = tileImg(L.url(key), put);
        if (im) put(im);
      }
    }
    s.dets.set(view, det);
    if (old && old.tex) gl.deleteTexture(old.tex);
  }

  // (not while the splash shows or fades: setting up the graphics card and sending it the pictures takes a moment, which
  // made the splash's animation jerk; the old drawing does until then, and the map is redrawn once it's gone)
  let later = 0;
  function waitSplash(view) {
    const left = GG.splashShowing ? 700 : GG.splashGoneAt ? GG.splashGoneAt + 650 - performance.now() : 0;
    if (left <= 0) return false;
    if (!GG.splashShowing && !gl) init(); // (the splash has gone: start compiling)
    clearTimeout(later); later = setTimeout(() => view.requestDraw(), Math.max(50, left + 20));
    return true;
  }
  // The card is given PATIENCE ms to draw a picture for the first time. Some never do and never say so (the shaders "still
  // compiling" for ever, a picture that's never decoded, one that comes out empty): the terrain was then missing for good,
  // as the callers left it out while they waited. After that they draw it the old way (coming() is false) until the card
  // is ready, if it ever is.
  const PATIENCE = 2500, GIVE_UP = 30000;
  const late = R => !!R.since && performance.now() - R.since > PATIENCE;
  function render(view, R, alpha = 1) {
    if (!R || !R.src || waitSplash(view)) return null;
    if (view.mode === "flat" && !view.wrap) return null;
    if (broken || off) return null;
    if (!R.shown && !R.since) { R.since = performance.now(); setTimeout(() => view.requestDraw(), PATIENCE + 20); }
    if (R.shown) return draw(view, R, alpha, R.ink);
    const out = draw(view, R, alpha, null); // (as it is, the first time: `blank` looks at it)
    if (out) {
      if (isImg(R.src) && blank(view)) { // (the card drew nothing)
        if (R._gl.up && !R._gl.up.whole) { R._gl.up.done = false; R._gl.up.strips = "img"; setTimeout(() => view.requestDraw(), 0); } // (once more, with the <img> itself)
        else { broken = true; setTimeout(() => view.requestDraw(), 0); }
        return null;
      }
      R.shown = true; R.since = 0;
      return R.ink ? draw(view, R, alpha, R.ink) : out;
    }
    return out;
  }
  // whether the terrain as just drawn is empty: a line of pixels across the middle of the map, all clear or all black (the
  // terrain is mostly white, with no gaps). Looked at once for each picture, as reading it back holds up the card.
  function blank(view) {
    const W = cv.width, H = cv.height, t = view.t, dpr = view.dpr;
    const y0 = view.mode === "flat" ? Math.max(0, t.y) : 0, y1 = view.mode === "flat" ? Math.min(view.h, t.y + view.BH * t.k) : view.h;
    if (y1 - y0 < 4 || W < 1 || gl.isContextLost()) return false;
    const px = new Uint8Array(W * 4);
    gl.readPixels(0, Math.max(0, Math.min(H - 1, Math.round(H - (y0 + y1) / 2 * dpr))), W, 1, gl.RGBA, gl.UNSIGNED_BYTE, px);
    for (let i = 0; i < px.length; i += 4) if (px[i] > 8 && px[i + 3] > 8) return false;
    return !gl.isContextLost(); // (lost just now: started again at the next draw)
  }
  function draw(view, R, alpha, ink) {
    if (!init()) return null;
    if (!ready()) {
      if (performance.now() - R.since > GIVE_UP) { broken = true; gl = null; return null; }
      setTimeout(() => view.requestDraw(), late(R) ? 1000 : 30); return null;
    }
    const W = view.canvas.width, H = view.canvas.height;
    if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; }
    let s = R._gl;
    if (!s) { s = R._gl = { tex: null, ver: null, dets: new Map(), src: null }; live.add(R); }
    if (isImg(R.src)) {
      const tx = imageTex(R, view); if (!tx) return null;
      if (s.tex !== tx) { if (s.tex) gl.deleteTexture(s.tex); s.tex = tx; s.ver = R.ver; s.src = R.src; }
    } else if (s.ver !== R.ver || s.src !== R.src) { if (s.tex) gl.deleteTexture(s.tex); s.tex = texture(R.src, gl.REPEAT); s.ver = R.ver; s.src = R.src; }
    s.used = performance.now();
    // the detail picture: made afresh when the view settles somewhere it doesn't cover (or needs it sharper)
    let det = null;
    if (R.tiles && R.tiles.levels.length) {
      const b = onScreen(view), p = b && plan(R, b);
      if (!p) { const d = s.dets.get(view); if (d) { if (d.tex) gl.deleteTexture(d.tex); s.dets.delete(view); } }
      else {
        const cur = s.dets.get(view), ok = cur && cur.L === p.L && covers(cur, b);
        if (!ok && (!view.moving || !cur || cur.L.ppd < p.L.ppd * 0.5)) build(view, R, p);
        const d = s.dets.get(view); det = d && (d.L === p.L || view.moving) ? d : null;
      }
      if (det && det.dirty) {
        const now = performance.now();
        if (!det.tex || now - det.up > 150) {
          if (det.tex) gl.deleteTexture(det.tex);
          det.tex = texture(det.cv, gl.CLAMP_TO_EDGE); det.dirty = false; det.up = now;
        } else setTimeout(() => view.requestDraw(), 160);
      }
      if (det && !det.tex) det = null;
    }
    gl.viewport(0, 0, W, H); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.disable(gl.BLEND); gl.useProgram(prog);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, s.tex); gl.uniform1i(U.uWorld, 0);
    gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, det ? det.tex : s.tex); gl.uniform1i(U.uDetail, 1);
    gl.uniform1i(U.uHasDetail, det ? 1 : 0);
    if (det) gl.uniform4f(U.uDet, det.w, det.n, det.dl, det.dh);
    gl.uniform1f(U.uAlpha, alpha); gl.uniform4fv(U.uInk, ink || [0, 0, 0, 0]); gl.uniform1f(U.uGain, R.gain || 1); gl.uniform1f(U.uH, H);
    const level = R.kind === "level";
    gl.uniform1i(U.uMode, level ? 1 : 0);
    if (level) { // (the sea level's colours: a 256 x 1 picture, sent again when they change)
      if (!s.lut) {
        s.lut = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, s.lut);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      }
      gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, s.lut);
      if (s.lutVer !== R.lutVer) {
        gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 256, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(R.lut.buffer));
        gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); s.lutVer = R.lutVer;
      }
      gl.uniform1i(U.uLut, 2); gl.uniform1f(U.uCut, R.cut); gl.uniform1i(U.uRise, R.rise ? 1 : 0);
    } else { gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, s.tex); gl.uniform1i(U.uLut, 2); }
    const dpr = view.dpr;
    if (view.mode === "flat") {
      const t = view.t, m = strips(view);
      gl.uniform1i(U.uGlobe, 0); gl.bindVertexArray(m.vao);
      gl.uniform2f(U.uScale, 2 * t.k / view.w, -2 * t.k / view.h);
      view.copies().forEach(dx => {
        if (t.x + dx + view.BW * t.k < 0 || t.x + dx > view.w) return;
        gl.uniform2f(U.uOff, 2 * (t.x + dx) / view.w - 1, 1 - 2 * t.y / view.h);
        gl.drawArrays(gl.TRIANGLE_STRIP, 0, m.n);
      });
    } else {
      const g = view.globeState(), phi0 = -g.rotate[1] * RAD;
      gl.uniform1i(U.uGlobe, 1); gl.bindVertexArray(quad.vao);
      gl.uniform2f(U.uScale, 1, 1); gl.uniform2f(U.uOff, 0, 0);
      gl.uniform2f(U.uC, view.w / 2 * dpr, view.h / 2 * dpr); gl.uniform1f(U.uR, g.scale * dpr);
      gl.uniform1f(U.uLon0, -g.rotate[0]); gl.uniform1f(U.uSp, Math.sin(phi0)); gl.uniform1f(U.uCp, Math.cos(phi0));
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    }
    gl.bindVertexArray(null);
    // pictures not drawn for a while give their memory back
    const now = performance.now();
    live.forEach(o => { if (o !== R && now - o._gl.used > 20000) drop(o); });
    return cv;
  }
  // whether the graphics-card drawing of picture R is expected any moment (it may still be starting): the callers then skip
  // the picture for those few frames rather than draw it the old way (not for longer: see PATIENCE)
  const coming = R => !off && !broken && (!!gl || typeof WebGL2RenderingContext !== "undefined") && !(R && late(R));
  GG.glRaster = { render, drop, ok: () => init(), coming };
})();
