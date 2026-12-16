// ── 9. ପହିଲି ଭୋଗ — its name.  (35.10 – 36.75)
// Gold leaf on a dark ground: the one scene that is only a name. Leaf is beaten, not cast, so
// it carries hammer marks and torn edges, and it is laid in overlapping squares the way a
// gilder lays it. THE ARC IS THE THALI'S RIM — the wire's sag closes into a circle.
import { W, H, clamp, lerp, seg, ss, eo, hh, mk, glow, vignette } from './common.js';
import * as K from './arc.js';

function leafFill(c, path, seed, a = 1) {
  c.save(); c.beginPath(); path(c); c.clip();
  const g = c.createLinearGradient(240, 820, 840, 1180);
  g.addColorStop(0, '#6d4a10'); g.addColorStop(.22, '#f6e3a6'); g.addColorStop(.46, '#cf9c37');
  g.addColorStop(.7, '#f3dd9c'); g.addColorStop(1, '#7a5312');
  c.globalAlpha = a; c.fillStyle = g; c.fillRect(0, 0, W, H);
  for (let k = 0; k < 90; k++) {                           // the squares of leaf, overlapping
    const x = hh(k * 3.1 + seed) * W, y = 700 + hh(k * 5.7 + seed) * 560;
    c.globalAlpha = a * (.05 + hh(k * 2.3) * .12);
    c.fillStyle = hh(k * 7.9) > .5 ? '#fff4cf' : '#8a5f1c';
    c.save(); c.translate(x, y); c.rotate((hh(k * 4.4) - .5) * .5);
    c.fillRect(-46, -46, 92, 92); c.restore();
  }
  c.globalAlpha = a * .3; c.strokeStyle = '#3c2808'; c.lineWidth = 1.6;
  for (let k = 0; k < 40; k++) {                           // hammer marks
    c.beginPath(); c.arc(300 + hh(k * 1.9 + seed) * 480, 840 + hh(k * 3.3 + seed) * 320,
      8 + hh(k * 6.1) * 30, hh(k * 8.3) * 6, hh(k * 8.3) * 6 + 2); c.stroke(); }
  c.restore();
}

export function sc9(c, t, a) {
  const rim = ss(seg(t, 35.0, 36.0));
  const nm  = ss(seg(t, 35.5, 36.4));
  c.fillStyle = '#080502'; c.fillRect(0, 0, W, H);
  c.save(); c.globalAlpha = .5;                            // the gilder's dark bole ground
  for (let i = 0; i < 2600; i++) {
    const v = hh(i * 4.7);
    c.fillStyle = `rgba(${90 + v * 70 | 0},${50 + v * 40 | 0},20,.05)`;
    c.fillRect(hh(i * 1.7) * W, hh(i * 2.9) * H, 2 + v * 40, 2 + v * 26); }
  c.restore();
  glow(c, 540, 980, 680, .40 * rim, '226,170,70');

  // ── THE PLATE. The carrier closes into the thali it will be served on, and the thali is a
  // single sheet of beaten leaf. The name is not written ON the gold — it is cut OUT of it,
  // so the dark ground reads through the letters. That cut happens in a buffer, never here.
  if (rim > .01) {
    const disc = mk(W, H), d = disc.getContext('2d');
    const ex = a.rx * (.3 + .7 * rim), ey = a.ry * (.3 + .7 * rim);
    leafFill(d, p => p.ellipse(a.cx, a.cy, ex, ey, 0, 0, 7), 3, 1);
    if (nm > .01) {                                   // the name, punched through the leaf
      d.save(); d.globalCompositeOperation = 'destination-out';
      d.textAlign = 'center'; d.textBaseline = 'middle'; d.font = '600 116px "Odia"';
      d.globalAlpha = nm; d.fillStyle = '#000'; d.fillText('ପହିଲି ଭୋଗ', a.cx, a.cy - 6);
      d.restore();
    }
    c.save(); c.globalAlpha = rim;
    c.shadowColor = 'rgba(226,168,66,.55)'; c.shadowBlur = 44; c.drawImage(disc, 0, 0);
    c.shadowBlur = 0; c.drawImage(disc, 0, 0); c.restore();
    // the rim itself, raised and catching the lamp
    const pts = K.pts(a, 160, 0, rim);
    c.save(); c.lineCap = 'round'; c.lineJoin = 'round'; c.globalAlpha = rim;
    c.strokeStyle = '#7d5413'; c.lineWidth = 12;
    c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.strokeStyle = '#c99e3f'; c.lineWidth = 6;
    c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.strokeStyle = 'rgba(255,246,214,.5)'; c.lineWidth = 2;
    c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.restore();
  }
  vignette(c, .9, true);
}
