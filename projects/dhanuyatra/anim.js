// Dhanu Yatra — the opening as ONE continuous camera, 0–21.6 s (v2; v1 kept in anim_v1.js).
// He says ଜୟ ଜଗନ୍ନାଥ → the words leave his lips → they fall to the scroll → the seal stamps them ଜୋରିମାନା → dive into the stamp →
// a gold mohur drops over it → the treasury → crane up to a clay mould → molten brass casts Kansa → his court, his eyes →
// the feather writes କୃଷ୍ଣ → the spears cut the name → the feather escapes → tilt onto the ikat pallu → ଧନୁଯାତ୍ରା, 11 lamps,
// ବରଗଡ଼ rewoven ମଥୁରା → pan down the same cloth → Jira dyed Yamuna → cattle walk in, Gopapura.
import { W, H, clamp, lerp, RND, mk, lg, rg, glow, shape, grain, vig, txt, feather, caption } from './kit.js';
import { durbar, coin, kansaBrass } from './frames.js';
import { F4 as clothA, F5 as clothB } from './frames2.js';
import { back, CAPS2 } from './back.js';

const ss = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const sp = (t, a, b) => ss((t - a) / (b - a));
const eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };

const CAPS = [
  [0.05, 3.34, ['A minister said *Jay Jagannath* —', 'and was fined for it.']],
  [3.80, 5.53, ['*Seventy lakh* gold mohurs!']],
  [5.92, 7.95, ['The fine was set by *Maharaja Kansa* —']],
  [8.37, 12.27, ['in his court, the name of *Krishna*', 'may not be spoken.']],
  [13.50, 14.45, ['At Bargarh’s *Dhanu Yatra*,']],   // starts after the cloth's own ଧନୁଯାତ୍ରା/ବରଗଡ଼ have risen clear of the caption band
  [14.56, 17.36, ['for eleven days the whole town', 'becomes *Mathura*.']],
  [17.84, 19.28, ['The Jira river becomes the *Yamuna*,']],
  [19.64, 21.38, ['Amapali village becomes *Gopapura*.']],
];
function caps(c, t) {
  for (const [a, b, l] of [...CAPS, ...CAPS2]) { const k = ss((t - a + .04) / .36) * (1 - ss((t - b + .26) / .32)); if (k <= 0) continue;
    c.save(); c.globalAlpha = k; caption(c, l); c.restore(); }
}
const view = (c, cx, cy, k) => { c.translate(W / 2, H / 2); c.scale(k, k); c.translate(-cx, -cy); };

// dust in the torchlight — the court is never still
function motes(c, t, n = 60, seed = 3) {
  const r = RND(seed); c.save(); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) { const x0 = r() * W, y0 = r() * 1300, v = 8 + r() * 14, ph = r() * 6;
    const x = x0 + Math.sin(t * .6 + ph) * 30, y = ((y0 - t * v) % 1300 + 1300) % 1300;
    c.fillStyle = `rgba(255,214,150,${.10 + r() * .22})`; c.beginPath(); c.arc(x, y, 1 + r() * 1.6, 0, 7); c.fill(); }
  c.restore();
}

