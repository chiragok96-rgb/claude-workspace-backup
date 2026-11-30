// 36.3 – 70.7: the notebook (fees) → the paper plane over a night city (wishes put off) → the doorway again (what he gets) → golden hour (trust).
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, load } from './common.js';
const ei = x => { x = clamp(x); return x * x * x; };
import { P, ell, cam, KEYS, paper, texture, basket, pole as poleSheet, hand, chitaArch, archP, FIBP, BLOTP, pat } from './sc_v3.js';
import * as B from './body.js';
const catmull = (pts, u) => { const n = pts.length - 1, f = clamp(u) * n, i = Math.min(n - 1, Math.floor(f)), t = f - i, g = k => pts[clamp(k, 0, n)], p0 = g(i - 1), p1 = g(i), p2 = g(i + 1), p3 = g(i + 2);
  return p1.map((_, d) => .5 * ((2 * p1[d]) + (-p0[d] + p2[d]) * t + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * t * t + (-p0[d] + 3 * p1[d] - 3 * p2[d] + p3[d]) * t * t * t)); };
// ———————————————— the notebook ————————————————
function ruled(c, x, y, w, h) { c.save(); c.strokeStyle = 'rgba(80,110,170,.35)'; c.lineWidth = 1.6; for (let k = 1; k < 17; k++) { c.beginPath(); c.moveTo(x + 18, y + 40 * k); c.lineTo(x + w - 18, y + 40 * k); c.stroke(); } c.strokeStyle = 'rgba(190,60,50,.4)'; c.beginPath(); c.moveTo(x + 52, y); c.lineTo(x + 52, y + h); c.stroke(); c.restore(); }
function scribble(c, x, y, w, rows, neat, seed) {   // handwriting-like strokes that grow steadier over the years (never legible text)
  c.save(); c.strokeStyle = '#1f2a5a'; c.lineCap = 'round'; c.lineWidth = 2.6;
  for (let r = 0; r < rows; r++) { let cx = x + 6; const yy = y + r * 40 + 30; c.beginPath(); c.moveTo(cx, yy);
    while (cx < x + w - 30 - hh(r + seed) * 90) { const wd = 10 + 14 * hh(cx + r + seed); const jit = (1 - neat) * 12; c.quadraticCurveTo(cx + wd * .5, yy - 12 - (hh(cx * 3 + r) * 12 + jit) * (1 - neat * .5), cx + wd, yy + (hh(cx + 2) - .5) * jit); cx += wd + (hh(cx * 7) < .18 ? 12 : 1); }
    c.stroke(); }
  c.restore();
}
function doodle(c, x, y, idx) {
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
  if (idx === 0) { c.strokeStyle = '#d4552a'; c.lineWidth = 5; c.beginPath(); c.moveTo(x - 50, y + 40); c.lineTo(x - 50, y - 10); c.lineTo(x, y - 52); c.lineTo(x + 50, y - 10); c.lineTo(x + 50, y + 40); c.closePath(); c.stroke(); c.strokeStyle = '#e0a020'; c.beginPath(); c.arc(x + 86, y - 56, 16, 0, 7); c.stroke(); }
  if (idx === 1) { c.fillStyle = '#1a2250'; c.beginPath(); c.arc(x, y, 16, 0, 7); c.fill(); for (let k = 0; k < 7; k++) { c.beginPath(); c.arc(x + 30 * Math.cos(k * 2.2) * (1 + k * .15), y + 22 * Math.sin(k * 2.2) * (1 + k * .15), 2 + hh(k) * 4, 0, 7); c.fill(); } }
  if (idx === 2) { c.strokeStyle = '#2a3a7a'; c.lineWidth = 2.4; c.beginPath(); c.arc(x, y, 46, 0, 7); c.moveTo(x - 46, y); c.lineTo(x + 46, y); c.moveTo(x, y - 46); c.lineTo(x, y + 46); c.stroke(); c.beginPath(); c.moveTo(x - 90, y + 70); c.lineTo(x - 20, y + 56); c.lineTo(x + 50, y + 74); c.lineTo(x + 100, y + 60); c.stroke(); }
  if (idx === 3) { c.fillStyle = '#e8a020'; for (let k = 0; k < 9; k++) { c.save(); c.translate(x, y); c.rotate(k * .7); c.beginPath(); c.ellipse(0, -26, 9, 22, 0, 0, 7); c.fill(); c.restore(); } c.fillStyle = '#a8501a'; c.beginPath(); c.arc(x, y, 10, 0, 7); c.fill(); }
  c.restore();
}
function pageArt(c, x, y, w, h, idx) { c.fillStyle = '#f3ead6'; c.fillRect(x, y, w, h); ruled(c, x, y, w, h); scribble(c, x + 62, y + 190, w - 90, 8 - (idx > 1 ? 0 : 3), clamp(idx / 4), idx * 11); doodle(c, x + w * .5, y + 110, idx % 4); }
const PG = { x: 540, y: 470, w: 420, h: 640 };
function flipPages(c, t, showLeft = true) {
  const tf = [37.9, 38.3, 38.7, 39.1], dur = .34;
  const n = tf.filter(a => t >= a + dur).length, idx = Math.min(n, 4);
  // left: the last flipped page's back (mirrored marks); right: the next page
  c.save(); c.globalAlpha *= showLeft; if (showLeft > 0) { c.fillStyle = '#f0e6cf'; c.fillRect(PG.x - PG.w, PG.y, PG.w, PG.h); ruled(c, PG.x - PG.w, PG.y, PG.w, PG.h); } if (showLeft > 0 && n > 0) { scribble(c, PG.x - PG.w + 40, PG.y + 190, PG.w - 90, 6, clamp((n - 1) / 4), n * 5); doodle(c, PG.x - PG.w * .5, PG.y + 110, (n + 1) % 4); } c.restore();
  pageArt(c, PG.x, PG.y, PG.w, PG.h, idx);
  const k = tf.findIndex(a => t >= a && t < a + dur);
  if (k >= 0) { const u = eio((t - tf[k]) / dur), ang = u * Math.PI, sx = Math.cos(ang);
    c.save(); c.translate(PG.x, 0); c.scale(sx, 1); c.translate(-PG.x, 0);
    if (sx >= 0) { pageArt(c, PG.x, PG.y, PG.w, PG.h, k); } else { c.save(); c.translate(PG.x, 0); c.scale(-1, 1); c.translate(-PG.x, 0); c.fillStyle = '#f0e6cf'; c.fillRect(PG.x, PG.y, PG.w, PG.h); ruled(c, PG.x, PG.y, PG.w, PG.h); scribble(c, PG.x + 40, PG.y + 190, PG.w - 90, 6, clamp(k / 4), k * 5 + 3); c.restore(); }
    const sh = 1 - Math.abs(sx); c.fillStyle = `rgba(30,10,4,${.3 * sh})`; c.fillRect(PG.x, PG.y, PG.w, PG.h); c.restore(); }
}
function coin(c, x, y, r, a = 1) { c.save(); c.globalAlpha *= a; const g = c.createRadialGradient(x - r * .3, y - r * .3, 1, x, y, r); g.addColorStop(0, '#fff0b0'); g.addColorStop(.6, '#e0a830'); g.addColorStop(1, '#8a5a14'); c.shadowColor = 'rgba(0,0,0,.45)'; c.shadowBlur = 6; c.shadowOffsetY = 3; c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.shadowColor = 'transparent'; c.fillStyle = 'rgba(70,40,6,.7)'; c.fillRect(x - r * .2, y - r * .2, r * .4, r * .4); c.strokeStyle = 'rgba(255,240,180,.6)'; c.lineWidth = 2; c.beginPath(); c.arc(x, y, r * .8, 0, 7); c.stroke(); c.restore(); }
export function sceneN(c, t) {
  pat();
  const [wx, wy, z, sy] = KEYS(t, [[36.3, 750, 790, 3.4, 800], [37.4, 540, 800, 1.0, 800], [39.9, 540, 790, 1.06, 800], [41.4, 540, 800, 1.1, 800]]);
  c.save(); cam(c, wx, wy, z, 540, sy);
  // the desk: dark teak planks, a warm lamp pool
  c.fillStyle = '#2a140a'; c.fillRect(-400, -400, W + 800, H + 800);
  for (let k = 0; k < 14; k++) { c.fillStyle = k % 2 ? 'rgba(80,40,18,.28)' : 'rgba(10,4,2,.28)'; c.fillRect(-400, -400 + k * 220, W + 800, 220); c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(-400, -400 + k * 220, W + 800, 3); }
  texture(c, P(p => p.rect(-400, -400, W + 800, H + 800)), FIBP, .3);
  const lg = c.createRadialGradient(540, 760, 60, 540, 800, 900); lg.addColorStop(0, 'rgba(255,200,120,.35)'); lg.addColorStop(1, 'rgba(255,160,80,0)'); c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = lg; c.fillRect(-400, -400, W + 800, H + 800); c.restore();
  // the notebook: shadow, cover edge, pages
  const open = eio(seg(t, 37.15, 37.75)), cx0 = 540;
  c.save(); c.shadowColor = 'rgba(0,0,0,.55)'; c.shadowBlur = 40; c.shadowOffsetY = 18; c.fillStyle = '#7a1812'; c.fillRect(open > .5 ? PG.x - PG.w - 14 : PG.x, PG.y - 12, open > .5 ? 2 * PG.w + 28 : PG.w + 14, PG.h + 24); c.restore();
  if (open > 0) flipPages(c, t, ss(seg(open, .5, .66)));
  // the cover: red with a gold frame, its spine stitched; it swings open around the spine
  const cs = Math.cos(open * Math.PI), showFront = cs >= 0;
  c.save(); c.translate(cx0, 0); c.scale(cs, 1); c.translate(-cx0, 0);
  if (showFront) { c.fillStyle = '#b3241c'; c.fillRect(PG.x, PG.y - 12, PG.w + 14, PG.h + 24); const gg = c.createLinearGradient(PG.x, 0, PG.x + PG.w, 0); gg.addColorStop(0, 'rgba(60,6,4,.4)'); gg.addColorStop(.3, 'rgba(255,170,110,.12)'); gg.addColorStop(1, 'rgba(255,200,140,.3)'); c.fillStyle = gg; c.fillRect(PG.x, PG.y - 12, PG.w + 14, PG.h + 24);
    c.strokeStyle = '#e3b65a'; c.lineWidth = 6; c.strokeRect(PG.x + 34, PG.y + 26, PG.w - 56, PG.h - 40); c.fillStyle = '#e3b65a'; c.fillRect(PG.x + 120, PG.y + 120, 190, 8); c.fillRect(PG.x + 150, PG.y + 140, 130, 5);
    texture(c, P(p => p.rect(PG.x, PG.y - 12, PG.w + 14, PG.h + 24)), FIBP, .25); }
  else { c.fillStyle = '#e9dcc0'; c.fillRect(PG.x, PG.y - 12, PG.w + 14, PG.h + 24); }
  c.restore();
  // the fee: coins fall onto a brass tray beside the notebook
  c.save(); const tray = P(p => ell(p, 830, 1232, 112, 112)); c.fillStyle = '#b8862a'; c.fill(tray); c.strokeStyle = '#6a4a12'; c.lineWidth = 6; c.stroke(tray); c.fillStyle = 'rgba(0,0,0,.28)'; c.beginPath(); c.arc(830, 1232, 86, 0, 7); c.fill(); c.restore();
  const spots = [[800, 1222], [862, 1212], [830, 1254], [816, 1198], [860, 1258], [790, 1262]];
  for (let k = 0; k < 6; k++) { const te = 37.2 + k * .26, f = seg(t, te - .4, te); if (f <= 0) continue; const e = 1 - Math.pow(1 - f, 3), by = Math.abs(Math.sin(Math.max(0, seg(t, te, te + .3)) * Math.PI)) * 10 * (1 - seg(t, te, te + .3)); coin(c, spots[k][0], spots[k][1] - (1 - e) * 700 - by, 34); }
  c.restore();
  const bs = c.createLinearGradient(0, 1250, 0, 1920); bs.addColorStop(0, 'rgba(10,4,2,0)'); bs.addColorStop(.35, 'rgba(10,4,2,.7)'); bs.addColorStop(1, 'rgba(10,4,2,.9)'); c.fillStyle = bs; c.fillRect(0, 1250, W, 670);
}
// the torn page → plane (screen space)
export function tearPage(c, t) {   // 39.95 – 40.9: the last page lifts at a corner, tears free, folds
  if (t < 39.95 || t > 41.1) return;
  const lift = eio(seg(t, 39.95, 40.45)), fold = eio(seg(t, 40.45, 40.95)), px = 750, py = 790;
  c.save(); c.translate(px, py - 40 * lift); c.rotate(lerp(0, -.22, lift)); c.scale(lerp(1, 1.12, lift), 1);
  const w = lerp(420, 200, fold), h = lerp(640, 330, fold);
  c.shadowColor = 'rgba(0,0,0,.45)'; c.shadowBlur = 24 * lift; c.shadowOffsetY = 14 * lift; c.fillStyle = '#f6eedb'; c.globalAlpha *= 1 - ss(seg(t, 40.85, 41.1)); c.fillRect(-w / 2, -h / 2, w, h);
  c.shadowColor = 'transparent'; ruled(c, -w / 2, -h / 2, w, h); if (fold > .1) { c.strokeStyle = 'rgba(120,100,70,.6)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-w / 2, 0); c.lineTo(w / 2, 0); c.stroke(); }
  if (lift > .5 && lift < 1) { c.fillStyle = 'rgba(0,0,0,.18)'; c.beginPath(); c.moveTo(w / 2 - 40, -h / 2); c.lineTo(w / 2, -h / 2 + 40); c.lineTo(w / 2, -h / 2); c.fill(); }
  c.restore();
}
export function planeAt(t) { return t; }
export function drawPlane(c, x, y, s, rot, a = 1) {
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.globalAlpha *= a; c.shadowColor = 'rgba(0,0,0,.4)'; c.shadowBlur = 16; c.shadowOffsetY = 10;
  const tri = (pts, col) => { c.beginPath(); c.moveTo(...pts[0]); pts.slice(1).forEach(q => c.lineTo(...q)); c.closePath(); c.fillStyle = col; c.fill(); };
  tri([[110, 0], [-80, -100], [-50, 0]], '#fbf5e6'); tri([[110, 0], [-80, 100], [-50, 0]], '#e2d7bd'); c.shadowColor = 'transparent'; tri([[110, 0], [-50, 0], [-80, 16], [-70, 30]], '#cfc2a2');
  c.strokeStyle = 'rgba(80,110,170,.4)'; c.lineWidth = 2; for (let k = 1; k < 4; k++) { c.beginPath(); c.moveTo(60 - k * 30, -k * 22); c.lineTo(-40 - k * 10, -k * 20); c.stroke(); }
  c.restore();
}
// ———————————————— the night city ————————————————
export const WIN4 = { x: 760, y: 440 };   // the arch window of home (top of its arch); at z = 8.333 it IS the doorway's inner arch
export function cityCam(t) { return KEYS(t, [[40.8, 540, 960, 1.0, 960], [44.2, 540, 940, 1.08, 960], [46.6, 760, 440, 8.333, 410]]); }
export function planePath(t) {
  const w = (tt) => { const [wx, wy, z, sy] = cityCam(tt); return [540 + z * (760 - wx), sy + z * (500 - wy)]; };
  const ks = [[40.85, 700, 800], [41.3, 830, 610], [41.9, 600, 440], [42.4, 330, 520], [42.75, 190, 790], [43.3, 380, 880], [43.9, 620, 690], [44.6, ...w(44.9)]];
  if (t < 40.85) return null;
  const u = (t - 40.85) / (44.6 - 40.85); const q = ks.map(k => [k[1], k[2]]); const tt = ks.map(k => (k[0] - 40.85) / (44.6 - 40.85));
  let i = 0; while (i < tt.length - 2 && u > tt[i + 1]) i++; const f = clamp((u - tt[i]) / (tt[i + 1] - tt[i])); const ff = ss(f) * .4 + f * .6;
  const pos = catmull(q, (i + ff) / (q.length - 1)), nxt = catmull(q, clamp((i + ff) / (q.length - 1) + .01));
  const rot = Math.atan2(nxt[1] - pos[1], nxt[0] - pos[0]);
  if (t > 44.6) { const [x, y] = w(t); return { x, y, s: lerp(.5, .05, ss(seg(t, 44.6, 45.2))), rot: -.3, a: 1 - ss(seg(t, 44.9, 45.2)) }; }
  return { x: pos[0], y: pos[1], s: lerp(.9, .5, ss(seg(t, 40.85, 44.4))) , rot, a: 1 };
}
const bld = (c, x, w, top, base, col, win, seed, a = 1) => { c.fillStyle = col; c.fillRect(x, top, w, base - top); if (win) for (let r = 0; r < (base - top) / 46 - 1; r++) for (let q = 0; q < w / 38 - 1; q++) if (hh(seed + r * 7 + q * 3 + x) < win) { c.fillStyle = `rgba(255,206,120,${.55 + .35 * hh(r + q + x)})`; c.fillRect(x + 14 + q * 38, top + 20 + r * 46, 16, 22); } };
export function sceneC2(c, t) {
  const [wx, wy, z, sy] = cityCam(t);
  c.save(); cam(c, wx, wy, z, 540, sy);
  const g = c.createLinearGradient(0, -400, 0, 1300); g.addColorStop(0, '#0a0f2e'); g.addColorStop(.6, '#1e2460'); g.addColorStop(1, '#5a3a5a'); c.fillStyle = g; c.fillRect(-4000, -4000, 9000, 9000);
  for (let k = 0; k < 70; k++) { c.fillStyle = `rgba(255,244,210,${.4 + .5 * Math.sin(t * 2 + k)})`; c.fillRect(hh(k) * 1080, hh(k + 9) * 900, 2.4, 2.4); }
  c.fillStyle = '#efe2bc'; c.beginPath(); c.arc(190, 250, 46, 0, 7); c.fill(); c.fillStyle = '#12184a'; c.beginPath(); c.arc(212, 238, 42, 0, 7); c.fill();
  const dr = (t - 40.8) * 8;
  for (let k = -1; k < 9; k++) bld(c, k * 150 - (dr * .4 % 150), 120, 880 - 120 * hh(k + 3), 1260, '#222a68', .12, k + 11);
  for (let k = -1; k < 7; k++) bld(c, k * 190 - (dr * 1.0 % 190), 150, 820 - 150 * hh(k + 31) - 40, 1260, '#141a4c', .22, k + 5);
  // the shop: a lit window with his kite on a stand; its light goes out, a shutter lowers (“later”)
  const lit = 1 - ss(seg(t, 42.3, 42.8)), sh = eio(seg(t, 42.55, 43.1));
  bld(c, -20, 420, 640, 1260, '#0b1038', 0, 2); c.fillStyle = '#7a2a1a'; c.fillRect(-20, 640, 420, 38);
  for (let k = 0; k < 8; k++) { c.fillStyle = k % 2 ? '#f0dcb0' : '#a8261d'; c.fillRect(-20 + k * 52, 678, 52, 22); }
  const wg = c.createLinearGradient(0, 760, 0, 1010); wg.addColorStop(0, `rgba(255,214,140,${.2 + .8 * lit})`); wg.addColorStop(1, `rgba(255,150,70,${.2 + .7 * lit})`); c.fillStyle = '#1a1030'; c.fillRect(60, 760, 280, 250); c.fillStyle = wg; c.fillRect(66, 766, 268, 238);
  c.save(); c.globalAlpha = .25 + .75 * lit; c.translate(200, 890); c.rotate(.18); c.fillStyle = '#d8281e'; c.beginPath(); c.moveTo(0, -78); c.lineTo(48, 0); c.lineTo(0, 78); c.lineTo(-48, 0); c.closePath(); c.fill(); c.strokeStyle = '#6a1008'; c.lineWidth = 3; c.beginPath(); c.moveTo(0, -78); c.lineTo(0, 78); c.moveTo(-48, 0); c.lineTo(48, 0); c.stroke(); c.strokeStyle = '#f0dcb0'; c.beginPath(); c.moveTo(0, 78); for (let k = 1; k < 6; k++) c.lineTo(Math.sin(k * 1.2 + t * 3) * 10, 78 + k * 14); c.stroke(); c.restore();
  c.fillStyle = '#0b1038'; c.fillRect(66, 766, 268, 238 * sh);
  if (lit > .02) { c.save(); c.globalCompositeOperation = 'lighter'; const gl = c.createRadialGradient(200, 900, 10, 200, 900, 340); gl.addColorStop(0, `rgba(255,190,110,${.35 * lit})`); gl.addColorStop(1, 'rgba(255,150,70,0)'); c.fillStyle = gl; c.fillRect(-200, 560, 800, 700); c.restore(); }
  // home: a small house far on the right; its arched window warms on “home”, wrapped in the same nested paper arches as the doorway
  bld(c, 640, 250, 560, 1260, '#0b1038', 0, 9); c.fillStyle = '#0b1038'; c.beginPath(); c.moveTo(620, 560); c.lineTo(765, 440 - 30); c.lineTo(910, 560); c.closePath(); c.fill();
  const hm = ss(seg(t, 43.8, 44.6)), flood = ss(seg(t, 45.0, 46.5)); c.fillStyle = `rgba(233,216,178,${flood})`; c.fillRect(-4000, -4000, 9000, 4000 + 541); const cols = ['#e2cb98', '#d2ae6c', '#b8864a', '#8a5530'], ins = [0, 44, 84, 120];
  const AR = (i) => P(p => archP(p, i / 8.333, 48, 760, 440 + 30 + 18 * 0, 541));
  for (let k = 3; k >= 0; k--) { c.save(); c.globalAlpha = .25 + .75 * Math.max(hm, flood); c.fillStyle = cols[k]; c.fill(P(p => archP(p, ins[k] / 8.333 * 1, 400 / 8.333, 760, 440 + 400 / 8.333 - 0, 541)), 'evenodd'); c.restore(); }
  const inner = P(p => archP(p, 150 / 8.333, 400 / 8.333, 760, 440 + 400 / 8.333, 541)); const ig = c.createRadialGradient(760, 500, 4, 760, 520, 40); ig.addColorStop(0, '#ffb060'); ig.addColorStop(1, '#4a1f10'); c.save(); c.fillStyle = '#12082a'; c.fill(inner); c.globalAlpha = .35 + .65 * hm; c.fillStyle = ig; c.fill(inner); c.restore();
  c.save(); c.globalCompositeOperation = 'lighter'; const hg = c.createRadialGradient(760, 500, 4, 760, 500, 160); hg.addColorStop(0, `rgba(255,180,100,${.5 * hm})`); hg.addColorStop(1, 'rgba(255,150,70,0)'); c.fillStyle = hg; c.fillRect(500, 260, 520, 520); c.restore();
  c.fillStyle = '#080c2a'; c.fillRect(-4000, 1260, 9000, 4000);
  c.restore();
}
// ———————————————— the doorway again: what he gets ————————————————
function kurta(c, x, y, s, a = 1) { c.save(); c.globalAlpha *= a; c.translate(x, y); c.scale(s, s); const k = P(p => { p.moveTo(-34, -120); p.quadraticCurveTo(0, -96, 34, -120); p.lineTo(80, -104); p.lineTo(150, -40); p.lineTo(120, -6); p.lineTo(78, -44); p.lineTo(84, 130); p.quadraticCurveTo(0, 142, -84, 130); p.lineTo(-78, -44); p.lineTo(-120, -6); p.lineTo(-150, -40); p.lineTo(-80, -104); p.closePath(); }); paper(c, k, '#a8261d', 1.4); c.save(); c.clip(k); c.fillStyle = '#e3b65a'; c.fillRect(-100, 112, 200, 26); c.fillRect(-6, -110, 12, 110); c.restore(); c.restore(); }
function leafPair(c, x, y, s, a = 1) { c.save(); c.globalAlpha *= a; c.translate(x, y); c.scale(s, s); for (const [dx, dy, r] of [[-46, 4, -.2], [38, -6, .15]]) { c.save(); c.translate(dx, dy); c.rotate(r); const l = P(p => { p.moveTo(-80, 0); p.quadraticCurveTo(0, -50, 80, 0); p.quadraticCurveTo(0, 50, -80, 0); p.closePath(); }); paper(c, l, '#5f7b2e', 1.2); c.strokeStyle = 'rgba(40,60,20,.55)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-80, 0); c.lineTo(80, 0); c.stroke(); c.restore(); } c.restore(); }
function weight(c, x, y, r, a = 1) { c.save(); c.globalAlpha *= a; const g = c.createRadialGradient(x - r * .3, y - r * .3, 2, x, y, r); g.addColorStop(0, '#fff0b0'); g.addColorStop(.55, '#e0a830'); g.addColorStop(1, '#8a5a14'); c.shadowColor = 'rgba(40,10,0,.5)'; c.shadowBlur = 10; c.shadowOffsetY = 5; c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(110,70,10,.7)'; c.lineWidth = 3; for (const k of [.78, .5, .24]) { c.beginPath(); c.arc(x, y, r * k, 0, 7); c.stroke(); } c.restore(); }
const EVB = { sari: 47.55, book: 48.1, box: 48.65, kite: 49.15, dress: 49.55, enduri: 51.85, w1: 55.3, w2: 56.62, w3: 57.93 };
const STEP = { sari: .05, book: .04, box: .04, kite: .03, dress: -.05, enduri: -.035, w1: .07, w2: .07, w3: .07 };
function poleAng(t) { let a = 0.0; for (const k in EVB) { const te = EVB[k]; a += STEP[k] * ss(seg(t, te - .08, te + .2)); if (t > te) a += STEP[k] * .55 * Math.exp(-(t - te) * 3.2) * Math.sin((t - te) * 15); } return a; }
export const SUN = { x: 540, y: 930, r: 330 };
function drop(t, te, rest, from = 520) { const f = seg(t, te - .5, te); return rest - (1 - eo(f)) * from; }
export function sceneK(c, t) {
  pat();
  const [wx, wy, z, sy] = KEYS(t, [[46.8, 540, 850, 1.0, 850], [50.5, 540, 850, 1.04, 850], [53.6, 520, 880, 1.16, 860], [55.0, 540, 900, 1.2, 860], [58.4, 540, 900, 1.1, 860], [60.0, 540, 900, 0.92, 860]]);
  c.save(); cam(c, wx, wy, z, 540, sy);
  c.fillStyle = '#e7d5ae'; c.fillRect(-400, -400, W + 800, H + 800); chitaArch(c);
  paper(c, P(p => p.rect(-400, 1250, W + 800, 900)), '#6b2716', 2.4);
  const fg = c.createLinearGradient(0, 1250, 0, 1920); fg.addColorStop(0, 'rgba(0,0,0,0)'); fg.addColorStop(1, 'rgba(20,6,2,.8)'); c.fillStyle = fg; c.fillRect(-400, 1250, W + 800, 900);
  const px = 540, py = 470, L = 740, ang = poleAng(t) * 1.0 + .006 * Math.sin(t * 1.3);
  c.save(); c.globalCompositeOperation = 'lighter'; for (let k = 0; k < 30; k++) { const x = 330 + hh(k) * 420 + Math.sin(t * .7 + k) * 16, y = 1230 - ((t * (22 + 14 * hh(k + 3)) + hh(k + 9) * 800) % 760); c.fillStyle = `rgba(255,214,150,${.28 * (.5 + .5 * Math.sin(t * 1.6 + k * 2))})`; c.beginPath(); c.arc(x, y, 2 + 2.4 * hh(k + 5), 0, 7); c.fill(); } c.restore();
  const exx = k => px + Math.cos(ang) * k * L / 2 * .93, eyy = k => py + Math.sin(ang) * k * L / 2 * .93;
  const lb = [exx(-1), eyy(-1)], rb = [exx(1), eyy(1)], lt = lb[1] + 190 * 1.0, rt = rb[1] + 190 * .95;
  basket(c, lb[0], lb[1], 1.0, 0, null); basket(c, rb[0], rb[1], .95, 0, null);
  // what he carries home (right basket) and what he gets (left)
  const R = (te, fn) => { if (t < te - .5) return; fn(); };
  R(EVB.sari, () => { const y = drop(t, EVB.sari, rt - 34); paper(c, P(p => p.roundRect(rb[0] - 80, y, 110, 40, 8)), '#b3241c', 1.4); c.fillStyle = '#e3b65a'; c.fillRect(rb[0] - 80, y + 26, 110, 7); });
  R(EVB.book, () => { const y = drop(t, EVB.book, rt - 58); paper(c, P(p => p.roundRect(rb[0] + 10, y, 74, 48, 6)), '#7a1812', 1.4); c.fillStyle = '#f3ead6'; c.fillRect(rb[0] + 16, y + 40, 62, 5); });
  R(EVB.box, () => { const y = drop(t, EVB.box, rt - 84); paper(c, P(p => p.rect(rb[0] - 40, y, 70, 50)), '#d9a23c', 1.4); c.fillStyle = '#a8261d'; c.fillRect(rb[0] - 8, y, 8, 50); c.fillRect(rb[0] - 40, y + 20, 70, 8); });
  R(EVB.kite, () => { const y = drop(t, EVB.kite, rt - 104); c.save(); c.translate(rb[0] + 24, y + 20); c.rotate(.4); paper(c, P(p => { p.moveTo(0, -34); p.lineTo(24, 0); p.lineTo(0, 34); p.lineTo(-24, 0); p.closePath(); }), '#d8281e', 1); c.restore(); });
  R(EVB.dress, () => kurta(c, lb[0] + 4, drop(t, EVB.dress, lt - 36, 700), .42));
  R(EVB.enduri, () => leafPair(c, lb[0] + 8, drop(t, EVB.enduri, lt - 78, 700), .5));
  const W3 = [[EVB.w1, -34, -150], [EVB.w2, 30, -150], [EVB.w3, 0, -190]];
  W3.forEach(([te, dx, dy], k) => { if (t < te - .5 || (k === 2 && t > 58.55)) return; weight(c, rb[0] + dx, drop(t, te, rt + dy + 60, 800), 28); });
  poleSheet(c, px, py, ang, L, 1);
  const up = ei(seg(t, 58.9, 59.7)); hand(c, px, py - 1300 * up, 1, ang);
  c.restore();
}
export function sunDisc(c, t) {   // the third brass weight leaves the basket and becomes the setting sun
  const u = eio(seg(t, 58.5, 60.0)); if (u <= 0 || t > 60.8) return; const fa = 1 - ss(seg(t, 60.2, 60.75));
  const [wx, wy, z, sy] = KEYS(Math.min(t, 58.5), [[46.8, 540, 850, 1.0, 850], [50.5, 540, 850, 1.04, 850], [53.6, 520, 880, 1.16, 860], [55.0, 540, 900, 1.2, 860], [58.4, 540, 900, 1.1, 860], [60.0, 540, 900, .92, 860]]);
  const ang = poleAng(58.5), rbx = 540 + Math.cos(ang) * 740 / 2 * .93, rby = 470 + Math.sin(ang) * 740 / 2 * .93 + 190 * .95 - 190 + 60;
  const sx = 540 + z * (rbx - wx), syy = sy + z * (rby - wy), x = lerp(sx, SUN.x, u), y = lerp(syy, SUN.y, u), r = lerp(28 * z, SUN.r, ei(u) * .6 + u * .4);
  c.save(); c.globalAlpha = fa; c.globalCompositeOperation = 'lighter'; const gg = c.createRadialGradient(x, y, r * .5, x, y, r * 3); gg.addColorStop(0, `rgba(255,220,150,${.5 * u})`); gg.addColorStop(1, 'rgba(255,140,60,0)'); c.fillStyle = gg; c.fillRect(0, 0, W, H); c.restore();
  const k2 = r / SUN.r, g = c.createRadialGradient(x - 40 * k2, y - 60 * k2, 20 * k2, x, y, r); g.addColorStop(0, '#fff6d0'); g.addColorStop(.7, '#ffd27a'); g.addColorStop(1, '#ffb050'); c.save(); c.globalAlpha = fa; c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.restore();
}
// ———————————————— golden hour: trust ————————————————
function palmS(c, x, y, h, col, lean) { c.fillStyle = col; c.strokeStyle = col; c.lineWidth = Math.max(3, h * .035); c.lineCap = 'round'; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + lean * .4, y - h * .55, x + lean, y - h); c.stroke(); for (let k = 0; k < 9; k++) { const a = -Math.PI / 2 + (k - 4) * .46, L = h * .4; c.beginPath(); c.moveTo(x + lean, y - h); c.quadraticCurveTo(x + lean + Math.cos(a) * L * .6, y - h + Math.sin(a) * L * .6 - L * .2, x + lean + Math.cos(a) * L, y - h + Math.sin(a) * L + L * .22); c.quadraticCurveTo(x + lean + Math.cos(a) * L * .6, y - h + Math.sin(a) * L * .6 - L * .06, x + lean, y - h); c.fill(); } }
function dark(c, draw, rim) { c.save(); c.fillStyle = '#ffd88a'; c.translate(-5, -2); draw(); c.restore(); c.fillStyle = '#2a0d07'; draw(); }
function personFig(c, kind, x, y, s, pose, a = 1) { let P2; c.save(); c.globalAlpha *= a; c.translate(x, y); c.scale(s, s); dark(c, () => { P2 = B.person(c, kind, pose); }); c.restore(); return { hand: [x + P2.hand[0] * s, y + P2.hand[1] * s], shoulder: [x + P2.shoulder[0] * s, y + P2.shoulder[1] * s], head: [x + P2.head[0] * s, y + P2.head[1] * s] }; }
export function sceneF(c, t) {
  const gy = 1330, wx = (t - 59) * 70;
  const g = c.createLinearGradient(0, 0, 0, gy); g.addColorStop(0, '#9a2c1a'); g.addColorStop(.55, '#ec7a2a'); g.addColorStop(1, '#ffc468'); c.fillStyle = g; c.fillRect(0, 0, W, gy + 2);
  c.save(); c.globalCompositeOperation = 'lighter'; const sg = c.createRadialGradient(SUN.x, SUN.y, SUN.r * .6, SUN.x, SUN.y, SUN.r * 3); sg.addColorStop(0, 'rgba(255,220,150,.5)'); sg.addColorStop(1, 'rgba(255,140,60,0)'); c.fillStyle = sg; c.fillRect(0, 0, W, H); c.restore();
  const sg2 = c.createRadialGradient(SUN.x - 40, SUN.y - 60, 20, SUN.x, SUN.y, SUN.r); sg2.addColorStop(0, '#fff6d0'); sg2.addColorStop(.7, '#ffd27a'); sg2.addColorStop(1, '#ffb050'); c.fillStyle = sg2; c.beginPath(); c.arc(SUN.x, SUN.y, SUN.r, 0, 7); c.fill();
  c.fillStyle = 'rgba(190,60,30,.8)'; for (let k = 0; k < 4; k++) { c.beginPath(); c.ellipse(((k * 330 + wx * (.1 + k * .02)) % 1600) - 200, 760 + k * 130, 280 + 70 * k, 7 + 3 * k, 0, 0, 7); c.fill(); }
  for (const [col, sp, base, amp] of [['#c4531f', .1, 1250, 90], ['#8e3418', .22, 1300, 70]]) { c.fillStyle = col; c.beginPath(); c.moveTo(-10, gy); for (let x = -10; x <= W + 10; x += 20) c.lineTo(x, base - amp * (.5 + .5 * Math.sin((x + wx * sp) * .006 + sp * 20)) * (.6 + .4 * Math.sin((x + wx * sp) * .017))); c.lineTo(W + 10, gy); c.fill(); }
  for (let k = -2; k < 14; k++) { const x = ((k * 110 - wx * .3) % 1500 + 1500) % 1500 - 200, h = 120 + 90 * hh(k * 3 + 1); palmS(c, x, gy - 30, h, '#4a1a0c', (hh(k * 7) - .5) * 40); }
  const wg = c.createLinearGradient(0, gy, 0, H); wg.addColorStop(0, '#d86a2a'); wg.addColorStop(.25, '#8a3418'); wg.addColorStop(1, '#1a0804'); c.fillStyle = wg; c.fillRect(0, gy, W, H - gy);
  c.save(); c.globalCompositeOperation = 'lighter'; for (let k = 0; k < 24; k++) { const y = gy + 10 + k * k * .9, w = 300 - k * 8; c.fillStyle = `rgba(255,210,130,${.4 - k * .014})`; c.fillRect(540 - w / 2 + Math.sin(t * 2 + k) * 10, y, w, 2 + k * .15); } c.restore();
  c.fillStyle = '#1a0804'; c.beginPath(); c.moveTo(0, gy + 40); c.quadraticCurveTo(540, gy + 14, W, gy + 40); c.lineTo(W, gy + 100); c.quadraticCurveTo(540, gy + 76, 0, gy + 100); c.fill();
  // the two carriers: the eldest, and the younger who grows into the other end of the pole
  const fy = gy + 36, grow = eio(seg(t, 61.45, 62.9)), ph = t * 4.0;
  const hE = 610, hY = lerp(330, 590, grow), enter = eo(seg(t, 59.4, 60.4));
  const eX = 700, yX = lerp(lerp(250, 300, enter), 238, grow) + 0 - 0;
  const reach = 1 - grow, boy = grow < .55;
  const A = personFig(c, 'man', eX, fy, hE / 1000, B.walk(ph, .08, .16));
  const yPose = boy ? { lean: .05, bow: -.1, legs: B.walk(ph + 1.2, .05, 0).legs, arms: [[2.55 * reach + .1 * (1 - reach), 0.1], [.1, .2]] } : B.walk(ph + 1.2, .08, .12);
  const Y = boy ? personFig(c, 'boy', yX, fy, hY / 700, yPose, 1 - ss(seg(t, 62.0, 62.5))) : null;
  const Ym = personFig(c, 'man', yX, fy, hY / 1000, yPose, ss(seg(t, 62.0, 62.5)));
  const Yp = Y && grow < .5 ? Y : Ym;
  // the pole between his shoulder and the younger's hands (child) or shoulder (grown); the house in its basket hangs in the middle
  const a = [A.shoulder[0] - 6, A.shoulder[1] - 30], b = grow < .5 ? [Yp.hand[0], Yp.hand[1] - 20] : [Ym.shoulder[0] + 4, Ym.shoulder[1] - 30];
  const lvl = ss(seg(t, 64.6, 64.95)), bounce = Math.exp(-(t - 64.95) * 3) * Math.sin((t - 64.95) * 12) * (t > 64.95 ? 1 : 0);
  const mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 26 + 12 * Math.sin(ph * 2) + 20 * bounce * 3];
  c.save(); c.strokeStyle = '#ffd88a'; c.lineWidth = 15; c.lineCap = 'round'; c.beginPath(); c.moveTo(a[0], a[1] - 2); c.quadraticCurveTo(mid[0], mid[1], b[0], b[1] - 2); c.stroke(); c.strokeStyle = '#2a0d07'; c.lineWidth = 13; c.beginPath(); c.moveTo(a[0], a[1]); c.quadraticCurveTo(mid[0], mid[1], b[0], b[1]); c.stroke();
  const bx = mid[0], by = mid[1] + 6; c.lineWidth = 3.5; c.beginPath(); c.moveTo(bx, by); c.lineTo(bx - 70, by + 120); c.moveTo(bx, by); c.lineTo(bx + 70, by + 120); c.stroke();
  c.fillStyle = '#2a0d07'; c.beginPath(); c.moveTo(bx - 100, by + 118); c.lineTo(bx + 100, by + 118); c.quadraticCurveTo(bx + 90, by + 200, bx, by + 206); c.quadraticCurveTo(bx - 90, by + 200, bx - 100, by + 118); c.fill();
  c.save(); c.translate(bx, by + 100); c.scale(.62, .62); dark(c, () => { c.beginPath(); c.moveTo(-70, 0); c.lineTo(-70, -70); c.lineTo(-96, -70); c.lineTo(0, -150); c.lineTo(96, -70); c.lineTo(70, -70); c.lineTo(70, 0); c.closePath(); c.fill(); });
  const lg = ss(seg(t, 62.9, 64.9)); c.fillStyle = `rgba(255,200,110,${.55 + .45 * lg})`; c.fillRect(-16, -62, 34, 34); c.globalCompositeOperation = 'lighter'; const hl = c.createRadialGradient(0, -44, 2, 0, -44, 110 * (.6 + lg)); hl.addColorStop(0, `rgba(255,190,100,${.55 * (.5 + lg)})`); hl.addColorStop(1, 'rgba(255,150,70,0)'); c.fillStyle = hl; c.fillRect(-130, -170, 260, 260); c.restore();
  c.restore();
  c.fillStyle = '#1a0804'; for (let k = 0; k < 5; k++) { const x = ((k * 190 + t * 55) % 1500) - 200, y = 540 + k * 36 + 10 * Math.sin(t * 2 + k), f = Math.sin(t * 7 + k * 1.7) * 9; c.beginPath(); c.moveTo(x - 24, y - f); c.quadraticCurveTo(x - 10, y - 8, x, y); c.quadraticCurveTo(x + 10, y - 8, x + 24, y - f); c.quadraticCurveTo(x + 10, y - 2, x, y + 3); c.quadraticCurveTo(x - 10, y - 2, x - 24, y - f); c.fill(); }
  const bs = c.createLinearGradient(0, gy - 20, 0, gy + 120); bs.addColorStop(0, 'rgba(14,4,2,0)'); bs.addColorStop(1, 'rgba(14,4,2,.95)'); c.fillStyle = bs; c.fillRect(0, gy - 20, W, H);
}
