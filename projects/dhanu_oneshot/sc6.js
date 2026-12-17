// ── 6. ଆମ ଘର — our own houses.  (17.07 – 21.81)
// "Just as in our own homes: when the bride goes to her father's house." The same painted panel,
// but now an ordinary village door instead of a temple: the bride walking out of it, her mother
// standing in it, the jhoti still fresh on the threshold. The rim of the butter pot opens up and
// becomes THE ARCH OF THAT DOORWAY.
import { W, H, clamp, lerp, seg, ss, eo } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, along, bez } from './patta.js';
import { lakshmi } from './pfig.js';

const GX = 1148, DX = 700, DY = 920, DR = 112;

export function sc6(c, t, a) {
  const wall = ss(seg(t, 16.70, 18.00));
  const ma   = ss(seg(t, 17.60, 18.80));
  const go   = ss(seg(t, 18.10, 21.60));

  cloth(c, '#e8d6ae');
  border(c, 44, 150, W - 88, 1080, {});
  c.save(); c.globalAlpha = .5; line(c, k => { k.moveTo(96, GX); k.lineTo(W - 96, GX); }, 3); c.restore();

  // ── THE HOUSE. Mud wall, three pidha courses, one door.
  if (wall > .01) {
    c.save(); c.globalAlpha = Math.min(1, wall * 1.3);
    paint(c, k => { k.rect(498, 706, 452, GX - 706); }, '#cdb785', { lw: 2.4 });
    for (let i = 0; i < 3; i++) {
      const yy = 706 - i * 42, hw = 236 - i * 34;
      paint(c, k => { k.moveTo(DX - hw, yy); k.lineTo(DX + hw, yy);
        k.lineTo(DX + hw - 16, yy - 34); k.lineTo(DX - hw + 16, yy - 34); k.closePath(); },
        i % 2 ? '#c99445' : '#b3762f', { lw: 2 });
      dots(c, along([DX - hw + 26, yy - 17], [DX + hw - 26, yy - 17], 6 - i), 3.2, PIG.red);
    }
    paint(c, k => { k.ellipse(DX, 580, 44, 18, 0, 0, 7); }, '#c99445', { lw: 2 });
    line(c, k => { k.moveTo(DX, 562); k.lineTo(DX, 500); }, 4);
    paint(c, k => { k.moveTo(DX + 2, 500); k.lineTo(DX + 64, 518); k.lineTo(DX + 2, 536); k.closePath(); }, PIG.red, { lw: 1.8 });
    // the door frame and the dark of the room behind it
    paint(c, k => { k.moveTo(DX - DR - 22, GX); k.lineTo(DX - DR - 22, DY);
      k.arc(DX, DY, DR + 22, Math.PI, 0); k.lineTo(DX + DR + 22, GX); k.closePath(); }, '#b3762f', { lw: 2.4 });
    paint(c, k => { k.moveTo(DX - DR, GX); k.lineTo(DX - DR, DY);
      k.arc(DX, DY, DR, Math.PI, 0); k.lineTo(DX + DR, GX); k.closePath(); }, '#1d1511', { lw: 2 });
    // the jhoti, drawn fresh on the threshold in rice paste
    const jx0 = DX - DR - 34, jx1 = DX + DR + 34;
    line(c, k => { k.moveTo(jx0, GX - 46); k.lineTo(jx1, GX - 46); }, 3, PIG.white);
    for (let i = 0; i < 7; i++) rosette(c, lerp(jx0 + 22, jx1 - 22, i / 6), GX - 22, 14, 6, PIG.white, PIG.white, { lw: 1.2 });
    c.restore();
  }

  // ── THE ARC: the doorway's own arch, which the pot's rim opened out into.
  {
    const q = K.pts(a, 90);
    c.save(); c.globalAlpha = Math.min(1, wall * 1.3); c.lineCap = 'round';
    c.strokeStyle = PIG.yel; c.lineWidth = Math.max(3, a.w * .8);
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.strokeStyle = '#2a1b10'; c.lineWidth = 2.6;
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.restore();
  }

  // ── HER MOTHER, standing in the door she is leaving by.
  if (ma > .01) {
    c.save(); c.globalAlpha = Math.min(1, ma * 1.3);
    lakshmi(c, DX + 10, GX - 4, .50, { crown: false, lotus: false, cloth: '#efe3c8', hand: [150, -300] });
    c.restore();
  }

  // ── THE BRIDE, walking out. Red, because every bride in these houses is.
  if (go > .005) {
    c.save(); c.globalAlpha = Math.min(1, ss(seg(t, 17.90, 18.60)) * 1.3);
    lakshmi(c, lerp(500, 286, eo(go)), GX, lerp(.58, .72, eo(go)), { crown: false, lotus: false, hand: [148, -330] });
    c.restore();
  }

  creeper(c, 96, W - 96, 1216, 12);
  texOver(c, .5);
}
