// DALMA — 55 s, one shot. The first third is a single oil painting travelled by one camera.
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
import { Impasto, POST_DEFAULT, Strokes } from '/styles/impasto/demo/engine/impasto.js';
import { buildWorld, buildRing, buildAlu, buildTom, buildLanka, steam, TEMPLE, HOME, RING } from './sc_pot.js';
import { sea, chart, gilded, door, bazar } from './scenes.js';
const cv = document.getElementById('c'); cv.width = W; cv.height = H; const ctx = cv.getContext('2d');
const Q = new URLSearchParams(location.search);
const DUR = 55.0, FROM = +(Q.get('from') || 0); window.DUR = (+(Q.get('to') || DUR)) - FROM;
const oilCv = document.createElement('canvas');
let E, world, ring, veg = {}, dyn;
function oilInit() { if (E) return; E = new Impasto(oilCv, { W, H, ss: 1 });
  world = buildWorld(); world.b = E.batch(world.strokes.data()); world.tex = E.texture(world.ref.ctx.canvas, 1.5);
  ring = buildRing(); ring.b = E.batch(ring.strokes.data());
  for (const [k, f] of [['alu', buildAlu], ['tom', buildTom], ['lanka', buildLanka]]) { const v = f(); v.b = E.batch(v.strokes.data()); v.tex = E.texture(v.ref.ctx.canvas, 1.2); veg[k] = v; }
  dyn = new Strokes(600); }
const KEYS = (t, ks) => { let i = 0; while (i < ks.length - 2 && t > ks[i + 1][0]) i++; const [t0, ...a] = ks[i], [t1, ...b] = ks[i + 1], u = eio(seg(t, t0, t1));
  return a.map((v, k) => k === 2 ? Math.exp(lerp(Math.log(v), Math.log(b[k]), u)) : lerp(v, b[k], u)); };
// one camera across the painting: the temple pot → back to see the ring → right to our own pot
const CAM = [[0, TEMPLE.cx, TEMPLE.cy, 1.12], [4.9, TEMPLE.cx, TEMPLE.cy - 24, 1.04], [6.0, TEMPLE.cx + 20, TEMPLE.cy + 10, .94], [9.1, 1180, 1660, .70], [10.0, 1220, 1690, .68],
  [11.4, 1900, 2120, .78], [14.2, HOME.cx - 30, HOME.cy - 130, 1.02], [14.9, HOME.cx, HOME.cy - 120, 1.22],
  [33.3, HOME.cx - 60, HOME.cy - 150, 1.18], [35.5, HOME.cx - 80, HOME.cy - 160, 1.1], [36.3, 1700, 2000, .70], [38.0, TEMPLE.cx + 40, TEMPLE.cy, 1.06],
  [45.9, HOME.cx - 20, HOME.cy - 90, 1.0], [49.6, HOME.cx + 60, HOME.cy - 40, 1.9], [52.6, HOME.cx + 120, HOME.cy - 20, 3.0], [53.6, TEMPLE.cx - 330, TEMPLE.cy - 620, 3.0], [55.0, TEMPLE.cx, TEMPLE.cy, 1.12]];
