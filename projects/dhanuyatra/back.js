// Dhanu Yatra — the second half, 21.6–67.7 s, the same one camera as the opening (anim.js).
// ikat hanging on a torch-lit wall → Kansa's elephant shadow, the summons, the white car and its red beacon →
// tilt up the wall to the torch: its smoke writes "?" (the flame is the dot), then ୧୯୪୮ → the year settles as soot
// on a 1948 photograph: the flag is hoisted, petals fall, moons pass → through the dark shop doorway into a linocut:
// the shackle on the wrist, yanked, broken — the wound still fresh → the carved rays become a petromax →
// the village stage: Kansa and Krishna in shadow on the painted cloth; the audience raises a scarred hand →
// Kansa's shadow becomes a British officer → Krishna's shadow feather catches colour: dawn and a flag in its eye →
// into the dark heart of the eye → the throne, the eleventh lamp, the bow breaks, the crown falls → pull back:
// a stage, then a whole town, fireworks → the abir clears on Kansa's court → the minister, who now looks round first.
import { W, H, clamp, lerp, RND, mk, lg, rg, glow, shape, inside, flame, txt, man, backHead, feather } from './kit.js';
import { crown, durbar } from './frames.js';
import { F5 as clothB } from './frames2.js';

const ss = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const sp = (t, a, b) => ss((t - a) / (b - a));
const eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const eo = x => 1 - Math.pow(1 - clamp(x), 3);
const view = (c, cx, cy, k) => { c.translate(W / 2, H / 2); c.scale(k, k); c.translate(-cx, -cy); };
const lerpK = (a, b, u) => Math.exp(lerp(Math.log(a), Math.log(b), u));
// a zoom from one framing to another that feels straight: the centre travels with the change in view size
function zc(p0, k0, p1, k1, u) {
  const k = lerpK(k0, k1, u), w = Math.abs(k1 - k0) < 1e-6 ? u : (1 / k0 - 1 / k) / (1 / k0 - 1 / k1);
  return { cx: lerp(p0[0], p1[0], w), cy: lerp(p0[1], p1[1], w), k };
}
const bump = (t, a, d) => t < a ? 0 : ((t - a) / d) * Math.exp(1 - (t - a) / d);
const mixc = (a, b, u) => a.map((v, i) => Math.round(lerp(v, b[i], u)));

// shadows: draw shapes in world space on a scratch canvas, recolour them as one shadow, soften, lay on
function shadowLayer(c, draw, a = .8, blur = 4, col = '24,13,7') {
  const M = mk(c.canvas.width, c.canvas.height), m = M.getContext('2d'); m.setTransform(c.getTransform()); m.fillStyle = '#000'; m.strokeStyle = '#000'; draw(m);
  m.setTransform(1, 0, 0, 1, 0, 0); m.globalCompositeOperation = 'source-in'; m.fillStyle = `rgb(${col})`; m.fillRect(0, 0, M.width, M.height);
  c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = a; c.filter = `blur(${blur}px)`; c.drawImage(M, 0, 0); c.restore();
}
function motes(c, t, n = 60, seed = 3) {
  const r = RND(seed); c.save(); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) { const x0 = r() * W, y0 = r() * 1300, v = 8 + r() * 14, ph = r() * 6;
    const x = x0 + Math.sin(t * .6 + ph) * 30, y = ((y0 - t * v) % 1300 + 1300) % 1300;
    c.fillStyle = `rgba(255,214,150,${.10 + r() * .22})`; c.beginPath(); c.arc(x, y, 1 + r() * 1.6, 0, 7); c.fill(); }
  c.restore();
}
function plane(c, src, pitch, cyS) {
  const D = 1700, s = Math.sin(pitch), co = Math.cos(pitch), SW = src.width;
  for (let v = 0; v < H; v += 3) { const z = (v - H / 2), q = 1 / (1 + z * s / D), y = cyS + z * co * q, h = 3 * co * q + 1, w = SW * q;
    if (y + h < 0 || y > H) continue; c.drawImage(src, 0, v, SW, 3, W / 2 - w / 2, y, w, h); }
}
const proj = (v, pitch, cyS) => { const z = v - H / 2, s = Math.sin(pitch), q = 1 / (1 + z * s / 1700); return [cyS + z * Math.cos(pitch) * q, q]; };

// ════════ S6 · 21.6–29 · the wall: Kansa rides through town, the officers are summoned, the car with the red beacon
let WALL = null;
function wallTex() {
  if (WALL) return WALL; WALL = mk(); const c = WALL.getContext('2d');
  c.fillStyle = lg(c, 0, 0, 0, 1240, [[0, '#4a3828'], [.45, '#94744f'], [1, '#c39f74']]); c.fillRect(0, 0, W, 1240);
  const r = RND(31);
  for (let i = 0; i < 1600; i++) { const x = r() * W, y = r() * 1200, l = 30 + r() * 90; c.strokeStyle = `rgba(${r() < .5 ? '255,244,222' : '70,48,30'},${.025 + r() * .05})`;
    c.lineWidth = 3 + r() * 9; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + l / 2, y + (r() - .5) * 14, x + l, y + (r() - .5) * 10); c.stroke(); }
  for (let i = 0; i < 6; i++) { c.fillStyle = rg(c, r() * W, 1090 + r() * 100, 10, 160 + r() * 120, [[0, 'rgba(60,40,24,.25)'], [1, 'rgba(60,40,24,0)']]); c.fillRect(0, 0, W, 1240); }
  c.fillStyle = lg(c, 0, 1180, 0, 1240, [[0, '#6a4e36'], [1, '#3a2818']]); c.fillRect(0, 1180, W, 60);
  c.fillStyle = lg(c, 0, 1240, 0, H, [[0, '#2e1d12'], [1, '#080504']]); c.fillRect(0, 1240, W, H - 1240);
  return WALL;
}
const HS = .2, HX = 820, HY = 400;
function hanging(c, t) {
  const B = mk(); clothB(B.getContext('2d'), { dye: .95, cows: 1, gopa: 1, ph: Math.sin(t * .7) * .22 });
  const x0 = HX - HS * 540, y0 = HY - HS * 960, w = HS * W, h = HS * H, ny = y0 - 56;
  c.save(); c.translate(HX, ny); c.rotate(.012 * Math.sin(t * 1.1) * sp(t, 21.8, 23)); c.translate(-HX, -ny);
  c.strokeStyle = '#2a1c12'; c.lineWidth = 2.5; c.beginPath(); c.moveTo(HX, ny); c.lineTo(x0 - 6, y0 - 6); c.moveTo(HX, ny); c.lineTo(x0 + w + 6, y0 - 6); c.stroke();
  c.drawImage(B, x0, y0, w, h);
  // the wall's torchlight falls on the cloth too
  const d = sp(t, 21.7, 22.9); if (d > 0) { c.fillStyle = `rgba(40,20,8,${.28 * d})`; c.fillRect(x0, y0, w, h); }
  shape(c, k => k.rect(x0 - 12, y0 - 10, w + 24, 9), lg(c, x0, 0, x0 + w, 0, [[0, '#6a4a18'], [.5, '#e0b860'], [1, '#6a4a18']]));
  shape(c, k => k.arc(HX, ny, 5, 0, 7), '#2a1c12');
  c.restore();
}
function elephant(m, x, y, s, ph, walk, arm) {
  m.save(); m.translate(x, y); m.scale(s, s); m.lineCap = 'round'; m.lineJoin = 'round';
  const bob = Math.sin(ph * 2) * 8 * walk;
  for (const [lx, p0] of [[-230, 0], [-120, Math.PI], [150, Math.PI], [250, 0]]) { const sw = Math.sin(ph + p0) * 44 * walk;
    m.beginPath(); m.moveTo(lx - 50, -430 + bob); m.lineTo(lx + 50, -430 + bob); m.lineTo(lx + 44 + sw, -10); m.quadraticCurveTo(lx + sw, 6, lx - 46 + sw, -10); m.closePath(); m.fill(); }
  m.translate(0, bob);
  m.beginPath(); m.ellipse(0, -580, 340, 220, 0, 0, 7); m.fill();
  m.beginPath(); m.ellipse(-40, -700, 240, 120, -.1, 0, 7); m.fill();
  m.beginPath(); m.ellipse(330, -620, 150, 165, .2, 0, 7); m.fill();
  m.beginPath(); m.ellipse(250, -610, 110, 150, -.15 + Math.sin(ph * .5 + 1) * .1, 0, 7); m.fill();
  const tr = Math.sin(ph * .7) * .15;
  m.lineWidth = 70; m.beginPath(); m.moveTo(420, -600); m.quadraticCurveTo(505, -420, 470 + tr * 200, -250); m.stroke();
  m.lineWidth = 44; m.beginPath(); m.moveTo(470 + tr * 200, -250); m.quadraticCurveTo(452 + tr * 240, -120, 505 + tr * 260, -96); m.stroke();
  m.lineWidth = 12; m.beginPath(); m.moveTo(-330, -640); m.quadraticCurveTo(-372 + Math.sin(ph) * 20, -520, -360, -400); m.stroke();
  m.beginPath(); m.moveTo(-170, -780); m.lineTo(170, -780); m.lineTo(150, -880); m.lineTo(-150, -880); m.closePath(); m.fill();
  m.beginPath(); m.moveTo(-60, -870); m.bezierCurveTo(-70, -960, -50, -1010, 0, -1020); m.bezierCurveTo(50, -1010, 70, -960, 60, -870); m.fill();
  m.beginPath(); m.arc(0, -1058, 40, 0, 7); m.fill();
  crown(m, 0, -1086, .5, '#000');
  const ax = 40 + Math.cos(arm) * 150, ay = -990 + Math.sin(arm) * 150;
  m.lineWidth = 34; m.beginPath(); m.moveTo(40, -990); m.lineTo(ax, ay); m.stroke();
  m.lineWidth = 14; m.beginPath(); m.moveTo(ax, ay); m.lineTo(ax + Math.cos(arm) * 280, ay + Math.sin(arm) * 280); m.stroke();
  m.restore();
}
function car(c, x, y, t, ang) {
  c.save(); c.translate(x, y);
  c.fillStyle = 'rgba(0,0,0,.5)'; c.beginPath(); c.ellipse(0, 4, 250, 14, 0, 0, 7); c.fill();
  const body = k => { k.moveTo(-232, -28); k.lineTo(-238, -62); k.quadraticCurveTo(-236, -92, -196, -98); k.lineTo(-96, -108);
    k.quadraticCurveTo(-70, -150, -36, -166); k.quadraticCurveTo(30, -178, 96, -166); k.quadraticCurveTo(130, -140, 150, -108);
    k.lineTo(214, -100); k.quadraticCurveTo(240, -92, 240, -56); k.lineTo(236, -28); k.closePath(); };
  shape(c, body, lg(c, 0, -178, 0, -20, [[0, '#f7f3ea'], [.55, '#d9d2c4'], [1, '#7e786c']]));
  shape(c, k => { k.moveTo(-74, -112); k.quadraticCurveTo(-52, -148, -28, -158); k.lineTo(18, -162); k.lineTo(18, -112); k.closePath();
    k.moveTo(30, -112); k.lineTo(30, -162); k.quadraticCurveTo(80, -162, 94, -154); k.quadraticCurveTo(118, -134, 134, -112); k.closePath(); }, '#24242a');
  c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-230, -70); c.lineTo(236, -70); c.stroke();
  shape(c, k => k.rect(-248, -42, 24, 14), '#cfc9bc'); shape(c, k => k.rect(228, -42, 22, 14), '#cfc9bc');
  c.strokeStyle = 'rgba(60,56,50,.5)'; c.lineWidth = 2; c.beginPath(); c.moveTo(24, -110); c.lineTo(24, -30); c.moveTo(-84, -106); c.lineTo(-84, -30); c.stroke();
  shape(c, k => k.arc(-226, -80, 11, 0, 7), '#fff6d8'); glow(c, -236, -80, 130, '255,236,190', .35);
  for (const wx of [-148, 150]) { shape(c, k => k.arc(wx, -36, 50, Math.PI, 0), '#1a1816'); shape(c, k => k.arc(wx, -36, 40, 0, 7), '#121010'); shape(c, k => k.arc(wx, -36, 18, 0, 7), '#a8a296');
    c.strokeStyle = '#5a564e'; c.lineWidth = 3; for (let i = 0; i < 4; i++) { const a = ang + i * Math.PI / 2; c.beginPath(); c.moveTo(wx, -36); c.lineTo(wx + Math.cos(a) * 16, -36 + Math.sin(a) * 16); c.stroke(); } }
  const b = .5 + .5 * Math.cos(t * 7);
  shape(c, k => k.rect(4, -184, 30, 10), '#5a5a5a');
  shape(c, k => { k.moveTo(8, -184); k.quadraticCurveTo(19, -210, 30, -184); k.closePath(); }, `rgb(${170 + 85 * b | 0},${30 + 20 * b | 0},20)`);
  glow(c, 19, -194, 60 + 100 * b, '255,40,20', .3 + .5 * b);
  c.restore();
}
function wallCam(t) { const z = zc([HX, HY], 1.1235 / HS, [540, 960], 1, eio((t - 21.6) / 1.7)); z.k *= 1 + .03 * sp(t, 23.3, 27.5); return z; }
function wallWorld(c, t) {
  const WT = wallTex(); c.drawImage(WT, 0, 0); for (const sd of [-1, 1]) { c.save(); c.translate(sd < 0 ? 0 : 2 * W, 0); c.scale(-1, 1); c.drawImage(WT, 0, 0); c.restore(); }
  const fl = .9 + .06 * Math.sin(t * 11) + .04 * Math.sin(t * 23);
  glow(c, 540, -60, 1300, '255,170,80', .2 * fl);
  hanging(c, t);
  const ex = lerp(-650, 300, eo((t - 22.0) / 1.8)), walk = 1 - sp(t, 23.3, 23.9);
  const arm = lerp(-1.0, .55, sp(t, 24.6, 24.9)) + lerp(0, -1.55, sp(t, 26.0, 26.5));
  const cx = lerp(1500, 860, eo((t - 25.6) / .75));
  shadowLayer(c, m => {
    elephant(m, ex, 1236, .72, ex / 70, walk, arm + Math.sin(t * 1.3) * .03);
    for (let i = 0; i < 3; i++) { const t0 = 23.2 + i * .3; if (t < t0) continue; const x = 1180 - (t - t0) * 250; if (x < 120) continue;
      man(m, x, 1236, .5, { flat: true, pose: 'walk', step: (1180 - x) / 40, flip: true, trousers: true, short: true, file: '#000' }); }
    if (t > 26.3) { const u = eo((t - 26.3) / .8), x = lerp(1000, 730, u);
      m.save(); m.translate(x, 1236); m.rotate(-.08 * sp(t, 27.09, 27.4)); m.translate(-x, -1236);
      man(m, x, 1236, .56, { flat: true, pose: 'namaskar', step: (1000 - x) / 40 * (1 - u * u), flip: true, shawl: '#8a8070' }); m.restore(); }
  }, .8, 4);
  // the red beacon's light sweeps the wall
  if (t > 25.4) { const a = t * 7, I = Math.max(0, Math.cos(a)); c.save(); c.globalCompositeOperation = 'lighter';
    c.fillStyle = rg(c, cx + 19 + Math.sin(a) * 650, 760, 20, 420, [[0, `rgba(255,50,30,${.26 * I})`], [1, 'rgba(255,50,30,0)']]); c.fillRect(-W, 0, 3 * W, 1240); c.restore(); }
  car(c, cx, 1332, t, -cx / 40);
}

