// ── the first ten seconds, as ONE SHOT. A camera path through the world in world.js: it starts
// close on her at the hearth, pulls back and tracks right out of the sanctum door with her, follows
// her up the road, then tilts up off the road into the sky where the month is counted in moons.
// Nothing cuts. The material changes by degree while the camera is moving.
import { W, H, clamp, lerp, hh, rnd, grain } from './common.js';
import { initPatta } from './patta.js';
import { drawWorld, matAt, nightAt } from './world.js';

const cv = document.getElementById('c'); cv.width = W; cv.height = H;
const ctx = cv.getContext('2d');

// ── the camera. Keys are [t, x, y, zoom]; a Catmull-Rom spline through them, so the move never
// stops, never snaps and never eases into a halt at a key. That continuity IS the one shot.
const KEY = [
  [  -1.0,   412,   646, 1.00],
  [   0.0,   420,   648, 0.995],
  [  2.20,   480,   662, 0.975],
  [  3.40,   740,   690, 0.935],
  [  4.60,  1290,   738, 0.855],
  [  6.20,  1960,   748, 0.715],
  [  7.80,  2520,   696, 0.645],
  [  9.10,  2620,   250, 0.640],
  [ 10.60,  2700,  -360, 0.660],
  [ 12.00,  2760,  -670, 0.680],
];
const cr = (p0, p1, p2, p3, u) => {
  const u2 = u * u, u3 = u2 * u;
  return .5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u2 + (-p0 + 3 * p1 - 3 * p2 + p3) * u3);
};
function camAt(t) {
  let i = 1; while (i < KEY.length - 3 && t > KEY[i + 1][0]) i++;
  const a = KEY[i - 1], b = KEY[i], c2 = KEY[i + 1], d = KEY[i + 2];
  const u = clamp((t - b[0]) / (c2[0] - b[0]));
  return { x: cr(a[1], b[1], c2[1], d[1], u), y: cr(a[2], b[2], c2[2], d[2], u), k: cr(a[3], b[3], c2[3], d[3], u) };
}

// ── the three lines that fall inside these ten seconds
const LINES = [
  [0.00, 3.42, ['From today, Ma Lakshmi will not cook', 'for *Mahaprabhu*.']],
  [3.99, 7.97, ['She is going to her *father\u2019s house* —', 'for a whole month.']],
  [8.63, 10.81, ['From *Dhanu* Sankranti to *Makar* Sankranti.']],
];
const ss = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const sg = (t, a, b) => clamp((t - a) / (b - a));
function capLine(c, ln, y) {
  const parts = ln.split('*');
  const fnt = j => j % 2 ? 'italic 600 56px "CormorantG"' : '600 50px "CormorantG"';
  c.letterSpacing = '0.4px';
  const ws = parts.map((p, j) => { c.font = fnt(j); return c.measureText(p).width; });
  let x = W / 2 - ws.reduce((m, n) => m + n, 0) / 2;
  parts.forEach((p, j) => { if (!p) return;
    c.font = fnt(j); c.fillStyle = j % 2 ? '#f0c672' : '#f6ecdc';
    c.shadowColor = 'rgba(8,3,2,.80)'; c.shadowBlur = 12; c.shadowOffsetY = 1.5; c.fillText(p, x, y);
    c.shadowBlur = 2; c.shadowOffsetY = 0; c.fillText(p, x, y); x += ws[j]; });
}
function captions(c, t) {
  for (const [a, b, lines] of LINES) {
    const k = ss(sg(t, a - .04, a + .32)) * (1 - ss(sg(t, b - .26, b + .06))); if (k <= 0) continue;
    c.save(); c.globalAlpha = k; c.textAlign = 'left'; c.textBaseline = 'alphabetic';
    const gd = c.createLinearGradient(0, 1312, 0, 1600);
    gd.addColorStop(0, 'rgba(20,11,5,0)'); gd.addColorStop(1, 'rgba(20,11,5,.34)');
    c.fillStyle = gd; c.fillRect(0, 1312, W, 290);
    const dy = (1 - ss(sg(t, a - .04, a + .6))) * 9;
    lines.forEach((ln, i) => capLine(c, ln, (lines.length === 1 ? 1470 : (i ? 1470 : 1408)) + dy));
    c.restore();
  }
}

// the paper tooth, which comes up as the pigment thins out
let TOOTH = null;
function toothCv() {
  if (TOOTH) return TOOTH;
  TOOTH = document.createElement('canvas'); TOOTH.width = W; TOOTH.height = H;
  const x = TOOTH.getContext('2d'); const r = rnd(31);
  for (let i = 0; i < 9000; i++) {
    x.globalAlpha = .025 + r() * .05; x.fillStyle = r() > .5 ? '#000' : '#fff';
    x.fillRect(r() * W, r() * H, 1 + r() * 2.4, 1 + r() * 2.4);
  }
  return TOOTH;
}

const img = src => new Promise(r => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = src; });
(async () => {
  try { await document.fonts.load('600 50px "CormorantG"'); await document.fonts.ready; } catch (e) {}
  initPatta(await img('assets/patta.png'));
  window.render = t => {
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.filter = 'none';
    ctx.globalCompositeOperation = 'source-over';
    ctx.fillStyle = '#0a0503'; ctx.fillRect(0, 0, W, H);
    try {
      const cam = camAt(t);
      ctx.save();
      ctx.translate(W / 2, H / 2); ctx.scale(cam.k, cam.k); ctx.translate(-cam.x, -cam.y);
      drawWorld(ctx, t, cam);
      ctx.restore();
      // the surface: paper comes up as the paint thins, and the night takes both back down
      const mat = matAt(cam), night = nightAt(cam);
      ctx.save(); ctx.globalAlpha = mat * (1 - night) * .85; ctx.drawImage(toothCv(), 0, 0); ctx.restore();
      // a warm vignette inside, a cool one outside
      const vg = ctx.createRadialGradient(W / 2, H * .46, H * .2, W / 2, H * .46, H * .8);
      const vc = night > .5 ? '2,6,20' : (mat > .5 ? '70,52,28' : '28,12,4');
      vg.addColorStop(0, `rgba(${vc},0)`); vg.addColorStop(1, `rgba(${vc},${lerp(.42, .52, night)})`);
      ctx.save(); ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H); ctx.restore();
      grain(ctx, t, .045);
      captions(ctx, t);
    } catch (e) { console.error('FILM10 ' + e.stack); throw e; }
  };
  window.DUR = 10.9;
  window.READY = true;
})();