// each outsider falls on its word, stops dead over the temple pot, hangs — then is swept to our pot
const DROP = [[1.52, 2.14, -330, -620], [3.02, 3.50, 60, -760], [4.26, 4.84, 350, -600]];
function three(t, k) {
  const [t0, t1, dx, dy] = DROP[k], f = eo(seg(t, t0, t1));
  const sweep = eio(seg(t, 10.6 + k * .22, 12.4 + k * .22));   // the hand gathers them and they go into our dalma
  const hx = lerp(TEMPLE.cx + dx, HOME.cx + (k - 1) * 185, sweep), hy = lerp(TEMPLE.cy + dy, HOME.cy - 30 + (k % 2) * 50, sweep);
  const arc = -340 * Math.sin(Math.PI * sweep);
  const back = ss(seg(t, 52.9, 53.9));   // the loop: it hangs over Mahaprabhu's pot again, still refused
  const bx = lerp(hx, TEMPLE.cx + dx, back), by2 = lerp(hy, TEMPLE.cy + dy, back);
  return { x: bx, y: lerp(TEMPLE.cy - 1500, by2, f) + arc * (1 - back) + Math.sin((t - t1) * 1.5 + k) * 9 * ss(seg(t, t1, t1 + .4)) * (1 - sweep + back),
    a: t < t0 ? 0 : (k > 0 ? 1 - back : 1), rot: lerp(lerp(-.5 + k * .3, [-.18, .12, .34][k], f) + sweep * 1.2, [-.18, .12, .34][k], back), s: lerp(lerp(1, .52, sweep), 1, back) };
}
function oil(t, o = {}) {
  oilInit(); const [cx, cy, z] = KEYS(t, CAM), cam = { x: cx, y: cy, zoom: z, rot: 0 };
  E.begin(); E.under(world.tex, 3400, 3400, { cam, alpha: .95 }); E.draw(world.b, { cam, t });
  if (t > 5.9) E.draw(ring.b, { cam, t: seg(t, 6.0, 9.4), appear: 0, appDur: .05 });
  ['alu', 'tom', 'lanka'].forEach((nm, k) => { const p = three(t, k); if (p.a <= 0) return;
    const s = p.s * 1.5, co = Math.cos(p.rot) * s, si = Math.sin(p.rot) * s;
    const M = [co, si, -si, co, p.x - 180 * co + 180 * si, p.y - 180 * si - 180 * co];
    E.under(veg[nm].tex, 360, 360, { cam, M, alpha: .9 }); E.draw(veg[nm].b, { cam, M, t }); });
  dyn.clear(); steam(dyn, t, TEMPLE, 1); steam(dyn, t + 3, HOME, .8); E.drawNow(dyn.data(), { cam, t });
  E.finish({ ...POST_DEFAULT, vig: .3, expo: 1.03 });
  ctx.drawImage(oilCv, 0, 0);
  { const k = clamp(.45 + (z - .7) * .7), g = ctx.createLinearGradient(0, 1100, 0, H);   // keep the caption band calm over the painting
    g.addColorStop(0, 'rgba(26,10,3,0)'); g.addColorStop(.4, `rgba(24,9,3,${.55 * k})`); g.addColorStop(.75, `rgba(20,7,2,${.86 * k})`); g.addColorStop(1, `rgba(16,5,2,${.94 * k})`); ctx.fillStyle = g; ctx.fillRect(0, 1100, W, H - 1100); }
}
const CAPS = [
  [0.13, 2.90, ['No *potato* in Mahaprabhu’s dalma.']],
  [3.04, 4.10, ['No *tomato*.']],
  [4.28, 5.60, ['No *chilli*, either.']],
  [5.75, 8.95, ['Because all three are not *Odia* —']],
  [9.11, 10.10, ['they are *foreign*.']],
  [10.31, 14.40, ['In our own dalma we call these three', '*pure Odia*.']],
  [14.62, 17.60, ['But they were born across *seven seas* —']],
  [17.76, 19.15, ['in the *Americas*.']],
  [19.37, 23.05, ['They reached India on *Portuguese* ships.']],
  [23.31, 27.80, ['By then the Srimandir kitchen', 'had burned for *centuries*.']],
  [28.07, 33.10, ['For these new guests, that door', 'never *opened*.']],
  [33.56, 35.60, ['Our dalma *changed*…']],
  [35.82, 38.15, ['his did *not*.']],
  [38.39, 41.80, ['So at *Ananda Bazar*, that first taste —']],
  [42.07, 45.95, ['is the Odisha of our *grandparents*.']],
  [46.21, 49.55, ['See a potato in your dalma today,', 'and *remember* —']],
  [49.79, 51.75, ['to us he is *pure Odia*,']],
  [51.93, 53.40, ['but to *Mahaprabhu* —']],
  [53.61, 55.00, ['still a *foreigner*.']],
];
function capLine(c, ln, y, sz = 1) {
  const parts = ln.split('*'), fnt = j => j % 2 ? `italic 600 ${Math.round(56 * sz)}px "CormorantG"` : `600 ${Math.round(50 * sz)}px "CormorantG"`;
  c.letterSpacing = '0.5px'; const ws = parts.map((p, j) => { c.font = fnt(j); return c.measureText(p).width; }); let x = 540 - ws.reduce((a, b) => a + b, 0) / 2;
  parts.forEach((p, j) => { if (!p) return; c.font = fnt(j); c.fillStyle = j % 2 ? '#f0c672' : '#f6ecdc'; c.shadowColor = 'rgba(8,3,2,.9)'; c.shadowBlur = 12; c.shadowOffsetY = 1.5; c.fillText(p, x, y); c.shadowBlur = 3; c.shadowOffsetY = 0; c.fillText(p, x, y); x += ws[j]; });
}
function captions(c, t) {
  if (Q.get('cap') === '0') return;
  for (const [a, b, lines] of CAPS) { const k = ss(seg(t, a - .05, a + .3)) * (1 - ss(seg(t, b - .28, b + .02))); if (k <= 0) continue;
    c.save(); c.globalAlpha = k; c.textAlign = 'left'; c.textBaseline = 'alphabetic'; const dy = (1 - eo(seg(t, a - .05, a + .5))) * 10;
    lines.forEach((ln, i) => capLine(c, ln, 1452 - (lines.length - 1 - i) * 62 + dy, ln.length > 38 ? .92 : 1)); c.restore(); }
}
let GRAIN; function grain(c, t) {
  if (!GRAIN) { GRAIN = mk(512, 512); const g = GRAIN.getContext('2d'), d = g.createImageData(512, 512); for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (hh(i * .25 + .5) - .5) * 120; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); }
  const f = Math.floor(t * 30), ox = (f * 197) % 512, oy = (f * 311) % 512; c.save(); c.globalCompositeOperation = 'overlay'; c.globalAlpha = .055; c.fillStyle = c.createPattern(GRAIN, 'repeat'); c.translate(-ox, -oy); c.fillRect(ox, oy, W, H); c.restore();
}
const layer = (a, fn) => { if (a <= 0) return; ctx.save(); ctx.globalAlpha *= a; fn(); ctx.restore(); };
window.render = t0 => {
  const t = t0 + FROM; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.fillStyle = '#0a0503'; ctx.fillRect(0, 0, W, H);
  try {
    if (t < 14.9) oil(t);
    if (t >= 14.45 && t < 19.5) layer(ss(seg(t, 14.45, 14.9)), () => sea(ctx, t));
    if (t >= 19.15 && t < 23.4) layer(ss(seg(t, 19.15, 19.5)), () => chart(ctx, t));
    if (t >= 23.05 && t < 28.2) layer(ss(seg(t, 23.05, 23.4)), () => gilded(ctx, t));
    if (t >= 27.9 && t < 33.6) layer(ss(seg(t, 27.9, 28.3)), () => door(ctx, t));
    if (t >= 33.3 && t < 38.6) layer(ss(seg(t, 33.3, 33.7)), () => oil(t));
    if (t >= 38.2 && t < 46.2) layer(ss(seg(t, 38.2, 38.6)), () => bazar(ctx, t));
    if (t >= 45.9) layer(ss(seg(t, 45.9, 46.4)), () => oil(t));
    { const g = ctx.createLinearGradient(0, 1215, 0, H);   // one soft scrim under the captions, in every medium
      g.addColorStop(0, 'rgba(14,6,3,0)'); g.addColorStop(.32, 'rgba(14,6,3,.58)'); g.addColorStop(.58, 'rgba(11,5,2,.88)'); g.addColorStop(1, 'rgba(9,4,2,.94)');
      ctx.fillStyle = g; ctx.fillRect(0, 1215, W, H - 1215); }
    grain(ctx, t); captions(ctx, t);
  } catch (e) { console.error('RENDER ' + e.stack); throw e; }
};
(async () => { for (const f2 of ['italic 600 56px "CormorantG"', '600 50px "CormorantG"']) await document.fonts.load(f2, 'Dalma');
  for (const tw of [1.0, 7.0, 12.0, 16.0, 21.0, 25.0, 30.0, 40.0]) window.render(tw - FROM); if (Q.get('t')) window.render(+Q.get('t')); window.READY = true; })();