// ════════ S7 · the sky: the torch smoke asks "?", then writes ୧୯୪୮ · S8 · the 1948 photograph
const QP = (() => { const P = []; for (let i = 0; i <= 24; i++) P.push([0, -115 - i * 135 / 24]);
  for (let i = 1; i <= 70; i++) { const a = Math.PI / 2 - i / 70 * Math.PI * 1.65; P.push([150 * Math.cos(a), -400 + 150 * Math.sin(a)]); } return P; })();
function sky(c) {
  c.fillStyle = lg(c, 0, -400, 0, H, [[0, '#03050d'], [.55, '#0b0a14'], [1, '#1c0f0a']]); c.fillRect(-400, -600, W + 800, H + 1200);
  const r = RND(2); c.fillStyle = '#e9e2d0'; for (let i = 0; i < 110; i++) { c.globalAlpha = .2 + r() * .6; c.beginPath(); c.arc(r() * W, r() * 1000, r() * 1.6 + .4, 0, 7); c.fill(); } c.globalAlpha = 1;
}
function smoke(c, t, fx, fy) {
  const S = mk(), s = S.getContext('2d'); s.lineCap = 'round'; s.lineJoin = 'round';
  // the plain column off the flame (while the camera rises, and while the year is written)
  const col = Math.max(1 - sp(t, 29.1, 29.4), sp(t, 31.45, 31.7) * (1 - sp(t, 32.5, 32.9)));
  if (col > 0) for (let i = 0; i < 16; i++) { const u = (t * .55 + i / 16) % 1, y = fy - 70 - u * 330, x = fx + Math.sin(u * 6 + t) * 16 * u;
    s.fillStyle = `rgba(214,206,196,${.2 * (1 - u) * col})`; s.beginPath(); s.arc(x, y, 10 + u * 30, 0, 7); s.fill(); }
  // the question: rising off the flame, the flame itself is the dot
  const p = sp(t, 29.3, 30.25), lift = eio((t - 30.95) / 1.0);
  if (p > 0 && lift < 1) { const n = Math.max(2, Math.floor(p * QP.length));
    s.save(); s.translate(fx, fy - 900 * lift); s.scale(1 + .5 * lift, 1 + .3 * lift);
    for (const [lw, a] of [[64, .22], [34, .5]]) { s.strokeStyle = `rgba(222,214,204,${a * (1 - .6 * lift)})`; s.lineWidth = lw; s.beginPath();
      for (let i = 0; i < n; i++) { const [x, y] = QP[i]; const wx = x + Math.sin(t * 1.6 + i * .35) * 5, wy = y + Math.cos(t * 1.2 + i * .3) * 4; i ? s.lineTo(wx, wy) : s.moveTo(wx, wy); } s.stroke(); }
    s.restore(); }
  c.save(); c.filter = 'blur(7px)'; c.drawImage(S, 0, 0); c.restore();
}
let XT = null;
function yearX() { if (XT) return XT; const g = mk(10, 10).getContext('2d'); g.font = '600 40px "Odia"'; const a = g.measureText('ବରଗଡ଼ · ').width, b = g.measureText('୧୯୪୮').width; XT = 150 + a + b / 2; return XT; }
function year(c, t) {
  if (t < 31.5) return;
  const rev = sp(t, 31.5, 32.42), land = eio((t - 32.62) / .85);
  const size = lerp(230, 40, land), x = lerp(540, yearX(), land), y = lerp(720, 1250, land);
  const T = mk(), g = T.getContext('2d'); g.font = `600 ${size}px "Odia"`; g.textAlign = 'center'; const w = g.measureText('୧୯୪୮').width;
  g.beginPath(); g.rect(x - w / 2 - 30, 0, (w + 60) * rev, H); g.clip();
  const [r, gg, b] = mixc([226, 218, 206], [52, 38, 26], land); g.fillStyle = `rgb(${r},${gg},${b})`; g.fillText('୧୯୪୮', x, y);
  c.save(); if (land < 1) { c.globalAlpha = .45 * (1 - land); c.filter = 'blur(16px)'; c.drawImage(T, 0, -16); }
  c.globalAlpha = lerp(.82, .92, land); c.filter = `blur(${lerp(2.5, 0, land)}px)`; c.drawImage(T, 0, 0); c.restore();
}
let PB = null, PE = null;
function photoBase() {
  if (PB) return PB; const pw = 860, ph = 900; PB = mk(pw, ph); const p = PB.getContext('2d');
  p.fillStyle = lg(p, 0, 0, 0, ph, [[0, '#e9dcc4'], [.55, '#c9b493'], [1, '#8a7658']]); p.fillRect(0, 0, pw, ph);
  for (let i = 0; i < 5; i++) { const x = -40 + i * 200, y = 520 + (i % 2) * 14;
    p.fillStyle = '#6e5a40'; p.beginPath(); p.moveTo(x - 14, y); p.lineTo(x + 40, y - 56); p.lineTo(x + 170, y - 56); p.lineTo(x + 224, y); p.closePath(); p.fill();
    p.strokeStyle = 'rgba(40,30,20,.45)'; p.lineWidth = 2; for (let k = 0; k < 12; k++) { p.beginPath(); p.moveTo(x - 6 + k * 19, y); p.lineTo(x + 40 + k * 11, y - 56); p.stroke(); }
    p.strokeStyle = 'rgba(40,30,20,.3)'; for (let k = 1; k < 4; k++) { p.beginPath(); p.moveTo(x - 14 + k * 13, y - k * 14); p.lineTo(x + 224 - k * 13, y - k * 14); p.stroke(); }
    p.fillStyle = '#b8a27e'; p.fillRect(x + 10, y, 190, 170); p.fillStyle = i === 2 ? '#141010' : '#4e3e2c'; p.fillRect(x + 70, y + 60, 60, 110); }
  p.fillStyle = lg(p, 0, 690, 0, ph, [[0, '#a58f6c'], [1, '#6e5b42']]); p.fillRect(0, 690, pw, ph - 690);
  return PB;
}
function photoEmulsion() {
  if (PE) return PE; const pw = 860, ph = 900; PE = mk(pw, ph); const p = PE.getContext('2d');
  const inDoor = (x, y) => x > 420 && x < 500 && y > 570 && y < 700;
  const r = RND(4); for (let i = 0; i < 9000; i++) { const x = r() * pw, y = r() * ph, a = r() * .12, d = r() < .5; if (inDoor(x, y)) continue; p.fillStyle = `rgba(${d ? '40,30,20' : '255,250,235'},${a})`; p.fillRect(x, y, 2, 2); }
  p.strokeStyle = 'rgba(255,250,235,.25)'; p.lineWidth = 1; for (let i = 0; i < 7; i++) { const x = r() * pw, dx = (r() - .5) * 40; if (x > 380 && x < 540) continue; p.beginPath(); p.moveTo(x, 0); p.lineTo(x + dx, ph); p.stroke(); }
  p.fillStyle = rg(p, 430, 450, 200, 720, [[0, 'rgba(60,40,20,0)'], [1, 'rgba(60,40,20,.55)']]); p.fillRect(0, 0, pw, ph);
  return PE;
}
function photo(t) {
  const P = mk(860, 900), p = P.getContext('2d'); p.drawImage(photoBase(), 0, 0);
  // moons crossing the sky, one exposure a month: only a few months since freedom
  const mp = clamp((t - 34.95) / .95), mx = u => lerp(890, 560, u), my = u => 100 - Math.sin(u * Math.PI) * 36;
  if (mp > 0) { for (let i = 0; i < 5; i++) { const ui = .15 + i * .2; if (mp >= ui) moon(p, mx(ui), my(ui), 15, (i + 1) / 5); }
    if (mp < 1) moon(p, mx(mp), my(mp), 15, Math.min(1, Math.floor((mp - .15) / .2 + 2) / 5)); }
  // the bullock cart, rolling
  const dx = (t - 33.2) * 14, wa = dx / 44;
  p.fillStyle = '#3e3022'; p.fillRect(520 + dx, 640, 180, 30);
  p.lineWidth = 7; p.strokeStyle = '#3e3022'; p.beginPath(); p.arc(570 + dx, 690, 44, 0, 7); p.stroke();
  p.lineWidth = 3; for (let i = 0; i < 4; i++) { const a = wa + i * Math.PI / 4; p.beginPath(); p.moveTo(570 + dx - Math.cos(a) * 42, 690 - Math.sin(a) * 42); p.lineTo(570 + dx + Math.cos(a) * 42, 690 + Math.sin(a) * 42); p.stroke(); }
  p.beginPath(); p.ellipse(760 + dx, 650, 70, 34, 0, 0, 7); p.fill();
  for (const [lx, ph0] of [[722, 0], [736, Math.PI], [784, Math.PI], [798, 0]]) { const s = Math.sin(wa * 2 + ph0) * 6; p.beginPath(); p.moveTo(lx + dx, 670); p.lineTo(lx + dx + s, 712); p.lineWidth = 9; p.stroke(); }
  p.beginPath(); p.ellipse(830 + dx, 632, 24, 18, 0, 0, 7); p.fill();
  // two people on the road
  man(p, 120 + (t - 33) * 22, 760, .23, { flat: true, pose: 'walk', step: (t - 33) * 3.4, kurta: '#e2d8c4', lower: '#d8ccb4', skin: '#5a4632', hair: '#2a2018', rim: false });
  man(p, 800 - (t - 33) * 16, 735, .2, { flat: true, pose: 'walk', step: (t - 33) * 3, flip: true, kurta: '#d8ccb4', skin: '#5a4632', hair: '#2a2018', rim: false });
  // the bamboo pole; the flag goes up folded, breaks open at the top and lets its petals go — tinted by hand
  p.strokeStyle = '#4a3a28'; p.lineWidth = 7; p.beginPath(); p.moveTo(330, 760); p.lineTo(318, 180); p.stroke();
  const up = eio((t - 34.0) / .6), open = eo((t - 34.6) / .5), top = lerp(640, 196, up);
  p.strokeStyle = 'rgba(40,30,20,.6)'; p.lineWidth = 1.5; p.beginPath(); p.moveTo(318, 180); p.lineTo(322, top); p.stroke();
  if (open <= 0) { p.fillStyle = 'rgba(214,150,80,.7)'; p.beginPath(); p.ellipse(330, top + 18, 12, 20, 0, 0, 7); p.fill(); }
  else { const fw = 180 * open, fh = 46 * lerp(.4, 1, open);
    [['rgba(214,140,70,.62)', 0], ['rgba(240,232,214,.62)', 1], ['rgba(84,128,74,.62)', 2]].forEach(([col, i]) => {
      const y0 = top + i * fh, y1 = top + (i + 1) * fh, wv = k => Math.sin(t * 3.2 - k * 2.2) * 9 * open;
      p.fillStyle = col; p.beginPath(); p.moveTo(320, y0); p.bezierCurveTo(320 + fw * .45, y0 - 14 + wv(.45), 320 + fw * .8, y0 + 16 + wv(.8), 320 + fw, y0 + 4 + wv(1));
      p.lineTo(320 + fw, y1 + 4 + wv(1)); p.bezierCurveTo(320 + fw * .8, y1 + 16 + wv(.8), 320 + fw * .45, y1 - 14 + wv(.45), 320, y1); p.closePath(); p.fill(); });
    { const wv = k => Math.sin(t * 3.2 - k * 2.2) * 9 * open; chakra(p, 320 + fw * .5, top + fh * 1.5 + 1 + wv(.5) * .9, fh * .4, 'rgba(40,52,100,.72)', Math.max(.05, open) * (.82 + .18 * Math.cos(t * 3.2 - 1.1))); }
    // petals, drifting down
    const r = RND(9), pu = t - 34.62; if (pu > 0) for (let i = 0; i < 26; i++) { const v = 40 + r() * 70, x = 330 + (r() - .2) * 200 + Math.sin(pu * 2 + i) * 14, y = top + 30 + pu * v + pu * pu * 18;
      if (y > 760) continue; p.fillStyle = r() < .6 ? 'rgba(230,140,50,.75)' : 'rgba(240,200,90,.75)'; p.beginPath(); p.ellipse(x, y, 4, 2.4, pu * 3 + i, 0, 7); p.fill(); } }
  p.drawImage(photoEmulsion(), 0, 0);
  return P;
}
function chakra(p, x, y, r, col, sx = 1) {   // the Ashoka chakra: a rim, a hub, 24 spokes
  p.save(); p.translate(x, y); p.scale(sx, 1); p.strokeStyle = col; p.fillStyle = col;
  p.lineWidth = Math.max(.6, r * .12); p.beginPath(); p.arc(0, 0, r, 0, 7); p.stroke();
  p.lineWidth = Math.max(.35, r * .05); p.beginPath(); for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; p.moveTo(0, 0); p.lineTo(Math.cos(a) * r, Math.sin(a) * r); } p.stroke();
  p.beginPath(); p.arc(0, 0, r * .16, 0, 7); p.fill(); p.restore();
}
function moon(p, x, y, r, ph) {
  p.save(); p.beginPath(); p.arc(x, y, r, 0, 7); p.clip();
  p.fillStyle = 'rgba(252,248,238,.95)'; p.fillRect(x - r, y - r, 2 * r, 2 * r);
  if (ph < 1) { p.fillStyle = '#e6d8be'; p.beginPath(); p.arc(x - 2 * r * ph, y, r * 1.02, 0, 7); p.fill(); }
  p.restore();
}
function photoGroup(c, t) {
  if (t < 32.6) return;
  const dy = (1 - eo((t - 32.6) / .85)) * 1750;
  { const m = c.getTransform(); c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = `rgba(10,7,5,${.72 * sp(t, 32.7, 33.5)})`; c.fillRect(0, 0, W, H); c.setTransform(m); c.restore(); }   // the torch burns low behind the photograph: the wall, the elephant and the beacon sink into the dark
  c.save(); c.translate(0, dy);
  c.save(); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 40; shape(c, k => k.rect(70, 230, 940, 1090), '#e6dccb'); c.restore();
  c.drawImage(photo(t), 110, 270);
  txt(c, 'ବରଗଡ଼ ·', 150, 1250, '600 40px "Odia"', 'rgba(52,38,26,.92)', { align: 'left' });
  c.restore();
}
function photoCam(t) {
  if (t < 33.5) return { cx: 540, cy: 960, k: 1 };
  const k1 = 1 + .08 * sp(t, 33.5, 35.9), c1 = { cx: lerp(540, 565, sp(t, 33.5, 35.9)), cy: lerp(960, 965, sp(t, 33.5, 35.9)), k: k1 };
  if (t < 35.9) return c1;
  return zc([565, 965], 1.08, [570, 905], 26, eio((t - 35.9) / .7));
}
function s68(c, t) {
  const WS = mk(3 * W, H), ws = WS.getContext('2d'), wc = wallCam(t); ws.save(); ws.translate(W, 0); view(ws, wc.cx, wc.cy, wc.k); wallWorld(ws, t); ws.restore();
  if (t < 27.55) { c.drawImage(WS, W, 0, W, H, 0, 0, W, H); return; }
  const tl = eio((t - 27.55) / 1.45), pitch = -1.0 * tl, cyS = lerp(960, 1411, tl);
  const pc = photoCam(t); c.save(); view(c, pc.cx, pc.cy, pc.k);
  sky(c); plane(c, WS, pitch, cyS);
  // the torch on the wall's crest
  const [yb, qb] = proj(0, pitch, cyS), [yf, qf] = proj(-60, pitch, cyS);
  c.strokeStyle = '#2b1a10'; c.lineWidth = 14 * qf; c.beginPath(); c.moveTo(540, yb + 30 * qb); c.lineTo(540, yf); c.stroke();
  flame(c, 540, yf, 92 * qf * (1 + .08 * Math.sin(t * 13) + .05 * Math.sin(t * 29)), 3 + Math.floor(t * 9) % 3); glow(c, 540, yf - 30 * qf, 260 * qf, '255,170,70', .35);
  smoke(c, t, 540, yf);
  photoGroup(c, t); year(c, t);
  c.restore();
}

