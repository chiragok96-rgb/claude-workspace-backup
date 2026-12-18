// ═══════════════════════════════════════════════════════════════════════════
// THE CARRIER — ଧନୁ, the bow. One curve, twelve jobs.
//
// Dhanu Sankranti is named after a bow, and the month is the distance the sun
// walks from the bow (Dhanu) to the sea-beast (Makara). So the film's carrier is
// a single ARC. It never leaves the screen and it is never decoration: in every
// scene it IS the thing the scene is made of —
//   1 the rim of the lid Lakshmi lowers      7 the bend of Yashoda's back at the chulha
//   2 the bend of the road out of Puri       8 the sag of the wire the crow sits on
//   3 the drawn bow of Dhanu                 9 the rim of the brass thali
//   4 the hook of the hanging ladle         10 the rim again, now real metal
//   5 the scallop of an appliqué arch       11 the curl of the Makara's tail
//   6 the arch of a lane doorway            12 the mother's arm around her son  → back to 1
//
// It is also the wipe. At every handoff the next scene floods in from the concave
// side of the curve while the curve rolls into its new role, so there is never a
// cut and never a dissolve — the same line hands the film on. What floods differs
// every time (wash, soot, cloth, light, stone dust); the line does not.
import { W, H, clamp, lerp, eio, ss, seg } from './common.js';

// an arc is an elliptical sweep: centre, radii, start/end angle, tilt, weight
export const A = (cx, cy, rx, ry, a0, a1, rot = 0, w = 10) => ({ cx, cy, rx, ry, a0, a1, rot, w });
export const mix = (a, b, u) => {
  const L = k => lerp(a[k], b[k], u);
  return { cx: L('cx'), cy: L('cy'), rx: L('rx'), ry: L('ry'), a0: L('a0'), a1: L('a1'), rot: L('rot'), w: L('w') };
};
export function at(a, u) {                       // point at parameter u along the sweep
  const th = lerp(a.a0, a.a1, u), c = Math.cos(a.rot), s = Math.sin(a.rot);
  const x = a.rx * Math.cos(th), y = a.ry * Math.sin(th);
  return [a.cx + x * c - y * s, a.cy + x * s + y * c];
}
export function tangent(a, u) {
  const [x0, y0] = at(a, clamp(u - .004)), [x1, y1] = at(a, clamp(u + .004));
  return Math.atan2(y1 - y0, x1 - x0);
}
export function pts(a, n = 96, u0 = 0, u1 = 1) {
  const o = []; for (let i = 0; i <= n; i++) o.push(at(a, lerp(u0, u1, i / n))); return o;
}
export function path(a, n = 96, u0 = 0, u1 = 1) {
  const p = new Path2D(), q = pts(a, n, u0, u1);
  q.forEach((v, i) => i ? p.lineTo(v[0], v[1]) : p.moveTo(v[0], v[1]));
  return p;
}
// the curve as a drawn line, with the weight falling off at both ends like a real stroke
export function stroke(c, a, o = {}) {
  const { col = '#000', w = a.w, u0 = 0, u1 = 1, taper = .18, alpha = 1, n = 110, blur = 0 } = o;
  const q = pts(a, n, u0, u1);
  c.save(); c.globalAlpha *= alpha; c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = col;
  if (blur) { c.shadowColor = col; c.shadowBlur = blur; }
  for (let i = 1; i < q.length; i++) {
    const p = i / q.length, e = taper > 0 ? Math.min(1, Math.min(p, 1 - p) / taper) : 1;
    c.lineWidth = Math.max(.4, w * (.35 + .65 * Math.pow(e, .7)));
    c.beginPath(); c.moveTo(q[i - 1][0], q[i - 1][1]); c.lineTo(q[i][0], q[i][1]); c.stroke();
  }
  c.restore();
}
// clip to the concave side of the arc — this is how the next scene floods in
export function clipInner(c, a, push = 0) {
  const q = pts(a, 120); const p = new Path2D();
  q.forEach((v, i) => i ? p.lineTo(v[0], v[1]) : p.moveTo(v[0], v[1]));
  // close through the centre, pushed outward by `push` so the flood can overrun the line
  const [ex, ey] = q[q.length - 1];
  p.lineTo(ex + (ex - a.cx) * push, ey + (ey - a.cy) * push);
  p.lineTo(a.cx, a.cy); p.lineTo(q[0][0] + (q[0][0] - a.cx) * push, q[0][1] + (q[0][1] - a.cy) * push);
  p.closePath(); c.clip(p);
}
// THE FLOOD. The next scene arrives only where this wedge has swept: it opens along the arc from
// u = 0 to u = g and runs outward past the frame, so the carrier's own line is the leading edge.
// (Returned as a path and FILLED under destination-in — a clip would leave the rest of the
// destination untouched instead of clearing it.)
export function sweepPath(a, g, over = 2600) {
  const p = new Path2D();
  if (g >= .999) { p.rect(-200, -200, W + 400, H + 400); return p; }
  const q = pts(a, 150, 0, Math.max(.0015, g));
  q.forEach((v, i) => i ? p.lineTo(v[0], v[1]) : p.moveTo(v[0], v[1]));
  for (let i = q.length - 1; i >= 0; i--) {
    const [x, y] = q[i], dx = x - a.cx, dy = y - a.cy, m = Math.hypot(dx, dy) || 1;
    p.lineTo(x + dx / m * over, y + dy / m * over);
  }
  p.closePath(); return p;
}
