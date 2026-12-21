// Dhanu Yatra — the opening as ONE continuous camera (0–17.4 s): durbar → seal → coin → treasury → crane up to Kansa
// → the feather → up into the dark → tilt down onto the ikat pallu → eleven lamps → Bargarh becomes Mathura.
import { W, H, clamp, lerp, mk, lg, rg, glow, shape, grain, vig, txt, feather, caption } from './kit.js';
import { durbar, coin, kansaBrass } from './frames.js';
import { F4 as cloth } from './frames2.js';

const ss = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const sp = (t, a, b) => ss((t - a) / (b - a));
const eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };

const CAPS = [
  [0.05, 3.34, ['A minister said *Jay Jagannath* —', 'and was fined for it.']],
  [3.80, 5.53, ['*Seventy lakh* gold mohurs!']],
  [5.92, 7.95, ['The fine was set by *Maharaja Kansa* —']],
  [8.37, 12.27, ['in his court, the name of *Krishna*', 'may not be spoken.']],
  [12.69, 14.25, ['At Bargarh’s *Dhanu Yatra*,']],
  [14.56, 17.36, ['for eleven days the whole town', 'becomes *Mathura*.']],
];
function caps(c, t) {
  for (const [a, b, l] of CAPS) { const k = ss((t - a + .04) / .36) * (1 - ss((t - b + .26) / .32)); if (k <= 0) continue;
    c.save(); c.globalAlpha = k; caption(c, l); c.restore(); }
}
const view = (c, cx, cy, k) => { c.translate(W / 2, H / 2); c.scale(k, k); c.translate(-cx, -cy); };

// ── A · 0–3.92 · the durbar; the seal comes down on "jorimana"; the camera dives into the imprint; a gold coin drops over it
function segA(c, t) {
  const push = 1 + .08 * ss(t / 3), u = clamp((t - 3.0) / .92);
  const k = push * Math.exp(Math.log(7) * u * u), cx = lerp(540, 888, ss(u * 1.4)), cy = lerp(960, 1164, ss(u * 1.4));
  const sealY = t < 2.30 ? -100 : t < 2.50 ? lerp(-100, 74, Math.pow((t - 2.30) / .2, 2)) : t < 2.75 ? 74 : lerp(74, -180, sp(t, 2.75, 3.15));
  const D = mk(), d = D.getContext('2d'); durbar(d, false, { sealY, imprint: t > 2.50 });
  c.save(); view(c, cx, cy, k); c.drawImage(D, 0, 0); c.restore();
  if (t > 3.40) { const v = clamp((t - 3.40) / .52); coin(c, 540, lerp(-520, 960, v * v), lerp(240, 1260, v * v), 1, 1); }
}

// ── B/C/D · the treasury and the king — one tall world: coins at the bottom, Kansa 1700 px above them
const DK = -1700;
function towers(c, t) {
  for (let i = 0; i < 7; i++) { const x = 110 + i * 143, base = 1330 - (i % 2) * 26, n = 14 + Math.round(Math.sin(i * 1.7) * 4 + i * .6);
    const m = Math.floor(n * clamp((t - 4.10 - i * .07) / 1.25)); for (let j = 0; j < m; j++) coin(c, x + Math.sin(i * 9 + j * 3) * 2.5, base - j * 13, 60, .3, i * 10 + j);
    if (m < n && m >= 0 && t > 4.10) { const f = ((t - 4.10 - i * .07) / 1.25 * n) % 1; coin(c, x, lerp(base - m * 13 - 260, base - m * 13, f * f), 60, .3, 99); } }
}
function rain(c, t) {
  const R = [[300, 4.10, 92, .62], [720, 4.30, 120, .85], [520, 4.55, 78, .4], [880, 4.75, 70, .55], [170, 4.95, 60, .25], [640, 5.20, 84, .5], [380, 5.45, 66, .7]];
  for (const [x, s0, r, tl] of R) { const u = (t - s0) / 1.7; if (u < 0 || u > 1) continue; coin(c, x, lerp(-140, 1420, u * u), r, tl, x); }
}
function counter(c, t) {
  const u = sp(t, 4.58, 5.30); if (u <= 0) return;
  c.save(); c.beginPath(); c.rect(540 - 330, 250, 660 * u, 240); c.clip();
  txt(c, '୭୦,୦୦,୦୦୦', 540, 380, '600 118px "Odia"', '#f0c672', { sp: '4px', blur: 24, sh: 'rgba(255,170,60,.45)' });
  txt(c, 'ସୁନା ମୋହର', 540, 452, '600 46px "Odia"', 'rgba(240,226,200,.82)', { sp: '6px' }); c.restore();
}
function spears(c, t) {
  const u = sp(t, 11.80, 12.12); if (u <= 0) return; c.lineCap = 'round';
  for (const [x0, y0, x1, y1, sd] of [[1120, 1330, 650, 620, 1], [640, 1330, 1110, 640, -1]]) {
    const a = Math.atan2(y1 - y0, x1 - x0) + sd * (1 - u) * 1.1, L = Math.hypot(x1 - x0, y1 - y0), ex = x0 + Math.cos(a) * L, ey = y0 + Math.sin(a) * L;
    c.strokeStyle = '#3a2412'; c.lineWidth = 12; c.beginPath(); c.moveTo(x0, y0 + DK); c.lineTo(ex, ey + DK); c.stroke();
    c.save(); c.translate(ex, ey + DK); c.rotate(a); shape(c, k => { k.moveTo(0, -16); k.lineTo(90, 0); k.lineTo(0, 16); k.closePath(); }, lg(c, 0, -16, 0, 16, [[0, '#f4f1ea'], [1, '#77746e']])); c.restore(); }
}
function segBCD(c, t) {
  c.fillStyle = rg(c, 540, 900, 60, 1200, [[0, '#24100b'], [1, '#070302']]); c.fillRect(0, 0, W, H);
  // camera: pull back from the coin (3.92–5.2), crane up to the king (5.7–7.5), hold and lean in, then rise with the feather into the dark
  const e = eio((t - 3.92) / 1.3), k0 = 1260 / 120;
  let cx = lerp(540, 540, e), cy = lerp(700, 900, e), k = Math.pow(k0, 1 - e);
  cy = lerp(cy, 960 + DK, eio((t - 5.7) / 1.8)); k *= 1 + .05 * sp(t, 7.5, 12.3);
  cy = lerp(cy, 960 + DK - 1700, eio((t - 12.35) / 1.5));
  c.save(); view(c, cx, cy, k);
  glow(c, 180, 420 + DK, 700, '255,160,70', .16);
  kansaBrass(c, 470, 640 + DK, 1.08);
  c.fillStyle = lg(c, 0, DK + 1250, 0, DK + 1560, [[0, 'rgba(14,6,4,0)'], [1, 'rgba(14,6,4,1)']]); c.fillRect(-2000, DK + 1250, 5000, 1900);
  if (t < 9) { rain(c, t); towers(c, t); counter(c, t);
    // the coin the camera came out of, still turning to rest
    coin(c, 540, 700, 120, lerp(1, .85, e), 1); }
  spears(c, t);
  c.restore();
}

