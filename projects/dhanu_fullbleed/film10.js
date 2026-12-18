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
  [   -1.00,   398,  1016, 1.068],
  [     0.00,   399,  1012, 1.060],
  [     2.00,  406,  1002, 1.022],
  [     3.40,  414,   994, 0.992],
  [     4.88,  430,   986, 0.962],
  [     5.60,   610,  984, 0.950],
  [     6.30,   900,  980, 0.918],
  [     7.00,  1240,  972, 0.880],
  [     7.70,  1620,  966, 0.840],
  [     8.40,  2020,  960, 0.790],
  [     9.10,  2390,  800, 0.740],
  [     9.80,  2760,  560, 0.700],
  [   10.60,  3140,  340, 0.672],
  // She goes on over the crest, smaller, and walks out of the top of the frame. The camera lets
  // her go, holds on the empty road — that hold is the question — and comes down with whoever
  // rises over the same crest coming the other way.
  [   11.30,  3400,  330, 0.700],
  [   12.30,  3520,  400, 0.780],
  [   13.40,  3480,  500, 0.850],
  [   14.60,  3420,  610, 0.930],
  [   15.80,  3360,  710, 1.000],
  [   16.80,  3330,  790, 1.060],   // ମା ଯଶୋଦା on the road, with her pot of butter
  // the camera turns off her to where she has come from, and the valley opens below
  [   17.30,  3450,  900, 0.955],
  [   17.85,  3760, 1010, 0.850],
  [   18.45,  4080, 1066, 0.775],
  [   18.80,  4200, 1072, 0.768],   // ବୋହୂ ବାପଘର ଗଲେ — her door, and she goes
  [   19.85,  4530, 1072, 0.800],
  [   20.90,  5000, 1066, 0.862],   // ପୁଅ ପୁଣି ମାଙ୍କ ହାତରନ୍ଧା ଖାଏ — the next door
  [   21.95,  5160, 1056, 0.940],
  [   23.90,  5250, 1042, 1.030],
  [   26.60,  5286, 1022, 1.106],
  // ସେଥିପାଇଁ ଏ ମାସ ସାରା — the camera lifts off her doorway and climbs back out of the valley.
  // The month runs across the sky above it, and the first light comes up behind the crest.
  [   27.60,  5302,  858, 1.032],
  [   28.59,  5208,  560, 0.930],
  [   29.54,  4900,   60, 0.840],
  [   30.33,  4400, -240, 0.790],
  [   31.01,  3860, -360, 0.754],   // ପ୍ରତିଦିନ ଭୋରରୁ · କୁଆ ରାବିବା ଆଗରୁ
  [   31.75,  3200, -200, 0.726],
  // ମହାପ୍ରଭୁଙ୍କୁ ଲାଗେ — back down the same road, past the deul, in by the same opening
  [   32.58,  2480,  380, 0.740],
  [   33.71,  1620,  860, 0.800],
  [   34.70,  1100, 1016, 0.852],
  [   35.30,   952, 1052, 0.902],   // ନାଁ ତାର?
  [   36.00,   866, 1064, 0.956],
  [   36.70,   802, 1068, 1.008],   // ପହିଲି ଭୋଗ — the lamp goes up
  [   37.40,   742, 1094, 1.048],   // ஘ିଅ ଖେଚୁଡ଼ି
  [   38.50,   770, 1116, 1.086],
  [   39.40,   806, 1138, 1.112],   // ଗରମ ପିଠା
  [   40.40,   848, 1130, 1.120],   // ଆଉ ଧନୁ ମୁଆଁ
  // ମକର ସଂକ୍ରାନ୍ତିରେ ମା ଲକ୍ଷ୍ମୀ ଫେରିବେ — the camera turns to the opening as she comes in by it
  [   41.60,  1030, 1100, 0.930],
  [   42.80,  1036, 1074, 0.902],
  // and the last image keeps pushing in gently, so it never sits still
  [   44.00,  1040, 1042, 0.918],
  [   45.60,  1043, 1010, 0.944],
  [   47.20,  1046,  980, 0.970],
  [   48.60,  1048,  956, 0.992],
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
  // from here every card is one phrase of the voiceover, on its own words. See VO_DHANU_WORDMAP.md
  [11.51, 12.08, ['Then\u2026']],
  [12.17, 13.95, ['Who will *cook*?']],
  [14.52, 15.46, ['Tradition says \u2014']],
  [15.64, 16.66, ['*Ma Yashoda*.']],
  [17.07, 18.24, ['Just as in our own homes \u2014']],
  [18.59, 19.94, ['when the *bride* goes to her', 'father\u2019s house,']],
  [20.16, 21.96, ['the son eats his *mother\u2019s*', 'cooking again.']],
  [22.80, 23.98, ['And a mother is always a mother.']],
  [24.23, 27.00, ['Before the son ever feels *hunger* \u2014']],
  [27.42, 29.12, ['so, all this month,']],
  [29.35, 30.70, ['every day from *dawn*,']],
  [30.91, 32.16, ['before the crow calls \u2014']],
  [32.36, 34.80, ['a special *bhoga* is offered', 'to Mahaprabhu.']],
  [35.10, 35.88, ['Its name?']],
  [37.26, 38.98, ['Ghee *khechudi*,']],
  [39.13, 40.06, ['hot *pitha*,']],
  [40.23, 41.22, ['and *Dhanu Muan*.']],
  [41.51, 43.78, ['On *Makar Sankranti*,', 'Ma Lakshmi returns.']],
  [44.13, 44.92, ['Until then \u2014']],
  [45.25, 46.40, ['the Lord of the Universe']],
  [46.70, 48.14, ['is only his *mother\u2019s son*.']],
];
// ପହିଲି ଭୋଗ. The name of the thing, set once, in Odia, as a title and not as a subtitle —
// the one frame of the film worth screenshotting. Noto Sans Oriya 600, because Serif Oriya
// 1.051 mis-renders the conjunct.
const NAME = [36.06, 37.20, '\u0b2a\u0b39\u0b3f\u0b32\u0b3f \u0b2d\u0b4b\u0b17', 'Pahili Bhoga'];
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
    gd.addColorStop(0, 'rgba(20,11,5,0)'); gd.addColorStop(.42, 'rgba(20,11,5,.36)'); gd.addColorStop(1, 'rgba(20,11,5,.58)');
    c.fillStyle = gd; c.fillRect(0, 1300, W, 620);   // all the way down: a wash that ends mid-frame leaves a seam
    lines.forEach((ln, i) => capLine(c, ln, lines.length === 1 ? 1470 : (i ? 1470 : 1408)));
    c.restore();
  }
  {
    const [a, b, od, en] = NAME;
    const k = ss(sg(t, a - .04, a + .34)) * (1 - ss(sg(t, b - .30, b + .06)));
    if (k > 0) {
      c.save(); c.globalAlpha = k; c.textAlign = 'center'; c.textBaseline = 'alphabetic';
      const gd = c.createLinearGradient(0, 1300, 0, 1920);
      gd.addColorStop(0, 'rgba(20,11,5,0)'); gd.addColorStop(.42, 'rgba(20,11,5,.40)');
      gd.addColorStop(1, 'rgba(20,11,5,.62)');
      c.fillStyle = gd; c.fillRect(0, 1300, W, 620);
      const put = (txt, font, sp, col, y, blur) => {
        c.letterSpacing = sp; c.font = font; c.fillStyle = col;
        c.shadowColor = 'rgba(8,3,2,.85)'; c.shadowBlur = blur; c.shadowOffsetY = 1.8;
        c.fillText(txt, W / 2, y);
        c.shadowBlur = 2; c.shadowOffsetY = 0; c.fillText(txt, W / 2, y);
      };
      put(od, '600 70px "Odia"', '6px', '#f0c672', 1396, 15);
      // a hairline between the name and its reading — a title plate, not a subtitle
      c.shadowBlur = 0; c.shadowOffsetY = 0;
      const rg = c.createLinearGradient(W / 2 - 150, 0, W / 2 + 150, 0);
      rg.addColorStop(0, 'rgba(240,198,114,0)'); rg.addColorStop(.5, 'rgba(240,198,114,.42)');
      rg.addColorStop(1, 'rgba(240,198,114,0)');
      c.fillStyle = rg; c.fillRect(W / 2 - 150, 1428, 300, 1.2);
      put(en, 'italic 600 34px "CormorantG"', '4.2px', 'rgba(246,236,220,.80)', 1470, 10);
      c.restore();
    }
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
  try { await document.fonts.load('600 50px "CormorantG"');
        await document.fonts.load('italic 600 56px "CormorantG"');
        await document.fonts.load('600 74px "Odia"');
        await document.fonts.ready; } catch (e) {}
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
  window.DUR = 48.2;
  window.READY = true;
})();
