// ── 9. ପହିଲି ଭୋଗ — its name.  (35.10 – 36.75)
// The first plate of the day, set down in front of him and uncovered. "Pahili" means first, so
// there is exactly one plate in the picture. The sun's disc comes down and becomes THE RIM OF
// ITS COVER, lifting.
import { W, H, clamp, lerp, seg, ss, eo, glow, vignette } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, along } from './patta.js';
import { jagannath } from './pfig.js';

const GX = 1148, TX = 540, TY = 1020;

export function sc9(c, t, a) {
  const him  = ss(seg(t, 34.40, 35.60));
  const set  = ss(seg(t, 34.70, 35.70));
  const lift = eo(ss(seg(t, 35.50, 36.70)));

  cloth(c, '#e8d6ae');
  border(c, 44, 150, W - 88, 1080, {});
  c.save(); c.globalAlpha = .5; line(c, k => { k.moveTo(96, GX); k.lineTo(W - 96, GX); }, 3); c.restore();

  if (him > .01) {
    c.save(); c.globalAlpha = Math.min(1, him * 1.25);
    paint(c, k => { k.moveTo(414, 706); k.lineTo(666, 706); k.lineTo(656, 762); k.lineTo(424, 762); k.closePath(); }, '#b3762f', { lw: 2 });
    paint(c, k => { k.rect(400, 686, 280, 22); }, '#c99445', { lw: 2 });
    jagannath(c, 540, 466, .50);
    rosette(c, 540, 284, 24, 8, PIG.yel, PIG.red);
    c.restore();
  }

  // ── THE PLATE, set on the floor in front of him.
  if (set > .01) {
    c.save(); c.globalAlpha = Math.min(1, set * 1.3);
    paint(c, k => { k.ellipse(TX, TY, 206, 62, 0, 0, 7); }, '#c08b33', { lw: 2.6 });
    paint(c, k => { k.ellipse(TX, TY - 8, 158, 45, 0, 0, 7); }, '#d8b878', { lw: 1.8 });
    paint(c, k => { k.moveTo(TX - 112, TY - 14); k.bezierCurveTo(TX - 92, TY - 84, TX - 26, TY - 102, TX + 8, TY - 74);
      k.bezierCurveTo(TX + 46, TY - 100, TX + 104, TY - 68, TX + 104, TY - 14);
      k.quadraticCurveTo(TX, TY + 14, TX - 112, TY - 14); k.closePath(); }, '#f2e6c8', { lw: 2 });
    dots(c, along([TX - 150, TY + 18], [TX + 150, TY + 18], 11), 3.2, PIG.red);
    c.restore();
  }

  // ── THE COVER, coming up off it. The arc is its rim.
  {
    const cy = lerp(TY - 56, TY - 180, lift), sc2 = lerp(1, .74, lift), ox = lerp(0, -286, lift);
    c.save(); c.globalAlpha = Math.min(1, set * 1.3); c.translate(ox, 0);
    paint(c, k => { k.ellipse(TX, cy, 182 * sc2, 52 * sc2, 0, 0, 7); }, '#c08b33', { lw: 2.6 });
    paint(c, k => { k.moveTo(TX - 182 * sc2, cy); k.bezierCurveTo(TX - 160 * sc2, cy - 104 * sc2, TX - 70 * sc2, cy - 142 * sc2, TX, cy - 142 * sc2);
      k.bezierCurveTo(TX + 70 * sc2, cy - 142 * sc2, TX + 160 * sc2, cy - 104 * sc2, TX + 182 * sc2, cy); k.closePath(); }, '#d8b878', { lw: 2.4 });
    dots(c, along([TX - 150 * sc2, cy - 30 * sc2], [TX + 150 * sc2, cy - 30 * sc2], 9), 3.2, PIG.red);
    paint(c, k => { k.ellipse(TX, cy - 158 * sc2, 20, 15, 0, 0, 7); }, '#8a5a2a', { lw: 1.8 });
    c.translate(-ox, 0);
    const q = K.pts(a, 90);
    c.lineCap = 'round'; c.strokeStyle = PIG.yel; c.lineWidth = Math.max(3, a.w);
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.restore();
  }

  // ── THE STEAM that was waiting under it.
  if (lift > .06) {
    c.save(); c.globalAlpha = lift * .6;
    for (let i = 0; i < 4; i++) line(c, k => { const x0 = TX - 96 + i * 64;
      k.moveTo(x0, TY - 74); k.bezierCurveTo(x0 + 34, TY - 190, x0 - 34, TY - 290, x0 + 18, TY - 410); }, 3, PIG.white);
    c.restore();
  }

  glow(c, TX, TY - 60, 420, .22 * lift, '255,206,140');
  creeper(c, 96, W - 96, 1216, 12);
  texOver(c, .5);
  vignette(c, .5);
}