// ════════ S9 · 36.9–42.1 · linocut: the shackle, yanked; broken; the wound still fresh
const hand = k => {
  k.moveTo(470, 1500); k.bezierCurveTo(470, 1200, 478, 1000, 482, 880); k.bezierCurveTo(470, 820, 420, 780, 372, 700);
  k.quadraticCurveTo(350, 664, 372, 650); k.quadraticCurveTo(396, 640, 418, 676); k.lineTo(448, 720);
  k.lineTo(448, 560); k.quadraticCurveTo(452, 470, 476, 468); k.quadraticCurveTo(500, 468, 500, 560);
  k.lineTo(504, 520); k.quadraticCurveTo(508, 438, 532, 436); k.quadraticCurveTo(556, 438, 556, 520);
  k.lineTo(560, 540); k.quadraticCurveTo(566, 462, 588, 462); k.quadraticCurveTo(610, 466, 608, 556);
  k.lineTo(612, 600); k.quadraticCurveTo(620, 524, 640, 528); k.quadraticCurveTo(660, 534, 652, 610);
  k.bezierCurveTo(646, 700, 620, 800, 604, 880); k.bezierCurveTo(608, 1000, 616, 1200, 620, 1500); k.closePath(); };
const band = (k, rr) => { const top = [], bot = []; for (let x = 430; x <= 660; x += 10) { top.push([x, 900 + (x - 545) * (x - 545) * -.0004 + (rr() - .5) * 14]); bot.push([x, 978 - (x - 545) * (x - 545) * .0004 + (rr() - .5) * 16]); }
  k.beginPath(); top.forEach(([x, y], i) => i ? k.lineTo(x, y) : k.moveTo(x, y)); bot.reverse().forEach(([x, y]) => k.lineTo(x, y)); k.closePath(); };
