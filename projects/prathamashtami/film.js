import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
import { girlKneeling, setLook, setHair } from './sc_fig.js';
import { manWalking, boyStanding, aaiStanding } from './sc_fig2.js';
import { puriVista } from './sc_puri.js';
import { bundWorld, banyan, hut, FEET } from './sc_bund.js';
import { pitchView, tiltAt } from './sc_tilt.js';
import { macroStrip, nightCourt, floorTop, NIGHT_MAN } from './sc_end.js';
import { courtWorld, worldT, mapP, dressFolded, thali, bharaRest, castShadow, FLOOR_Y, patchX } from './sc_court.js';
const Q = new URLSearchParams(location.search), cv = document.getElementById('c'); cv.width = W; cv.height = H; const ctx = cv.getContext('2d');
const DUR = 70.7; window.DUR = DUR;
function off(x) { x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; x.filter = 'none'; x.clearRect(0, 0, W, H); }
// ———————— scene A: the courtyard (0 – 16.6) ————————
const CAMA = t => {   // slow push on the eldest; a push to the plate; a drift to her; then she looks up and we rise
  let x = 540, y = 960, z = 1;
  z = lerp(1, 1.07, ss(seg(t, 0, 5.6))); x = lerp(540, 470, ss(seg(t, 0, 5.6))); y = lerp(960, 990, ss(seg(t, 0, 5.6)));
  const p = eio(seg(t, 9.9, 12.9)); z = lerp(z, 1.75, p); x = lerp(x, 610, p); y = lerp(y, 1340, p);
  const q = eio(seg(t, 13.3, 15.0)); z = lerp(z, 1.5, q); x = lerp(x, 880, q); y = lerp(y, 1160, q);
  const r = eio(seg(t, 16.25, 18.35)); z = lerp(z, 1, ss(seg(t, 16.25, 17.3))); x = lerp(x, 540, r); y = lerp(y, -1260, r);
  return { x, y, z };
};
function sCourt(c, t, overlay = false) {
  const cam = CAMA(t), z = cam.z, P = (x, y) => mapP(cam, x, y);
  if (!overlay) { c.fillStyle = '#120a05'; c.fillRect(0, 0, W, H); }
  const gifts = { dress: ss(seg(t, 5.55, 5.95)), bhara: ss(seg(t, 7.75, 8.15)), thali: ss(seg(t, 10.2, 10.6)) };
  const drop = (a, h) => -(1 - eo(a)) * h;
  c.save(); worldT(c, cam); courtWorld(c, t, { shrink: (gifts.dress + gifts.bhara + gifts.thali) / 3, light: 1 }); c.restore();
  // boy (the eldest), in the sun, facing the window; the younger, kneeling just outside the light
  const B = P(410, 1335), G = P(930, 1348);
  castShadow(c, B[0], B[1], x => boyStanding(x, B[0], B[1], 1.9 * z, { flip: true, rim: 0, shade: 0, t }), .4);
  boyStanding(c, B[0], B[1], 1.9 * z, { flip: true, rimCol: '255,222,160', eye: 'open', tilt: .04 + .04 * Math.sin(t * .8), smile: .5, t, glow: .25, glowCol: '255,200,120', glowAt: [-120, -300] });
  const bp = P(290, 1352); bharaRest(c, bp[0], bp[1] + drop(gifts.bhara, 700) * z, .8 * z, gifts.bhara);
  const dp = P(560, 1352); dressFolded(c, dp[0], dp[1] + drop(gifts.dress, 700) * z, 1.0 * z, gifts.dress);
  const tp = P(610, 1425); thali(c, t, tp[0], tp[1] + drop(gifts.thali, 600) * z, 1.0 * z, { a: gifts.thali, steam: ss(seg(t, 10.8, 11.8)) });
  setLook({ saree: '#d8921c', sareeD: '#a86a12', border: '#dcae4e', skin: '#a8694a', skinD: '#7a4630' }); setHair('#16100c');
  const look = ss(seg(t, 15.0, 16.0));
  girlKneeling(c, G[0], G[1], 1.75 * z, { flip: true, open: [-.55, -.25 - .5 * look], tilt: -.04 - .1 * look, brow: .3, hands: [[70, -118], [88, -110]], rimCol: '255,214,150', rim: .55, shade: .5, glow: .5, glowCol: '255,176,100', glowAt: [-90, -250] });
  // a dark vignette: the younger is in the unlit part of the room
  const vg = c.createRadialGradient(400, 1000, 300, 540, 960, 1300); vg.addColorStop(0, 'rgba(10,4,2,0)'); vg.addColorStop(1, `rgba(10,4,2,${.55 * (1 - ss(seg(t, 16.25, 17.5)))})`); c.fillStyle = vg; c.fillRect(0, 0, W, H);
}
// ———————— scenes C + D: the bund; Aai and the boy; the long shadow; the banyan; the walk (21.0 – 46.9) ————————
const dusk = t => ss(seg(t, 25.0, 31.0));
const cam1 = t => 780 * eio(seg(t, 27.4, 30.6)), wm = t => 1150 + 150 * (t - 30.0);
const camX = t => { const a = cam1(t); return t < 30.0 ? a : a + (wm(t) - 380 - a) * ss(seg(t, 30.0, 32.2)); };
const pulse = (t, t0) => Math.exp(-Math.pow((t - t0 - .28) / .42, 2));
function sBund(c, t) {
  const d = dusk(t), cx = camX(t), S = 1.5, rim = d > .6 ? '255,190,110' : '255,216,150';
  bundWorld(c, t, cx, d);
  // the boy, Aai, and the boy's long shadow — he carries nothing; his shadow carries the pole
  const bx = 520 - cx, ax = 350 - cx;
  if (bx > -300 && bx < 1400) {
    const sk = lerp(1.0, 1.7, d), sq = lerp(.2, .1, d);
    castShadow(c, bx, FEET, x => manWalking(x, bx, FEET, 1.5 * S / 1.5 * 1.0, { ph: .7, load: 1, rim: 0, shade: 0, drop: 210, items: { front: { sari: 1 }, back: { books: 1 } }, bow: .1 }), .72 * (1 - .15 * d), { dir: -1, skew: sk, sq, blur: 5 });
    castShadow(c, ax, FEET, x => aaiStanding(x, ax, FEET, S, { reach: [117, -385], rim: 0, shade: 0 }), .4, { dir: -1, skew: sk, sq, blur: 6 });
    boyStanding(c, bx, FEET, S, { rimCol: rim, eye: 'open', tilt: -.12, smile: .3, hold: 1, glow: .2 * (1 - d), glowCol: '255,190,110', glowAt: [160, -300] });
    aaiStanding(c, ax, FEET, S, { reach: [(bx + 18 - ax) / S, (FEET - 392 * S + 12 - FEET) / S], rimCol: rim, stoop: .05 });
  }
  // the banyan passes the lens; the man comes out behind it
  const bnx = 393 + (757 - cx) * 1.25;
  if (t > 30.0) {
    const wx = wm(t) - cx, sari = ss(seg(t, 32.6, 33.4)), books = ss(seg(t, 36.5, 37.3)), wish = t < 41.0 ? -1 : ss(seg(t, 42.5, 43.3)), wapp = ss(seg(t, 41.0, 41.6));
    const load = .5 + .15 * sari + .15 * books + .2 * wapp, bow = lerp(.2, .05, ss(seg(t, 43.9, 45.2)));
    castShadow(c, wx, FEET + 6, x => manWalking(x, wx, FEET + 6, 1.2, { ph: wm(t) * .029, load, drop: 220, rim: 0, shade: 0, items: { front: { sari }, back: { books } }, bow }), .45, { dir: -1, skew: 1.2, sq: .2, blur: 6 });
    manWalking(c, wx, FEET + 6, 1.2, { ph: wm(t) * .029, load, bow, drop: 220, rimCol: '255,186,104', rim: .9, shade: .55, items: { front: { sari, books }, back: { wish } } });
    for (const t0 of [35.67, 39.95, 45.82]) { const p = pulse(t, t0); if (p > .01) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(wx + 40, 1000, 20, wx + 40, 1000, 520); g.addColorStop(0, `rgba(255,196,110,${.3 * p})`); g.addColorStop(1, 'rgba(255,150,60,0)'); c.fillStyle = g; c.fillRect(0, 300, W, 1300); c.restore(); } }
    const hs = eo(seg(t, 43.0, 45.4)); if (hs > 0) hut(c, lerp(1420, 880, hs), FEET + 8, lerp(.5, .8, hs), ss(seg(t, 43.4, 44.4)), t, 1);
  }
  banyan(c, bnx, d);
  // the light closes on the eldest at each “bada”: a soft vignette
  let vp = 0; for (const t0 of [35.67, 39.95, 45.82]) vp = Math.max(vp, pulse(t, t0)); if (vp > .01) { const vg = c.createRadialGradient(420, 1000, 260, 540, 960, 1300); vg.addColorStop(0, 'rgba(10,4,2,0)'); vg.addColorStop(1, `rgba(10,4,2,${.5 * vp})`); c.fillStyle = vg; c.fillRect(0, 0, W, H); }
}
function veil(c, a) {   // the cloth close to the lens, out of focus: cream, with a faint fall of folds
  if (a <= 0) return; c.save(); c.globalAlpha *= a; let g = c.createLinearGradient(0, 0, W, 0); g.addColorStop(0, '#e2d6bc'); g.addColorStop(.35, '#f4ecd6'); g.addColorStop(.7, '#eadfc4'); g.addColorStop(1, '#d8cbb0'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.fillStyle = 'rgba(120,96,60,.10)'; for (let k = 0; k < 9; k++) { c.beginPath(); c.moveTo(k * 130 - 40, 0); c.bezierCurveTo(k * 130 + 60, 600, k * 130 - 60, 1300, k * 130 + 20, H); c.lineTo(k * 130 + 70, H); c.bezierCurveTo(k * 130 - 10, 1300, k * 130 + 120, 600, k * 130 + 30, 0); c.fill(); }
  c.restore();
}
function cloth(c, t) {   // 20.6–22.1: we go in on the nearest carrier's white kurta until it is all cloth; the cloth is Aai's white sari, and we draw back out of it
  const a = seg(t, 20.6, 21.45), b = seg(t, 21.45, 22.1);
  if (t < 21.45) { const Z = Math.exp(Math.log(5) * eio(a)); c.save(); c.translate(120, 1150); c.scale(Z, Z); c.translate(-120, -1150); sRise(c, t, true); c.restore(); veil(c, ss(seg(t, 20.95, 21.45))); }
  else { const Z = Math.exp(Math.log(2.6) * (1 - eio(b))); c.save(); c.translate(350, 960); c.scale(Z, Z); c.translate(-350, -960); sBund(c, t); c.restore(); veil(c, 1 - ss(seg(t, 21.5, 22.05))); }
}
// ———————— scene E: the macro strip (46.4 – 59.9), F/G: the night courtyard and the floor from above (59.3 – 70.7) ————————
const camE = t => { if (t <= 53.35) return 540; if (t < 55.25) { const u = (t - 53.35) / 1.9, p0 = 540, v0 = 0, p1 = 3500, v1 = 606 * 1.9, h = u * u * u, h2 = u * u; return (2 * h - 3 * h2 + 1) * p0 + (h - 2 * h2 + u) * v0 + (-2 * h + 3 * h2) * p1 + (h - h2) * v1; } return 3500 + (t - 55.25) * 606; };
function sMacro(c, t) {
  const pz = 1 + .1 * eio(seg(t, 46.9, 53.3)) * (1 - ss(seg(t, 53.3, 54.2)));
  c.save(); c.translate(540, 900); c.scale(pz, pz); c.translate(-540, -900);
  macroStrip(c, t, camE(t), { dress: ss(seg(t, 49.4, 49.95)), p1: ss(seg(t, 51.7, 52.2)), p2: ss(seg(t, 52.35, 52.85)), steam: 1, lamp: .3 });
  c.restore();
}
function bloom(c, a, cx, cy, k) { if (a <= 0) return; c.save(); c.globalAlpha *= a; const r = lerp(90, 2200, k), g = c.createRadialGradient(cx, cy, 0, cx, cy, r); g.addColorStop(0, 'rgba(255,240,200,1)'); g.addColorStop(.35, 'rgba(255,206,130,.95)'); g.addColorStop(1, 'rgba(255,170,90,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore(); }
function sNightG(c, t) {
  const k = ss(seg(t, 62.9, 65.0)), tk = seg(t, 65.8, 67.3);
  if (tk <= 0) { nightCourt(c, t, { k, zoom: Math.exp(Math.log(4.2) * (1 - eio(seg(t, 59.35, 60.6)))), zc: [800, 1016] }); return; }
  const WC = sNightG.WC || (sNightG.WC = mk(W, H)), GC = sNightG.GC || (sNightG.GC = mk(W, H)), wx = WC.getContext('2d'), gx = GC.getContext('2d');
  off(wx); nightCourt(wx, t, { k: 1, zoom: 1 }); off(gx); floorTop(gx, t); pitchView(c, WC, GC, { ...tiltAt(tk, H, 1200), gW: W, bg: '#150a05' });
}
// ———————— captions (English gloss; Cormorant Garamond, one gold italic word) ————————
const CAPS = [
  [0.25, 4.35, ['For the *younger* ones of the house,', 'the most unfair day of the year…']],
  [4.5, 5.7, ['*Prathamashtami*.']],
  [5.75, 7.7, ['A new dress — for the *eldest*.']],
  [7.9, 10.1, ['The uncle’s *bhara* — for the eldest.']],
  [10.3, 13.4, ['Even the turmeric-leaf *enduri* —', 'for the eldest.']],
  [13.6, 15.2, ['And the *younger*?']],
  [15.3, 16.5, ['Just *watches*.']],
  [16.55, 21.1, ['Even to *Mahaprabhu*, the bhara comes', 'from his maternal home, *Niali*!']],
  [21.45, 23.3, ['But why only the *eldest*?']],
  [23.6, 24.75, ['Aai used to *say*—']],
  [24.85, 27.2, ['“The uncle’s bhara comes to the *eldest*…”']],
  [27.35, 30.4, ['because one day, the *house’s* load', 'will be carried by him too.']],
  [30.6, 32.3, ['And he truly *did*.']],
  [32.55, 35.5, ['Who bought Maa a sari with', 'his *first salary*?']],
  [35.6, 36.4, ['The *eldest*.']],
  [36.5, 39.7, ['Who said, “I’ll pay the *fees*,”', 'for the younger one’s studies?']],
  [39.9, 40.7, ['That *eldest*.']],
  [41.0, 43.8, ['Who told his own wishes, “*later*” —']],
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
  parts.forEach((p, j) => { if (!p) return; c.font = fnt(j); c.fillStyle = j % 2 ? '#f0c672' : '#f6ecdc'; c.shadowColor = 'rgba(8,3,2,.85)'; c.shadowBlur = 10; c.shadowOffsetY = 1.5; c.fillText(p, x, y); c.shadowBlur = 3; c.shadowOffsetY = 0; c.fillText(p, x, y); x += ws[j]; });
}
function captions(c, t) {
  if (Q.get('cap') === '0') return;
  for (const [a, b, lines] of CAPS) { const k = ss(seg(t, a - .05, a + .3)) * (1 - ss(seg(t, b - .28, b + .02))); if (k <= 0) continue;
    c.save(); c.globalAlpha = k; c.textAlign = 'left'; c.textBaseline = 'alphabetic'; const dy = (1 - eo(seg(t, a - .05, a + .5))) * 10;
    lines.forEach((ln, i) => capLine(c, ln, 1452 - (lines.length - 1 - i) * 62 + dy, ln.length > 38 ? .92 : 1)); c.restore(); }
}
function title(c, t) {   // the day's name, gilded into the wall as it is spoken
  const k = ss(seg(t, 4.45, 5.1)) * (1 - ss(seg(t, 6.6, 7.4))); if (k <= 0) return;
  c.save(); c.globalAlpha *= k; c.textAlign = 'center'; c.textBaseline = 'middle'; c.shadowColor = 'rgba(40,14,0,.9)'; c.shadowBlur = 22; c.font = '700 104px "OdiaSerif"';
  const g = c.createLinearGradient(0, 250, 0, 350); g.addColorStop(0, '#fff2c4'); g.addColorStop(.5, '#f0c35e'); g.addColorStop(1, '#b8801e'); c.fillStyle = g; c.fillText('ପ୍ରଥମାଷ୍ଟମୀ', 540, 300 + (1 - eo(k)) * 14); c.shadowBlur = 0; c.fillText('ପ୍ରଥମାଷ୍ଟମୀ', 540, 300 + (1 - eo(k)) * 14);
  c.restore();
}
let GRAIN; function grain(c, t) {
  if (!GRAIN) { GRAIN = mk(512, 512); const g = GRAIN.getContext('2d'), d = g.createImageData(512, 512); for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (hh(i * .25 + .5) - .5) * 120; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); }
  const f = Math.floor(t * 30), ox = (f * 197) % 512, oy = (f * 311) % 512; c.save(); c.globalCompositeOperation = 'overlay'; c.globalAlpha = .07; c.fillStyle = c.createPattern(GRAIN, 'repeat'); c.translate(-ox, -oy); c.fillRect(ox, oy, W, H); c.restore();
}
function sRise(c, t, noCourt = false) {   // 16.2–21.4: she looks up, the camera rises up the wall over the roof into the sunrise; Srimandir; the bhara arrives
  const u = seg(t, 16.25, 18.35), push = eio(seg(t, 18.5, 21.4));
  puriVista(c, t, { push, car: eio(seg(t, 17.6, 21.2)) * .9 });
  if (u < 1 && !noCourt) sCourt(c, t, true);
}
window.render = t0 => {
  const t = t0; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  try { if (Q.get('scene') === 'puri') puriVista(ctx, t, { push: +(Q.get('push') || 0), car: +(Q.get('car') || 0) }); else { if (t < 16.25) sCourt(ctx, t); else if (t < 20.6) sRise(ctx, t); else if (t < 22.1) cloth(ctx, t); else if (t < 47.6) { sBund(ctx, t); if (t > 46.2) { const bk = ss(seg(t, 46.2, 46.85)) * (1 - ss(seg(t, 46.9, 47.6))); if (t > 46.8) { ctx.save(); ctx.globalAlpha = ss(seg(t, 46.8, 47.5)); sMacro(ctx, t); ctx.restore(); } bloom(ctx, bk, 880, 1280, ss(seg(t, 46.2, 46.9))); } } else if (t < 59.9) { sMacro(ctx, t); if (t > 59.35) { ctx.save(); ctx.globalAlpha = ss(seg(t, 59.35, 59.9)); sNightG(ctx, t); ctx.restore(); } } else sNightG(ctx, t); title(ctx, t); grain(ctx, t); captions(ctx, t); } } catch (e) { console.error('RENDER ' + e.stack); throw e; }
};
(async () => {
  for (const f of ['italic 600 56px "CormorantG"', '600 50px "CormorantG"', '700 52px "OdiaSerif"', '700 46px "InterT"']) await document.fonts.load(f, f.includes('Odia') ? 'ଅଆଇ ପ୍ରଥମାଷ୍ଟମୀ' : 'Ab');
  if (Q.get('t')) window.render(+Q.get('t'));
  window.READY = true;
})();