// ── A · 0–3.92 · the court
function words(d, t) {
  if (t < 0.05 || t > 2.52) return;
  const rev = sp(t, 0.05, 0.95);                                   // the words leave his lips as he says them
  let x, y, s, flat = 1, rot = 0;
  if (t < 1.85) { const u = eio((t - 0.05) / 1.6); x = lerp(372, 560, u); y = lerp(452, 520, u) + Math.sin(t * 2.4) * 6; s = lerp(.55, 1, u); }
  else { const u = clamp((t - 1.85) / .5), e = u * u; x = lerp(560, 888, e); y = lerp(520, 1164, e) - Math.sin(u * Math.PI) * 60; s = lerp(1, .62, e); flat = lerp(1, .5, e); rot = Math.sin(u * Math.PI) * .25; }
  d.save(); d.translate(x, y); d.rotate(rot); d.scale(s, s * flat);
  d.font = '600 64px "Odia"'; const w = d.measureText('ଜୟ ଜଗନ୍ନାଥ').width;
  d.beginPath(); d.rect(-w / 2 - 10, -80, (w + 20) * rev, 120); d.clip();
  d.shadowColor = 'rgba(255,190,90,.8)'; d.shadowBlur = 22; d.fillStyle = '#f6d58a'; d.textAlign = 'center'; d.fillText('ଜୟ ଜଗନ୍ନାଥ', 0, 20);
  d.restore();
}
function segA(c, t) {
  const push = 1 + .08 * ss(t / 3), u = clamp((t - 3.0) / .92);
  const k = push * Math.exp(Math.log(7) * u * u), cx = lerp(540, 888, ss(u * 1.4)), cy = lerp(960, 1164, ss(u * 1.4));
  const sealY = t < 2.30 ? -100 : t < 2.50 ? lerp(-100, 74, Math.pow((t - 2.30) / .2, 2)) : t < 2.75 ? 74 : lerp(74, -180, sp(t, 2.75, 3.15));
  const eyes = sp(t, .35, .8) * (1 - sp(t, 2.9, 3.4)) * (.75 + .25 * Math.sin(t * 9));
  const D = mk(), d = D.getContext('2d'); durbar(d, false, { sealY, imprint: t > 2.50, t, eyes });
  words(d, t);
  if (t > 2.48 && t < 3.0) { const p = sp(t, 2.48, 2.9); d.save(); d.globalCompositeOperation = 'lighter'; const r = RND(5);
    for (let i = 0; i < 26; i++) { const a = r() * Math.PI, v = 60 + r() * 160; d.fillStyle = `rgba(255,${150 + r() * 80},70,${(1 - p) * .9})`;
      d.beginPath(); d.arc(888 + Math.cos(a) * v * p * 1.6, 1160 - Math.sin(a) * v * p + 200 * p * p, 2.4, 0, 7); d.fill(); } d.restore(); }
  motes(d, t);
  c.save(); view(c, cx, cy, k); c.drawImage(D, 0, 0); c.restore();
  if (t > 3.40) { const v = clamp((t - 3.40) / .52); coin(c, 540, lerp(-520, 960, v * v), lerp(240, 1260, v * v), 1, 1); }
}

