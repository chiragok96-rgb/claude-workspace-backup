// ── 10. ଘିଅ ଖେଚୁଡ଼ି, ପିଠା, ଧନୁ ମୁଆଁ.  (37.26 – 40.99)
// Straight down onto the plate. Three foods, named in the line and separated on the brass so
// each one is its own thing. The cover's rim comes down and becomes THE RIM OF THE THALI.
import { W, H, clamp, lerp, seg, ss, eo, hh, glow, vignette } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, creeper, along } from './patta.js';

const TX = 540, TY = 900;

export function sc10(c, t, a) {
  const pl = ss(seg(t, 36.80, 37.90));
  const f1 = ss(seg(t, 37.10, 38.00));
  const f2 = ss(seg(t, 37.80, 38.70));
  const f3 = ss(seg(t, 38.50, 39.50));

  cloth(c, '#e8d6ae');
  border(c, 44, 150, W - 88, 1080, {});

  if (pl > .01) {
    c.save(); c.globalAlpha = Math.min(1, pl * 1.3);
    paint(c, k => { k.ellipse(TX, TY, 372, 300, 0, 0, 7); }, '#c08b33', { lw: 3 });
    paint(c, k => { k.ellipse(TX, TY, 318, 256, 0, 0, 7); }, '#d8b878', { lw: 2.2 });
    paint(c, k => { k.ellipse(TX, TY, 286, 230, 0, 0, 7); }, '#e3c58e', { lw: 1.8 });
    dots(c, Array.from({ length: 24 }, (_, i) => { const an = i / 24 * Math.PI * 2;
      return [TX + Math.cos(an) * 344, TY + Math.sin(an) * 277]; }), 4, PIG.red);
    c.restore();
  }

  // ── GHEE KHECHUDI, in the middle, with the ghee pooled on it.
  if (f1 > .01) {
    c.save(); c.globalAlpha = Math.min(1, f1 * 1.3);
    paint(c, k => { k.moveTo(TX - 150, TY + 54); k.bezierCurveTo(TX - 164, TY - 40, TX - 80, TY - 104, TX - 10, TY - 92);
      k.bezierCurveTo(TX + 70, TY - 118, TX + 150, TY - 42, TX + 140, TY + 48);
      k.quadraticCurveTo(TX, TY + 102, TX - 150, TY + 54); k.closePath(); }, '#f0e2b4', { lw: 2.4 });
    for (let i = 0; i < 220; i++) { const u = hh(i * 3.1), v = hh(i * 7.7);
      const px = TX - 136 + u * 272, py = TY - 76 + v * 150;
      if (Math.hypot((px - TX) / 146, (py - TY + 14) / 88) > 1) continue;
      line(c, k => { k.moveTo(px - 7, py); k.lineTo(px + 7, py - 3); }, 2.4, '#cdb078'); }
    paint(c, k => { k.ellipse(TX + 4, TY - 44, 32, 14, -.2, 0, 7); }, '#f3e0a6', { lw: 0 });
    c.restore();
  }

  // ── PITHA, two of them, at the left.
  if (f2 > .01) {
    c.save(); c.globalAlpha = Math.min(1, f2 * 1.3);
    for (const [px, py, r] of [[TX - 236, TY + 92, 64], [TX - 196, TY - 118, 58]]) {
      paint(c, k => { k.ellipse(px, py, r, r * .72, -.2, 0, 7); }, '#f4ead2', { lw: 2.4 });
      paint(c, k => { k.ellipse(px, py - 4, r * .64, r * .44, -.2, 0, 7); }, '#e8d6ae', { lw: 1.6 });
      dots(c, along([px - r * .5, py + r * .3], [px + r * .5, py + r * .22], 5), 2.6, '#c08b33');
    }
    c.restore();
  }

  // ── DHANU MUAN, the ball, at the right.
  if (f3 > .01) {
    c.save(); c.globalAlpha = Math.min(1, f3 * 1.3);
    paint(c, k => { k.ellipse(TX + 224, TY + 28, 86, 86, 0, 0, 7); }, '#c68a33', { lw: 2.6 });
    for (let i = 0; i < 70; i++) { const an = hh(i * 2.3) * 6.3, rr = Math.sqrt(hh(i * 5.1)) * 74;
      dots(c, [[TX + 224 + Math.cos(an) * rr, TY + 28 + Math.sin(an) * rr]], 4.4, i % 3 ? '#e0a94e' : '#f2e6c8'); }
    c.restore();
  }

  {
    const q = K.pts(a, 96);
    c.save(); c.globalAlpha = Math.min(1, pl * 1.3); c.lineCap = 'round';
    c.strokeStyle = PIG.yel; c.lineWidth = Math.max(3, a.w);
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.restore();
  }

  glow(c, TX, TY, 520, .18, '255,206,140');
  creeper(c, 96, W - 96, 1216, 12);
  texOver(c, .5);
  vignette(c, .46);
}