let LINO = null, GOUGE = null;
function linoBase() {
  if (LINO) return; LINO = mk(); const c = LINO.getContext('2d');
  c.fillStyle = '#efe6d2'; c.fillRect(0, 0, W, H); c.fillStyle = '#141010'; c.fillRect(40, 190, 1000, H);
  GOUGE = mk(); const g = GOUGE.getContext('2d'), r = RND(7); g.strokeStyle = '#efe6d2'; g.lineCap = 'round'; g.lineWidth = 2; g.globalAlpha = .35;
  for (let i = 0; i < 240; i++) { const x = 40 + r() * 1000, y = 190 + r() * 1300, a = r(), b = r(); if (Math.hypot(x - 760, y - 1350) < 280) continue;
    g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 14, y - 4, x + 22 + a * 16, y + (b - .5) * 6); g.stroke(); }
}
function cuffPath(k) { k.moveTo(458, 896); k.quadraticCurveTo(545, 880, 632, 896); k.lineTo(636, 984); k.quadraticCurveTo(545, 1000, 454, 984); k.closePath(); }
function cuffHalf(c, left) {
  inside(c, k => { cuffPath(k); }, () => {
    c.save(); c.beginPath(); c.rect(left ? 0 : 545, 850, left ? 545 : 600, 200); c.clip();
    c.fillStyle = lg(c, 0, 886, 0, 994, [[0, '#9a948a'], [.45, '#6e6860'], [1, '#3e3a34']]); c.fillRect(440, 870, 210, 140);
    c.strokeStyle = '#efe6d2'; c.lineWidth = 2; for (const y of [906, 920, 968]) { c.beginPath(); c.moveTo(456, y); c.quadraticCurveTo(545, y - 12, 636, y); c.stroke(); }
    c.fillStyle = '#2a2622'; for (const x of [484, 606]) { c.beginPath(); c.arc(x, 944, 7, 0, 7); c.fill(); }
    c.restore(); });
}
function linoCam(t) {
  if (t < 37.4) return zc([760, 1350], 6, [540, 960], 1, eio((t - 36.6) / .8));
  if (t < 41.4) return { cx: 540, cy: 960, k: 1 + .03 * sp(t, 37.4, 41.4) };
  return zc([540, 960], 1.03, [540, 700], 1.9, eio((t - 41.4) / .7));
}
function sLino(c, t) {
  linoBase(); const cam = linoCam(t);
  c.save(); view(c, cam.cx, cam.cy, cam.k);
  c.drawImage(LINO, 0, 0); c.save(); c.globalAlpha = 1 - sp(t, 41.5, 42.1); c.drawImage(GOUGE, 0, 0); c.restore();
  // rays carved outward when the iron breaks
  const L = sp(t, 39.15, 40.0); if (L > 0) { c.strokeStyle = '#efe6d2'; c.lineWidth = 3; for (let i = 0; i < 26; i++) { const a = -Math.PI / 2 + (i - 12.5) * .085, r1 = 330 + 230 * L;
    c.beginPath(); c.moveTo(540 + Math.cos(a) * 330, 600 + Math.sin(a) * 330); c.lineTo(540 + Math.cos(a) * r1, 600 + Math.sin(a) * r1); c.stroke(); } }
  const tug = bump(t, 38.12, .1) + .8 * bump(t, 38.64, .1), broke = t >= 39.1;
  const hx = -16 * tug, hy = 22 * tug - 50 * sp(t, 39.15, 39.9) + 1500 * eio((t - 41.35) / .75);
  // the chain, from the cuff down out of the frame (the hand it answers to is never seen)
  const u = Math.max(0, t - 39.1), lx = -80 * u, ly = 1100 * u * u, lr = -1.3 * u;
  const A = broke ? [440 + lx + hx * 0, 940 + ly] : [440 + hx, 940 + hy], E = broke ? [-120, 1640 + ly] : [-80 - hx * 2, 1620];
  const sag = broke ? 60 * Math.min(1, u * 3) : 18 * (1 - Math.min(1, tug * 1.2));
  c.lineCap = 'round';
  for (let i = 0; i < 11; i++) { const s = (i + .5) / 11, x = lerp(A[0], E[0], s) + Math.sin(s * Math.PI) * sag * .5, y = lerp(A[1], E[1], s) + Math.sin(s * Math.PI) * sag;
    const ang = Math.atan2(E[1] - A[1], E[0] - A[0]); c.save(); c.translate(x, y); c.rotate(ang);
    c.strokeStyle = '#7a746c'; c.lineWidth = 11; c.beginPath(); if (i % 2) { c.moveTo(-24, 0); c.lineTo(24, 0); } else c.ellipse(0, 0, 28, 13, 0, 0, 7); c.stroke();
    c.strokeStyle = '#efe6d2'; c.lineWidth = 2; c.beginPath(); c.ellipse(0, -2, 28, 13, 0, Math.PI * 1.1, Math.PI * 1.9); c.stroke(); c.restore(); }
  // the hand
  c.save(); c.translate(hx, hy);
  shape(c, hand, '#efe6d2');
  c.strokeStyle = '#141010'; c.lineWidth = 3.5;
  c.beginPath(); c.moveTo(452, 760); c.bezierCurveTo(500, 800, 540, 830, 560, 860); c.moveTo(470, 720); c.quadraticCurveTo(560, 716, 640, 690); c.moveTo(456, 690); c.quadraticCurveTo(540, 680, 630, 640); c.stroke();
  for (const [x, y] of [[474, 600], [474, 540], [530, 570], [530, 500], [586, 590], [586, 520], [636, 630], [636, 580]]) { c.beginPath(); c.moveTo(x - 14, y); c.quadraticCurveTo(x, y + 5, x + 14, y); c.stroke(); }
  inside(c, hand, () => { c.lineWidth = 2.2; for (let y = 470; y < 1500; y += 12) { c.beginPath(); c.moveTo(590 + Math.sin(y * .02) * 8, y); c.lineTo(660, y - 18); c.stroke(); } });
  // the wound, under the iron
  inside(c, hand, () => { const rr = RND(19); band(c, rr);
    c.fillStyle = lg(c, 0, 895, 0, 985, [[0, '#5e0c08'], [.3, '#b8231a'], [.5, '#e0442e'], [.7, '#b8231a'], [1, '#5e0c08']]); c.fill();
    c.strokeStyle = 'rgba(255,210,190,.75)'; c.lineWidth = 2; c.beginPath(); c.moveTo(462, 930); c.quadraticCurveTo(545, 944, 628, 926); c.stroke();
    // fresh: it glistens, and a drop runs
    const g = sp(t, 40.82, 41.25); if (g > 0 && g < 1) { c.save(); band(c, RND(19)); c.clip(); c.globalCompositeOperation = 'lighter'; c.fillStyle = rg(c, lerp(430, 660, g), 930, 4, 60, [[0, 'rgba(255,240,230,.85)'], [1, 'rgba(255,240,230,0)']]); c.fillRect(400, 880, 300, 120); c.restore(); }
    const d = sp(t, 40.9, 41.6); if (d > 0) { const dy = lerp(984, 1170, d); c.strokeStyle = '#b8231a'; c.lineWidth = 4; c.beginPath(); c.moveTo(522, 980); c.lineTo(522, dy - 8); c.stroke();
      shape(c, k => { k.moveTo(522, dy - 22); k.quadraticCurveTo(532, dy - 4, 522, dy + 6); k.quadraticCurveTo(512, dy - 4, 522, dy - 22); }, '#c3281c'); }
    c.fillStyle = lg(c, 0, 1180, 0, 1380, [[0, 'rgba(20,16,16,0)'], [1, 'rgba(20,16,16,1)']]); c.fillRect(0, 1180, W, 740); });
  // the iron: whole, then cracked, then two halves falling away
  if (!broke) { cuffHalf(c, true); cuffHalf(c, false); c.strokeStyle = '#7a746c'; c.lineWidth = 8; c.beginPath(); c.arc(446, 940, 14, 0, 7); c.stroke();
    if (t > 39.05) { c.strokeStyle = '#efe6d2'; c.lineWidth = 3; c.beginPath(); c.moveTo(545, 886); c.lineTo(538, 912); c.lineTo(551, 936); c.lineTo(540, 962); c.lineTo(548, 992); c.stroke(); } }
  c.restore();
  if (broke) { for (const [left, dx, rot] of [[true, lx + hx, lr], [false, 90 * u + hx, 1.1 * u]]) { const px = left ? 500 : 590;
    c.save(); c.translate(px + dx, 940 + ly + hy * 0); c.rotate(rot); c.translate(-px, -940); cuffHalf(c, left);
    if (left) { c.strokeStyle = '#7a746c'; c.lineWidth = 8; c.beginPath(); c.arc(446, 940, 14, 0, 7); c.stroke(); } c.restore(); } }
  c.restore();
}

