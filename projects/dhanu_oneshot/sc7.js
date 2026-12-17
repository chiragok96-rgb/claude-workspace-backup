// ── 7. ପୁଅ ଖାଉଛି — the son eating his mother's cooking.  (22.80 – 26.95)
// Close in and lamplit. The boy with his hand in the rice, and his mother's arm coming into the
// frame with the ladle. The door arch of the last picture closes down into THE RIM OF HIS PLATE.
import { W, H, clamp, lerp, seg, ss, eo, glow, vignette } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, along } from './patta.js';
import { child } from './pfig.js';

const GX = 1148, PX = 596, PY = 1004;

export function sc7(c, t, a) {
  const room = ss(seg(t, 22.30, 23.50));
  const boy  = ss(seg(t, 22.80, 23.90));
  const arm  = ss(seg(t, 23.50, 24.80));
  const eat  = eo(ss(seg(t, 24.10, 26.40)));

  cloth(c, '#e8d6ae');
  border(c, 44, 150, W - 88, 1080, {});
  c.save(); c.globalAlpha = .5; line(c, k => { k.moveTo(96, GX); k.lineTo(W - 96, GX); }, 3); c.restore();

  // ── THE LAMP. One dipa, because this is a house at night and not a temple at noon.
  if (room > .01) {
    c.save(); c.globalAlpha = Math.min(1, room * 1.3);
    paint(c, k => { k.moveTo(856, 1092); k.bezierCurveTo(868, 1138, 962, 1138, 974, 1092);
      k.closePath(); }, '#c08b33', { lw: 2.2 });
    paint(c, k => { k.ellipse(915, 1090, 62, 17, 0, 0, 7); }, '#8a5a2a', { lw: 1.8 });
    paint(c, k => { k.moveTo(936, 1090); k.bezierCurveTo(944, 1058, 936, 1034, 918, 1020);
      k.bezierCurveTo(930, 1044, 926, 1072, 910, 1086); k.closePath(); }, PIG.yel, { lw: 1.6 });
    paint(c, k => { k.moveTo(930, 1086); k.bezierCurveTo(936, 1062, 930, 1046, 920, 1036);
      k.bezierCurveTo(926, 1054, 924, 1072, 916, 1084); k.closePath(); }, PIG.red, { lw: 0 });
    c.restore();
  }

  // ── THE BOY, with his hand on the way to his mouth.
  if (boy > .01) {
    c.save(); c.globalAlpha = Math.min(1, boy * 1.3);
    child(c, 300, GX, 1.08, { butter: false,
      hand2: [lerp(196, 74, eat), lerp(-286, -552, eat)] });
    c.restore();
  }

  // ── HIS PLATE, full. The arc is its rim.
  if (room > .02) {
    c.save(); c.globalAlpha = Math.min(1, room * 1.3);
    paint(c, k => { k.ellipse(PX, PY, 212, 66, 0, 0, 7); }, '#c08b33', { lw: 2.6 });
    paint(c, k => { k.ellipse(PX, PY - 8, 164, 48, 0, 0, 7); }, '#d8b878', { lw: 1.8 });
    paint(c, k => { k.moveTo(PX - 114, PY - 12); k.bezierCurveTo(PX - 96, PY - 88, PX - 24, PY - 108, PX + 10, PY - 78);
      k.bezierCurveTo(PX + 48, PY - 106, PX + 110, PY - 70, PX + 110, PY - 12);
      k.quadraticCurveTo(PX, PY + 18, PX - 114, PY - 12); k.closePath(); }, '#f2e6c8', { lw: 2.2 });
    for (let i = 0; i < 46; i++) { const an = i * 2.4, rr = 22 + (i % 6) * 15;
      dots(c, [[PX + Math.cos(an) * rr * 2.3, PY - 42 + Math.sin(an) * rr * .55]], 2.4, '#cdb078'); }
    paint(c, k => { k.ellipse(PX + 128, PY - 20, 34, 17, -.2, 0, 7); }, PIG.yel, { lw: 1.8 });
    c.restore();
  }
  {
    const q = K.pts(a, 90);
    c.save(); c.globalAlpha = Math.min(1, room * 1.3); c.lineCap = 'round';
    c.strokeStyle = PIG.yel; c.lineWidth = Math.max(3, a.w * .8);
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.strokeStyle = '#2a1b10'; c.lineWidth = 2.6;
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.restore();
  }

  // ── HIS MOTHER'S ARM, coming in from the edge with the ladle. She is not a figure here; she
  // is a hand that keeps arriving, which is what a mother is at a meal.
  if (arm > .01) {
    const dx = lerp(190, 0, eo(arm));
    c.save(); c.beginPath(); c.rect(136, 242, 808, 900); c.clip();
    c.globalAlpha = Math.min(1, arm * 1.3); c.translate(dx, 0);
    paint(c, k => { k.moveTo(960, 512); k.bezierCurveTo(906, 566, 858, 634, 834, 700);
      k.lineTo(894, 722); k.bezierCurveTo(914, 662, 952, 600, 1000, 552); k.closePath(); }, '#d9a05c', { lw: 2.2 });
    for (const u of [0, 1, 2]) line(c, k => { k.moveTo(856 - u * 10, 672 + u * 18); k.lineTo(912 - u * 10, 694 + u * 18); }, 7, PIG.red);
    paint(c, k => { k.ellipse(858, 726, 31, 25, -.8, 0, 7); }, '#d9a05c', { lw: 1.8 });
    line(c, k => { k.moveTo(846, 746); k.lineTo(730, 846); }, 11, '#2a1b10');
    line(c, k => { k.moveTo(846, 746); k.lineTo(730, 846); }, 5, PIG.yel);
    paint(c, k => { k.ellipse(708, 866, 44, 25, -.72, 0, 7); }, PIG.yel, { lw: 2.4 });
    paint(c, k => { k.ellipse(712, 860, 28, 14, -.72, 0, 7); }, '#f2e6c8', { lw: 1.4 });
    c.restore();
  }

  glow(c, 898, 1050, 420, .22 * room, '255,176,88');
  creeper(c, 96, W - 96, 1216, 12);
  texOver(c, .5);
  vignette(c, .5);
}
