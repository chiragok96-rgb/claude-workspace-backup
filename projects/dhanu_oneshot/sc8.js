// ── 8. ପ୍ରତି ଭୋର — every dawn, before the crow calls.  (27.42 – 34.64)
// The Srimandir before light: the rekha deul, the crow still sitting silent on its branch, and
// the first bhoga going up the steps on a sevak's head. His plate's rim rises and becomes
// THE DISC OF THE SUN coming up behind the tower.
import { W, H, clamp, lerp, seg, ss, eo, glow, vignette } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, along } from './patta.js';

const GX = 1148;

function deul(c, x, y, s) {                          // the curvilinear rekha tower, not a dome
  c.save(); c.translate(x, y); c.scale(s, s);
  paint(c, k => { k.moveTo(-150, 0);
    k.bezierCurveTo(-146, -300, -128, -560, -70, -716);
    k.lineTo(70, -716);
    k.bezierCurveTo(128, -560, 146, -300, 150, 0); k.closePath(); }, '#b3762f', { lw: 2.6 });
  for (let i = 0; i < 9; i++) {                      // the bhumi courses
    const u = i / 8, yy = lerp(-40, -690, u), hw = lerp(146, 72, Math.pow(u, .78));
    line(c, k => { k.moveTo(-hw, yy); k.lineTo(hw, yy); }, 2.4);
    if (i % 2 === 0) dots(c, along([-hw + 16, yy - 18], [hw - 16, yy - 18], 5), 3, PIG.red);
  }
  for (const d of [-1, 1]) line(c, k => { k.moveTo(d * 40, -20); k.bezierCurveTo(d * 36, -300, d * 30, -540, d * 18, -700); }, 2.2);
  paint(c, k => { k.ellipse(0, -762, 104, 42, 0, 0, 7); }, '#c99445', { lw: 2.6 });   // amalaka
  for (let i = 0; i < 11; i++) line(c, k => { k.moveTo(-92 + i * 18.4, -792); k.lineTo(-92 + i * 18.4, -732); }, 1.8);
  paint(c, k => { k.moveTo(-30, -790); k.bezierCurveTo(-26, -844, 26, -844, 30, -790); k.closePath(); }, PIG.red, { lw: 2.2 });
  line(c, k => { k.moveTo(0, -832); k.lineTo(0, -922); }, 5);
  paint(c, k => { k.moveTo(2, -920); k.lineTo(92, -892); k.lineTo(2, -864); k.closePath(); }, PIG.red, { lw: 2 });
  c.restore();
}

function crow(c, x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  paint(c, k => { k.moveTo(-54, -6); k.bezierCurveTo(-70, -54, -36, -86, 6, -84);
    k.bezierCurveTo(50, -82, 72, -46, 62, -8);
    k.bezierCurveTo(96, 6, 128, 18, 150, 38);
    k.bezierCurveTo(110, 40, 64, 32, 26, 16);
    k.bezierCurveTo(-8, 18, -42, 12, -54, -6); k.closePath(); }, PIG.black, { lw: 2 });
  paint(c, k => { k.ellipse(-56, -74, 34, 30, -.2, 0, 7); }, PIG.black, { lw: 1.8 });
  paint(c, k => { k.moveTo(-84, -80); k.lineTo(-136, -68); k.lineTo(-84, -56); k.closePath(); }, '#2a1b10', { lw: 1.6 });
  paint(c, k => { k.ellipse(-64, -82, 7, 7, 0, 0, 7); }, PIG.white);
  paint(c, k => { k.ellipse(-64, -82, 3.4, 3.4, 0, 0, 7); }, PIG.black);
  line(c, k => { k.moveTo(-6, 14); k.lineTo(-10, 46); }, 3.4, '#2a1b10');
  line(c, k => { k.moveTo(22, 12); k.lineTo(20, 46); }, 3.4, '#2a1b10');
  c.restore();
}

