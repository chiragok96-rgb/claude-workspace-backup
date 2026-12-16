// ── steam.js — the spine of the film.
// ONE ribbon of 64 points. Every beat defines where those 64 points sit; between beats they
// are interpolated, so the line is never cut, never dissolved — it simply becomes the next
// thing. This is the film's conceit and its transition grammar at the same time.
import { W, H, clamp, lerp, hh } from './common.js';

export const N = 64;

// ── draw: a soft tapering wisp, warm cream, drawn in two passes (wide+faint, narrow+bright)
export function ribbon(c, pts, o = {}) {
  const a = o.a == null ? 1 : o.a; if (a <= .01 || pts.length < 2) return;
  const w = o.w == null ? 20 : o.w, col = o.col || '246,238,222';
  c.save(); c.globalAlpha *= a; c.lineCap = 'round'; c.lineJoin = 'round';
  const tt = o.t || 0;
  // vapour, not wire: several strands that wander off the spine, each soft and wide,
  // each fading out along its length. No bright core anywhere.
  const STR = o.strands == null ? 5 : o.strands;
  for (let s = 0; s < STR; s++) {
    const ph = s * 1.9 + 0.3, spread = (s - (STR - 1) / 2) / Math.max(1, STR - 1);
    for (let i = 1; i < pts.length; i++) {
      const u = i / (pts.length - 1);
      // widen and fade as it rises; each strand drifts further out the higher it goes
      const drift = spread * w * (0.5 + 3.2 * u) + Math.sin(u * 5.1 + ph + tt * 0.8) * w * u * 0.9;
      const dpv = Math.cos(u * 5.1 + ph + tt * 0.8) * w * u * 0.3;
      const q = pts[i - 1], p = pts[i];
      const fade = o.taper === 0 ? 0.5 : Math.pow(1 - u, 1.15);
      const alpha = 0.085 * fade * (0.55 + 0.45 * Math.sin(u * 7 + ph));
      if (alpha < 0.004) continue;
      c.strokeStyle = `rgba(${col},${alpha})`;
      c.lineWidth = w * (0.55 + 2.6 * u) * (o.swell ? (0.4 + Math.sin(u * Math.PI)) : 1);
      c.beginPath(); c.moveTo(q[0] + drift, q[1] + dpv); c.lineTo(p[0] + drift, p[1] + dpv); c.stroke();
    }
  }
  // the dense warm root where it leaves the source
  const r0 = pts[0], rg = c.createRadialGradient(r0[0], r0[1], 1, r0[0], r0[1], w * 3.4);
  rg.addColorStop(0, `rgba(${col},.3)`); rg.addColorStop(1, `rgba(${col},0)`);
  c.fillStyle = rg; c.fillRect(r0[0] - w * 4, r0[1] - w * 4, w * 8, w * 8);
  c.restore();
}

// ── morph between two point sets of equal length
export const morph = (A, B, u) => A.map((p, i) => [lerp(p[0], B[i][0], u), lerp(p[1], B[i][1], u)]);

// ── the shapes. Every one returns exactly N points, start (i=0) = the source of the steam.
const S = {};

// a plume lifting off a hearth at (x,y) and drifting
S.plume = (t, x = 330, y = 1180) => Array.from({ length: N }, (_, i) => {
  const u = i / (N - 1), ry = y - u * 900;
  const sway = Math.sin(u * 5.2 + t * 1.3) * (30 + u * 150) + Math.sin(u * 11 + t * .7) * u * 48;
  return [x + sway + u * u * 120, ry];
});
// a road winding away into depth — wide at the bottom, converging up-frame
S.road = (t, x = 540) => Array.from({ length: N }, (_, i) => {
  const u = i / (N - 1);
  const yy = 1290 - u * 820, amp = (1 - u) * 230;
  return [x + Math.sin(u * 3.4 + .6) * amp - u * 40, yy];
});
// a coil of thirty nights: a slow spiral
S.coil = (t, cx = 540, cy = 760) => Array.from({ length: N }, (_, i) => {
  const u = i / (N - 1), a = u * Math.PI * 5.4 + t * .18, r = 60 + u * 340;
  return [cx + Math.cos(a) * r, cy + Math.sin(a) * r * .62];
});
// almost gone: collapsed to a short stub near the source
S.gone = (t, x = 540, y = 1180) => Array.from({ length: N }, (_, i) => {
  const u = i / (N - 1);
  return [x + Math.sin(u * 4 + t) * 12 * (1 - u), y - u * 120 * (1 - u * .7)];
});
// a steady vertical column (before dawn)
S.column = (t, x = 540, y = 1300) => Array.from({ length: N }, (_, i) => {
  const u = i / (N - 1);
  return [x + Math.sin(u * 6.1 + t * .9) * 22 * u, y - u * 1000];
});
// a long horizontal run across the frame (the month as a band)
S.band = (t, y = 900) => Array.from({ length: N }, (_, i) => {
  const u = i / (N - 1);
  return [90 + u * 900, y + Math.sin(u * 7.3 + t * 1.1) * 38];
});
// rises and settles onto a plate at (x,y) — the loop point
S.settle = (t, x = 540, y = 1210) => Array.from({ length: N }, (_, i) => {
  const u = i / (N - 1), a = u * Math.PI * 2.2;
  const r = 250 * (1 - u) + 40;
  return [x + Math.cos(a + t * .3) * r * .8, y - 420 * (1 - Math.pow(1 - u, 2)) + Math.sin(a) * r * .22];
});
export const shape = S;
