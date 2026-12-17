// ── 4. ରୋଷଘର — the kitchen with nobody in it.  (11.51 – 13.80)
// "Then who will cook for Mahaprabhu?" The question is asked by what is missing: the pots of the
// Rosaghara stacked and cold, the ladle hung up on its peg, the hearth grey — and him still
// sitting there with an empty plate in front of him. The makara scroll unwinds into the mouth
// of the topmost pot: THE ARC IS THAT RIM.
import { W, H, clamp, lerp, seg, ss, eo } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, along } from './patta.js';
import { jagannath } from './pfig.js';

export function initSc4() {}
const GX = 1148;

function pot(c, x, y, r, a = 1) {
  c.save(); c.globalAlpha *= a;
  paint(c, k => { k.moveTo(x - r * .52, y - r * .46);
    k.bezierCurveTo(x - r * 1.06, y - r * .14, x - r, y + r * .48, x - r * .54, y + r * .7);
    k.bezierCurveTo(x - r * .2, y + r * .86, x + r * .2, y + r * .86, x + r * .54, y + r * .7);
    k.bezierCurveTo(x + r, y + r * .48, x + r * 1.06, y - r * .14, x + r * .52, y - r * .46);
    k.closePath(); }, '#b3762f', { lw: 2.2 });
  paint(c, k => { k.ellipse(x, y - r * .46, r * .6, r * .17, 0, 0, 7); }, '#2a1b10', { lw: 2 });
  dots(c, along([x - r * .86, y + r * .16], [x + r * .86, y + r * .16], 5), 2.8, PIG.red);
  c.restore();
}

export function sc4(c, t, a) {
  const pile = ss(seg(t, 11.20, 12.70));          // the pots come up, course by course
  const him  = ss(seg(t, 11.90, 13.10));          // and he is still sitting there
  
  cloth(c, '#e8d6ae');
  border(c, 44, 150, W - 88, 1080, {});
  c.save(); c.globalAlpha = .5; line(c, k => { k.moveTo(96, GX); k.lineTo(W - 96, GX); }, 3); c.restore();

  // ── THE PEG AND THE LADLE, hung up. Nobody has taken it down today.
  {
    c.save(); c.globalAlpha = Math.min(1, pile * 1.4);
    line(c, k => { k.moveTo(150, 436); k.lineTo(W - 150, 436); }, 4);
    for (const [px, L, rr] of [[214, 128, 36], [330, 92, 27], [446, 150, 31]]) {
      line(c, k => { k.moveTo(px, 440); k.lineTo(px, 440 + L); }, 9, '#2a1b10');
      line(c, k => { k.moveTo(px, 440); k.lineTo(px, 440 + L); }, 4, PIG.yel);
      paint(c, k => { k.ellipse(px, 440 + L + rr * .84, rr, rr * .88, 0, 0, 7); }, PIG.yel, { lw: 2.4 });
      paint(c, k => { k.ellipse(px, 440 + L + rr * .78, rr * .64, rr * .54, 0, 0, 7); }, '#8a5a2a', { lw: 1.4 });
    }
    c.restore();
  }

  // ── THE POTS OF THE ROSAGHARA, stacked and cold. Five courses, nothing on the fire.
  const ROW = [[5, 1092, 52], [4, 1012, 50], [3, 934, 48], [2, 858, 46], [1, 784, 44]];
  ROW.forEach(([n, y, r], ri) => {
    const vis = clamp(pile * 1.5 - ri * .22);
    if (vis < .02) return;
    for (let i = 0; i < n; i++) pot(c, 420 + (i - (n - 1) / 2) * (r * 2.1), y, r, Math.min(1, vis));
  });

  // ── MAHAPRABHU, still sitting there. The plate in front of him is still empty.
  if (him > .01) {
    c.save(); c.globalAlpha = Math.min(1, him * 1.25);
    paint(c, k => { k.moveTo(700, 1104); k.lineTo(944, 1104); k.lineTo(934, GX); k.lineTo(710, GX); k.closePath(); }, '#b3762f', { lw: 2 });
    paint(c, k => { k.rect(686, 1084, 272, 22); }, '#c99445', { lw: 2 });
    jagannath(c, 822, 836, .52);
    rosette(c, 822, 606, 26, 8, PIG.yel, PIG.red);
    paint(c, k => k.ellipse(822, 1080, 74, 23, 0, 0, 7), '#c08b33', { lw: 2.2 });
    paint(c, k => k.ellipse(822, 1076, 50, 15, 0, 0, 7), '#e8d6ae', { lw: 1.6 });
    c.restore();
  }

  // ── THE ARC: the rim of the topmost pot, which the makara scroll unwound into.
  {
    const q = K.pts(a, 80);
    c.save(); c.globalAlpha = Math.min(1, pile * 1.3); c.lineCap = 'round';
    c.strokeStyle = PIG.yel; c.lineWidth = Math.max(2, a.w * .7);
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.strokeStyle = '#2a1b10'; c.lineWidth = 2.4;
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.restore();
  }

  creeper(c, 96, W - 96, 1216, 12);
  texOver(c, .5);
}
