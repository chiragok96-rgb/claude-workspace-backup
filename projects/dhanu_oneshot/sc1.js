// ── 1. ରୋଷଘର — the night Ma Lakshmi stops cooking.  (0.00 – 3.42)
// Everything the line names is in the picture: Mahaprabhu on his seat, Ma Lakshmi standing
// before him, the fire she cooks on, and the moment she puts the ladle down. Pattachitra, so
// both of them can be shown properly and with dignity: flat colour, the black line last.
// THE ARC IS THE GOLD EDGE OF HER PALLU — it becomes the road she walks out on.
import { W, H, clamp, lerp, seg, ss, eo, hh, mk, glow, vignette } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, pedestal, along } from './patta.js';
import { lakshmi, jagannath } from './pfig.js';

const GX = 1182;                                  // the ground the whole panel stands on

export function sc1(c, t, a) {
  const bd   = ss(seg(t, 0.00, 0.80));
  const him  = ss(seg(t, 0.35, 1.25));
  const her  = ss(seg(t, 0.85, 1.90));
  const lay  = ss(seg(t, 1.45, 2.95));            // her hand comes down with the ladle
  const live = 1 - .92 * ss(seg(t, 2.30, 3.40));  // and the fire goes out: "from today"

  cloth(c, '#e8d6ae');
  if (bd > .01) { c.save(); c.globalAlpha = bd; border(c, 44, 150, W - 88, 1080, {}); c.restore(); }
  c.save(); c.globalAlpha = bd * .5;
  line(c, k => { k.moveTo(96, GX); k.lineTo(W - 96, GX); }, 3); c.restore();

  // ── MAHAPRABHU, on the ratnavedi. The cooking is for him, so he is in the frame from the
  // first second, not a picture on a wall.
  if (him > .01) {
    c.save(); c.globalAlpha = Math.min(1, him * 1.3);
    pedestal(c, 788, 1146, 276, {});
    jagannath(c, 788, 756, .74);
    rosette(c, 788, 560, 34, 8, PIG.yel, PIG.red);              // the chakra over him
    line(c, k => { k.moveTo(788, 530); k.lineTo(788, 442); }, 5);
    paint(c, k => { k.moveTo(788, 444); k.lineTo(874, 468); k.lineTo(788, 492); k.closePath(); }, PIG.red);
    c.restore();
  }

  // ── MA LAKSHMI, standing before him, the ladle in her hand.
  if (her > .01) {
    c.save(); c.globalAlpha = Math.min(1, her * 1.3);
    lakshmi(c, 318, GX, .78, { hand: [176, lerp(-500, -372, eo(lay))] });
    c.restore();
  }

  // ── THE CHULHA, and the pot she cooks his food in. The flame under it dies on "from today".
  {
    const cx = 584, cy = 1034;
    c.save(); c.globalAlpha = Math.min(1, her * 1.3);
    paint(c, k => { k.moveTo(cx - 118, GX); k.lineTo(cx - 92, cy + 6);
      k.lineTo(cx + 92, cy + 6); k.lineTo(cx + 118, GX); k.closePath(); }, PIG.ochre || '#b3762f');
    paint(c, k => { k.moveTo(cx - 54, GX); k.bezierCurveTo(cx - 50, cy + 56, cx - 24, cy + 38, cx, cy + 38);
      k.bezierCurveTo(cx + 24, cy + 38, cx + 50, cy + 56, cx + 54, GX); k.closePath(); }, PIG.black);
    // the pot
    paint(c, k => { k.moveTo(cx - 52, cy - 46);
      k.bezierCurveTo(cx - 118, cy - 14, cx - 112, cy + 48, cx - 58, cy + 70);
      k.bezierCurveTo(cx - 20, cy + 86, cx + 20, cy + 86, cx + 58, cy + 70);
      k.bezierCurveTo(cx + 112, cy + 48, cx + 118, cy - 14, cx + 52, cy - 46); k.closePath(); }, '#8a5a2a');
    paint(c, k => { k.ellipse(cx, cy - 46, 62, 17, 0, 0, 7); }, '#2a1b10', { lw: 2 });
    dots(c, along([cx - 92, cy + 16], [cx + 92, cy + 16], 9), 3, PIG.yel);
    // the flames in the chulha's mouth, in FRONT of the pot's foot, shrinking to nothing
    for (let k2 = 0; k2 < 5; k2++) {
      const u = (k2 - 2) / 2, fh = (82 + Math.sin(t * 7 + k2) * 12) * live;
      if (fh < 4) continue;
      paint(c, p => { const bx2 = cx + u * 34;
        p.moveTo(bx2 - 15, GX - 4);
        p.bezierCurveTo(bx2 - 12, GX - fh * .55, bx2 - 7, GX - fh, bx2, GX - fh - 10);
        p.bezierCurveTo(bx2 + 7, GX - fh, bx2 + 12, GX - fh * .55, bx2 + 15, GX - 4);
        p.closePath(); }, k2 % 2 ? PIG.red : PIG.yel, { lw: 1.4 });
    }
    c.restore();
    // ── THE LADLE she is putting down, laid across the pot's mouth
    if (lay > .02) {
      const hx = 318 + 176 * .78, hy = GX + lerp(-500, -372, eo(lay)) * .78;
      c.save(); c.globalAlpha = Math.min(1, lay * 1.6);
      line(c, k => { k.moveTo(hx + 4, hy + 6); k.lineTo(cx + 52, cy - 50); }, 11, '#2a1b10');
      line(c, k => { k.moveTo(hx + 4, hy + 6); k.lineTo(cx + 52, cy - 50); }, 5, PIG.yel);
      paint(c, k => { k.ellipse(cx + 2, cy - 54, 44, 19, -.14, 0, 7); }, PIG.yel, { lw: 2.4 });
      paint(c, k => { k.ellipse(cx + 2, cy - 56, 30, 11, -.14, 0, 7); }, '#8a5a2a', { lw: 1.4 });
      c.restore();
    }
    // the last steam off it, thinning as she stops
    const sm = (1 - .85 * lay) * her;
    if (sm > .02) {
      c.save(); c.globalAlpha = sm * .5;
      for (let i = 0; i < 3; i++) line(c, k => {
        const x0 = cx - 34 + i * 34; k.moveTo(x0, cy - 62);
        k.bezierCurveTo(x0 + 22, cy - 150, x0 - 22, cy - 230, x0 + 10, cy - 320); }, 2.6, PIG.white);
      c.restore();
    }
  }

  // ── THE ARC. It is the gold edge of her pallu, and nothing else: the hem of the sari she is
  // about to walk away in. When the scene hands over, this edge is what becomes the road.
  if (her > .02) {
    const q = K.pts(a, 90);
    c.save(); c.globalAlpha = Math.min(1, her * 1.3); c.lineCap = 'round';
    c.strokeStyle = PIG.yel; c.lineWidth = 6;
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.strokeStyle = PIG.black; c.lineWidth = 2.2;
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.restore();
  }

  if (bd > .01) { c.save(); c.globalAlpha = bd * .85; creeper(c, 96, W - 96, 1216, 12); c.restore(); }
  texOver(c, .5);
  glow(c, 596, 1140, 420, .22 * live, '255,176,88');
  vignette(c, .66);
}
