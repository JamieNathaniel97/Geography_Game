// A photo, full screen (the user, 2026-12-22: "zoom into the images themselves"): pinch, scroll or double-tap to zoom, drag
// to move about; ×, Escape or the phone's back button closes it. GG.Photo.open(src, caption); GG.Photo.zoomable(el, get)
// makes a picture on the page open here with a tap, or by pinching it (the same pinch carries on in the viewer).
(function () {
  const GG = (window.GG = window.GG || {});
  const MAX = 6;
  let box = null, img, cap, back = null, z = 1, x = 0, y = 0, moved = 0, lastTap = null;
  const ptrs = new Map();
  function make() {
    box = document.createElement("div");
    box.className = "photoview"; box.id = "photoView"; box.hidden = true;
    box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true"); box.setAttribute("aria-label", "Photo");
    box.innerHTML = `<img alt="" draggable="false"><p></p><button type="button" aria-label="Close the photo">×</button>`;
    img = box.querySelector("img"); cap = box.querySelector("p");
    box.querySelector("button").onclick = close;
    box.addEventListener("wheel", e => { e.preventDefault(); zoomAt(z * Math.exp(-e.deltaY * 0.002), e.clientX, e.clientY); }, { passive: false });
    box.addEventListener("pointerdown", e => { if (e.target.tagName !== "BUTTON") down(e); });
    document.body.appendChild(box);
  }
  // the picture's size on screen at zoom 1 (it's fitted to the screen), so it can't be dragged out of sight
  function fitted() {
    const W = box.clientWidth, H = box.clientHeight, k = Math.min(W / (img.naturalWidth || W), H / (img.naturalHeight || H));
    return [W, H, (img.naturalWidth || W) * k, (img.naturalHeight || H) * k];
  }
  function place() {
    const [W, H, w, h] = fitted(), mx = Math.max(0, (w * z - W) / 2), my = Math.max(0, (h * z - H) / 2);
    x = Math.max(-mx, Math.min(mx, x)); y = Math.max(-my, Math.min(my, y));
    img.style.transform = `translate(${x}px, ${y}px) scale(${z})`;
  }
  // zoom, keeping the spot under (cx, cy) where it is
  function zoomAt(to, cx, cy) {
    const n = Math.max(1, Math.min(MAX, to)), dx = cx - box.clientWidth / 2, dy = cy - box.clientHeight / 2;
    x = dx - (dx - x) * n / z; y = dy - (dy - y) * n / z; z = n; place();
  }
  const down = e => { if (!ptrs.size) moved = 0; else moved = 99; ptrs.set(e.pointerId, [e.clientX, e.clientY]); };
  function move(e) {
    const o = ptrs.get(e.pointerId); if (!o) return;
    const before = [...ptrs.values()], now = [e.clientX, e.clientY];
    ptrs.set(e.pointerId, now);
    moved += Math.hypot(now[0] - o[0], now[1] - o[1]);
    if (ptrs.size === 1) { x += now[0] - o[0]; y += now[1] - o[1]; place(); return; }
    const after = [...ptrs.values()], gap = p => Math.hypot(p[0][0] - p[1][0], p[0][1] - p[1][1]), mid = p => [(p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2];
    const a = mid(before), b = mid(after);
    x += b[0] - a[0]; y += b[1] - a[1];
    zoomAt(z * gap(after) / Math.max(1, gap(before)), b[0], b[1]);
  }
  function up(e) {
    if (!ptrs.delete(e.pointerId) || e.type === "pointercancel" || moved > 10) return;
    const t = e.timeStamp; // two quick taps: zoom in there, or back out
    if (lastTap && t - lastTap.t < 320 && Math.hypot(e.clientX - lastTap.x, e.clientY - lastTap.y) < 40) { zoomAt(z > 1.05 ? 1 : 2.5, e.clientX, e.clientY); lastTap = null; }
    else lastTap = { t, x: e.clientX, y: e.clientY };
  }
  const key = e => { if (e.key === "Escape") { e.stopPropagation(); close(); } };
  function open(src, caption, fingers) {
    if (!box) make();
    if (!box.hidden) return;
    back = document.activeElement;
    z = 1; x = y = 0; lastTap = null; ptrs.clear();
    if (fingers) { fingers.forEach((p, id) => ptrs.set(id, p)); moved = 99; }
    img.src = src; img.alt = caption || "Photo"; cap.textContent = caption || ""; cap.hidden = !caption;
    box.hidden = false; place(); img.onload = place;
    // (on the document: a pinch begun on the small picture keeps sending its moves there)
    document.addEventListener("pointermove", move); document.addEventListener("pointerup", up); document.addEventListener("pointercancel", up);
    document.addEventListener("keydown", key, true);
    box.querySelector("button").focus({ preventScroll: true });
  }
  function close() {
    if (!box || box.hidden) return false;
    box.hidden = true; ptrs.clear();
    document.removeEventListener("pointermove", move); document.removeEventListener("pointerup", up); document.removeEventListener("pointercancel", up);
    document.removeEventListener("keydown", key, true);
    if (back && back.isConnected) back.focus({ preventScroll: true });
    return true;
  }
  // el: what's listened on; get(event) gives [src, caption], or null when what was touched isn't a picture
  function zoomable(el, get) {
    const on = new Map();
    el.addEventListener("click", e => { const g = get(e); if (g) open(g[0], g[1]); });
    el.addEventListener("pointerdown", e => {
      const g = get(e); if (!g || e.pointerType !== "touch") return;
      on.set(e.pointerId, [e.clientX, e.clientY]);
      if (on.size === 2) { open(g[0], g[1], on); on.clear(); }
    });
    ["pointerup", "pointercancel"].forEach(t => el.addEventListener(t, e => on.delete(e.pointerId)));
  }
  GG.Photo = { open, close, zoomable, zoom: () => z, isOpen: () => !!box && !box.hidden };
})();