// ════════ S10–11 · 42.1–52.7 · the village stage: shadows on the painted cloth
let STAGE = null;
function stageBase() {
  if (STAGE) return STAGE; STAGE = mk(); const c = STAGE.getContext('2d');
  c.fillStyle = '#060403'; c.fillRect(0, 0, W, H);
  // the painted backdrop: their own town, painted as Mathura
  c.fillStyle = lg(c, 0, 470, 0, 1250, [[0, '#d6b98a'], [.5, '#c8a676'], [1, '#9c7c54']]); c.fillRect(40, 470, 1000, 780);
  c.save(); c.beginPath(); c.rect(40, 470, 1000, 780); c.clip();
  c.fillStyle = 'rgba(120,90,60,.35)'; for (let i = 0; i < 6; i++) { const x = 90 + i * 180; c.fillRect(x, 760, 6, 140); c.beginPath(); c.ellipse(x + 3, 756, 46, 18, 0, 0, 7); c.fill(); }
  // a rekha deula on the horizon
  shape(c, k => { k.moveTo(700, 900); k.lineTo(712, 760); k.quadraticCurveTo(740, 690, 768, 760); k.lineTo(780, 900); k.closePath(); }, 'rgba(140,90,50,.5)');
  for (let i = 0; i < 6; i++) { const x = 80 + i * 160, y = 940 + (i % 2) * 12;
    c.fillStyle = 'rgba(112,64,40,.55)'; c.beginPath(); c.moveTo(x - 10, y); c.lineTo(x + 30, y - 44); c.lineTo(x + 110, y - 44); c.lineTo(x + 150, y); c.closePath(); c.fill();
    c.fillStyle = 'rgba(232,212,176,.6)'; c.fillRect(x, y, 140, 80); c.fillStyle = 'rgba(80,50,30,.5)'; c.fillRect(x + 54, y + 26, 32, 54); }
  c.fillStyle = 'rgba(110,130,60,.5)'; c.fillRect(40, 1030, 1000, 220);
  c.strokeStyle = 'rgba(80,100,40,.45)'; c.lineWidth = 2; for (let x = 50; x < 1040; x += 13) { c.beginPath(); c.moveTo(x, 1250); c.lineTo(x + 5, 1040 + (x % 3) * 6); c.stroke(); }
  c.restore();
  // a red border with white dots, folk-painted
  c.strokeStyle = '#7a1c14'; c.lineWidth = 22; c.strokeRect(51, 481, 978, 758);
  c.fillStyle = 'rgba(240,226,200,.8)'; for (let x = 70; x < 1020; x += 26) { c.beginPath(); c.arc(x, 481, 3, 0, 7); c.arc(x, 1239, 3, 0, 7); c.fill(); }
  // the stage floor
  c.fillStyle = lg(c, 0, 1250, 0, 1330, [[0, '#3a2414'], [1, '#160c06']]); c.fillRect(0, 1250, W, 80);
  c.strokeStyle = 'rgba(0,0,0,.4)'; c.lineWidth = 2; for (let x = 0; x < W; x += 90) { c.beginPath(); c.moveTo(x, 1252); c.lineTo(x - 20, 1330); c.stroke(); }
  return STAGE;
}
const KB = [[-120, -560], [-92, -420], [-76, -330], [-122, -180], [-132, -40], [-62, -40], [-40, -200], [-10, -190], [40, -200], [62, -40], [132, -40], [122, -180], [76, -330], [92, -420], [120, -560], [0, -592]];
const OB = [[-96, -560], [-90, -420], [-82, -330], [-86, -180], [-74, -2], [-28, -2], [-22, -210], [0, -262], [22, -210], [28, -2], [74, -2], [86, -180], [82, -330], [90, -420], [96, -560], [0, -588]];
function kansaShadow(m, x, y, sc, mo, walk, ph) {
  m.save(); m.translate(x, y); m.scale(sc, sc); m.lineCap = 'round';
  const sw = Math.sin(ph) * 22 * walk;
  m.beginPath(); KB.forEach(([kx, ky], i) => { const [ox, oy] = OB[i]; let px = lerp(kx, ox, mo); const py = lerp(ky, oy, mo); if (py > -60) px += i < 8 ? -sw : sw; i ? m.lineTo(px, py) : m.moveTo(px, py); }); m.closePath(); m.fill();
  m.fillRect(-26, -612, 52, 44); m.beginPath(); m.arc(0, -644, 46, 0, 7); m.fill();
  if (mo < 1) crown(m, 0, -676, .55 * (1 - mo), '#000');
  if (mo > 0) { m.beginPath(); m.ellipse(0, -668, 118 * mo, 22 * mo, 0, 0, 7); m.fill(); m.beginPath(); m.ellipse(0, -684, 74 * mo, 66 * mo, 0, Math.PI, 0); m.fill(); }
  const hx = lerp(240, 150, mo), hy = lerp(-720, -330, mo);
  m.lineWidth = 40; m.beginPath(); m.moveTo(100, -545); m.quadraticCurveTo(lerp(200, 130, mo), lerp(-560, -440, mo), hx, hy); m.stroke();
  const a = lerp(-1.25, 1.35, mo), L = lerp(330, 300, mo); m.lineWidth = lerp(16, 9, mo); m.beginPath(); m.moveTo(hx, hy); m.lineTo(hx + Math.cos(a) * L, hy + Math.sin(a) * L); m.stroke();
  m.lineWidth = 38; m.beginPath(); m.moveTo(-100, -545); m.quadraticCurveTo(-170, -440, -96, -360); m.stroke();
  m.restore();
}
const KT = 863;   // the top of Krishna's head on the cloth; his head and feather are the F12 drawing at 0.12
// Krishna in shadow: the boy with the flute at his lips, legs crossed in his own stance (tribhanga) — readable with no face at all
function krishnaBody(m, x, walk, ph, play = 0, cross = 0) {
  m.save(); m.translate(x, 1245); m.lineCap = 'round'; m.lineJoin = 'round'; const sw = Math.sin(ph) * 14 * walk;
  m.save(); m.translate(0, -120); m.rotate(.06 * cross); m.translate(0, 120);   // the hip sways out as he settles
  m.beginPath(); m.moveTo(-46, -300); m.quadraticCurveTo(-52, -220, -40, -170); m.lineTo(-60, -52); m.quadraticCurveTo(0, -40, 60, -52); m.lineTo(40, -170); m.quadraticCurveTo(52, -220, 46, -300); m.closePath(); m.fill();
  // arms: hanging as he walks in; raised to the flute when he plays
  m.lineWidth = 17; const A = (a, b) => lerp(a, b, play);
  m.beginPath(); m.moveTo(-40, -290); m.quadraticCurveTo(A(-72, -92), A(-220, -262), A(-58, -104), A(-158, -326)); m.stroke();
  m.beginPath(); m.moveTo(40, -290); m.quadraticCurveTo(A(72, 46), A(-220, -250), A(58, -30), A(-158, -334)); m.stroke();
  if (play > 0) { m.lineWidth = 8; m.beginPath(); m.moveTo(-8, -338); m.lineTo(lerp(-8, -150, play), lerp(-338, -318, play)); m.stroke();
    m.lineWidth = 3; m.beginPath(); m.moveTo(-150 * play + 6, -318); m.quadraticCurveTo(-150 * play + 2, -296, -150 * play - 8, -282); m.stroke(); }   // the flute, and its tassel
  m.restore();
  // legs: walking, then the right foot crossed over the left, toe down
  m.lineWidth = 24; const lf = [lerp(-12 - sw, -6, cross), 0], rf = [lerp(12 + sw, -46, cross), lerp(0, -8, cross)];
  m.beginPath(); m.moveTo(-16, -60); m.lineTo(lf[0], lf[1]); m.moveTo(16, -60); m.quadraticCurveTo(lerp(16, 18, cross), lerp(-30, -34, cross), rf[0], rf[1]); m.stroke();
  m.restore();
}
function krishnaHead(m, x, t, shadow) { m.save(); m.translate(x - 540 * .12, KT - 1236 * .12); m.scale(.12, .12); f12art(m, { t, shadow }); m.restore(); }
function stageCam(t) {
  if (t < 43.4) return { cx: 540, cy: lerp(520, 900, eio((t - 42.1) / 1.3)), k: 1 };
  if (t < 46.58) return { cx: 540, cy: 900, k: 1 + .05 * sp(t, 43.4, 46.58) };
  if (t < 48.6) return zc([540, 900], 1.05, [560, 880], 1.3, eio((t - 46.58) / 2.02));   // both of them in frame: the tyrant and the boy with the flute
  if (t < 50.8) return { cx: 560, cy: 880, k: 1.3 + .05 * sp(t, 48.6, 50.8) };
  if (t < 51.5) return zc([560, 880], 1.35, [800, 880], 1.9, eio((t - 50.8) / .7));
  if (t < 52.15) return zc([800, 880], 1.9, [800, 1236 * .12 + KT - 1236 * .12 - 33.12 + 0], 25 / 3, eio((t - 51.5) / .65));
  return { cx: 800, cy: KT - 33.12, k: 25 / 3 };
}
function sStage(c, t) {
  const B = stageBase(), light = sp(t, 42.15, 42.9), cam = stageCam(t);
  const th = (.05 * Math.sin(t * 1.25) + .14 * Math.sin((t - 48.9) * 5.5) * sp(t, 48.9, 49.2) * (1 - sp(t, 49.8, 50.5))) * (1 - sp(t, 50.8, 51.5)) * sp(t, 42.1, 42.9);   // the carved rays hand over still; the lamp only starts to swing once lit
  const lx = 540 + Math.sin(th) * 330, ly = Math.cos(th) * 330, sx = -(lx - 540) * 1.4;
  c.save(); view(c, cam.cx, cam.cy, cam.k);
  c.drawImage(B, 0, 0);
  // the shadows on the painted cloth
  const kx = lerp(-200, 330, eo((t - 42.6) / .9)), kw = 1 - sp(t, 43.3, 43.6), mo = sp(t, 49.27, 49.85);
  const qx = lerp(1180, 800, eo((t - 43.57) / .8)), qw = 1 - sp(t, 44.2, 44.5);
  c.save(); c.beginPath(); c.rect(40, 470, 1000, 780); c.clip();
  shadowLayer(c, m => { m.save(); m.translate(sx, 0); kansaShadow(m, kx, 1245, .85, mo, kw, kx / 30); m.restore(); if (t > 43.57) { krishnaBody(m, qx, qw, qx / 26, sp(t, 44.35, 44.85), sp(t, 44.55, 45.05)); krishnaHead(m, qx, t, true); } }, .8, 3);
  c.restore();
  // the lamp's light, and the dark
  c.fillStyle = rg(c, lx, ly + 320, 150, 1150, [[0, `rgba(20,16,16,${1 - light})`], [1, `rgba(20,16,16,${1 - .45 * light})`]]); c.fillRect(-2000, -2000, W + 4000, H + 4000);
  // the colour coming into Krishna's feather (from its eye outward)
  if (t > 52.15) { const R = 3000 * eio((t - 52.15) / .55), M = mk(), m = M.getContext('2d'); m.setTransform(c.getTransform()); krishnaHead(m, qx, t, false);
    m.setTransform(1, 0, 0, 1, 0, 0); m.globalCompositeOperation = 'destination-in'; m.fillStyle = rg(m, 540, 600, 0, Math.max(1, R), [[0, '#000'], [.55, '#000'], [1, 'rgba(0,0,0,0)']]); m.fillRect(0, 0, W, H);
    c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(M, 0, 0); c.restore(); }
  // the petromax and its beams (they were the linocut's carved rays)
  c.strokeStyle = '#2a2018'; c.lineWidth = 3; c.beginPath(); c.moveTo(540, -400); c.lineTo(lx, ly - 30); c.stroke();
  shape(c, k => { k.moveTo(lx - 26, ly - 30); k.lineTo(lx + 26, ly - 30); k.lineTo(lx + 16, ly - 46); k.lineTo(lx - 16, ly - 46); k.closePath(); }, '#3a2a18');
  shape(c, k => k.ellipse(lx, ly, 22, 30, 0, 0, 7), light > 0 ? `rgb(${lerp(40, 255, light) | 0},${lerp(30, 246, light) | 0},${lerp(20, 220, light) | 0})` : '#281e14');
  shape(c, k => { k.moveTo(lx - 20, ly + 28); k.lineTo(lx + 20, ly + 28); k.lineTo(lx + 12, ly + 50); k.lineTo(lx - 12, ly + 50); k.closePath(); }, '#3a2a18');
  const off = 1 - sp(t, 52.15, 52.7);   // as the feather takes its colour, the petromax's wash leaves with the stage
  if (light > 0) { glow(c, lx, ly, 950, '255,236,190', .24 * light * off); glow(c, lx, ly, 80, '255,250,230', .9 * light); }
  const b = sp(t, 42.1, 43.0); c.save(); c.translate(lx, ly); c.lineCap = 'butt'; if (b > .02) { c.globalCompositeOperation = 'lighter'; c.filter = `blur(${b * 6}px)`; }
  for (let i = 0; i < 26; i++) { const a = -Math.PI / 2 + (i - 12.5) * .085, [r, g, bb] = mixc([239, 230, 210], [255, 214, 150], b);
    c.strokeStyle = `rgba(${r},${g},${bb},${lerp(1, .09, b) * off})`; c.lineWidth = lerp(5.7, 16, b); c.beginPath(); c.moveTo(Math.cos(a) * 627, Math.sin(a) * 627); c.lineTo(Math.cos(a) * 1064, Math.sin(a) * 1064); c.stroke(); }
  c.restore();
  // footlights
  if (light > 0) for (let i = 0; i < 9; i++) { const x = 100 + i * 110; flame(c, x, 1262, 26 * light * (1 + .1 * Math.sin(t * 9 + i)), i + Math.floor(t * 8) % 3); glow(c, x, 1250, 120, '255,180,90', .2 * light * off); }
  // the village watching, and a hand raised among them: the same scar at the wrist — their own story
  const r = RND(5); c.save(); c.globalAlpha = light;   // the audience is seen only as the lamp comes up
  for (let row = 0; row < 4; row++) for (let i = 0; i < 6 + row; i++) {
    const x = 60 + i * (980 / (5 + row)) + (r() - .5) * 30 + Math.sin(t * .8 + i + row) * 3, y = 1380 + row * 120, s = .9 + row * .28, veil = r() < .45, vc = Math.floor(r() * 4);
    backHead(c, x, y, s, { veil: veil ? ['#4a1e1a', '#1e3442', '#4e4420', '#2e2036'][vc] : null, col: '#1c140e', ra: (.55 - row * .1) * light }); }
  c.restore();
  const hu = eo((t - 44.35) / .6); if (hu > 0) { const y0 = lerp(1950, 760, hu) + Math.sin(t * 2.3) * 4;
    c.save(); c.translate(-60, y0); c.scale(.55, .55);
    shape(c, hand, '#140e0a');
    inside(c, hand, () => { const rr = RND(19); band(c, rr); c.fillStyle = lg(c, 0, 895, 0, 985, [[0, '#3e0a06'], [.5, '#9a2416'], [1, '#3e0a06']]); c.fill(); });
    glow(c, 500, 940, 170, '235,80,45', .55 * light * sp(t, 44.6, 45.0));   // the same fresh wound as the linocut wrist: their own story
    c.globalCompositeOperation = 'lighter'; c.strokeStyle = `rgba(255,200,130,${.45 * light})`; c.lineWidth = 5; c.filter = 'blur(2px)'; c.beginPath(); hand(c); c.stroke();
    c.restore(); }
  c.restore();
}

