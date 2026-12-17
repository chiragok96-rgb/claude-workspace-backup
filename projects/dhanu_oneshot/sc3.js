// ── 3. ଧନୁ → ମକର — the month the sun walks.  (8.63 – 10.81)
// Still the same painted cloth and the same border: the first twenty seconds are one shot, so
// the material does not change here, only what is painted on it. The road she walked stands up
// off the ground and becomes THE BOW OF DHANU; the arrow it looses is the sun, and it crosses
// thirty marks to land in the Makara. Sankranti means exactly that crossing.
import { W, H, clamp, lerp, seg, ss, eo, ei } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, along } from './patta.js';

const BAND = 1096, X0 = 176, X1 = 904;

// the makara curl: the scroll that ends a Kalinga torana. A drawn crocodile was tried here
// three times and never read as anything but a sticker of a fish, so the animal is gone and the
// ornament that stands for it in the stone itself is what closes the month.
function curl(c, x, y, r, turns, col) {
  const q = [];
  for (let i = 0; i <= 150; i++) {
    const u = i / 150, th = u * turns * Math.PI * 2, rr = r * (1 - u * .82);
    q.push([x + Math.cos(th - Math.PI / 2) * rr, y + Math.sin(th - Math.PI / 2) * rr]);
  }
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
  for (const [w, cl] of [[14, col], [5, PIG.black]]) {
    c.strokeStyle = cl; c.lineWidth = w;
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
  }
  dots(c, q.filter((_, i) => i % 26 === 8), 3.2, PIG.red);
  c.restore();
}

const qb = (u) => {                                // the sun's path across the month
  const p0 = [430, 822], cp = [676, 402], p1 = [864, 742], v = 1 - u;
  return [v * v * p0[0] + 2 * v * u * cp[0] + u * u * p1[0],
          v * v * p0[1] + 2 * v * u * cp[1] + u * u * p1[1]];
};

export function sc3(c, t, a) {
  const stand = ss(seg(t, 7.90, 9.30));           // the road stands up and becomes the bow
  const mark  = ss(seg(t, 8.90, 9.80));           // the thirty days are ruled across the sky
  const mkr   = ss(seg(t, 9.00, 9.90));           // the Makara is painted at the far end
  const fly   = ss(seg(t, 9.55, 10.80));          // and the sun crosses

  cloth(c, '#e8d6ae');
  border(c, 44, 150, W - 88, 1080, {});

  // ── THE MONTH: thirty marks ruled along the path the sun has to walk.
  if (mark > .01) {
    c.save();
    for (let k2 = 0; k2 <= 30; k2++) {
      const u = k2 / 30, vis = clamp(mark * 1.3 - u * .3);
      if (vis < .02) continue;
      const [x, y] = qb(u), [ax, ay] = qb(Math.max(0, u - .02)), [bx, by] = qb(Math.min(1, u + .02));
      let dx = bx - ax, dy = by - ay; const L = Math.hypot(dx, dy) || 1;
      const nx = dy / L, ny = -dx / L, big = k2 % 10 === 0, h = big ? 26 : 13;
      c.globalAlpha = vis;
      line(c, p => { p.moveTo(x - nx * h, y - ny * h); p.lineTo(x + nx * h, y + ny * h); },
        big ? 5 : 2.6, big ? PIG.red : PIG.black);
    }
    c.globalAlpha = mark * .65;
    dots(c, Array.from({ length: 31 }, (_, k2) => qb(k2 / 30)), 2.2, PIG.black);
    c.restore();
  }

  // ── THE BOW. The carrier itself: the road she walked, stood on end and strung.
  {
    const q = K.pts(a, 90);
    c.save(); c.globalAlpha = Math.min(1, stand * 1.2); c.lineCap = 'round';
    c.strokeStyle = '#7a4a22'; c.lineWidth = Math.max(3, a.w);
    c.beginPath(); q.forEach((p, i2) => i2 ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.strokeStyle = PIG.black; c.lineWidth = 2.4;
    c.beginPath(); q.forEach((p, i2) => i2 ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    const [e0x, e0y] = K.at(a, 0), [e1x, e1y] = K.at(a, 1), [mx] = K.at(a, .5);
    line(c, k => { k.moveTo(e0x, e0y); k.lineTo(e1x, e1y); }, 3);
    paint(c, k => { k.ellipse(mx + 8, (e0y + e1y) / 2, 14, 46, 0, 0, 7); }, PIG.red, { lw: 2 });
    dots(c, [[e0x, e0y], [e1x, e1y]], 6, PIG.yel);
    c.restore();
  }

  // ── THE FAR END of the month: the makara scroll of a temple torana, curling shut.
  if (mkr > .01) { c.save(); c.globalAlpha = mkr; curl(c, 878, 772, 62, 2.2, PIG.yel); c.restore(); }

  // ── THE SUN. Sankranti IS the crossing: it leaves the bow and enters the Makara's mouth.
  if (stand > .05) {
    const [sx, sy] = qb(eo(fly) * .97);
    c.save(); c.globalAlpha = Math.min(1, stand * 1.4);
    for (let i2 = 0; i2 < 12; i2++) { const an = i2 / 12 * Math.PI * 2;
      line(c, k => { k.moveTo(sx + Math.cos(an) * 40, sy + Math.sin(an) * 40);
        k.lineTo(sx + Math.cos(an) * 60, sy + Math.sin(an) * 60); }, 3, PIG.red); }
    rosette(c, sx, sy, 38, 12, PIG.yel, PIG.red, { lw: 2.2 });
    c.restore();
  }

  creeper(c, 96, W - 96, 1216, 12);
  texOver(c, .5);
}