// the feather — Krishna, whose name may not be said: in from the right on "Krishnanka", away up on "mana", down onto the cloth
function featherAt(c, t, k, cy) {
  if (t < 10.05) return;
  // screen positions over time (it shares the king's frame until it rises)
  const P = [[10.05, 1260, 1240, .32, .95], [11.0, 880, 1120, .32, .95], [12.2, 870, 1110, .30, .95], [13.4, 600, 720, -.2, .8], [14.6, 880, 1190, -.7, .6], [99, 880, 1190, -.7, .6]];
  let i = 0; while (t > P[i + 1][0]) i++;
  const [t0, x0, y0, r0, s0] = P[i], [t1, x1, y1, r1, s1] = P[i + 1], u = eio((t - t0) / (t1 - t0)), bob = Math.sin(t * 2.1) * 6;
  feather(c, lerp(x0, x1, u), lerp(y0, y1, u) + bob, lerp(s0, s1, u), lerp(r0, r1, u) + Math.sin(t * 1.3) * .04, { seed: 7 });
}

// ── E · 13.3– · the camera tips down onto the pallu: the cloth comes up as a plane from below and lies flat
let CLOTH = null, CKEY = '';
function clothAt(t) {
  const lamps = Math.floor(11 * clamp((t - 14.56) / 1.0) + .0001), nm = sp(t, 16.05, 17.05), key = lamps + ':' + nm.toFixed(3);
  if (key !== CKEY) { CLOTH = mk(); cloth(CLOTH.getContext('2d'), { lamps, name: nm }); CKEY = key; }
  return CLOTH;
}
function plane(c, src, pitch, cyS) {
  const D = 1700, s = Math.sin(pitch), co = Math.cos(pitch);
  for (let v = 0; v < H; v += 3) { const z = (v - H / 2), q = 1 / (1 + z * s / D), y = cyS + z * co * q, h = 3 * co * q + 1, w = W * q;
    if (y + h < 0 || y > H) continue; c.drawImage(src, 0, v, W, 3, (W - w) / 2, y, w, h); }
}

const cv = document.getElementById('c'); cv.width = W; cv.height = H; const c = cv.getContext('2d');
(async () => {
  for (const f of ['600 50px "CormorantG"', 'italic 600 56px "CormorantG"', '600 74px "Odia"', '600 120px "Odia"']) await document.fonts.load(f);
  window.render = t => {
    c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.filter = 'none'; c.globalCompositeOperation = 'source-over';
    c.fillStyle = '#000'; c.fillRect(0, 0, W, H);
    try {
      if (t < 3.92) segA(c, t);
      else {
        segBCD(c, t);
        if (t > 13.25) { const u = eio((t - 13.25) / 1.35); plane(c, clothAt(t), lerp(1.35, 0, u), lerp(2500, 960, u)); }
        featherAt(c, t);
      }
      vig(c, .35); grain(c, .045); caps(c, t);
    } catch (e) { console.error('ANIM ' + e.stack); throw e; }
  };
  window.DUR = 17.4; window.READY = true;
})();