// ════════ S12 · 52.7–54.75 · the feather: in its dark eye, a dawn and a flag going up
const EYE = (k, rx, ry, cy = 600) => { k.moveTo(540, cy - ry * 1.08); k.bezierCurveTo(540 + rx * 1.2, cy - ry, 540 + rx * 1.05, cy + ry * .7, 540, cy + ry);
  k.bezierCurveTo(540 - rx * 1.05, cy + ry * .7, 540 - rx * 1.2, cy - ry, 540, cy - ry * 1.08); k.closePath(); };
function f12art(c, o = {}) {
  const t = o.t || 0, sh = !!o.shadow;
  if (!sh) { c.fillStyle = rg(c, 540, 640, 50, 1200, [[0, '#0f3a3a'], [.5, '#071c22'], [1, '#02080a']]); c.fillRect(0, 0, W, H); }
  const r = RND(12); c.lineCap = 'round';
  for (let i = 0; i < 260; i++) { const y = 1180 - i * 3.6, sd = i % 2 ? 1 : -1, len = 120 + Math.sin(Math.min(1, i / 200) * Math.PI) * 260 + r() * 40, g = r(), lw = 1 + r() * 1.4;
    const sw = Math.sin(t * 1.4 + i * .05) * 7 * len / 380;
    c.strokeStyle = g < .55 ? `rgba(70,${150 + g * 140 | 0},${110 + g * 70 | 0},.42)` : `rgba(${180 + g * 50 | 0},${150 + g * 40 | 0},70,.36)`; c.lineWidth = lw;
    c.beginPath(); c.moveTo(540, y); c.quadraticCurveTo(540 + sd * len * .5 + sw * .4, y - len * .2, 540 + sd * len + sw, y - len * .55); c.stroke(); }
  const E = (rx, ry, col) => { c.save(); c.filter = 'blur(2.5px)'; shape(c, k => EYE(k, rx, ry), col); c.restore(); };
  if (sh) {   // a leather puppet: the rings are cut thin, so its shadow still reads as a peacock's eye
    const cut = (rx, ry, a) => { c.save(); c.globalCompositeOperation = 'destination-out'; E(rx, ry, `rgba(0,0,0,${a})`); c.restore(); };
    E(270, 300, '#000'); cut(214, 242, .72); E(196, 222, 'rgba(0,0,0,.82)'); cut(136, 156, .6); E(120, 140, '#000');
  } else {
  E(270, 300, rg(c, 500, 520, 60, 300, [[0, '#e0904a'], [1, '#9a4c18']]));
  E(214, 242, 'rgba(232,214,160,.9)');
  E(196, 222, rg(c, 540, 560, 30, 222, [[0, '#3fa060'], [1, '#14603a']]));
  E(136, 156, '#2a8a8a');
  E(120, 140, rg(c, 540, 650, 10, 150, [[0, '#1a2a70'], [.55, '#0e1648'], [.8, '#0a0c1c'], [1, '#0a0c1c']])); }
  // inside the dark heart of the eye — a dawn, and a flag going up its pole: the dream
  const dawn = sp(t, 52.4, 53.3), fl = sp(t, 53.45, 53.95);
  if (!sh) { c.save(); c.beginPath(); EYE(c, 116, 136); c.clip();
    if (dawn > 0) { c.fillStyle = lg(c, 0, 560, 0, 715, [[0, 'rgba(233,150,70,0)'], [1, `rgba(240,160,80,${.7 * dawn})`]]); c.fillRect(400, 540, 280, 180); glow(c, 520, lerp(745, 704, dawn), 90, '255,190,110', .7 * dawn); }
    if (fl > 0) { const fy = lerp(716, 556, eo(fl)), wv = (k, i) => Math.sin(t * 4.2 - k * 3 + i * .3) * 4 * k;
      [[222, 140, 60], [240, 234, 220], [70, 150, 90]].forEach(([R, G, B], i) => { const y0 = fy + i * 12, y1 = y0 + 12; c.fillStyle = `rgba(${R},${G},${B},.92)`;
        c.beginPath(); c.moveTo(582, y0); c.quadraticCurveTo(611, y0 + wv(.5, i), 640, y0 + 2 + wv(1, i)); c.lineTo(640, y1 + 2 + wv(1, i)); c.quadraticCurveTo(611, y1 + wv(.5, i), 582, y1); c.closePath(); c.fill(); });
      chakra(c, 611, fy + 18 + wv(.5, 1) * .5, 4.6, 'rgba(30,44,120,.95)'); }
    c.fillStyle = '#060818'; c.beginPath(); c.moveTo(400, 710); c.quadraticCurveTo(540, 698, 680, 710); c.lineTo(680, 780); c.lineTo(400, 780); c.fill();
    c.strokeStyle = 'rgba(12,14,34,.95)'; c.lineWidth = 3; c.beginPath(); c.moveTo(580, 708); c.lineTo(580, 552); c.stroke();
    c.restore(); }
  // the near barbs: as the camera goes into the eye they sweep past it and out of frame
  const near = o.near || 0;
  c.save(); if (near > 0) { c.translate(510, 500); c.scale(1 + 8 * near * near, 1 + 8 * near * near); c.translate(-510, -500); }
  { const r2 = RND(41); for (let i = 0; i < 120; i++) { const x = 300 + r2() * 480, y = 320 + r2() * 560, warm = r2() < .5, dx = r2(); const sw = Math.sin(t * 1.4 + i * .3) * 3;
    c.strokeStyle = `rgba(${warm ? '140,210,170' : '230,190,110'},.22)`; c.lineWidth = 1;
    c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + 30 + sw, y - 40, x + 24 + dx * 40 + sw * 2, y - 120); c.stroke(); } }
  c.restore();
  if (!sh) glow(c, 470 + Math.sin(t * .8) * 30, 470, 340, '170,255,230', .14 * (1 - near));
  c.strokeStyle = 'rgba(239,228,198,.75)'; c.lineWidth = 3.5; c.beginPath(); c.moveTo(540, 1270); c.quadraticCurveTo(552, 800, 540, 280); c.stroke();
  if (sh) { c.save(); c.translate(540, 0); c.scale(.6, 1); c.translate(-540, 0); }   // in shadow: a boy's head under the crown band, not the macro's wide dome
  shape(c, k => { k.moveTo(120, H); k.bezierCurveTo(140, 1330, 300, 1240, 540, 1236); k.bezierCurveTo(780, 1240, 940, 1330, 960, H); k.closePath(); }, '#0c0a12');
  for (let i = 0; i < 18; i++) { const x = 190 + i * 40; c.fillStyle = '#16121e'; c.beginPath(); c.arc(x, 1268 + Math.abs(i - 8.5) * 5, 22, 0, 7); c.fill(); }
  shape(c, k => { k.moveTo(250, 1320); k.bezierCurveTo(360, 1220, 720, 1220, 830, 1320); k.lineTo(820, 1350); k.bezierCurveTo(710, 1260, 370, 1260, 260, 1350); k.closePath(); },
    lg(c, 250, 0, 830, 0, [[0, '#6a4410'], [.5, '#ffd77a'], [1, '#6a4410']]));
  c.fillStyle = '#b8321f'; for (let i = 0; i < 9; i++) { const u = i / 8, x = 290 + u * 500, y = 1306 - Math.sin(u * Math.PI) * 52; c.beginPath(); c.arc(x, y, 7, 0, 7); c.fill(); }
  if (sh) c.restore();
  if (!sh) { c.save(); c.translate(560, 1190); c.rotate(-.42);
  shape(c, k => k.rect(-330, -12, 660, 24), lg(c, 0, -12, 0, 12, [[0, '#f0cf86'], [1, '#8a5a22']]));
  for (const x of [-290, 230, 290]) shape(c, k => k.rect(x, -13, 12, 26), '#d4a030');
  c.fillStyle = '#3a2010'; for (let i = 0; i < 6; i++) { c.beginPath(); c.arc(-120 + i * 40, 0, 4.5, 0, 7); c.fill(); }
  c.strokeStyle = '#b8321f'; c.lineWidth = 3; c.beginPath(); c.moveTo(300, 12); c.quadraticCurveTo(310 + Math.sin(t * 2) * 4, 60, 296, 100); c.moveTo(306, 12); c.quadraticCurveTo(322 + Math.sin(t * 2 + 1) * 4, 56, 318, 96); c.stroke();
  c.restore(); }
}
function sFeather(c, t) {
  let k = 1 + .04 * sp(t, 52.7, 54.1), cx = 540, cy = 600 + 360 / k;
  if (t > 54.1) ({ cx, cy, k } = zc([540, 600 + 360 / 1.04], 1.04, [510, 500], 34, eio((t - 54.1) / .65)));
  c.save(); view(c, cx, cy, k); f12art(c, { t, near: sp(t, 54.2, 54.72) }); c.restore();
}

