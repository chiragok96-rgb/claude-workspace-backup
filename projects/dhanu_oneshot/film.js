// ═══════════════════════════════════════════════════════════════════════════
// ଧନୁ — ପହିଲି ଭୋଗ   (Dhanu — Pahili Bhoga)   48.17 s · 1080×1920 · 30 fps
// One arc, twelve jobs. See arc.js for the carrier.
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk, grain } from './common.js';
import * as K from './arc.js';
import { sc1 } from './sc1.js';
import { sc2, initSc2 } from './sc2.js';
import { sc3 } from './sc3.js';
import { sc4, initSc4 } from './sc4.js';
import { sc5 } from './sc5.js';
import { sc6 } from './sc6.js';
import { sc7 } from './sc7.js';
import { sc8 } from './sc8.js';
import { sc9 } from './sc9.js';
import { sc10 } from './sc10.js';
import { sc11 } from './sc11.js';
import { sc12 } from './sc12.js';
import { initPatta } from './patta.js';

const cv = document.getElementById('c'); cv.width = W; cv.height = H;
const ctx = cv.getContext('2d');
const Q = new URLSearchParams(location.search);
export const DUR = 48.17; const FROM = +(Q.get('from') || 0);
window.DUR = (+(Q.get('to') || DUR)) - FROM;
const BUF = mk(), bx = BUF.getContext('2d');
const BUF2 = mk(), b2 = BUF2.getContext('2d');
const PI = Math.PI;

// ── the twelve lines, measured off the owner's VO (ASR-verified)
export const LINES = [
  [ 0.00,  3.42, ['From today, Ma Lakshmi will not cook', 'for *Mahaprabhu*.'],      2.95],
  [ 3.99,  7.97, ['She is going to her *father’s house* —', 'for a whole month.'],   5.85],
  [ 8.63, 10.81, ['From *Dhanu* Sankranti to *Makar* Sankranti.'],                   8.80],
  [11.51, 13.80, ['Then who will cook for Mahaprabhu?'],                            13.40],
  [14.52, 16.50, ['Tradition says — *Ma Yashoda*.'],                                15.95],
  [17.07, 21.81, ['Just as in our own homes: when the bride', 'goes to her father’s house,'], 19.10],
  [22.80, 26.95, ['the son eats his *mother’s* cooking again.'],                    24.40],
  [27.42, 34.64, ['Every dawn this month — before the *crow* calls —', 'a special bhoga is offered.'], 31.05],
  [35.10, 36.75, ['Its name — *Pahili Bhoga*.'],                                    36.20],
  [37.26, 40.99, ['Ghee *khechudi*, hot *pitha*, and *Dhanu Muan*.'],               38.45],
  [41.51, 43.61, ['On Makar Sankranti, Ma Lakshmi *returns*.'],                     43.10],
  [44.13, 47.84, ['Till then the Lord of the Universe', 'is only *his mother’s son*.'], 47.10],
];

