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
  // Nothing travels sideways until she does. The fire going out carries the opening; the camera
  // only leaves the room when she leaves it.
  [  -1.0,   398,  1016, 1.068],
  [   0.0,   399,  1012, 1.060],
  [   2.00,  406,  1002, 1.022],
  [   3.40,  414,   994, 0.992],
  [   4.88,  430,   986, 0.962],
  [   5.60,   610,  984, 0.950],
  [   6.30,   900,  980, 0.918],
  [   7.00,  1240,  972, 0.880],
  [   7.70,  1620,  966, 0.840],
  [   8.40,  2020,  960, 0.790],
  [   9.10,  2390,  800, 0.740],
  [   9.80,  2760,  560, 0.700],
  [  10.60,  3140,  340, 0.672],
  // the top of the rise: the moons are at their fullest, and then the camera crests behind her
  [  11.00,  3290,  300, 0.668],
  // down the far face to the sanctum door — the question arrives as we go in. The fall is spread
  // over a second and a half: a dive this steep taken quickly reads as a lurch, not as a crest.
  [  11.70,  3620,  560, 0.716],
  [  12.40,  3990,  830, 0.786],
  [  13.10,  4360,  890, 0.832],
  [  13.60,  4620,  900, 0.852],   // the plate nobody has filled, centred on "ରାନ୍ଧିବେ"
  [  14.40,  4900,  900, 0.856],
  [  15.70,  5250,  900, 0.852],   // the lamp finds Ma Yashoda as the voice names her
  [  16.80,  5700,  900, 0.842],
  [  17.60,  6120,  900, 0.822],   // out through the courtyard gate: "our own homes"
  [  18.70,  6640,  900, 0.802],
  [  20.20,  7100,  900, 0.792],   // the lane the bride goes up
  [  21.60,  7560,  900, 0.790],
  [  22.90,  8020,  900, 0.800],   // the far doorway comes in on "then the son"
  [  24.30,  8420,  900, 0.830],   // the mother's hand on the ladle
  [  25.60,  8570,  900, 0.880],   // and the shot settles in on the one doorway
  [  27.00,  8680,  900, 0.930],
  [  28.40,  8770,  900, 0.960],
];
// A monotone cubic (Fritsch-Carlson) through the keys, on real time. The old spline normalised
// each segment separately, so the camera's speed jumped at every key and the move read as a lag.
// This one is C1 across the whole path: the speed never steps and never falls to zero.
function pchip(xs, ys) {
  const n = xs.length, h = [], d = [], m = new Array(n);
  for (let i = 0; i < n - 1; i++) { h[i] = xs[i + 1] - xs[i]; d[i] = (ys[i + 1] - ys[i]) / h[i]; }
  m[0] = d[0]; m[n - 1] = d[n - 2];
  for (let i = 1; i < n - 1; i++) {
    if (d[i - 1] * d[i] <= 0) m[i] = 0;
    else { const w1 = 2 * h[i] + h[i - 1], w2 = h[i] + 2 * h[i - 1]; m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i]); }
  }
  return t => {
    let i = 0; while (i < n - 2 && t > xs[i + 1]) i++;
    const hh = h[i], a = (t - xs[i]) / hh, a2 = a * a, a3 = a2 * a;
    return (2 * a3 - 3 * a2 + 1) * ys[i] + (a3 - 2 * a2 + a) * hh * m[i]
         + (-2 * a3 + 3 * a2) * ys[i + 1] + (a3 - a2) * hh * m[i + 1];
  };
}
const TT = KEY.map(k => k[0]);
const CX = pchip(TT, KEY.map(k => k[1])), CY = pchip(TT, KEY.map(k => k[2])), CK = pchip(TT, KEY.map(k => k[3]));
function camAt(t) { const u = clamp(t, TT[0], TT[TT.length - 1]); return { x: CX(u), y: CY(u), k: CK(u) }; }
export { pchip };

// ── the three lines that fall inside these ten seconds
// One thought per card, each one landing on the words that carry it, each one gone before the
// next arrives. Nothing is held on screen after the voice has left it.
const LINES = [
  [0.10,  3.68, ['From today, Ma Lakshmi will not cook', 'for *Mahaprabhu*.']],
  [4.58,  6.46, ['She is going to her *father\u2019s house*.']],
  [6.70,  8.14, ['For a whole month.']],
  [8.56, 10.88, ['From *Dhanu* Sankranti to *Makar* Sankranti.']],
  [11.60, 13.95, ['Then who will cook for *Mahaprabhu*?']],
  [14.55, 15.48, ['Tradition says \u2014']],
  [15.64, 16.72, ['*Ma Yashoda*.']],
  [17.10, 18.42, ['Just as in our own homes \u2014']],
  [18.59, 21.95, ['when the *bride* goes to her', 'father\u2019s house,']],
  [22.85, 24.10, ['then the son']],
  [24.23, 27.10, ['eats his *mother\u2019s* cooking again.']],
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
    const gd = c.createLinearGradient(0, 1300, 0, 1920);
    gd.addColorStop(0, 'rgba(20,11,5,0)'); gd.addColorStop(1, 'rgba(20,11,5,.34)');
    c.fillStyle = gd; c.fillRect(0, 1300, W, 620);   // all the way down: a wash that ends mid-frame leaves a seam
    lines.forEach((ln, i) => capLine(c, ln, lines.length === 1 ? 1470 : (i ? 1470 : 1408)));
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
      const mat = matAt(cam), night = nightAt(t);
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
  window.DUR = 27.4;
  window.READY = true;
})();
