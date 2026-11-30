// PRATHAMASHTAMI v2 — "the scale". VO 70.6 s, loops. One camera, four media:
// 3D brass tarazu (dawn / lamp still-life) → Pipili appliqué → shadows on the night wall → sunset silhouette → the tarazu again.
// The scale = the bhara pole = the eldest's shoulder: gifts tip it "unfairly"; at the end his own pan is balanced by birth, duty, sacrifice; the pans become lamps.
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
import * as S3 from './s3d.js';
import { sunsetWalk, applique, templeDawn, palmLeaf } from './sc2d.js';
import * as B from './body.js';
import { puppetPlay, put, AAI, BOY, BOYH, MANH, UNCLE, HUT, TOWER, BEARER } from './sc_puppet.js';
const Q = new URLSearchParams(location.search), cv = document.getElementById('c'); cv.width = W; cv.height = H; const ctx = cv.getContext('2d');
const DUR = 70.7, FROM = +(Q.get('from') || 0); window.DUR = (+(Q.get('to') || DUR)) - FROM;
const L3 = (a, b, u) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)];
const springs = (t, ev) => ev.reduce((s, [te, d]) => { const u = t - te; return u <= 0 ? s : s + d * (1 - Math.exp(-3.6 * u) * Math.cos(9 * u)); }, 0);
const HOOK_EV = [[3.02, .08], [5.85, .04], [7.95, .045], [10.45, .04]];
const END_EV = [[49.55, .015], [51.85, .012], [55.3, .06], [56.62, .06], [57.93, .053]];
function beams(c, t, a = 1) {
  if (a <= 0) return; c.save(); c.globalCompositeOperation = 'screen';
  for (let k = 0; k < 3; k++) { const g = c.createLinearGradient(-200 + k * 90, 0, 700 + k * 120, 1500); g.addColorStop(0, `rgba(255,214,150,${.14 * a})`); g.addColorStop(1, 'rgba(255,200,130,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(-300 + k * 140, -100); c.lineTo(-120 + k * 170, -100); c.lineTo(820 + k * 120, 1500); c.lineTo(560 + k * 100, 1500); c.closePath(); c.fill(); }
  for (let i = 0; i < 90; i++) { const u = (hh(i * 3.1) + t * .01 * (1 + hh(i))) % 1, y = u * 1500, x = -200 + y * .62 + hh(i * 1.7) * 420 + Math.sin(t * .7 + i) * 12; c.fillStyle = `rgba(255,236,196,${a * (.1 + .35 * hh(i * 7))})`; c.beginPath(); c.arc(x, y, 1 + 1.8 * hh(i * 9), 0, 7); c.fill(); }
  c.restore();
}
const vign = (c, a, cy = 900) => { const g = c.createRadialGradient(540, cy, 300, 540, cy, 1250); g.addColorStop(0, 'rgba(8,4,2,0)'); g.addColorStop(1, `rgba(8,4,2,${a})`); c.fillStyle = g; c.fillRect(0, 0, W, H); };
function bloom(c, a, x = 540, y = 960, r = 1400, col = '255,214,150') { if (a <= .01) return; c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(1, `rgba(${col},0)`); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore(); }

// ———— 0 – 32.6: one wall, one scale; the light goes from dawn to night; the story plays as shadows on the wall ————
function camHook(t) {
  const a = eio(seg(t, 0, 13.4)), b = eio(seg(t, 13.55, 15.0)), d = eio(seg(t, 16.0, 17.4));
  let p = L3([0, .8, 4.0], [-.04, .8, 3.75], a), tg = L3([0, .36, 0], [-.04, .32, 0], a);
  p = L3(p, [.42, .74, 3.3], b); tg = L3(tg, [.42, .34, 0], b);
  p = L3(p, [0, .82, 4.05], d); tg = L3(tg, [0, .36, 0], d);
  return { x: p[0], y: p[1], z: p[2], tx: tg[0], ty: tg[1], fov: 32 };
}
const HZ = 1240, F = 1130;
function sWall(c, t) {
  const tilt = springs(t, HOOK_EV), g = te => seg(t, te - .45, te), night = ss(seg(t, 21.0, 22.2)), off = eio(seg(t, 15.9, 16.8));
  const st = { tilt, gifts: { weight: g(3.02), dress: g(5.85), basket: g(7.95), enduri: g(10.45) }, cam: camHook(t), reach: Math.round(ss(seg(t, 13.75, 14.7)) * 20) / 20, t,
    keyI: 1 - night, amb: lerp(1, .14, night), win: night < .99 ? 1 : 0, noScaleShadow: night > .5, diya: night > 0 ? { x: .55, y: 0, z: 1.3, i: 14 * night } : null,
    sib: { elder: off < 1 ? [lerp(-1.55, -3.4, off), .95, 2.2, 2.4] : null, younger: off < 1 ? [lerp(-.55, 1.6, off), .95, 2.2, 2.4] : null } };
  c.drawImage(S3.render(st), 0, 0);
  // the story, in shadow, on the wall behind the scale
  if (t > 16.4) {
    const mh = ss(seg(t, 16.5, 17.2)) * (1 - ss(seg(t, 20.9, 21.7))), walk = seg(t, 16.6, 20.9);
    if (mh > 0) { const FM = 470; put(c, TOWER(), 850, FM, .62, mh, 1, false, false);
      for (let i = 0; i < 2; i++) put(c, BEARER(Math.round(t * 6 + i * 3) % 8), lerp(-200 - i * 200, 690 - i * 170, walk), FM, .34, mh, 1, false, false);
      const gl = Math.exp(-Math.pow((t - 17.7) / .35, 2)); if (gl > .02) bloom(c, .5 * gl * mh, 850, FM - 455, 120, '255,236,190'); }
    const ai = ss(seg(t, 21.9, 22.6)), aai = ss(seg(t, 23.55, 24.1)), unc = ss(seg(t, 24.7, 25.2)), give = eio(seg(t, 24.9, 27.2)), hut = ss(seg(t, 28.2, 29.3)), grow = seg(t, 30.4, 32.0);
    if (ai > 0) { put(c, AAI(), 230, F, .72, aai * (1 - .5 * hut), 1, false, false); put(c, BOY(), 462, F, .72, ai * (1 - hut), 1, true, false);
      put(c, UNCLE(Math.round(t * 6) % 8), lerp(1350, 800, give), F, .66, unc * (1 - hut), 1, true, false);
      if (hut > 0) { const hy = lerp(300, F - 640 * lerp(.68, 1, grow) * .72, eio(hut)); put(c, HUT(), 462, hy, .78, hut, 1, false, false); }
      const near = Math.sin(Math.PI * clamp(grow)); put(c, BOYH(), 462, F, .72, hut * (grow < .5 ? 1 : 0), 1 - .9 * near, false, false); put(c, MANH(), 462, F, .72, hut * (grow >= .5 ? 1 : 0), 1 - .9 * near, false, false); }
    c.drawImage(S3.render({ ...st, only: 'fg' }), 0, 0);   // the scale in front of its wall
  }
  beams(c, t, 1 - night); vign(c, .62 + .1 * night);
}
// ———— C. the night wall (21.4 – 31) ————
function sNight(c, t) {
  const back = eio(seg(t, 21.4, 22.6)), grow = seg(t, 28.2, 30.0), sw = t > 29.15;
  const bz = lerp(.75, 1.12, eio(Math.min(1, grow * 1.6))), mz = lerp(1.12, .8, eio(seg(t, 29.15, 30.3)));
  const cam = { x: lerp(.02, 0, back), y: lerp(.12, .78, back), z: lerp(1.75, 3.7, back), tx: lerp(.02, 0, back), ty: lerp(.06, 1.12, back), fov: 32 };
  const sib = { elder: sw ? null : [.04, .3, bz, .8], younger: null, aai: [-.14, .32, .72, .8], man: sw ? [.02, .3, mz, .95] : null };
  const im = S3.render({ tilt: 0, keyI: .0, amb: .12, win: 0, scale: false, sib, diya: { x: .02, y: 0, z: 1.35, i: 14 }, cam, t });
  c.drawImage(im, 0, 0); vign(c, .75, 860); { const g = c.createLinearGradient(0, 1250, 0, 1700); g.addColorStop(0, 'rgba(8,4,2,0)'); g.addColorStop(.45, `rgba(8,4,2,${.55 + .4 * (1 - back)})`); g.addColorStop(1, 'rgba(8,4,2,.9)'); c.fillStyle = g; c.fillRect(0, 1250, W, 670); }
  if (t < 22.2) { c.save(); c.globalAlpha *= 1 - ss(seg(t, 21.5, 22.2)); flameGlow(c, 540, lerp(1040, 1300, back), lerp(2.6, .6, back)); c.restore(); }
}
// ———— D/E. the sunset walk (30.3 – 47.2) ————
function sWalk(c, t) {
  const sari = ss(seg(t, 33.4, 34.3)), books = ss(seg(t, 37.3, 38.2)), kite = eio(seg(t, 42.35, 43.7)), home = eo(seg(t, 43.95, 45.3)), dusk = ss(seg(t, 31, 46.5));
  sunsetWalk(c, t, { sari, books, kite, home, dusk, sunY: lerp(930, 1060, ss(seg(t, 44, 47))), wx: (t - 30) * 90, ph: t * 4.2 });
  for (const [te, kind] of [[35.67, 0], [39.95, 1], [45.82, 2]]) { const p = Math.exp(-Math.pow((t - te - .3) / .45, 2)); if (p > .02) bloom(c, .32 * p, kind === 2 ? 860 : 520, kind === 1 ? 700 : 1000, 700, '255,200,120'); }
}
// ———— F–I. the scale at night (46.6 – 70.7) ————
function camEnd(t) {
  const a = eio(seg(t, 47.0, 48.4)), b = eio(seg(t, 53.6, 55.0)), d = eio(seg(t, 58.6, 60.2)), e = eio(seg(t, 63.0, 64.6)), f = eio(seg(t, 66.2, 70.2));
  let p = L3([.38, .58, 1.2], [0, .8, 3.7], a), tg = L3([.42, .46, 0], [0, .42, 0], a);
  p = L3(p, [-.28, .7, 2.3], b); tg = L3(tg, [-.42, .46, 0], b);
  p = L3(p, [.1, .82, 3.8], d); tg = L3(tg, [.1, .46, 0], d);
  p = L3(p, [0, .82, 3.5], e); tg = L3(tg, [0, .36, 0], e);
  p = L3(p, [0, .86, 4.0], f); tg = L3(tg, [0, .3, 0], f);
  return { x: p[0], y: p[1], z: p[2], tx: tg[0], ty: tg[1], fov: 32 };
}
const WORDS = [['ଜନ୍ମ', 55.3], ['ଦାୟିତ୍ୱ', 56.62], ['ତ୍ୟାଗ', 57.93]];
function sEnd(c, t) {
  const tilt = -.2 + springs(t, END_EV), g = te => seg(t, te - .45, te), lamps = ss(seg(t, 64.9, 66.0)), motes = seg(t, 62.9, 65.2);
  const right = { sari: 1, books: 1 }, left = { dress: g(49.55), enduri: g(51.85), w: WORDS.map(([, te]) => g(te)) };
  const gz = lerp(1.0, 1.45, eio(seg(t, 61.3, 62.15))), wz = lerp(1.45, 1.0, eio(seg(t, 62.15, 62.9)));   // her shadow swells toward the lamp, and comes back a woman
  const sib = { elder: null, younger: t > 59.3 && t < 62.15 ? [.24, .39, lerp(.5, .85, (gz - 1) / .45), 1.0] : null, woman: t >= 62.15 ? [.24, .39, lerp(.85, .5, (1.45 - wz) / .45), 1.0] : null };
  const im = S3.render({ tilt, right, left, keyI: 0, amb: .1 + .25 * lamps, win: 0, lamps, cam: camEnd(t), diya: { x: .02, y: 0, z: 1.6, i: 9 * (1 - lamps * .5) }, sib, t });
  c.drawImage(im, 0, 0);
  if (motes > 0 && motes < 1) { c.save(); c.globalCompositeOperation = 'lighter'; for (const k of [0, 1]) { const P = S3.panPos(k), [px, py] = S3.project(P[0], P[1] + .05, P[2]); for (let i = 0; i < 30; i++) { const u = (motes * 1.4 + hh(i * 3.7 + k)) % 1; c.fillStyle = `rgba(255,214,130,${Math.sin(Math.PI * u) * .9})`; c.beginPath(); c.arc(px + (hh(i * 5.1 + k) - .5) * 160, py - u * 320, 2 + 3 * hh(i), 0, 7); c.fill(); } } c.restore(); }
  if (lamps > 0) for (const k of [0, 1]) { const P = S3.panPos(k), [px, py] = S3.project(P[0], P[1] + .09, P[2]); bloom(c, .5 * lamps, px, py, 420, '255,196,110'); }
  const wa = 1 - ss(seg(t, 58.7, 59.3)); WORDS.forEach(([w, te], k) => { const a = ss(seg(t, te - .1, te + .3)) * wa; if (a <= 0) return;
    c.save(); c.globalAlpha = a; c.font = '700 74px "OdiaSans"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.shadowColor = 'rgba(255,170,60,.7)'; c.shadowBlur = 26; const y = 330 + k * 118 + (1 - eo(seg(t, te - .1, te + .4))) * 16;
    const gg = c.createLinearGradient(0, y - 40, 0, y + 40); gg.addColorStop(0, '#fff2c4'); gg.addColorStop(1, '#d8962c'); c.fillStyle = gg; c.fillText(w, 540, y); c.restore(); });
  vign(c, .78, 950);
  if (t > 66.2) title(c, ss(seg(t, 66.4, 67.4)), 330);
}
function title(c, k, y) { if (k <= 0) return; c.save(); c.globalAlpha *= k; c.textAlign = 'center'; c.textBaseline = 'middle'; c.shadowColor = 'rgba(40,14,0,.9)'; c.shadowBlur = 22; c.font = '700 108px "OdiaSans"';
  const g = c.createLinearGradient(0, y - 55, 0, y + 55); g.addColorStop(0, '#fff2c4'); g.addColorStop(.5, '#f0c35e'); g.addColorStop(1, '#b8801e'); c.fillStyle = g; c.fillText('ପ୍ରଥମାଷ୍ଟମୀ', 540, y + (1 - eo(k)) * 12); c.shadowBlur = 0; c.fillText('ପ୍ରଥମାଷ୍ଟମୀ', 540, y + (1 - eo(k)) * 12); c.restore(); }

const CAPS = [
  [0.25, 4.35, ['For the *younger* ones of the house,', 'the most unfair day of the year…']],
  [4.5, 5.7, ['*Prathamashtami*.']],
  [5.75, 7.7, ['A new dress — for the *eldest*.']],
  [7.9, 10.1, ['The uncle’s *bhara* — for the eldest.']],
  [10.3, 13.4, ['Even the turmeric-leaf *enduri* —', 'for the eldest.']],
  [13.6, 15.2, ['And the *younger*?']],
  [15.3, 16.5, ['Just *watches*.']],
  [16.55, 21.1, ['Even Mahaprabhu’s bhara comes', 'from his uncle’s home in *Niali*!']],
  [21.45, 23.3, ['But why only the *eldest*?']],
  [23.6, 24.75, ['Aai used to *say*—']],
  [24.85, 27.2, ['“The uncle’s bhara comes to the *eldest*…”']],
  [27.35, 30.4, ['because one day, he will carry', 'the *house’s* load too.']],
  [30.6, 32.3, ['And he truly *did*.']],
  [32.55, 35.5, ['Who bought Maa a sari', 'with his *first salary*?']],
  [35.6, 36.4, ['The *eldest*.']],
  [36.5, 39.7, ['Who said, “I’ll pay the *fees*”?']],
  [39.9, 40.7, ['That *eldest*.']],
  [41.0, 43.8, ['Who told his own wishes, “*later*”?']],
  [43.9, 45.6, ['and thought of *home* first?']],
  [45.8, 46.6, ['That *eldest*.']],
  [46.95, 49.1, ['And what does he *get*?']],
  [49.4, 51.55, ['One new dress a *year*…']],
  [51.7, 53.5, ['and two pieces of *enduri*.']],
  [53.75, 55.1, ['Such is the *eldest* —']],
  [55.2, 59.3, ['First in birth, first in duty,', 'and first in *sacrifice*.']],
  [59.45, 61.3, ['As a child, it felt *unfair*…']],
  [61.45, 62.9, ['Growing up, I *understood* —']],
  [62.9, 64.8, ['that load was never a *gift*,']],
  [64.95, 66.2, ['it was *trust*.']],
  [66.35, 70.6, ['This Prathamashtami, send this to', 'the *eldest* of your home.']],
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
  const f = Math.floor(t * 30), ox = (f * 197) % 512, oy = (f * 311) % 512; c.save(); c.globalCompositeOperation = 'overlay'; c.globalAlpha = .06; c.fillStyle = c.createPattern(GRAIN, 'repeat'); c.translate(-ox, -oy); c.fillRect(ox, oy, W, H); c.restore();
}
const layer = (c, a, fn) => { if (a <= 0) return; c.save(); c.globalAlpha *= a; fn(); c.restore(); };
window.render = t0 => {
  const t = t0 + FROM; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  try {
    ctx.fillStyle = '#0a0503'; ctx.fillRect(0, 0, W, H);
    if (t < 32.6) sWall(ctx, t);
    if (t >= 32.6 && t < 47.2) sWalk(ctx, t);
    if (false) bloom(ctx, Math.sin(Math.PI * seg(t, 30.2, 31.2)) * .45, 540, 760, 900, '255,170,90');
    if (t >= 46.6) layer(ctx, ss(seg(t, 46.6, 47.3)), () => sEnd(ctx, t));
    if (t >= 46.2 && t < 47.6) bloom(ctx, Math.sin(Math.PI * seg(t, 46.2, 47.6)) * .55, 540, 820, 820, '255,190,110');
    if (t >= 70.2) layer(ctx, ss(seg(t, 70.2, 70.7)), () => sWall(ctx, 0));
    if (t < 7.6) title(ctx, ss(seg(t, 4.45, 5.1)) * (1 - ss(seg(t, 6.6, 7.4))), 300);
    grain(ctx, t); captions(ctx, t);
  } catch (e) { console.error('RENDER ' + e.stack); throw e; }
};
(async () => {
  for (const f of ['italic 600 56px "CormorantG"', '600 50px "CormorantG"', '700 52px "OdiaSans"']) await document.fonts.load(f, f.includes('Odia') ? 'ପ୍ରଥମାଷ୍ଟମୀ ଜନ୍ମ ଦାୟିତ୍ୱ ତ୍ୟାଗ ଅ' : 'Ab');
  for (const tw of [0.6, 18.0, 25.0, 34.0, 50.0, 66.0]) window.render(tw);   // warm up: build the 3D scene, compile day and night lighting, draw each world once
  if (Q.get('t')) window.render(+Q.get('t'));
  window.READY = true;
})();
