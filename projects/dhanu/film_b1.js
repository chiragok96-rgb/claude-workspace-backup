import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk, grain } from './common.js';
import { dark, glow, lamp } from './sc_temple.js';
import { jag } from './jag.js';
import { ribbon, shape } from './steam.js';
import { caption } from './cap.js';

const cv = document.getElementById('c'); cv.width = W; cv.height = H;
const ctx = cv.getContext('2d');
export const DUR = 48.17; window.DUR = DUR;

// ═══ B1 · 0.00–1.77 · "From today — for Mahaprabhu." ═══
// The sanctum before dawn. He is lit only by the lamps at his feet. The bhoga plate is set
// before him and its steam is the first sight of the ribbon that carries the whole film.
function b1(c, t) {
  const ap = ss(seg(t, 0, 1.0));
  dark(c, t, { cx: 540, cy: 1060, warm: 1.05 });
  // the sanctum: an arched niche cut out of the dark, not a row of bars
  c.save(); c.globalAlpha = ap;
  const ng = c.createLinearGradient(0, 380, 0, 1300);
  ng.addColorStop(0, 'rgba(96,62,30,.30)'); ng.addColorStop(1, 'rgba(34,20,10,.12)');
  c.fillStyle = ng;
  c.beginPath(); c.moveTo(214, 1300); c.lineTo(214, 700);
  c.quadraticCurveTo(214, 420, 540, 404); c.quadraticCurveTo(866, 420, 866, 700);
  c.lineTo(866, 1300); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(214,166,94,.26)'; c.lineWidth = 7; c.stroke();
  c.globalAlpha = ap * .18;                                  // a second arch outside it
  c.strokeStyle = 'rgba(214,166,94,.5)'; c.lineWidth = 4;
  c.beginPath(); c.moveTo(158, 1300); c.lineTo(158, 690);
  c.quadraticCurveTo(158, 372, 540, 354); c.quadraticCurveTo(922, 372, 922, 690);
  c.lineTo(922, 1300); c.stroke();
  c.restore();
  glow(c, 540, 1180, 620, .5 * ap, '255,180,96');
  jag(c, 540, 880, .55, { a: ap, lit: 1, t });
  // the lamps at his feet
  lamp(c, t, 262, 1292, 1.5, ap, 1);
  lamp(c, t, 818, 1292, 1.5, ap, 2);
  // the plate of bhoga, set a little to his right so the steam rises BESIDE him and never
  // crosses his face — the ribbon must clear the deity, always.
  const PX = 700, PY = 1296;
  c.save(); c.globalAlpha = ap;
  c.fillStyle = '#2e2410'; c.beginPath(); c.ellipse(PX, PY + 8, 92, 24, 0, 0, 7); c.fill();
  c.fillStyle = '#8a6a22'; c.beginPath(); c.ellipse(PX, PY, 88, 22, 0, 0, 7); c.fill();
  c.fillStyle = '#e0bc62'; c.beginPath(); c.ellipse(PX, PY - 6, 70, 16, 0, 0, 7); c.fill();
  c.fillStyle = '#f2ddA0'.replace('A','a'); c.beginPath(); c.ellipse(PX - 14, PY - 10, 30, 7, 0, 0, 7); c.fill();
  c.restore();
  // the ribbon is routed deliberately OUTSIDE his silhouette: his arms reach x=868 at this
  // scale, so the steam climbs the gap between his arm and the arch and never touches him.
  const spine = [];
  for (let i = 0; i < 64; i++) {
    const u = i / 63;
    const bx = PX + 230 * ss(clamp(u * 1.5)) - 14 * Math.sin(u * 4.2 + t * .9) * (1 - u);
    const by = PY - 18 - u * 920;
    spine.push([bx + Math.sin(u * 5.6 + t * 1.1) * 26 * u, by]);
  }
  ribbon(c, spine, { a: ap * .85, w: 22, t, strands: 6 });
  caption(c, ['From today — for Mahaprabhu.'], 'night', ss(seg(t, .35, 1.05)));
}

const BEAT = [[0, b1]];
window.render = t => {
  ctx.setTransform(1,0,0,1,0,0); ctx.globalAlpha = 1; ctx.filter = 'none';
  ctx.fillStyle = '#040302'; ctx.fillRect(0, 0, W, H);
  let f = BEAT[0][1]; for (const [a, fn] of BEAT) if (t >= a) f = fn;
  try { f(ctx, t); } catch (e) { console.error('R ' + e.stack); throw e; }
  grain(ctx, t, .035);
};
// await the faces before READY, or the first frames render in a fallback serif
(async () => {
  for (const f of ['italic 500 46px "CormorantG"', '500 46px "CormorantG"'])
    await document.fonts.load(f, 'Dhanu');
  window.render(0); window.READY = true;
})();