// ── B · the treasury, and above it the court: one tall world, Kansa 1700 px above the coins
const DK = -1700;
function towers(c, t) {
  for (let i = 0; i < 7; i++) { const x = 110 + i * 143, base = 1330 - (i % 2) * 26, n = 14 + Math.round(Math.sin(i * 1.7) * 4 + i * .6);
    const m = Math.floor(n * clamp((t - 4.10 - i * .07) / 1.25)); for (let j = 0; j < m; j++) coin(c, x + Math.sin(i * 9 + j * 3) * 2.5, base - j * 13, 60, .3, i * 10 + j);
    if (m < n && t > 4.10) { const f = ((t - 4.10 - i * .07) / 1.25 * n) % 1; coin(c, x, lerp(base - m * 13 - 260, base - m * 13, f * f), 60, .3, 99); } }
}
function rain(c, t) {
  const R = [[300, 4.10, 92, .62], [720, 4.30, 120, .85], [520, 4.55, 78, .4], [880, 4.75, 70, .55], [170, 4.95, 60, .25], [640, 5.20, 84, .5], [380, 5.45, 66, .7]];
  for (const [x, s0, r, tl] of R) { const u = (t - s0) / 1.7; if (u < 0 || u > 1) continue; coin(c, x, lerp(-140, 1420, u * u), r, tl, x); }
}
function counter(c, t) {
  const u = sp(t, 4.58, 5.30); if (u <= 0) return;
  c.save(); c.beginPath(); c.rect(540 - 330, 250, 660 * u, 240); c.clip();
  txt(c, '୭୦,୦୦,୦୦୦', 540, 380, '600 118px "Odia"', '#f0c672', { sp: '4px', blur: 24, sh: 'rgba(255,170,60,.45)' });
  txt(c, 'ସୁନା ମୋହର', 540, 452, '600 46px "Odia"', 'rgba(20,10,4,.9)', { sp: '6px', blur: 18, sh: 'rgba(10,5,2,1)' });
  txt(c, 'ସୁନା ମୋହର', 540, 452, '600 46px "Odia"', 'rgba(250,236,210,.95)', { sp: '6px' }); c.restore();
}
// Kansa cast before our eyes in Dhokra brass: a clay mould, molten metal rising inside it, cooling to brass
function kansaCast(c, t) {
  const look = sp(t, 10.10, 10.55), K = mk(), k = K.getContext('2d');
  kansaBrass(k, 470, 640, 1.08, { look });
  const fill = lerp(1500, 110, eio((t - 6.25) / 1.25));          // the molten line, in the king's own frame
  const M = mk(), m = M.getContext('2d'); m.drawImage(K, 0, 0); m.globalCompositeOperation = 'source-atop';
  m.fillStyle = '#5a3a26'; m.fillRect(0, 0, W, H); m.fillStyle = 'rgba(30,16,8,.25)'; for (let y = 0; y < H; y += 9) m.fillRect(0, y, W, 2);
  c.save(); c.translate(0, DK); c.drawImage(M, 0, 0);
  if (fill < 1500) { const L = mk(), l = L.getContext('2d'); l.drawImage(K, 0, 0);
    // heat: white-orange at the rising line, still glowing below it, the whole figure cooling after the pour
    const cool = sp(t, 7.5, 9.0); l.globalCompositeOperation = 'source-atop';
    l.fillStyle = lg(l, 0, fill, 0, fill + 420, [[0, 'rgba(255,190,90,.95)'], [.25, `rgba(255,110,30,${.7 * (1 - cool)})`], [1, `rgba(220,70,20,${.25 * (1 - cool)})`]]); l.fillRect(0, fill, W, H);
    c.save(); c.beginPath(); c.rect(0, fill, W, H); c.clip(); c.drawImage(L, 0, 0); c.restore(); }
  // the pour: a bright stream from above into the rising metal, its tail falling in after
  const st = sp(t, 7.35, 7.75); if (t > 6.15 && st < 1) { const top = lerp(-400, fill, st);
    c.fillStyle = lg(c, 450, 0, 490, 0, [[0, 'rgba(255,140,40,.4)'], [.5, 'rgba(255,240,190,1)'], [1, 'rgba(255,140,40,.4)']]); c.fillRect(462, top, 16, Math.max(0, fill - top));
    glow(c, 470, fill, 160, '255,150,60', .55); }
  // the eyes kindle as the metal reaches them, then cool
  const ey = sp(t, 7.25, 7.5) * (1 - sp(t, 8.0, 9.2)); if (ey > 0) for (const sd of [-1, 1]) glow(c, 470 + sd * 76, 634, 60, '255,150,50', .6 * ey);
  c.restore();
}
// the court's spears: upright at either side, then crossed on "mana"
function spears(c, t) {
  const u = sp(t, 11.86, 12.10); c.lineCap = 'round';
  for (const [b0, t0, b1, t1] of [[[1020, 1420], [1020, 330], [1120, 1330], [650, 620]], [[60, 1420], [60, 330], [640, 1330], [1110, 640]]]) {
    const bx = lerp(b0[0], b1[0], u), by = lerp(b0[1], b1[1], u), tx = lerp(t0[0], t1[0], u), ty = lerp(t0[1], t1[1], u);
    c.strokeStyle = '#3a2412'; c.lineWidth = 12; c.beginPath(); c.moveTo(bx, by + DK); c.lineTo(tx, ty + DK); c.stroke();
    const a = Math.atan2(ty - by, tx - bx); c.save(); c.translate(tx, ty + DK); c.rotate(a);
    shape(c, k => { k.moveTo(0, -16); k.lineTo(90, 0); k.lineTo(0, 16); k.closePath(); }, lg(c, 0, -16, 0, 16, [[0, '#f4f1ea'], [1, '#77746e']])); c.restore(); }
}
// the name, written in light by the feather — and cut down by the spears
let PARTS = null;
function nameParts() {
  if (PARTS) return PARTS; const T = mk(600, 200), g = T.getContext('2d'); g.font = '600 120px "Odia"'; g.textAlign = 'center'; g.fillStyle = '#fff'; g.fillText('କୃଷ୍ଣ', 300, 140);
  const d = g.getImageData(0, 0, 600, 200).data, r = RND(17); PARTS = [];
  for (let y = 0; y < 200; y += 5) for (let x = 0; x < 600; x += 5) if (d[(y * 600 + x) * 4 + 3] > 120) PARTS.push([x - 300 + 740, y - 100 + 960, (r() - .5) * 260, -60 - r() * 200]);
  return PARTS;
}
function krishnaName(c, t) {
  if (t < 10.40) return;
  if (t < 12.10) { const rev = sp(t, 10.40, 11.30);
    c.save(); c.beginPath(); c.rect(740 - 190, 960 - 120 + DK, 380 * rev, 200); c.clip();
    txt(c, 'କୃଷ୍ଣ', 740, 1000 + DK, '600 120px "Odia"', '#ffe2a0', { blur: 26, sh: 'rgba(255,200,110,.9)' }); c.restore(); return; }
  const dt = t - 12.10; if (dt > 1.4) return;
  c.save(); c.globalCompositeOperation = 'lighter';
  for (const [x, y, vx, vy] of nameParts()) { const px = x + vx * dt, py = y + vy * dt + 900 * dt * dt; c.fillStyle = 'rgba(255,214,140,.85)'; c.fillRect(px, py + DK, 4, 4); }
  c.restore();
}
function segB(c, t) {
  c.fillStyle = rg(c, 540, 900, 60, 1200, [[0, '#24100b'], [1, '#070302']]); c.fillRect(0, 0, W, H);
  const e = eio((t - 3.92) / 1.3), k0 = 1260 / 120;
  let cx = 540 + 50 * sp(t, 9.8, 12.0) * (1 - sp(t, 12.2, 13.0)), cy = lerp(700, 900, e), k = Math.pow(k0, 1 - e);
  cy = lerp(cy, 960 + DK, eio((t - 5.6) / 1.6));
  k *= 1 - .07 * sp(t, 8.3, 9.6) + .1 * sp(t, 9.8, 12.0);          // a breath back to show his court, then lean in on the name
  cy = lerp(cy, 960 + DK - 1700, eio((t - 12.20) / .85));
  c.save(); view(c, cx, cy, k);
  glow(c, 180, 420 + DK, 700, '255,160,70', .16 + .04 * Math.sin(t * 3));
  kansaCast(c, t);
  c.fillStyle = lg(c, 0, DK + 1250, 0, DK + 1560, [[0, 'rgba(14,6,4,0)'], [1, 'rgba(14,6,4,1)']]); c.fillRect(-2000, DK + 1250, 5000, 1900);
  if (t < 9) { rain(c, t); towers(c, t); coin(c, 540, 700, 120, lerp(1, .85, e), 1); counter(c, t); }
  spears(c, t); krishnaName(c, t);
  c.restore();
  return { cx, cy, k };
}

