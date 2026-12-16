// Shared helpers for DHANU — Pahili Bhoga.
export const W = 1080, H = 1920;
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export const ss = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const eo = x => 1 - Math.pow(1 - clamp(x), 3);
export const ei = x => Math.pow(clamp(x), 3);
export const eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
export const mk = (w = W, h = H) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
// deterministic hash noise — same value for the same input in every render worker
export const hh = x => { const s = Math.sin(x * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
export const rnd = (seed) => { let s = seed; return () => { s = (s * 1664525 + 1013904223) % 4294967296; return s / 4294967296; }; };

export function fill(c, col, a = 1) { if (a <= 0) return; c.save(); c.globalAlpha *= clamp(a); c.fillStyle = col; c.fillRect(0, 0, W, H); c.restore(); }
export function glow(c, x, y, r, a, col = '255,226,180') {
  if (a <= 0) return; c.save(); c.globalCompositeOperation = 'lighter';
  const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(.5, `rgba(${col},${a * .34})`); g.addColorStop(1, `rgba(${col},0)`);
  c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); c.restore();
}
// a paper / cloth / stone tooth, baked once per tint
const TOOTH = {};
export function tooth(key, w, h, build) { if (!TOOTH[key]) { const cv = mk(w, h); build(cv.getContext('2d'), cv); TOOTH[key] = cv; } return TOOTH[key]; }

// ── film grain, identical every frame index so workers agree
let GRAIN;
export function grain(c, t, amt = .055) {
  if (!GRAIN) {
    GRAIN = mk(512, 512); const g = GRAIN.getContext('2d'), d = g.createImageData(512, 512);
    for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (hh(i * .25 + .5) - .5) * 120; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
    g.putImageData(d, 0, 0);
  }
  const f = Math.floor(t * 30), ox = (f * 197) % 512, oy = (f * 311) % 512;
  c.save(); c.globalCompositeOperation = 'overlay'; c.globalAlpha = amt;
  c.fillStyle = c.createPattern(GRAIN, 'repeat'); c.translate(-ox, -oy); c.fillRect(ox, oy, W, H); c.restore();
}
export function vignette(c, a = .5, warm = false) {
  const g = c.createRadialGradient(540, 980, 300, 540, 980, 1250);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, warm ? `rgba(26,10,3,${a})` : `rgba(0,0,0,${a})`);
  c.save(); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
}
