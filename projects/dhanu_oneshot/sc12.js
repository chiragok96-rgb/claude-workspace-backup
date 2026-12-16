// ── 12. ସେ କେବଳ ମା'ଙ୍କ ପୁଅ — till then, only his mother's son.  (44.13 – 48.17)
// Pattachitra: primed cloth, a drawn border, flat mineral colour, the fine black line last.
// "Lord of the Universe" is the wheel of sun, moon, water and stars he is painted inside.
// "only his mother's son" is one forearm coming in from outside the picture and settling on
// his shoulder. She is never drawn — the hand is enough, and it is the last mark in the film.
// THE ARC IS THAT FOREARM.
import { W, H, clamp, lerp, seg, ss, eo, hh, mk, glow, vignette } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, pedestal, bez } from './patta.js';

const SKIN = '#cf9456';
const CX = 560, CY = 700, S = .92;

export function sc12(c, t, a) {
  const bd  = ss(seg(t, 44.00, 45.10));
  const uni = ss(seg(t, 44.55, 46.00));
  const him = ss(seg(t, 45.00, 46.40));
  const arm = ss(seg(t, 46.50, 48.05));
  cloth(c, '#e8d6ae');
  if (bd > .01) { c.save(); c.globalAlpha = bd; border(c, 44, 150, W - 88, 1080, {}); c.restore(); }

  // ── THE UNIVERSE. A flat wheel: a band of water, a band of stars, the sun and the moon on
  // its rim. He is inside it, which is the whole of "Lord of the Universe".
  if (uni > .01) {
    const R0 = 420, k = eo(uni);
    c.save(); c.globalAlpha = uni * .9;
    paint(c, p => p.arc(CX, CY, R0, 0, 7), '#2b3550');
    paint(c, p => p.arc(CX, CY, R0 - 44, 0, 7), '#e8d6ae');
    line(c, p => p.arc(CX, CY, R0, 0, 7), 3.6);
    line(c, p => p.arc(CX, CY, R0 - 44, 0, 7), 3);
    for (let i = 0; i < 34; i++) {                              // water running round the rim
      const g = i / 34 * 6.283 + .1, r = R0 - 22;
      const px = CX + Math.cos(g) * r, py = CY + Math.sin(g) * r;
      c.save(); c.translate(px, py); c.rotate(g + 1.571);
      line(c, p => { p.moveTo(-17, 6); p.bezierCurveTo(-8, -8, 8, -8, 17, 6); }, 2.6, PIG.white);
      c.restore();
    }
    const ring = []; for (let i = 0; i < 26; i++) { const g = i / 26 * 6.283 + .12;
      ring.push([CX + Math.cos(g) * (R0 + 34), CY + Math.sin(g) * (R0 + 34)]); }
    dots(c, ring, 4.2, PIG.white);
    rosette(c, CX - 300, CY - 302, 42, 12, PIG.yel, PIG.red);    // the sun on the rim
    const mx = CX + 300, my = CY - 302;                           // the moon on the rim
    const cres = p => { p.arc(mx, my, 40, -1.35, 1.35); p.arc(mx - 26, my, 42, 1.12, -1.12, true); };
    paint(c, cres, PIG.white); line(c, cres, 3);
    c.globalAlpha = uni * .35 * (1 - .4 * k);
    glow(c, CX, CY, 520, .5, '255,226,170');
    c.restore();
  }

  // ── him. Flat colour, then the line, the way the chitrakar lays it down. The arms are short
  // and stay joined to the body, so the silhouette is ONE mass, not a trunk with sticks on it.
  if (him > .01) {
    c.save(); c.globalAlpha = Math.min(1, him * 1.4);
    pedestal(c, CX, CY + 420 * S, 540 * S, {});
    c.translate(CX, CY); c.scale(S, S);
    paint(c, p => { p.moveTo(-130, 128);                                   // the body, narrowing
      p.bezierCurveTo(-146, 250, -138, 350, -118, 416);
      p.lineTo(118, 416); p.bezierCurveTo(138, 350, 146, 250, 130, 128); p.closePath(); }, PIG.black);
    for (const d of [-1, 1]) paint(c, p => {                               // the arms: thick where they leave him
      p.moveTo(d * 112, 148);
      p.bezierCurveTo(d * 180, 130, d * 224, 108, d * 252, 80);
      p.bezierCurveTo(d * 274, 112, d * 266, 150, d * 240, 164);
      p.bezierCurveTo(d * 200, 186, d * 152, 206, d * 104, 220); p.closePath(); }, PIG.black);
    paint(c, p => { p.moveTo(-124, 268);                                   // the pitambara
      p.bezierCurveTo(-62, 296, 62, 296, 124, 268);
      p.lineTo(130, 416); p.lineTo(-130, 416); p.closePath(); }, PIG.red);
    for (let k = 0; k < 9; k++) line(c, p => { p.moveTo(-112 + k * 28, 292); p.lineTo(-116 + k * 28, 414); }, 1.8, 'rgba(26,20,14,.5)');
    paint(c, p => { p.ellipse(0, 0, 152, 162, 0, 0, 7); }, PIG.black);     // the head
    for (const d of [-1, 1]) {                                             // the great round eyes
      paint(c, p => { p.ellipse(d * 64, -16, 55, 55, 0, 0, 7); }, PIG.white);
      paint(c, p => { p.ellipse(d * 64, -16, 28, 28, 0, 0, 7); }, PIG.black);
      line(c, p => { p.ellipse(d * 64, -16, 57, 57, 0, 0, 7); }, 4, PIG.red);
    }
    paint(c, p => { p.moveTo(0, -104); p.lineTo(15, -14); p.lineTo(-15, -14); p.closePath(); }, PIG.white);
    line(c, p => { p.moveTo(-66, 70); p.bezierCurveTo(-22, 98, 22, 98, 66, 70); }, 6, PIG.red);
    line(c, p => { p.ellipse(0, 0, 152, 162, 0, 0, 7); }, 4);
    line(c, p => { p.moveTo(-130, 128); p.bezierCurveTo(-146, 250, -138, 350, -118, 416); }, 3.4);
    line(c, p => { p.moveTo(130, 128); p.bezierCurveTo(146, 250, 138, 350, 118, 416); }, 3.4);
    c.restore();
    // the Nila Chakra over him, upright, with its flag — Puri, and the wheel of the world
    c.save(); c.globalAlpha = Math.min(1, him * 1.4) * .95;
    rosette(c, CX, CY - 262 * S, 40, 8, PIG.yel, PIG.red);
    line(c, p => { p.moveTo(CX, CY - 300 * S); p.lineTo(CX, CY - 380 * S); }, 4);
    paint(c, p => { p.moveTo(CX, CY - 378 * S); p.lineTo(CX + 96, CY - 352 * S); p.lineTo(CX, CY - 326 * S); p.closePath(); }, PIG.red);
    c.restore();
  }

  // ── HER ARM. It comes in from outside the picture, over the border, and the hand settles on
  // his shoulder. No face, no body: the size of the hand beside him says mother and son.
  if (arm > .01) {
    const q = K.pts(a, 64, 0, arm), n = q.length - 1;
    const L = [], R = [];
    for (let i = 0; i <= n; i++) {
      const j = Math.min(n, i + 1), k = Math.max(0, i - 1);
      const vx = q[j][0] - q[k][0], vy = q[j][1] - q[k][1], m = Math.hypot(vx, vy) || 1;
      const nx = -vy / m, ny = vx / m, w = lerp(38, 26, i / n);
      L.push([q[i][0] + nx * w, q[i][1] + ny * w]); R.push([q[i][0] - nx * w, q[i][1] - ny * w]);
    }
    const shape = p => { L.forEach((pt, i) => i ? p.lineTo(pt[0], pt[1]) : p.moveTo(pt[0], pt[1]));
      for (let i = n; i >= 0; i--) p.lineTo(R[i][0], R[i][1]); p.closePath(); };
    c.save(); c.globalAlpha = Math.min(1, arm * 1.3);
    paint(c, shape, SKIN); line(c, shape, 3.6);
    for (const u of [.50, .57, .64]) {                                     // her bangles
      const i = Math.round(u * n); if (i > n - 2) continue;
      line(c, p => { p.moveTo(L[i][0], L[i][1]); p.lineTo(R[i][0], R[i][1]); }, 7, PIG.white);
      line(c, p => { p.moveTo(L[i][0], L[i][1]); p.lineTo(R[i][0], R[i][1]); }, 2.4, PIG.black);
    }
    // the hand, lying over his shoulder: palm, four fingers, alta at the tips
    const ex = q[n][0], ey = q[n][1];
    const vx = q[n][0] - q[n - 1][0], vy = q[n][1] - q[n - 1][1], m = Math.hypot(vx, vy) || 1;
    c.translate(ex, ey); c.rotate(Math.atan2(vy / m, vx / m));
    paint(c, p => { p.moveTo(-18, -34); p.bezierCurveTo(26, -38, 58, -26, 62, 0);
      p.bezierCurveTo(60, 26, 24, 38, -18, 34); p.closePath(); }, SKIN);
    line(c, p => { p.moveTo(-18, -34); p.bezierCurveTo(26, -38, 58, -26, 62, 0);
      p.bezierCurveTo(60, 26, 24, 38, -18, 34); }, 3.2);
    for (let k = 0; k < 4; k++) {
      const fy = -24 + k * 16, fl = 66 - Math.abs(k - 1) * 9;
      paint(c, p => { p.moveTo(40, fy - 6); p.bezierCurveTo(40 + fl * .6, fy - 9, 40 + fl, fy - 4, 40 + fl, fy + 1);
        p.bezierCurveTo(40 + fl, fy + 7, 40 + fl * .6, fy + 10, 40, fy + 7); p.closePath(); }, SKIN);
      line(c, p => { p.moveTo(40, fy - 6); p.bezierCurveTo(40 + fl * .6, fy - 9, 40 + fl, fy - 4, 40 + fl, fy + 1);
        p.bezierCurveTo(40 + fl, fy + 7, 40 + fl * .6, fy + 10, 40, fy + 7); }, 2.4);
      paint(c, p => { p.ellipse(40 + fl - 7, fy + 1, 7, 6.5, 0, 0, 7); }, PIG.red);
    }
    c.restore();
  }
  if (bd > .01) { c.save(); c.globalAlpha = bd * .9; creeper(c, 90, W - 90, 1196, 13); c.restore(); }
  texOver(c, .5);
  vignette(c, .7);
}