// the feather: in on "Krishnanka", writing the name, away on "mana", down onto the cloth
function featherAt(c, t, cam) {
  if (t < 10.05) return;
  const toS = (x, y) => [W / 2 + (x - (cam.cx || 540)) * cam.k, H / 2 + (y + DK - cam.cy) * cam.k];
  const P = [[10.05, 1200, 1180, .3, .8], [10.40, 560, 1030, .55, .62], [11.30, 900, 1020, .55, .62], [12.05, 760, 840, .3, .62]];
  let x, y, r, s;
  if (t < 12.05) { let i = 0; while (i < 2 && t > P[i + 1][0]) i++; const [t0, x0, y0, r0, s0] = P[i], [t1, x1, y1, r1, s1] = P[i + 1], u = eio((t - t0) / (t1 - t0));
    [x, y] = toS(lerp(x0, x1, u), lerp(y0, y1, u)); r = lerp(r0, r1, u); s = lerp(s0, s1, u) * cam.k; }
  else { const [x0, y0] = toS(760, 840), u = eio((t - 12.05) / 1.6);
    x = lerp(x0, 880, u) - Math.sin(u * Math.PI) * 260; y = lerp(y0, 1100, u) - Math.sin(u * Math.PI) * 520; r = lerp(.3, -.7, u); s = lerp(.62 * cam.k, .6, u); }
  feather(c, x, y + Math.sin(t * 2.1) * 5, s, r + Math.sin(t * 1.3) * .04, { seed: 7 });
}

