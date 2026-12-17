// ── 5. ମା ଯଶୋଦା.  (14.52 – 16.50)
// "Tradition says — Ma Yashoda." A mother, not a goddess: no crown, a bun, a green sari, her
// hands in the butter pot, and the child who will not wait reaching up for it. The cold rim of
// the Rosaghara's topmost pot becomes THE RIM OF HER BUTTER POT — the cooking has moved house.
import { W, H, clamp, lerp, seg, ss, eo } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, along } from './patta.js';
import { lakshmi, child } from './pfig.js';

const GX = 1148;

export function sc5(c, t, a) {
  const her  = ss(seg(t, 14.00, 15.20));
  const pt   = ss(seg(t, 13.90, 14.90));
  const kid  = ss(seg(t, 14.70, 15.80));
  const reach = eo(ss(seg(t, 15.10, 16.40)));

  cloth(c, '#e8d6ae');
  border(c, 44, 150, W - 88, 1080, {});
  c.save(); c.globalAlpha = .5; line(c, k => { k.moveTo(96, GX); k.lineTo(W - 96, GX); }, 3); c.restore();

  // ── YASHODA. The same hand that drew Lakshmi, but a village mother: no mukuta, hair in a bun,
  // a green sari. She must not be mistaken for the goddess who just left.
  if (her > .01) {
    c.save(); c.globalAlpha = Math.min(1, her * 1.3);
    lakshmi(c, 318, GX, .74, { crown: false, lotus: false, cloth: '#3f6e63', hand: [232, -296] });
    c.restore();
  }

  // ── THE BUTTER POT, with the churn standing in it and the butter heaped at its mouth.
  if (pt > .01) {
    const cx = 580, cy = 1010, r = 118;
    c.save(); c.globalAlpha = Math.min(1, pt * 1.3);
    paint(c, k => { k.moveTo(cx - r * .52, cy - r * .46);
      k.bezierCurveTo(cx - r * 1.06, cy - r * .14, cx - r, cy + r * .48, cx - r * .54, cy + r * .7);
      k.bezierCurveTo(cx - r * .2, cy + r * .86, cx + r * .2, cy + r * .86, cx + r * .54, cy + r * .7);
      k.bezierCurveTo(cx + r, cy + r * .48, cx + r * 1.06, cy - r * .14, cx + r * .52, cy - r * .46);
      k.closePath(); }, '#b3762f', { lw: 2.4 });
    dots(c, along([cx - r * .86, cy + r * .16], [cx + r * .86, cy + r * .16], 7), 3.2, PIG.red);
    paint(c, k => { k.ellipse(cx, cy - r * .46, r * .6, r * .18, 0, 0, 7); }, '#8a5a2a', { lw: 2 });
    // the butter, heaped above the rim
    paint(c, k => { k.moveTo(cx - 52, cy - 52); k.bezierCurveTo(cx - 44, cy - 96, cx - 12, cy - 104, cx + 4, cy - 86);
      k.bezierCurveTo(cx + 22, cy - 108, cx + 52, cy - 92, cx + 50, cy - 52);
      k.quadraticCurveTo(cx, cy - 36, cx - 52, cy - 52); k.closePath(); }, PIG.white, { lw: 2 });
    // the churn: the staff and its rope
    line(c, k => { k.moveTo(cx + 18, cy - 92); k.lineTo(cx + 44, cy - 330); }, 11, '#7a4a22');
    line(c, k => { k.moveTo(cx + 18, cy - 92); k.lineTo(cx + 44, cy - 330); }, 4, PIG.yel);
    for (let i = 0; i < 5; i++) line(c, k => { const yy = cy - 190 - i * 24;
      k.moveTo(cx + 34 - i * 1.6, yy); k.quadraticCurveTo(cx + 60, yy - 10, cx + 34, yy - 22); }, 2.4);
    c.restore();
  }

  // ── THE ARC: the rim of her pot. It was the cold pot of the Rosaghara one line ago.
  {
    const q = K.pts(a, 80);
    c.save(); c.globalAlpha = Math.min(1, pt * 1.3); c.lineCap = 'round';
    c.strokeStyle = PIG.yel; c.lineWidth = Math.max(2, a.w * .7);
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.strokeStyle = '#2a1b10'; c.lineWidth = 2.4;
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.restore();
  }

  // ── THE CHILD, who will not wait for it to be served.
  if (kid > .01) {
    c.save(); c.globalAlpha = Math.min(1, kid * 1.3);
    child(c, lerp(840, 792, reach), GX, .66);
    c.restore();
  }

  creeper(c, 96, W - 96, 1216, 12);
  texOver(c, .5);
}