// ── THE ARC, scene by scene. Each row is the shape the carrier takes in that scene.
const A = K.A;
export const SHAPE = [
  A(253,  862,  15, 212,  PI * 1.5,  PI * .5,   0,   7),    //  1 the gold edge of her pallu
  A(140,  500, 840, 620,  0,         PI * .5,   0,  12),    //  2 the road she walks out on
  A(520,  830, 250, 250,  PI * .62,  PI * 1.38, 0,  16),    //  3 the bow of Dhanu
  A(420,  764,  27,  8,   0,         PI * 2,    0,   6),    //  4 the rim of the topmost pot
  A(580,  956,  70, 21,   0,         PI * 2,    0,   7),    //  5 the rim of Yashoda's butter pot
  A(700,  920, 112, 112,  PI,        PI * 2,    0,  11),    //  6 the arch of the house door
  A(620, 1016, 176,  54,   0,         PI * 2,    0,   8),    //  7 the rim of his plate
  A(766,  686, 148, 148,   0,         PI * 2,    0,   8),    //  8 the disc of the dawn sun
  A(540,  964, 182,  52,   0,         PI * 2,    0,   8),    //  9 the rim of the bhoga cover
  A(540,  900, 372, 300,   0,         PI * 2,    0,   9),    // 10 the rim of the thali
  A(560,  848, 176, 176,  PI,         PI * 2,    0,  12),    // 11 the arch she comes back through
  A(499,  862, 149, 156,  PI * 1.5,  PI * 2,    0,  22),    // 12 her arm, in from the edge on to his shoulder
];
// each scene owns a span; between spans the arc (and the picture) travel continuously
export const SPAN = [
  [ 0.00,  3.42], [ 3.99,  7.97], [ 8.63, 10.81], [11.51, 13.80],
  [14.52, 16.50], [17.07, 21.81], [22.80, 26.95], [27.42, 34.64],
  [35.10, 36.75], [37.26, 40.99], [41.51, 43.61], [44.13, 48.17],
];
// the handoff windows — they start inside the outgoing line and finish inside the incoming one
export const HAND = [
  [ 3.05,  4.55], [ 7.45,  8.60], [10.55, 11.85], [13.30, 14.80],
  [16.10, 17.45], [21.20, 23.25], [26.30, 27.85], [34.10, 35.40],
  [36.40, 37.60], [40.40, 41.80], [43.10, 44.45],
];
// ── HOW THE CAMERA TRAVELS between scenes. This is not a transition effect: the two scenes are
// laid side by side in ONE space and the camera moves through it, exactly as Radha Pada Darshan
// panned from the sanctum to the amla tree. [dx, dy] is the direction of travel in screen-widths.
export const MOVE = [
  [ 1,  0],   //  1→2  the road runs out of the temple: the camera follows it right
  [ 0, -1],   //  2→3  up off the road into the sky, where the month is written
  [ 0,  1],   //  3→4  down from the sky into the kitchen the bow points at
  [ 1,  0],   //  4→5  along the wall to the cloth hanging beside the hearth
  [ 1,  0],   //  5→6  out of the cloth into the lane it is hung in
  [ 0,  1],   //  6→7  down through the doorway into the dark room behind it
  [ 0, -1],   //  7→8  up off the sleeping boy to the wire against the dawn
  [ 0,  1],   //  8→9  down the wire onto the plate it hangs over
  [ 0,  1],   //  9→10 down from the drawn plate onto the real one
  [ 1,  0],   // 10→11 across the plate's rim into the Makara's curl
  [ 0,  1],   // 11→12 down out of the sky onto the two of them
];
export function sceneAt(t) { for (let i = SPAN.length - 1; i >= 0; i--) if (t >= SPAN[i][0]) return i; return 0; }
export function handAt(t) { for (let i = 0; i < HAND.length; i++) if (t >= HAND[i][0] && t < HAND[i][1]) return i; return -1; }
export function arcAt(t) {
  const h = handAt(t);
  if (h < 0) return SHAPE[sceneAt(t)];
  return K.mix(SHAPE[h], SHAPE[h + 1], eio(seg(t, HAND[h][0], HAND[h][1])));
}

const SC = [sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12];
function paint(c, i, t, a) { (SC[i] || SC[0])(c, t, a); }

// ── captions: Cormorant Garamond 600 + one gold italic accent
function capLine(c, ln, y, sz = 1) {
  const parts = ln.split('*'), fnt = j => j % 2 ? `italic 600 ${Math.round(56 * sz)}px "CormorantG"` : `600 ${Math.round(50 * sz)}px "CormorantG"`;
  c.letterSpacing = '0.4px';
  const ws = parts.map((p, j) => { c.font = fnt(j); return c.measureText(p).width; });
  let x = 540 - ws.reduce((m, n) => m + n, 0) / 2;
  parts.forEach((p, j) => { if (!p) return; c.font = fnt(j); c.fillStyle = j % 2 ? '#f0c672' : '#f6ecdc';
    c.shadowColor = 'rgba(8,3,2,.92)'; c.shadowBlur = 13; c.shadowOffsetY = 1.5; c.fillText(p, x, y);
    c.shadowBlur = 3; c.shadowOffsetY = 0; c.fillText(p, x, y); x += ws[j]; });
}
function captions(c, t) {
  if (Q.get('cap') === '0') return;
  for (const [a, b, lines] of LINES) {
    const k = ss(seg(t, a - .04, a + .30)) * (1 - ss(seg(t, b - .26, b + .04))); if (k <= 0) continue;
    c.save(); c.globalAlpha = k;
    // a scrim under the words. Cream type on a pale frame was the one thing that kept going
    // unreadable; this is the clean floor every caption in the good films sat on.
    const sg = c.createLinearGradient(0, 1215, 0, 1620);
    sg.addColorStop(0, 'rgba(10,6,3,0)'); sg.addColorStop(.52, 'rgba(10,6,3,.40)');
    sg.addColorStop(1, 'rgba(10,6,3,.52)');
    c.fillStyle = sg; c.fillRect(0, 1215, W, H - 1215);
    c.textAlign = 'left'; c.textBaseline = 'alphabetic';
    const dy = (1 - eo(seg(t, a - .04, a + .5))) * 10, long = lines.some(l => l.replace(/\*/g, '').length > 40);
    lines.forEach((ln, i) => capLine(c, ln, 1446 - (lines.length - 1 - i) * 62 + dy, long ? .9 : 1));
    c.restore();
  }
}