export function sc8(c, t, a) {
  const up   = ss(seg(t, 27.00, 29.00));
  const sun  = ss(seg(t, 28.60, 31.40));
  const bird = ss(seg(t, 29.60, 31.20));
  const walk = ss(seg(t, 30.60, 34.40));

  cloth(c, '#e8d6ae');
  border(c, 44, 150, W - 88, 1080, {});

  // ── THE SUN, coming up behind the tower. The arc IS this disc.
  if (sun > .01) {
    c.save(); c.globalAlpha = sun;
    for (let i = 0; i < 20; i++) { const an = i / 20 * Math.PI * 2;
      line(c, k => { k.moveTo(766 + Math.cos(an) * 152, 686 + Math.sin(an) * 152);
        k.lineTo(766 + Math.cos(an) * 196, 686 + Math.sin(an) * 196); }, 3.4, PIG.red); }
    paint(c, k => { k.ellipse(766, 686, 148, 148, 0, 0, 7); }, '#e8b23c', { lw: 2.6 });
    rosette(c, 766, 686, 92, 16, PIG.yel, PIG.red, { lw: 2 });
    c.restore();
  }
  {
    const q = K.pts(a, 96);
    c.save(); c.globalAlpha = Math.min(1, sun * 1.3); c.lineCap = 'round';
    c.strokeStyle = PIG.red; c.lineWidth = Math.max(3, a.w);
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.restore();
  }

  c.save(); c.globalAlpha = .5; line(c, k => { k.moveTo(96, GX); k.lineTo(W - 96, GX); }, 3); c.restore();

  // ── THE DEUL, and the jagamohana in front of it.
  if (up > .01) {
    c.save(); c.globalAlpha = Math.min(1, up * 1.25);
    deul(c, 452, 1040, .62);
    for (let i = 0; i < 4; i++) {
      const yy = 1052 - i * 38, hw = 168 - i * 30;
      paint(c, k => { k.moveTo(250 - hw, yy); k.lineTo(250 + hw, yy);
        k.lineTo(250 + hw - 14, yy - 32); k.lineTo(250 - hw + 14, yy - 32); k.closePath(); },
        i % 2 ? '#c99445' : '#b3762f', { lw: 2.2 });
      dots(c, along([250 - hw + 20, yy - 16], [250 + hw - 20, yy - 16], 5 - i), 3, PIG.red);
    }
    paint(c, k => { k.rect(132, 1052, 236, GX - 1052); }, '#cdb785', { lw: 2.2 });
    for (let i = 0; i < 2; i++) line(c, k => { k.moveTo(144, 1082 + i * 28); k.lineTo(356, 1082 + i * 28); }, 2.2);
    c.restore();
  }

  // ── THE CROW, still sitting. The line is "BEFORE the crow calls", so its beak is shut.
  if (bird > .01) {
    c.save(); c.globalAlpha = bird;
    line(c, k => { k.moveTo(150, 392); k.bezierCurveTo(248, 404, 316, 436, 364, 486); }, 8, '#7a4a22');
    line(c, k => { k.moveTo(272, 414); k.lineTo(318, 376); }, 4.5, '#7a4a22');
    crow(c, 338, 400, .82);
    c.restore();
  }

  // ── THE FIRST BHOGA, going up on a sevak's head while it is still dark.
  if (walk > .01) {
    const by = lerp(1126, 1086, eo(walk));
    c.save(); c.globalAlpha = Math.min(1, ss(seg(t, 30.40, 31.20)) * 1.3);
    paint(c, k => { k.ellipse(560, by, 92, 28, 0, 0, 7); }, '#c08b33', { lw: 2.4 });
    paint(c, k => { k.moveTo(560 - 80, by - 8); k.bezierCurveTo(560 - 70, by - 86, 560 + 70, by - 86, 560 + 80, by - 8);
      k.closePath(); }, '#d8b878', { lw: 2.2 });
    dots(c, along([560 - 62, by - 36], [560 + 62, by - 36], 7), 3.2, PIG.red);
    paint(c, k => { k.ellipse(560, by - 98, 17, 13, 0, 0, 7); }, '#8a5a2a', { lw: 1.6 });
    c.save(); c.globalAlpha = .45 * walk;
    for (let i = 0; i < 3; i++) line(c, k => { const x0 = 520 + i * 40;
      k.moveTo(x0, by - 112); k.bezierCurveTo(x0 + 26, by - 196, x0 - 26, by - 262, x0 + 14, by - 342); }, 2.8, PIG.white);
    c.restore();
    c.restore();
  }

  glow(c, 766, 700, 520, .3 * sun, '255,186,90');
  creeper(c, 96, W - 96, 1216, 12);
  texOver(c, .5);
  vignette(c, .52);
}