// ════════ S13 · 54.75–58.24 · the last day: the eleventh lamp, the light, the bow breaks, the crown falls
const CROWN_PATH = [[0, 540, 978, 0], [.3, 640, 1066, 1.9], [.52, 700, 1118, 3.6], [.72, 760, 1222, 5.4], [.88, 806, 1262, 7.1], [1.05, 818, 1262, 7.55]];
function s13cam(t) {   // held on the eleventh lamp in the dark until it lights on ଦିନ, then back to the throne
  if (t < 55.15) return { cx: 874, cy: 1040, k: 9 * Math.pow(6 / 9, sp(t, 54.75, 55.15)) };
  if (t < 55.9) return zc([874, 1040], 6, [540, 960], 1, eio((t - 55.15) / .75));
  return { cx: 540, cy: 960, k: 1 + .05 * sp(t, 55.9, 58.3) }; }
function s13(c, t) {
  const cam = s13cam(t); c.save(); view(c, cam.cx, cam.cy, cam.k);
  c.fillStyle = lg(c, 0, 0, 0, H, [[0, '#0b0b1a'], [1, '#050304']]); c.fillRect(-100, -100, W + 200, H + 200);
  // the light reaching down — he is the light, never a face
  const Ls = sp(t, 55.5, 56.1); if (Ls > 0) { c.save(); c.beginPath(); c.rect(0, 0, W, 160 + 1300 * Ls); c.clip(); c.globalCompositeOperation = 'lighter';
    c.fillStyle = lg(c, 160, 160, 700, 1300, [[0, 'rgba(255,236,190,.38)'], [1, 'rgba(255,236,190,0)']]); c.filter = 'blur(22px)';
    c.beginPath(); c.moveTo(60, 160); c.lineTo(360, 160); c.lineTo(1040, 1340); c.lineTo(520, 1340); c.closePath(); c.fill(); c.restore(); }
  shape(c, k => { k.moveTo(360, 1090); k.lineTo(360, 560); k.quadraticCurveTo(540, 420, 720, 560); k.lineTo(720, 1090); k.closePath(); }, lg(c, 360, 0, 720, 0, [[0, '#3a240c'], [.5, '#9a6c28'], [1, '#3a240c']]));
  shape(c, k => { k.moveTo(400, 1090); k.lineTo(400, 600); k.quadraticCurveTo(540, 500, 680, 600); k.lineTo(680, 1090); k.closePath(); }, '#2a0c08');
  for (let i = 0; i < 5; i++) shape(c, k => k.rect(160 - i * 60, 1080 + i * 52, 760 + i * 120, 52), lg(c, 0, 0, W, 0, [[0, '#2a1a0c'], [.5, i % 2 ? '#6e4a1c' : '#8a5e24'], [1, '#2a1a0c']]));
  shape(c, k => k.ellipse(540, 990, 120, 22, 0, 0, 7), '#5a160c');
  // the spot on the seat, on "Kansa"
  glow(c, 540, 900, 230, '255,220,150', .32 * sp(t, 56.55, 56.85));
  // eleven lamps for eleven days: ten burnt out, the last one lit
  for (let i = 0; i < 11; i++) { const x = 220 + i * 64;
    shape(c, k => { k.moveTo(x - 16, 1074); k.quadraticCurveTo(x, 1094, x + 18, 1072); k.lineTo(x + 24, 1068); k.lineTo(x - 16, 1074); k.closePath(); }, '#5a3a22');
    if (i < 10) { c.strokeStyle = 'rgba(200,190,180,.22)'; c.lineWidth = 2; c.beginPath(); c.moveTo(x + 14, 1068); for (let j = 1; j < 8; j++) c.lineTo(x + 14 + Math.sin(t * 2 + j * .9 + i) * 5 * j / 4, 1068 - j * 9); c.stroke(); }
    else { const dk = .92 * (1 - sp(t, 55.15, 55.55)); if (dk > 0) { c.fillStyle = `rgba(10,12,28,${dk})`; c.fillRect(-2000, -2000, W + 4000, H + 4000); }   // dark until the last lamp catches; its own flame is drawn above the dark
      const f = sp(t, 55.15, 55.4); if (f > 0) { flame(c, x + 14, 1068, 30 * f * (1 + .1 * Math.sin(t * 11)), 4); glow(c, x + 14, 1056, 160, '255,180,90', .4 * f); } } }
  // the great bow across the throne — whole, then broken in two on "badha"
  const s = eo((t - 57.16) / .4), whole = t < 57.16; c.lineCap = 'round';
  const half = (sd, rot, dx, dy) => { c.save(); c.translate(540 + sd * 40 + dx, 760 + dy); c.rotate(rot);
    c.strokeStyle = lg(c, 0, -20, 0, 20, [[0, '#f3cf7c'], [1, '#6a4010']]); c.lineWidth = 30; c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(sd * 150, -150, sd * 300, -110, sd * 400, -10); c.stroke();
    c.strokeStyle = '#7a1c14'; c.lineWidth = 34; c.beginPath(); c.moveTo(sd * 8, -6); c.lineTo(sd * 60, -46); c.stroke();
    if (!whole) { c.strokeStyle = '#e9e2d0'; c.lineWidth = 2.4; c.beginPath(); c.moveTo(sd * 400, -10); c.bezierCurveTo(sd * 330, 90 * s, sd * 180, 10, sd * 130, 120 * s); c.stroke(); }
    c.restore(); };
  if (whole) { c.strokeStyle = '#e9e2d0'; c.lineWidth = 2.4; c.beginPath(); c.moveTo(100, 750); c.lineTo(980, 750); c.stroke(); shape(c, k => k.rect(490, 724, 100, 34), '#7a1c14'); }
  half(-1, -.18 * s - .2 * s, -50 * s, 30 * s); half(1, .22 * s + .2 * s, 60 * s, 40 * s);
  if (!whole) { const u = t - 57.16, r = RND(13); c.fillStyle = '#f3cf7c'; for (let i = 0; i < 26; i++) { const a = r() * Math.PI * 2, v = 200 + r() * 500;
    c.save(); c.translate(540 + Math.cos(a) * v * u, 750 + Math.sin(a) * v * u + 900 * u * u); c.rotate(r() * 6 + u * 8); c.fillRect(-12, -2, 24, 4); c.restore(); }
    glow(c, 540, 750, 260, '255,220,150', .55 * Math.exp(-u * 4)); }
  // the feather, drifting down the light
  if (t > 55.5) { const u = clamp((t - 55.5) / 3); feather(c, lerp(230, 500, u) + Math.sin(t * 1.3) * 18, lerp(-60, 690, eo(u)), .55, .5 + Math.sin(t * 1.1) * .12, { seed: 2 }); }
  // the crown: on the seat, then tumbling down the steps
  const f = t - 57.25; let cx = 540, cy = 978, cr = 0;
  if (f > 0) { let j = 0; while (j < CROWN_PATH.length - 2 && f > CROWN_PATH[j + 1][0]) j++; const [f0, x0, y0, r0] = CROWN_PATH[j], [f1, x1, y1, r1] = CROWN_PATH[j + 1], u = clamp((f - f0) / (f1 - f0));
    cx = lerp(x0, x1, u); cy = lerp(y0, y1, u) - Math.sin(u * Math.PI) * (j < 4 ? 46 : 0); cr = lerp(r0, r1, u); }
  c.save(); c.translate(cx, cy); c.rotate(cr); crown(c, 0, 0, .62, lg(c, -100, 0, 100, 0, [[0, '#5b3a12'], [.5, '#f3cf7c'], [1, '#4a2e0c']]), '#5a360c'); c.restore();
  c.restore();
}

