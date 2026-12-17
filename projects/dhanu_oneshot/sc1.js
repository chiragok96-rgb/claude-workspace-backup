// ── 1. ରୋଷଘର — the night Ma Lakshmi STOPS cooking.  (0.00 – 3.42)
// The line is a negative: "ମା ଲକ୍ଷ୍ମୀ ରାନ୍ଧିବେ ନାହିଁ". A woman standing at a lit chulha reads as
// cooking, so the scene is built as the act of stopping and the picture ends on its evidence:
//   the fire is grey ash · the pot is covered · the ladle is laid down on the floor
//   her hand is empty and drawn back · and the bhoga plate in front of Mahaprabhu is EMPTY.
// THE ARC IS THE GOLD EDGE OF HER PALLU — it becomes the road she walks out on.
import { W, H, clamp, lerp, seg, ss, eo, hh, mk, glow, vignette } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, pedestal, along } from './patta.js';
import { lakshmi, jagannath } from './pfig.js';

const GX = 1148;                                  // the ground; the floor strip runs below it

export function sc1(c, t, a) {
  const bd   = ss(seg(t, 0.00, 0.70));
  const him  = ss(seg(t, 0.25, 1.05));
  const her  = ss(seg(t, 0.60, 1.40));
  const down = eo(ss(seg(t, 0.95, 1.95)));        // her hand comes down with the ladle
  const live = 1 - ss(seg(t, 1.70, 2.60));        // the fire goes out: "ଆଜିଠାରୁ" — from today
  const lid  = eo(ss(seg(t, 1.95, 2.45)));        // the pot is covered
  const drop = eo(ss(seg(t, 2.30, 2.80)));        // the ladle is laid down on the lid
  const back = eo(ss(seg(t, 2.45, 2.98)));        // and her hand comes away EMPTY

  cloth(c, '#e8d6ae');
  if (bd > .01) { c.save(); c.globalAlpha = bd; border(c, 44, 150, W - 88, 1080, {}); c.restore(); }
  c.save(); c.globalAlpha = bd * .5;
  line(c, k => { k.moveTo(96, GX); k.lineTo(W - 96, GX); }, 3); c.restore();

  // ── MAHAPRABHU, on the ratnavedi. The cooking is for him, so he is in the frame from the
  // first second — and the plate in front of him stays empty for all three seconds.
  if (him > .01) {
    c.save(); c.globalAlpha = Math.min(1, him * 1.3);
    // the ratnavedi — a built seat he stands ON, not a plank he floats above
    paint(c, k => { k.moveTo(684, 1100); k.lineTo(936, 1100); k.lineTo(926, GX); k.lineTo(694, GX); k.closePath(); }, '#b3762f');
    paint(c, k => { k.rect(668, 1078, 280, 24); }, '#c99445', { lw: 2 });
    dots(c, along([700, 1124], [920, 1124], 9), 3.4, PIG.red);
    jagannath(c, 808, 802, .60);
    rosette(c, 808, 548, 30, 8, PIG.yel, PIG.red);              // the chakra over him
    line(c, k => { k.moveTo(808, 522); k.lineTo(808, 434); }, 5);
    paint(c, k => { k.moveTo(808, 436); k.lineTo(884, 458); k.lineTo(808, 480); k.closePath(); }, PIG.red);
    // THE EMPTY BHOGA PLATE, set on the vedi at his feet. This is the sentence: a plate put
    // before the Lord with nothing on it.
    paint(c, k => k.ellipse(808, 1074, 84, 26, 0, 0, 7), '#c08b33', { lw: 2.4 });
    paint(c, k => k.ellipse(808, 1070, 58, 17, 0, 0, 7), '#e8d6ae', { lw: 1.8 });
    c.restore();
  }

  // ── MA LAKSHMI, standing before him. Her near hand carries the ladle down, then comes away.
  if (her > .01) {
    const hy = lerp(lerp(-500, -372, down), -548, back);
    c.save(); c.globalAlpha = Math.min(1, her * 1.3);
    lakshmi(c, 360, GX, .72, { hand: [lerp(176, 132, back), hy] });
    c.restore();
  }

  // ── THE CHULHA. Alive for one second, then ash.
  const cx = 556, cy = 1000;
  {
    c.save(); c.globalAlpha = Math.min(1, her * 1.3);
    paint(c, k => { k.moveTo(cx - 100, GX); k.lineTo(cx - 80, cy + 6);
      k.lineTo(cx + 80, cy + 6); k.lineTo(cx + 100, GX); k.closePath(); }, PIG.ochre || '#b3762f');
    paint(c, k => { k.moveTo(cx - 54, GX); k.bezierCurveTo(cx - 50, cy + 56, cx - 24, cy + 38, cx, cy + 38);
      k.bezierCurveTo(cx + 24, cy + 38, cx + 50, cy + 56, cx + 54, GX); k.closePath(); }, PIG.black);
    // the pot
    paint(c, k => { k.moveTo(cx - 52, cy - 46);
      k.bezierCurveTo(cx - 106, cy - 14, cx - 100, cy + 48, cx - 54, cy + 70);
      k.bezierCurveTo(cx - 20, cy + 86, cx + 20, cy + 86, cx + 58, cy + 70);
      k.bezierCurveTo(cx + 100, cy + 48, cx + 106, cy - 14, cx + 52, cy - 46); k.closePath(); }, '#8a5a2a');
    paint(c, k => { k.ellipse(cx, cy - 46, 62, 17, 0, 0, 7); }, '#2a1b10', { lw: 2 });
    dots(c, along([cx - 82, cy + 16], [cx + 82, cy + 16], 9), 3, PIG.yel);
    // the flames, in front of the pot's foot, shrinking to nothing
    for (let k2 = 0; k2 < 5; k2++) {
      const u = (k2 - 2) / 2, fh = (82 + Math.sin(t * 7 + k2) * 12) * live;
      if (fh < 5) continue;
      paint(c, p => { const bx2 = cx + u * 34;
        p.moveTo(bx2 - 15, GX - 4);
        p.bezierCurveTo(bx2 - 12, GX - fh * .55, bx2 - 7, GX - fh, bx2, GX - fh - 10);
        p.bezierCurveTo(bx2 + 7, GX - fh, bx2 + 12, GX - fh * .55, bx2 + 15, GX - 4);
        p.closePath(); }, k2 % 2 ? PIG.red : PIG.yel, { lw: 1.4 });
    }
    // and what is left of them: cold grey ash in the mouth of the chulha
    if (live < .9) {
      c.save(); c.globalAlpha = Math.min(1, (1 - live) * 1.4) * Math.min(1, her * 1.3);
      paint(c, k => { k.moveTo(cx - 46, GX - 2);
        k.bezierCurveTo(cx - 30, GX - 26, cx - 8, GX - 18, cx + 6, GX - 30);
        k.bezierCurveTo(cx + 22, GX - 20, cx + 32, GX - 28, cx + 46, GX - 2); k.closePath(); }, '#9b9389', { lw: 1.6 });
      dots(c, [[cx - 22, GX - 14], [cx + 2, GX - 20], [cx + 26, GX - 14]], 2.6, '#6d665e');
      c.restore();
    }
    c.restore();
  }

  // ── THE LADLE. Down to the pot while she finishes, then laid across the lid and left there.
  // Her hand comes away empty: that, with the ash and the lid, is "ରାନ୍ଧିବେ ନାହିଁ".
  if (down > .02) {
    const hx = 360 + lerp(176, 132, back) * .72;
    const hy = GX + lerp(lerp(-500, -372, down), -548, back) * .72;
    const bX = lerp(cx + 44, cx + 62, drop), bY = lerp(cy - 48, cy - 62, drop);
    const eX = lerp(hx - 2, cx - 100, drop),  eY = lerp(hy + 2, cy - 80, drop);
    c.save(); c.globalAlpha = Math.min(1, down * 1.6) * Math.min(1, her * 1.3);
    line(c, k => { k.moveTo(eX, eY); k.lineTo(lerp(bX + 26, bX - 24, drop), bY - 4); }, 11, '#2a1b10');
    line(c, k => { k.moveTo(eX, eY); k.lineTo(lerp(bX + 26, bX - 24, drop), bY - 4); }, 5, PIG.yel);
    paint(c, k => { k.ellipse(bX, bY, 33, lerp(17, 14, drop), lerp(-.12, .14, drop), 0, 7); }, PIG.yel, { lw: 2.4 });
    paint(c, k => { k.ellipse(bX, bY - 2, 21, lerp(10, 8, drop), lerp(-.12, .14, drop), 0, 7); }, '#8a5a2a', { lw: 1.4 });
    c.restore();
  }

  // ── THE LID, set over the pot's mouth. Covered, finished, nothing more goes in.
  if (lid > .02) {
    c.save(); c.globalAlpha = Math.min(1, lid * 1.5) * Math.min(1, her * 1.3);
    const ly = lerp(cy - 160, cy - 52, lid);
    paint(c, k => { k.ellipse(cx, ly, 62, 18, 0, 0, 7); }, '#a97433', { lw: 2.2 });
    paint(c, k => { k.ellipse(cx, ly - 14, 15, 10, 0, 0, 7); }, '#8a5a2a', { lw: 1.8 });
    c.restore();
  }

  // the last steam off the pot, gone before she steps back
  const sm = (1 - down) * her;
  if (sm > .02) {
    c.save(); c.globalAlpha = sm * .5;
    for (let i = 0; i < 3; i++) line(c, k => {
      const x0 = cx - 34 + i * 34; k.moveTo(x0, cy - 62);
      k.bezierCurveTo(x0 + 22, cy - 150, x0 - 22, cy - 230, x0 + 10, cy - 320); }, 2.6, PIG.white);
    c.restore();
  }

  // ── THE ARC. The gold edge of her pallu, and nothing else: the hem of the sari she is about
  // to walk away in. At the seam, this edge is what becomes the road.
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
  glow(c, 566, 1106, 420, .22 * live, '255,176,88');
  vignette(c, .66);
}
