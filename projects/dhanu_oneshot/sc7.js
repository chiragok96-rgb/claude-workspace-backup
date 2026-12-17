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
    const hx = lerp(178, 58, eat), hy = lerp(-286, -534, eat);
    child(c, 352, GX, 1.08, { butter: false, hand2: [hx, hy] });
    // the rice he has picked up, travelling with his fingers
    c.save(); c.translate(352, GX); c.scale(1.08, 1.08);
    paint(c, k => { k.ellipse(hx - 14, hy - 26, 17, 13, -.2, 0, 7); }, '#f2e6c8', { lw: 1.6 });
    c.restore();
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
    const dx = lerp(150, 0, eo(arm));
    c.save(); c.beginPath(); c.rect(136, 242, 808, 900); c.clip();
    c.globalAlpha = Math.min(1, arm * 1.3); c.translate(dx, 0);
    // upper arm from the frame edge, the elbow, then the forearm down to the wrist
    paint(c, k => { k.moveTo(1010, 598); k.bezierCurveTo(950, 616, 902, 664, 880, 718);
      k.bezierCurveTo(866, 756, 850, 786, 834, 806);
      k.lineTo(886, 836);
      k.bezierCurveTo(904, 812, 920, 780, 934, 742);
      k.bezierCurveTo(954, 690, 996, 650, 1046, 636); k.closePath(); }, '#d9a05c', { lw: 2.2 });
    // her bangles, at the wrist where bangles go
    for (const u of [0, 1, 2]) line(c, k => { k.moveTo(836 + u * 13, 800 - u * 7); k.lineTo(884 + u * 13, 828 - u * 7); }, 7, PIG.red);
    // the hand, and four fingers closed round the ladle handle
    paint(c, k => { k.ellipse(828, 846, 36, 27, -.52, 0, 7); }, '#d9a05c', { lw: 2 });
    for (let i = 0; i < 4; i++) paint(c, k => {
      k.ellipse(806 - i * 7, 866 + i * 13, 16, 8.5, -.42 + i * .12, 0, 7); }, '#d9a05c', { lw: 1.5 });
    paint(c, k => { k.ellipse(856, 862, 15, 20, -.5, 0, 7); }, '#d9a05c', { lw: 1.5 });
    // the ladle running through her fist, down to the rice
    line(c, k => { k.moveTo(862, 806); k.lineTo(744, 902); }, 11, '#2a1b10');
    line(c, k => { k.moveTo(862, 806); k.lineTo(744, 902); }, 5, PIG.yel);
    paint(c, k => { k.ellipse(722, 922, 44, 25, -.72, 0, 7); }, PIG.yel, { lw: 2.4 });
    paint(c, k => { k.ellipse(726, 916, 28, 14, -.72, 0, 7); }, '#f2e6c8', { lw: 1.4 });
    c.restore();
  }

  // ── the roof beam over them, so the room has a ceiling and the top of the picture is not sky.
  if (room > .02) {
    c.save(); c.globalAlpha = Math.min(1, room * 1.2) * .96;
    paint(c, k => { k.rect(150, 352, W - 300, 30); }, '#b3762f', { lw: 2.2 });
    paint(c, k => { k.rect(150, 382, W - 300, 13); }, '#8a5a2a', { lw: 1.6 });
    for (const [x, r] of [[300, 46], [438, 36]]) {
      line(c, k => { k.moveTo(x, 395); k.lineTo(x, 452); }, 3);
      paint(c, k => { k.moveTo(x - r, 470); k.bezierCurveTo(x - r - 12, 522, x + r + 12, 522, x + r, 470);
        k.quadraticCurveTo(x, 448, x - r, 470); k.closePath(); }, '#b3762f', { lw: 2.2 });
      paint(c, k => { k.ellipse(x, 468, r * .72, r * .22, 0, 0, 7); }, '#8a5a2a', { lw: 1.6 });
    }
    c.restore();
  }

  glow(c, 898, 1050, 420, .22 * room, '255,176,88');
  creeper(c, 96, W - 96, 1216, 12);
  texOver(c, .5);
  vignette(c, .5);
}