// ── C · the pallu: tipped up from below as a plane, then lying flat; the camera pans down the same cloth
function clothA_(t) { const A = mk(); clothA(A.getContext('2d'), { lamps: Math.floor(11 * clamp((t - 14.56) / 1.2) + 1e-4), name: sp(t, 16.05, 17.05), bow: sp(t, 13.70, 14.20), ph: Math.sin(t * .7) * .22 }); return A; }
function clothView(t) { return clothA_(t); }
// the whole pallu is one cloth, two panels tall. The camera drifts in, then pulls back to see the length of it and settles on the lower panel.
function clothCam(c, t) {
  const u = eio((t - 16.9) / 2.2);
  const cy = 960 + 1920 * u, k = (1 + .07 * sp(t, 13.8, 16.9)) * (1 - .5 * Math.sin(Math.PI * u)) * (1 + .05 * sp(t, 19.1, 21.6));
  c.save(); c.translate(540, 960); c.scale(k, k); c.translate(-540, -cy);
  const A = clothA_(t), wide = t > 16.9 && t < 18.9;   // when the camera pulls back, the cloth is seen to run on either side
  c.drawImage(A, 0, 0); if (wide) { c.drawImage(A, -W, 0); c.drawImage(A, W, 0); }
  if (t > 16.9) { const B = mk(); clothB(B.getContext('2d'), { dye: lerp(0, .95, sp(t, 18.55, 19.9)), cows: sp(t, 19.8, 21.0), gopa: sp(t, 20.7, 21.25), ph: Math.sin(t * .7) * .22 });
    c.drawImage(B, 0, H); if (wide) { c.drawImage(B, -W, H); c.drawImage(B, W, H); } }
  feather(c, 880, 1100 + Math.sin(t * 2.1) * 5, .6, -.7 + Math.sin(t * 1.3) * .04, { seed: 7 });
  c.restore();
}
function plane(c, src, pitch, cyS) {
  const D = 1700, s = Math.sin(pitch), co = Math.cos(pitch);
  for (let v = 0; v < H; v += 3) { const z = (v - H / 2), q = 1 / (1 + z * s / D), y = cyS + z * co * q, h = 3 * co * q + 1, w = W * q;
    if (y + h < 0 || y > H) continue; c.drawImage(src, 0, v, W, 3, (W - w) / 2, y, w, h); }
}

const cv = document.getElementById('c'); cv.width = W; cv.height = H; const c = cv.getContext('2d');
(async () => {
  for (const f of ['600 50px "CormorantG"', 'italic 600 56px "CormorantG"', '600 74px "Odia"', '600 120px "Odia"', '600 30px "Odia"', '600 40px "Odia"', '600 230px "Odia"']) await document.fonts.load(f);
  window.render = t => {
    c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.filter = 'none'; c.globalCompositeOperation = 'source-over';
    c.fillStyle = '#000'; c.fillRect(0, 0, W, H);
    try {
      if (t < 3.92) segA(c, t);
      else {
        const cam = t < 13.7 ? segB(c, t) : { cy: 0, k: 1 };
        if (t >= 21.6) { back(c, t); vig(c, .35); grain(c, .045); caps(c, t); return; }
        if (t > 12.85 && t < 13.75) plane(c, clothView(t), lerp(1.35, 0, eio((t - 12.85) / .9)), lerp(2500, 960, eio((t - 12.85) / .9)));
        if (t >= 13.75) clothCam(c, t);
        else featherAt(c, t, cam);
      }
      vig(c, .35); grain(c, .045); caps(c, t);
    } catch (e) { console.error('ANIM ' + e.stack); throw e; }
  };
  window.DUR = 67.7; window.READY = true;
})();
