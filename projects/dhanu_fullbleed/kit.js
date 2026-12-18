// ── shared marks for the full-bleed board. Every beat fills all 1080x1920; nothing sits in a
// decorative box. The one invariant is the CAPTION BAND: from y 1360 down the picture must stay
// quiet — flat floor, flat sky, mist, water — so the words sit on clean ground and overlap nothing.
import { W, H, clamp, lerp, hh, rnd, mk } from './common.js';

export const CAP_TOP = 1360;                 // nothing busy below this line
export const BASE2 = 1408, BASE1 = 1470;     // the two caption baselines

export function vgrad(c, y0, y1, stops) {
  const g = c.createLinearGradient(0, y0, 0, y1);
  for (const [p, col] of stops) g.addColorStop(p, col);
  c.fillStyle = g; c.fillRect(0, 0, W, H);
}
export function band(c, y0, y1, col) { c.fillStyle = col; c.fillRect(0, y0, W, y1 - y0); }

// a soft paper tooth over everything, so flat fills do not read as vector
export function tooth(c, a = .06, seed = 7) {
  const r = rnd(seed * 9973 + 11); c.save(); c.globalAlpha = a;
  for (let i = 0; i < 2600; i++) {
    const x = r() * W, y = r() * H, s = 1 + r() * 2.6;
    c.fillStyle = r() > .5 ? '#000' : '#fff';
    c.fillRect(x, y, s, s);
  }
  c.restore();
}

// an ink stroke that wobbles like a nib, for the drawn-on-paper beats
export function nib(c, pts, lw = 3, col = '#3a2a1c', wob = 1.6, seed = 3) {
  if (pts.length < 2) return;
  c.save(); c.strokeStyle = col; c.lineCap = 'round'; c.lineJoin = 'round';
  for (let k = 0; k < 2; k++) {
    c.lineWidth = lw * (k ? .55 : 1); c.globalAlpha = k ? .5 : 1;
    c.beginPath();
    pts.forEach((p, i) => {
      const o = (hh(i * 3.7 + seed * 11 + k * 5) - .5) * wob * 2;
      const q = [p[0] + o, p[1] + o * .7];
      i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]);
    });
    c.stroke();
  }
  c.restore();
}
export function nibShape(c, pts, fillCol, lw = 3, inkCol = '#3a2a1c', seed = 3) {
  c.save(); c.beginPath();
  pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]));
  c.closePath(); if (fillCol) { c.fillStyle = fillCol; c.fill(); } c.restore();
  nib(c, pts.concat([pts[0]]), lw, inkCol, 1.3, seed);
}
// hatching inside a path, the way a pen fills a shadow
export function hatch(c, build, x0, x1, y0, y1, step = 13, ang = -.6, col = '#3a2a1c', a = .4) {
  c.save(); c.beginPath(); build(c); c.clip();
  c.globalAlpha = a; c.strokeStyle = col; c.lineWidth = 1.5;
  const d = Math.hypot(x1 - x0, y1 - y0);
  for (let s = -d; s < d * 2; s += step) {
    c.beginPath();
    c.moveTo(x0 + s, y0 - d); c.lineTo(x0 + s + Math.tan(ang) * d * 2, y1 + d);
    c.stroke();
  }
  c.restore();
}

export function stars(c, n, y0, y1, seed = 5, col = '#f3e9d2') {
  const r = rnd(seed); c.save();
  for (let i = 0; i < n; i++) {
    const x = r() * W, y = y0 + r() * (y1 - y0), s = r();
    c.globalAlpha = .25 + s * .7; c.fillStyle = col;
    c.beginPath(); c.arc(x, y, .9 + s * 2.1, 0, 7); c.fill();
  }
  c.restore();
}
// a star joined into a figure: the dot, then the line to the next
export function constellation(c, pts, col = '#f3e9d2', lw = 1.6, big = 5.5) {
  c.save(); c.strokeStyle = col; c.globalAlpha = .55; c.lineWidth = lw;
  c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
  c.globalAlpha = 1;
  for (const p of pts) {
    c.fillStyle = col; c.beginPath(); c.arc(p[0], p[1], big * (p[2] || 1), 0, 7); c.fill();
    c.globalAlpha = .18; c.beginPath(); c.arc(p[0], p[1], big * 3.4 * (p[2] || 1), 0, 7); c.fill();
    c.globalAlpha = 1;
  }
  c.restore();
}
export function softGlow(c, x, y, r, col, a = .5) {
  const g = c.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, col.replace(')', `,${a})`).replace('rgb', 'rgba'));
  g.addColorStop(1, col.replace(')', ',0)').replace('rgb', 'rgba'));
  c.save(); c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); c.restore();
}
// a torn-paper edge, for the collage beats
export function tornRect(c, x, y, w, h, col, seed = 2, amp = 7) {
  const pts = []; const n = 44;
  for (let i = 0; i <= n; i++) pts.push([x + w * i / n, y + (hh(i + seed) - .5) * amp * 2]);
  for (let i = 0; i <= n; i++) pts.push([x + w, y + h * i / n]);
  for (let i = n; i >= 0; i--) pts.push([x + w * i / n, y + h + (hh(i + seed * 3) - .5) * amp * 2]);
  for (let i = n; i >= 0; i--) pts.push([x, y + h * i / n]);
  c.save(); c.beginPath();
  pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]));
  c.closePath(); c.fillStyle = col; c.fill();
  c.globalAlpha = .18; c.strokeStyle = '#3a2a1c'; c.lineWidth = 2; c.stroke(); c.restore();
}
export const vig = (c, a = .45, col = '0,0,0') => {
  const g = c.createRadialGradient(W / 2, H * .46, H * .22, W / 2, H * .46, H * .78);
  g.addColorStop(0, `rgba(${col},0)`); g.addColorStop(1, `rgba(${col},${a})`);
  c.save(); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
};