// ════════ S14 · 58.24–63.55 · not just a play: the stage in the middle of a whole town; fireworks; abir
const R = [405, 800, 270, 480];
function s14cam(t) {
  if (t < 60.5) return zc([540, 1040], 4, [540, 960], 1, eio((t - 58.24) / 2.26));
  if (t < 61.4) return { cx: 540, cy: lerp(960, 900, eio((t - 60.5) / .9)), k: 1 };
  if (t < 62.3) return { cx: 540, cy: 900, k: 1 + .02 * sp(t, 61.4, 62.3) };
  return zc([540, 900], 1.02, [540, 1040], 4, eio((t - 62.3) / 1.25));
}
function burst(c, x, y, Rr, col, n, seed, u) {
  if (u <= 0) return; const r = RND(seed), a0 = Math.max(0, 1 - Math.max(0, u - .55) / .9); if (a0 <= 0) return;
  c.save(); c.globalCompositeOperation = 'lighter'; const g = eo(u / .55);
  for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + r() * .05, l = Rr * (.75 + r() * .25) * g, droop = u * u * 60;
    c.strokeStyle = `rgba(${col},${(.45 + r() * .4) * a0})`; c.lineWidth = 2; c.beginPath(); c.moveTo(x + Math.cos(a) * l * .35, y + Math.sin(a) * l * .35 + droop * .3);
    c.quadraticCurveTo(x + Math.cos(a) * l * .7, y + Math.sin(a) * l * .7 + droop * .5, x + Math.cos(a) * l, y + Math.sin(a) * l + l * .12 + droop); c.stroke();
    c.fillStyle = `rgba(${col},${.9 * a0})`; c.beginPath(); c.arc(x + Math.cos(a) * l, y + Math.sin(a) * l + l * .12 + droop, 2.6, 0, 7); c.fill(); }
  c.restore(); glow(c, x, y, Rr * 1.1, col, .22 * a0);
}
function s14(c, t) {
  const cam = s14cam(t);
  const I = mk(), ig = I.getContext('2d'); if (t < 61.9) s13(ig, t); else endScene(ig, t);
  c.save(); view(c, cam.cx, cam.cy, cam.k);
  c.fillStyle = lg(c, 0, -400, 0, 1100, [[0, '#04050f'], [.6, '#0e0b1a'], [1, '#1c1008']]); c.fillRect(-400, -800, W + 800, 2000);
  const r = RND(21); c.fillStyle = '#e9e2d0'; for (let i = 0; i < 90; i++) { c.globalAlpha = .2 + r() * .5; c.beginPath(); c.arc(r() * W, -300 + r() * 1100, r() * 1.4 + .4, 0, 7); c.fill(); } c.globalAlpha = 1;
  // rockets, then the sky breaking open on "utsaba"
  for (const [x, y, tb, col, Rr, n, sd] of [[270, 330, 61.58, '255,190,90', 250, 64, 1], [800, 270, 61.68, '250,245,235', 280, 72, 2], [540, 520, 61.8, '110,210,120', 200, 56, 3]]) {
    const ru = clamp((t - (tb - .55)) / .55); if (ru > 0 && ru < 1) { const yy = lerp(880, y, eo(ru)); c.strokeStyle = `rgba(${col},.7)`; c.lineWidth = 2; c.beginPath(); c.moveTo(x, yy); c.lineTo(x + 3, yy + 60); c.stroke(); glow(c, x, yy, 30, col, .6); }
    burst(c, x, y, Rr, col, n, sd, t - tb); }
  // the town's rooftops and its strings of bulbs
  c.fillStyle = '#07050a'; c.beginPath(); c.moveTo(-400, 900); for (let x = -400; x <= W + 400; x += 60) c.lineTo(x, 860 + ((x + 400) / 60 % 3) * 24); c.lineTo(W + 400, 1400); c.lineTo(-400, 1400); c.fill();
  c.fillStyle = '#ffd98a'; for (let s = 0; s < 3; s++) for (let x = -400; x < W + 400; x += 16) { c.globalAlpha = .6 + .4 * Math.sin(t * 4 + x * .1 + s); c.fillRect(x, 900 + s * 24 + Math.sin((x + 400) / (W + 800) * Math.PI) * 40, 3, 3); } c.globalAlpha = 1;
  glow(c, 540, 1040, 600, '255,210,140', .3);
  { const rh = RND(44); for (let row = 0; row < 9; row++) { const y = 1000 + row * 34, s = .3 + row * .08, step = 46 * s;
      for (let x = -420 + (row % 2) * step / 2; x < W + 420; x += step) { const jx = (rh() - .5) * step * .5, jy = (rh() - .5) * 8, ph = rh() * 6, hx = x + jx + Math.sin(t * 1.5 + ph) * 2 * s, hy = y + jy;
        c.fillStyle = '#120a06'; c.beginPath(); c.ellipse(hx, hy - 30 * s, 22 * s, 26 * s, 0, 0, 7); c.fill(); c.beginPath(); c.ellipse(hx, hy + 10 * s, 46 * s, 30 * s, 0, Math.PI, 0); c.fill();
        c.strokeStyle = `rgba(255,190,120,${.22 + .2 * (1 - Math.abs(hx - 540) / 900)})`; c.lineWidth = 1.6 * s + .4; c.beginPath(); c.arc(hx, hy - 30 * s, 23 * s, Math.PI * 1.15, Math.PI * 1.85); c.stroke();
        if (rh() < .06) { c.fillStyle = 'rgba(255,200,110,.8)'; c.beginPath(); c.arc(hx + 14 * s, hy - 10 * s, 3 * s + 1, 0, 7); c.fill(); } } } }
  // the stage: a painted gate on a platform, a petromax, footlights — and the play inside it
  c.drawImage(I, R[0], R[1], R[2], R[3]);
  // the play ends: the curtain comes down — and goes up again on Kansa's court, as we go in
  const cd = sp(t, 60.95, 61.5) * (1 - sp(t, 62.2, 62.85)); if (cd > 0) { const [x, y, w, h] = R, ch = h * cd;
    c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip();
    const st = []; for (let i = 0; i <= 12; i++) st.push([i / 12, i % 2 ? '#a21c16' : '#4e0a08']); c.fillStyle = lg(c, x, 0, x + w, 0, st);
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + w, y); for (let i = 12; i >= 0; i--) c.lineTo(x + i * w / 12, y + ch + (i % 2 ? 6 : 0)); c.closePath(); c.fill();
    c.fillStyle = lg(c, 0, y, 0, y + ch, [[0, 'rgba(0,0,0,.35)'], [.3, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,.2)']]); c.fillRect(x, y, w, ch);
    c.fillStyle = '#d4a24a'; c.fillRect(x, y + ch - 12, w, 8); for (let i = 0; i < 18; i++) { const tx = x + 8 + i * (w - 16) / 17; c.beginPath(); c.moveTo(tx - 4, y + ch - 4); c.lineTo(tx, y + ch + 10); c.lineTo(tx + 4, y + ch - 4); c.fill(); }
    c.restore(); }
  for (const x of [372, 675]) shape(c, k => k.rect(x, 760, 33, 530), lg(c, x, 0, x + 33, 0, [[0, '#4a2c0c'], [.5, '#d4a24a'], [1, '#4a2c0c']]));
  shape(c, k => { k.moveTo(356, 800); k.lineTo(356, 750); k.quadraticCurveTo(540, 680, 724, 750); k.lineTo(724, 800); k.closePath(); }, lg(c, 0, 690, 0, 800, [[0, '#d4a24a'], [1, '#6a3e10']]));
  c.fillStyle = '#7a1c14'; for (let i = 0; i < 9; i++) { const x = 380 + i * 40; c.beginPath(); c.moveTo(x, 760); c.lineTo(x + 14, 790); c.lineTo(x + 28, 760); c.fill(); }
  shape(c, k => { k.moveTo(330, 1280); k.lineTo(750, 1280); k.lineTo(780, 1330); k.lineTo(300, 1330); k.closePath(); }, lg(c, 0, 1280, 0, 1330, [[0, '#c89a54'], [1, '#4a2e12']]));
  const fl = sp(t, 58.45, 59.1) * (1 - sp(t, 62.85, 63.4));   // the footlights catch as we pull back, and go down as the show ends
  if (fl > 0) for (let i = 0; i < 8; i++) { const x = 360 + i * 52; flame(c, x, 1284, 14 * fl, i + Math.floor(t * 8) % 3); }
  c.strokeStyle = '#2a2018'; c.lineWidth = 2; c.beginPath(); c.moveTo(540, 600); c.lineTo(540, 700); c.stroke(); glow(c, 540, 712, 200, '255,236,190', .45 * (1 - clamp((cam.k - 1.3) / 1.7)));   // its wash is part of the wide view only: none of it on the play at 1:1 shape(c, k => k.ellipse(540, 712, 9, 12, 0, 0, 7), '#fff3d8');
  // the crowd, from inside it: heads and arms, rising on "utsaba"
  const rise = sp(t, 61.58, 61.95), rc = RND(30), fdy = 700 * (1 - eo((t - 58.24) / 1.2)) + 700 * eio((t - 62.3) / 1.15);   // foreground parallax: in from below as we pull back, out below as we push in
  for (let row = 0; row < 3; row++) for (let i = 0; i < 8 - row; i++) {
    const x = 40 + i * (1000 / (7 - row)) + (rc() - .5) * 50, y = 1290 + row * 120, s = 1 + row * .45, arm = rc() < .7, sd = rc() < .5 ? -1 : 1, jx = (rc() - .5) * 30;
    c.save(); c.translate(x + Math.sin(t * 1.7 + i) * 3, y + fdy * (1 + row * .4)); c.scale(s, s); c.fillStyle = '#0d0806';
    c.beginPath(); c.ellipse(0, -60, 30, 36, 0, 0, 7); c.fill();
    c.beginPath(); c.moveTo(-70, 80); c.quadraticCurveTo(-64, -10, -26, -22); c.lineTo(26, -22); c.quadraticCurveTo(64, -10, 70, 80); c.fill();
    if (arm) { const ar = rise * (.8 + .2 * Math.sin(t * 6 + i)); c.lineWidth = 16; c.lineCap = 'round'; c.strokeStyle = '#0d0806';
      const hx = sd * lerp(60, 50 + jx, ar), hy = lerp(20, -170, ar); c.beginPath(); c.moveTo(sd * 34, -14); c.quadraticCurveTo(sd * 60, lerp(0, -90, ar), hx, hy); c.stroke();
      c.beginPath(); c.arc(hx, hy - 6, 12, 0, 7); c.fill(); }
    c.globalCompositeOperation = 'lighter'; c.strokeStyle = 'rgba(255,200,130,.45)'; c.lineWidth = 2.5; c.beginPath(); c.arc(0, -60, 31, Math.PI * 1.15, Math.PI * 1.85); c.stroke();
    c.restore(); }
  c.restore();
}

// ════════ S15 · 63.55–67.7 · Kansa's court again: he begins "Jay Jagannath" — stops — looks round. (→ the first frame)
// the payoff, mirrored on the opening: he begins "ଜୟ…" — the word leaves his lips at full size — he stops, swallows it back,
// Kansa's eyes kindle, he glances behind him, back, and behind him again; then we pull back to the very first frame.
function endWords(d, t) {
  if (t < 64.12 || t > 65.4) return;
  const out = eo((t - 64.12) / .45), back = eio((t - 64.9) / .45), u = out * (1 - back);
  d.save(); d.font = '600 64px "Odia"'; const w0 = d.measureText('ଜୟ ଜଗନ୍ନାଥ').width, wj0 = d.measureText('ଜୟ').width;
  const s = lerp(.4, 1.05, u), jx = lerp(392, 482, u), y = lerp(446, 392, u) + Math.sin(t * 2.4) * 5 * u + Math.sin(t * 40) * 2.2 * sp(t, 64.55, 64.9) * (1 - back);
  const x = jx + (w0 / 2 - wj0 / 2) * s;   // place it by where ଜୟ itself sits: just in front of his lips, out into the dark
  d.translate(x, y); d.scale(s, s);
  const w = w0, wj = wj0, rev = Math.min(sp(t, 64.12, 64.5), 1 - back) * (wj + 14);
  d.beginPath(); d.rect(-w / 2 - 10, -80, rev, 120); d.clip();
  d.shadowColor = 'rgba(255,190,90,.8)'; d.shadowBlur = 22; d.fillStyle = '#f6d58a'; d.textAlign = 'center'; d.fillText('ଜୟ ଜଗନ୍ନାଥ', 0, 20); d.restore();
}
export function endScene(c, t) {
  const tt = t - 67.7;
  const g1 = sp(t, 66.06, 66.2) * (1 - sp(t, 66.42, 66.56)), g2 = sp(t, 66.72, 66.86) * (1 - sp(t, 67.12, 67.3)), turn = Math.max(g1, g2);
  const eyes = sp(t, 65.6, 65.85) * (1 - sp(t, 67.2, 67.5)) * (.75 + .25 * Math.sin(t * 9));
  // in on his face as he speaks; a small drift after each glance; back out to the wide court for the loop (drawn at the zoomed scale: sharp)
  const pin = eio((t - 63.55) / .9) * (1 - eio((t - 66.95) / .75)), dx = -14 * g1 + -14 * g2;
  c.save(); view(c, lerp(540, 470 + dx, pin), lerp(960, 620, pin), lerp(1, 1.45, pin));
  durbar(c, false, { sealY: -100, imprint: false, t: tt, eyes: eyes > 0 ? eyes : 0, turn: turn > 0 ? turn : undefined });
  endWords(c, t); motes(c, tt); c.restore();
}

export const CAPS2 = [
  [21.92, 25.17, ['King Kansa summons', 'government *officers* to his court —']],
  [25.57, 28.00, ['even the *Chief Minister*', 'has had to appear.']],
  [28.72, 31.06, ['But why did this *yatra* begin?']],
  [31.48, 32.65, ['It was *1948*.']],
  [33.55, 36.29, ['India had been free', 'for only a few *months*.']],
  [36.80, 41.39, ['The wound of British rule', 'was still *fresh* in every mind.']],
  [41.79, 46.06, ['Then Bargarh saw its own story', 'in the *Krishna Leela*.']],
  [46.58, 50.33, ['In cruel Kansa,', 'they saw *British rule* —']],
  [50.80, 51.97, ['and in Krishna —']],
  [52.32, 54.06, ['the dream of a *free India*.']],
  [54.47, 57.95, ['So on the last day, when Krishna', 'slays *Kansa*,']],
  [58.24, 60.42, ['for Bargarh it is not just a *play* —']],
  [60.72, 62.14, ['it is a festival of *freedom*.']],
  [62.48, 67.46, ['Until then, in Bargarh,', 'before *Jay Jagannath* — look around!']],
];

export function back(c, t) {
  if (t < 36.6) return s68(c, t);
  if (t < 42.1) return sLino(c, t);
  if (t < 52.7) return sStage(c, t);
  if (t < 54.75) return sFeather(c, t);
  if (t < 58.24) return s13(c, t);
  if (t < 63.55) return s14(c, t);
  return endScene(c, t);
}
