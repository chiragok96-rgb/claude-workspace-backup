export const W = 1080, H = 1920;
export const clamp = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v;
export const lerp = (a, b, t) => a + (b - a) * t;
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export const ss = t => { t = clamp(t); return t * t * (3 - 2 * t); };
export const eo = t => 1 - Math.pow(1 - clamp(t), 3);
export const ei = t => Math.pow(clamp(t), 3);
export const eio = t => { t = clamp(t); return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
export const hh = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
export const mk = (w = W, h = H) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };

// ── the ground every scene sits on: laid cream paper with a real tooth
let PAPER = null;
export function paper(c, tint = 0) {
  if (!PAPER) {
    PAPER = mk(); const p = PAPER.getContext('2d');
    const g = p.createLinearGradient(0, 0, 340, 1920);
    g.addColorStop(0, '#f6efdd'); g.addColorStop(.45, '#efe6d0'); g.addColorStop(1, '#e6dbc2');
    p.fillStyle = g; p.fillRect(0, 0, W, H);
    for (let i = 0; i < 150; i++) {                        // the pulp, in soft blooms
      const x = hh(i * 2.7) * W, y = hh(i * 5.3) * H, r = 70 + 240 * hh(i * 1.3);
      const b = p.createRadialGradient(x, y, 0, x, y, r);
      b.addColorStop(0, `rgba(188,166,120,${.016 + .03 * hh(i)})`); b.addColorStop(1, 'rgba(188,166,120,0)');
      p.fillStyle = b; p.fillRect(x - r, y - r, r * 2, r * 2);
    }
    p.globalAlpha = .5;                                     // laid lines, as in real handmade paper
    for (let y = 0; y < H; y += 26) { p.fillStyle = 'rgba(206,188,146,.16)'; p.fillRect(0, y, W, 1); }
    for (let x = 0; x < W; x += 180) { p.fillStyle = 'rgba(206,188,146,.1)'; p.fillRect(x, 0, 1.4, H); }
    p.globalAlpha = 1;
    for (let i = 0; i < 9000; i++) {                        // the tooth
      const v = hh(i * 3.1);
      p.fillStyle = `rgba(${v > .55 ? '255,252,240' : '150,128,88'},${.025 + .05 * hh(i * 7)})`;
      p.fillRect(hh(i * 1.9) * W, hh(i * 2.3) * H, 1.7, 1.7);
    }
  }
  c.drawImage(PAPER, 0, 0);
  if (tint) { c.save(); c.globalAlpha = clamp(tint); c.fillStyle = '#1b1208'; c.fillRect(0, 0, W, H); c.restore(); }
}
// ── the engraver's crosshatch. `d` is a density 0..1; strokes follow `ang`.
export function hatch(c, path, ang, d, o = {}) {
  const { col = '42,30,20', step = 7, w = 1.25, k = 0, jit = .5 } = o;
  if (d <= .01) return;
  c.save(); c.clip(path);
  const R = Math.hypot(W, H), ca = Math.cos(ang), sa = Math.sin(ang);
  const n = Math.ceil(R * 2 / step);
  c.lineCap = 'butt'; c.strokeStyle = `rgba(${col},1)`;
  for (let i = -n; i < n; i++) {
    const off = i * step + (hh(i * 1.7 + k) - .5) * jit * step;
    // each line's weight swells in the middle, the way a burin cut does
    const a = clamp(d * (.55 + .8 * hh(i * 3.1 + k)));
    if (a < .04) continue;
    c.globalAlpha = a; c.lineWidth = w * (.6 + .9 * hh(i * 5.3 + k));
    c.beginPath();
    c.moveTo(540 + ca * -R - sa * off, 960 + sa * -R + ca * off);
    c.lineTo(540 + ca * R - sa * off, 960 + sa * R + ca * off);
    c.stroke();
  }
  c.restore();
}
// a drawn contour with the slight swell of an etched line
export function cut(c, pts, o = {}) {
  const { col = '34,24,16', a = .9, w = 2.6, close = false } = o;
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = `rgba(${col},1)`;
  for (let p = 0; p < 3; p++) {
    c.globalAlpha = a * [.28, .55, 1][p]; c.lineWidth = w * [2.1, 1.35, .72][p];
    c.beginPath(); pts.forEach((q, i) => i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]));
    if (close) c.closePath(); c.stroke();
  }
  c.restore();
}
export function bez(p0, p1, p2, p3, n = 24) {
  const o = []; for (let i = 0; i <= n; i++) { const t = i / n, u = 1 - t;
    o.push([u*u*u*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t*t*t*p3[0],
            u*u*u*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t*t*t*p3[1]]); } return o;
}
export function glow(c, x, y, r, a, col = '255,186,96') {
  if (a <= .005) return; c.save(); c.globalAlpha = clamp(a);
  const g = c.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, `rgba(${col},.95)`); g.addColorStop(.42, `rgba(${col},.3)`); g.addColorStop(1, `rgba(${col},0)`);
  c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); c.restore();
}
export function grain(c, t, amt = .05) {
  const f = Math.floor(t * 30), g = mk(256, 256), x = g.getContext('2d');
  const d = x.createImageData(256, 256);
  for (let i = 0; i < d.data.length; i += 4) {
    const v = 128 + (hh(i * .013 + f * 7.3) - .5) * 255;
    d.data[i] = d.data[i+1] = d.data[i+2] = v; d.data[i+3] = 255;
  }
  x.putImageData(d, 0, 0);
  c.save(); c.globalCompositeOperation = 'overlay'; c.globalAlpha = amt;
  for (let y = 0; y < H; y += 256) for (let x2 = 0; x2 < W; x2 += 256) c.drawImage(g, x2, y);
  c.restore();
}
export function vignette(c, a = .5) {
  const g = c.createRadialGradient(540, 940, 440, 540, 960, 1260);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(28,18,8,${a})`);
  c.save(); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
}
