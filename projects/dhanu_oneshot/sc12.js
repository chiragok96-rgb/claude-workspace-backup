// ── 12. ମାଆର ପୁଅ — only his mother's son.  (44.13 – 47.84)
// The last picture is the smallest one: him on the vedi, and a mother's hand on his shoulder.
// The door arch straightens out and becomes HER FOREARM, coming in from the edge of the frame.
import { W, H, clamp, lerp, seg, ss, eo, glow, vignette } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, along } from './patta.js';
import { jagannath } from './pfig.js';

const GX = 1148;

export function sc12(c, t, a) {
  const him  = ss(seg(t, 43.60, 45.00));
  const arm  = ss(seg(t, 44.60, 46.40));
  const warm = ss(seg(t, 45.60, 47.60));

  cloth(c, '#e8d6ae');
  border(c, 44, 150, W - 88, 1080, {});
  c.save(); c.globalAlpha = .5; line(c, k => { k.moveTo(96, GX); k.lineTo(W - 96, GX); }, 3); c.restore();

  if (him > .01) {
    c.save(); c.globalAlpha = Math.min(1, him * 1.25);
    paint(c, k => { k.moveTo(596, 1098); k.lineTo(916, 1098); k.lineTo(904, GX); k.lineTo(608, GX); k.closePath(); }, '#b3762f', { lw: 2.2 });
    paint(c, k => { k.rect(578, 1076, 356, 24); }, '#c99445', { lw: 2 });
    dots(c, along([612, 1122], [900, 1122], 10), 3.4, PIG.red);
    jagannath(c, 756, 760, .70);
    rosette(c, 756, 470, 32, 8, PIG.yel, PIG.red);
    line(c, k => { k.moveTo(756, 442); k.lineTo(756, 352); }, 5);
    paint(c, k => { k.moveTo(756, 354); k.lineTo(836, 376); k.lineTo(756, 398); k.closePath(); }, PIG.red, { lw: 1.8 });
    paint(c, k => k.ellipse(756, 1070, 80, 25, 0, 0, 7), '#c08b33', { lw: 2.2 });
    paint(c, k => { k.moveTo(712, 1062); k.bezierCurveTo(722, 1024, 790, 1024, 800, 1062);
      k.quadraticCurveTo(756, 1078, 712, 1062); k.closePath(); }, '#f2e6c8', { lw: 1.8 });
    c.restore();
  }

  // ── HER ARM, coming in along the carrier and ending on his shoulder.
  if (arm > .01) {
    const g = eo(arm), q = K.pts(a, 70);
    const n = Math.max(6, Math.round(q.length * g));
    const seg2 = q.slice(0, n);
    const fat = (i) => lerp(34, 19, i / Math.max(1, seg2.length - 1));
    const L = [], R = [];
    for (let i = 0; i < seg2.length; i++) {
      const p0 = seg2[Math.max(0, i - 1)], p1 = seg2[Math.min(seg2.length - 1, i + 1)];
      let dx = p1[0] - p0[0], dy = p1[1] - p0[1]; const m = Math.hypot(dx, dy) || 1;
      const nx = dy / m * fat(i), ny = -dx / m * fat(i);
      L.push([seg2[i][0] + nx, seg2[i][1] + ny]); R.push([seg2[i][0] - nx, seg2[i][1] - ny]);
    }
    c.save(); c.beginPath(); c.rect(136, 242, 808, 900); c.clip();
    c.globalAlpha = Math.min(1, arm * 1.3);
    paint(c, k => { L.forEach((p, i) => i ? k.lineTo(p[0], p[1]) : k.moveTo(p[0], p[1]));
      for (let i = R.length - 1; i >= 0; i--) k.lineTo(R[i][0], R[i][1]); k.closePath(); }, '#d9a05c', { lw: 2.4 });
    // her bangles
    for (const u of [.24, .32, .40]) {
      const p = K.at(a, u * g), p2 = K.at(a, u * g + .02);
      const an = Math.atan2(p2[1] - p[1], p2[0] - p[0]);
      c.save(); c.translate(p[0], p[1]); c.rotate(an);
      paint(c, k => { k.ellipse(0, 0, 7, 30, 0, 0, 7); }, PIG.red, { lw: 2 });
      c.restore();
    }
    // her hand, closing on his shoulder
    const e = seg2[seg2.length - 1];
    paint(c, k => { k.ellipse(e[0] + 6, e[1] - 2, 34, 25, -.35, 0, 7); }, '#d9a05c', { lw: 2.2 });
    for (let i = 0; i < 4; i++) paint(c, k => {
      k.ellipse(e[0] + 26 + i * 17, e[1] + 16 - i * 9, 15, 8.5, -.45, 0, 7); }, '#d9a05c', { lw: 1.6 });
    dots(c, [[e[0] + 32, e[1] + 14], [e[0] + 46, e[1] + 7], [e[0] + 60, e[1] + 1]], 3.2, PIG.red);
    c.restore();
  }

  glow(c, 740, 820, 620, .22 * warm, '255,196,120');
  creeper(c, 96, W - 96, 1216, 12);
  texOver(c, .5);
  vignette(c, .5);
}
