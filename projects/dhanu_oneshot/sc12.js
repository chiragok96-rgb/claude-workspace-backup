// ── 12. ମାଆର ପୁଅ — only his mother's son.  (44.13 – 47.84)
// The last picture is the smallest one: him on the vedi, and a mother's hand on his shoulder.
// The door arch straightens out and becomes HER FOREARM, coming in from the edge of the frame.
import { W, H, clamp, lerp, seg, ss, eo, glow, vignette } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, along } from './patta.js';
import { jagannath, lakshmi } from './pfig.js';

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
    rosette(c, 756, 370, 30, 8, PIG.yel, PIG.red);
    line(c, k => { k.moveTo(756, 344); k.lineTo(756, 262); }, 5);
    paint(c, k => { k.moveTo(756, 264); k.lineTo(832, 285); k.lineTo(756, 306); k.closePath(); }, PIG.red, { lw: 1.8 });
    // the canopy over the vedi, so the picture has a roof and not a blank sky
    paint(c, k => { k.moveTo(430, 408); k.lineTo(1000, 408); k.lineTo(960, 452); k.lineTo(470, 452); k.closePath(); }, '#b3762f', { lw: 2.2 });
    for (let i = 0; i < 11; i++) paint(c, k => { const x = 486 + i * 46;
      k.moveTo(x - 17, 452); k.quadraticCurveTo(x, 508, x + 17, 452); k.closePath(); }, PIG.red, { lw: 1.6 });
    paint(c, k => k.ellipse(756, 1070, 80, 25, 0, 0, 7), '#c08b33', { lw: 2.2 });
    paint(c, k => { k.moveTo(712, 1062); k.bezierCurveTo(722, 1024, 790, 1024, 800, 1062);
      k.quadraticCurveTo(756, 1078, 712, 1062); k.closePath(); }, '#f2e6c8', { lw: 1.8 });
    c.restore();
  }

  // ── HIS MOTHER. Not a hand out of nowhere: the woman herself, standing beside the vedi with
  // her hand on his shoulder. The door she came back through straightens into her arm.
  if (arm > .01) {
    const g = eo(arm);
    c.save(); c.beginPath(); c.rect(136, 242, 808, 900); c.clip();
    c.globalAlpha = Math.min(1, arm * 1.35);
    lakshmi(c, lerp(430, 470, g), GX, .60, { crown: false, lotus: false,
      cloth: '#e7dcc0', hand: [lerp(210, 297, g), lerp(-560, -477, g)] });
    c.restore();
    // her bangles, at the wrist
    const wx = lerp(430, 470, g) + lerp(210, 297, g) * .6, wy = GX + lerp(-560, -477, g) * .6;
    c.save(); c.globalAlpha = Math.min(1, arm * 1.35);
    for (const u of [0, 1, 2]) line(c, k => { k.moveTo(wx - 44 + u * 11, wy - 20 + u * 9); k.lineTo(wx - 30 + u * 11, wy + 8 + u * 9); }, 6, PIG.red);
    c.restore();
  }

  glow(c, 740, 820, 620, .22 * warm, '255,196,120');
  creeper(c, 96, W - 96, 1216, 12);
  texOver(c, .5);
  vignette(c, .5);
}
