// ── 11. ମକର ସଂକ୍ରାନ୍ତି — she comes back.  (41.51 – 43.61)
// The sun of Makar over the kitchen door, the jhoti laid fresh INSIDE the threshold where it
// belongs, and Ma Lakshmi stepping back in with her lotus. The thali's rim stands up and
// becomes THE ARCH OF THE DOOR she comes through.
import { W, H, clamp, lerp, seg, ss, eo, glow, vignette } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, along } from './patta.js';
import { lakshmi } from './pfig.js';

const GX = 1148, DX = 560, DY = 848, DR = 176;

export function sc11(c, t, a) {
  const wall = ss(seg(t, 41.00, 42.20));
  const sun  = ss(seg(t, 41.50, 42.60));
  const come = ss(seg(t, 42.00, 43.55));

  cloth(c, '#e8d6ae');
  border(c, 44, 150, W - 88, 1080, {});
  c.save(); c.globalAlpha = .5; line(c, k => { k.moveTo(96, GX); k.lineTo(W - 96, GX); }, 3); c.restore();

  // ── THE SUN OF MAKAR, over the lintel.
  if (sun > .01) {
    c.save(); c.globalAlpha = sun;
    for (let i = 0; i < 18; i++) { const an = i / 18 * Math.PI * 2;
      line(c, k => { k.moveTo(DX + Math.cos(an) * 92, 406 + Math.sin(an) * 92);
        k.lineTo(DX + Math.cos(an) * 126, 406 + Math.sin(an) * 126); }, 3.2, PIG.red); }
    paint(c, k => { k.ellipse(DX, 406, 88, 88, 0, 0, 7); }, '#e8b23c', { lw: 2.4 });
    rosette(c, DX, 406, 56, 12, PIG.yel, PIG.red, { lw: 2 });
    c.restore();
  }

  // ── THE WALL AND THE DOOR of the Rosaghara.
  if (wall > .01) {
    c.save(); c.globalAlpha = Math.min(1, wall * 1.3);
    paint(c, k => { k.rect(214, 556, 700, GX - 556); }, '#cdb785', { lw: 2.6 });
    for (let i = 0; i < 2; i++) {
      const yy = 556 - i * 40, hw = 374 - i * 42;
      paint(c, k => { k.moveTo(DX - hw, yy); k.lineTo(DX + hw, yy);
        k.lineTo(DX + hw - 16, yy - 32); k.lineTo(DX - hw + 16, yy - 32); k.closePath(); },
        i % 2 ? '#c99445' : '#b3762f', { lw: 2.2 });
    }
    paint(c, k => { k.moveTo(DX - DR - 26, GX); k.lineTo(DX - DR - 26, DY);
      k.arc(DX, DY, DR + 26, Math.PI, 0); k.lineTo(DX + DR + 26, GX); k.closePath(); }, '#b3762f', { lw: 2.6 });
    paint(c, k => { k.moveTo(DX - DR, GX); k.lineTo(DX - DR, DY);
      k.arc(DX, DY, DR, Math.PI, 0); k.lineTo(DX + DR, GX); k.closePath(); }, '#2a211a', { lw: 2 });
    // the jhoti, in white rice paste, laid INSIDE the threshold for her to walk over
    c.save(); c.beginPath(); c.moveTo(DX - DR, GX); c.lineTo(DX - DR, DY);
    c.arc(DX, DY, DR, Math.PI, 0); c.lineTo(DX + DR, GX); c.closePath(); c.clip();
    for (let i = 0; i < 5; i++) rosette(c, lerp(DX - 128, DX + 128, i / 4), GX - 34, 26, 8, '#f4ead2', '#f4ead2', { lw: 1.4 });
    line(c, k => { k.moveTo(DX - DR + 12, GX - 72); k.lineTo(DX + DR - 12, GX - 72); }, 3, '#f4ead2');
    c.restore();
    // the lamps either side, lit for her
    for (const px of [DX - DR - 92, DX + DR + 92]) {
      paint(c, k => { k.moveTo(px - 36, 1086); k.bezierCurveTo(px - 28, 1126, px + 28, 1126, px + 36, 1086); k.closePath(); }, '#c08b33', { lw: 2 });
      paint(c, k => { k.moveTo(px, 1080); k.bezierCurveTo(px + 20, 1044, px + 10, 1010, px - 4, 996);
        k.bezierCurveTo(px + 2, 1026, px - 10, 1058, px - 16, 1078); k.closePath(); }, PIG.yel, { lw: 1.6 });
    }
    c.restore();
  }

  {
    const q = K.pts(a, 96);
    c.save(); c.globalAlpha = Math.min(1, wall * 1.3); c.lineCap = 'round';
    c.strokeStyle = PIG.yel; c.lineWidth = Math.max(3, a.w);
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.strokeStyle = '#2a1b10'; c.lineWidth = 2.6;
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.restore();
  }

  // ── MA LAKSHMI, coming back through it. Crown, lotus, red: the goddess again.
  if (come > .01) {
    c.save(); c.globalAlpha = Math.min(1, come * 1.4);
    lakshmi(c, DX + 10, GX - 6, lerp(.52, .60, eo(come)), { hand: [150, -430] });
    c.restore();
  }

  glow(c, DX, 440, 520, .26 * sun, '255,196,110');
  creeper(c, 96, W - 96, 1216, 12);
  texOver(c, .5);
  vignette(c, .48);
}