const img = src => new Promise(r => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = src; });
(async () => {
  try { await document.fonts.load('600 50px "CormorantG"'); await document.fonts.load('600 72px "Odia"'); await document.fonts.ready; } catch (e) {}
  const [wc, fl, fb, pu, pt] = await Promise.all([img('assets/wcpaper.png'), img('assets/floor.png'),
    img('assets/fibre.png'), img('assets/pulp.png'), img('assets/patta.png')]);
  initSc2(wc); initSc4(fl || wc); initPatta(pt);
  window.render = t0 => {
  const t = t0 + FROM;
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.filter = 'none';
  ctx.globalCompositeOperation = 'source-over'; ctx.fillStyle = '#0a0503'; ctx.fillRect(0, 0, W, H);
  try {
    const h = handAt(t), i = sceneAt(t);
    if (h < 0) paint(ctx, i, t, SHAPE[i]);
    else {
      // ── THE CAMERA GOES THROUGH THE CARRIER. Not a wipe and not a dissolve: both pictures
      // are painted in the same space around the SAME tweened carrier, the camera pushes in on
      // that carrier and pulls back out on the far side of it, and the next world is seen
      // THROUGH the carrier's own opening as it widens. A pot's rim, a door's arch, a plate's
      // edge — you go in one and come out the other. Because both buffers take the identical
      // camera, the carrier's line never moves: it is the one thing that holds.
      const e = eio(seg(t, HAND[h][0], HAND[h][1]));
      const am = K.mix(SHAPE[h], SHAPE[h + 1], e);
      const g = eio(seg(t, HAND[h][0], HAND[h][1] - .05));
      const [cx, cy] = K.at(am, .5);
      const S = 1 + .46 * Math.sin(Math.PI * clamp(seg(t, HAND[h][0], HAND[h][1])));
      const cam = c2 => { c2.translate(cx, cy); c2.scale(S, S); c2.translate(-cx, -cy); };

      // Each scene's own animation is keyed to its own span. During a handoff the clock runs
      // outside both spans, so if we passed it straight through, the outgoing picture would
      // already have faded out and the incoming one would not have faded in — the frame went
      // empty. Hold each at the near edge of its own span instead: the last pose of the one
      // we are leaving, the first pose of the one we are entering.
      const tOut = Math.min(t, SPAN[h][1] - .02);
      const tIn  = Math.max(t, SPAN[h + 1][0] + .02);
      clear(bx); bx.save(); cam(bx); paint(bx, h, tOut, am); bx.restore();
      clear(b2); b2.save(); cam(b2); paint(b2, h + 1, tIn, am); b2.restore();
      ctx.drawImage(BUF, 0, 0);

      // the opening. A closed carrier (a rim, an arch, a thali) widens as a ring you fly
      // through; an open one (a hem, a road, a bow) opens along its own length.
      const closed = Math.abs(am.a1 - am.a0) > 6.0;
      b2.save(); b2.globalCompositeOperation = 'destination-in';
      b2.filter = 'blur(26px)'; b2.fillStyle = '#000';
      if (closed) {
        const k2 = Math.pow(Math.max(.0001, g), .72) * 5.4 + .05;
        b2.translate(cx, cy); b2.scale(S, S); b2.translate(-cx, -cy);
        b2.beginPath(); b2.ellipse(am.cx, am.cy, Math.max(2, am.rx * k2), Math.max(2, am.ry * k2), am.rot, 0, 7); b2.fill();
      } else {
        b2.translate(cx, cy); b2.scale(S, S); b2.translate(-cx, -cy);
        b2.fill(K.sweepPath(am, g, 3200));
      }
      b2.restore();
      ctx.drawImage(BUF2, 0, 0);
    }
    grain(ctx, t); captions(ctx, t);
  } catch (e) { console.error('RENDER ' + e.stack); throw e; }
};
function clear(c) {
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.filter = 'none';
  c.globalCompositeOperation = 'source-over'; c.clearRect(0, 0, W, H);
}
// the nearest point of an arc (already offset) to a target, with its tangent
function near(a, off, tx, ty) {
  const q = K.pts(a, 140); let bi = 0, bd = 1e9;
  for (let i = 0; i < q.length; i++) { const d = (q[i][0] + off[0] - tx) ** 2 + (q[i][1] + off[1] - ty) ** 2; if (d < bd) { bd = d; bi = i; } }
  const j = Math.min(q.length - 1, bi + 1), k = Math.max(0, bi - 1);
  const vx = q[j][0] - q[k][0], vy = q[j][1] - q[k][1], m = Math.hypot(vx, vy) || 1;
  return { x: q[bi][0] + off[0], y: q[bi][1] + off[1], tx: vx / m, ty: vy / m, i: bi, q, off };
}
function carry(c, A1, oA, A2, oB, e) {
  const cA = [A1.cx + oA[0], A1.cy + oA[1]], cB = [A2.cx + oB[0], A2.cy + oB[1]];
  const pA = near(A1, oA, cB[0], cB[1]), pB = near(A2, oB, cA[0], cA[1]);
  const d = Math.hypot(pB.x - pA.x, pB.y - pA.y), g = Math.max(90, d * .42);
  const s1 = Math.sign((pB.x - pA.x) * pA.tx + (pB.y - pA.y) * pA.ty) || 1;
  const s2 = Math.sign((pA.x - pB.x) * pB.tx + (pA.y - pB.y) * pB.ty) || 1;
  const bridge = []; const n = 48;
  const c1 = [pA.x + pA.tx * g * s1, pA.y + pA.ty * g * s1], c2 = [pB.x + pB.tx * g * s2, pB.y + pB.ty * g * s2];
  for (let k = 0; k <= n; k++) { const u = k / n, v = 1 - u;
    bridge.push([v*v*v*pA.x + 3*v*v*u*c1[0] + 3*v*u*u*c2[0] + u*u*u*pB.x,
                 v*v*v*pA.y + 3*v*v*u*c1[1] + 3*v*u*u*c2[1] + u*u*u*pB.y]); }
  // a run of each scene's own arc, so the line visibly leaves one picture and enters the other
  const tail = (p, back) => { const o = []; const L = 46;
    for (let k = 0; k <= L; k++) { const idx = p.i + (back ? -1 : 1) * Math.round(k * (p.q.length - 1) / 140 * 2.6);
      if (idx < 0 || idx >= p.q.length) break; o.push([p.q[idx][0] + p.off[0], p.q[idx][1] + p.off[1]]); } return o; };
  const whole = tail(pA, true).reverse().concat(bridge, tail(pB, false));
  const fade = Math.sin(Math.PI * clamp(e * .94 + .03));
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
  const run = (w, col, al) => { c.globalAlpha = al * fade; c.strokeStyle = col; c.lineWidth = w;
    c.beginPath(); whole.forEach((p, k) => k ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke(); };
  c.filter = 'blur(11px)'; run(16, 'rgba(255,196,110,1)', .30);
  c.filter = 'blur(3px)';  run(6.5, 'rgba(255,224,170,1)', .42);
  c.filter = 'none';       run(2.4, 'rgba(255,243,219,1)', .80);
  c.restore();
}
  window.render(0 - FROM);
  if (Q.get('t')) window.render(+Q.get('t'));
  window.READY = true;
})();
