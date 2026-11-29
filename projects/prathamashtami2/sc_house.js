// The family's house in watercolour (21.0 – 36.6 s): night → the bhara pole becomes the ridge beam → dawn → the sari on the line.
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, load } from './common.js';
import { P, ell, cam, KEYS, basket, gifts, paper, FIBP } from './sc_v3.js';
import * as B from './body.js';
import { PROP } from './sc_v3.js';
const IMG = {}; const NAMES = ['sky_dawn', 'sky_night', 'back_dawn', 'back_night', 'wall_dawn', 'wall_night', 'roof_dawn', 'roof_night'];
export async function loadHouse() { for (const n of NAMES) IMG[n] = await load(`plates4/${n}.png`); }
const dr = (c, n, a = 1, dy = 0) => { if (a <= 0) return; const im = IMG[n], k = im.height / H; c.save(); c.globalAlpha *= a; c.drawImage(im, 0, dy, W, H);
  if (n.startsWith('sky')) c.drawImage(im, 0, 0, im.width, 3, 0, dy - 1600, W, 1600 + 1);   // the sky continues above the plate
  if (n.startsWith('back')) c.drawImage(im, 0, im.height - 3, im.width, 3, 0, dy + H - 1, W, 1700);   // and the courtyard below it
  c.restore(); };
export const POLE = { x: 540, y: 842, L: 540 };   // the bhara resting on its two pegs under the eave
const RIDGE = { y: 506, L: 600 };
function silhouettes(c, t) {   // Aai (sari, pallu over her head, bangled arm) and the younger girl (braid) inside the lit window: her hand comes down to the child's head
  const k = ss(seg(t, 23.7, 24.6)) * (1 - ss(seg(t, 27.0, 27.6)));
  c.save(); c.beginPath(); c.rect(584, 904, 112, 134); c.clip(); c.fillStyle = '#2b1208';
  if (PROP) {   // a window shows people from the chest up: Aai bends toward the girl, her bangled arm comes down to her head
    c.save(); c.translate(610, 1170); c.scale(.27, .27); B.person(c, 'aai', { lean: .1 + .06 * k, bow: .3, legs: [[.02, 0], [-.02, 0]], arms: [[.3 + .7 * k + .05 * Math.sin(t * 4) * k, .28], [.1, .2]] }); c.restore();
    c.save(); c.translate(676, 1112); c.scale(-.23, .23); B.person(c, 'girl', { bow: -.2 + .1 * k, legs: [[.03, 0], [-.03, 0]], arms: [[.3, 1.0], [.2, 1.1]] }); c.restore(); c.restore(); return; }
  c.save(); c.translate(624, 1040); c.scale(.14, .14); B.person(c, 'aai', { lean: .08 + .08 * k, bow: .3, legs: [[.02, 0], [-.02, 0]], arms: [[.3 + .7 * k + .05 * Math.sin(t * 4) * k, .28], [.1, .2]] }); c.restore();
  c.save(); c.translate(672, 1040); c.scale(-.125, .125); B.person(c, 'girl', { bow: -.2 + .1 * k, legs: [[.03, 0], [-.03, 0]], arms: [[.3, 1.0], [.2, 1.1]] }); c.restore();
  c.restore();
}
function windowGlow(c, t, night) {
  const g = c.createLinearGradient(0, 904, 0, 1038); g.addColorStop(0, '#ffe3a2'); g.addColorStop(1, '#ff9a3c'); c.save(); c.fillStyle = g; c.globalAlpha *= lerp(.55, 1, night) * (.97 + .03 * Math.sin(t * 9)); c.fillRect(580, 900, 120, 142); c.restore();
  silhouettes(c, t);
}
function pegs(c) { for (const x of [300, 780]) { c.save(); c.fillStyle = '#3a1c0c'; c.beginPath(); c.roundRect(x - 9, 836, 18, 34, 4); c.fill(); c.fillStyle = 'rgba(255,214,150,.35)'; c.fillRect(x - 6, 838, 3, 28); c.restore(); } }
function bamboo(c, x, y, L, ang, lw = 20) {
  c.save(); c.translate(x, y); c.rotate(ang);
  const g = c.createLinearGradient(0, -lw / 2, 0, lw / 2); g.addColorStop(0, '#e6c87a'); g.addColorStop(.5, '#c59a4a'); g.addColorStop(1, '#8c6428'); c.fillStyle = g; c.beginPath(); c.roundRect(-L / 2, -lw / 2, L, lw, lw / 2); c.fill();
  c.fillStyle = 'rgba(70,40,12,.7)'; for (let k = -2; k <= 2; k++) c.fillRect(k * L * .2 - 2, -lw / 2, 4, lw);
  c.restore();
}
function hang(c, x, y, s, items, a = 1) {   // a basket hanging from the pole's end (y is the pole), with its cords
  const top = y + 190 * s; c.save(); c.globalAlpha *= a; basket(c, x, y, s, 1, items ? (cc, xx, tt, ss_) => items(cc, xx, tt, ss_) : null); c.restore();
}
function dust(c, x, y, k) { if (k <= 0 || k >= 1) return; c.save(); for (let i = 0; i < 16; i++) { const a = hh(i) * Math.PI, d = 30 + 90 * eo(k) * hh(i + 5); c.globalAlpha = (1 - k) * .5; c.fillStyle = '#d9c39a'; c.beginPath(); c.arc(x + (hh(i + 2) - .5) * 520 + Math.cos(a) * d * .3, y - Math.sin(a) * d * .5, 8 + 10 * hh(i + 9), 0, 7); c.fill(); } c.restore(); }
function sariLine(c, t) {
  const un = eo(seg(t, 33.0, 34.4)); if (un <= 0) return;
  const y0 = 1296, h = 330 * un, x0 = 250, x1 = 830; c.save();
  c.strokeStyle = '#6a4a28'; c.lineWidth = 8; c.lineCap = 'round'; for (const x of [150, 930]) { c.beginPath(); c.moveTo(x, 1620); c.lineTo(x + (x < 500 ? 6 : -6), 1270); c.stroke(); }
  c.lineWidth = 3; c.strokeStyle = '#3a2a1a'; c.beginPath(); c.moveTo(156, 1276); c.quadraticCurveTo(540, y0 - 6, 924, 1276); c.stroke();
  const sw = y => Math.sin(y * .018 + t * 2.1) * (5 + 10 * un) * (y - y0) / 330;
  const cloth = P(p => { p.moveTo(x0, y0); p.lineTo(x1, y0); for (let k = 0; k <= 12; k++) { const y = y0 + h * k / 12; p.lineTo(x1 + sw(y), y); } for (let k = 12; k >= 0; k--) { const y = y0 + h * k / 12; p.lineTo(x0 + sw(y) + 8 * Math.sin(k * 1.3 + t * 3) * un * (k / 12), y + (k === 12 ? 6 * Math.sin(t * 3) : 0)); } p.closePath(); });
  c.save(); c.shadowColor = 'rgba(60,20,10,.4)'; c.shadowBlur = 14; c.shadowOffsetY = 8; c.fillStyle = '#b3241c'; c.fill(cloth); c.restore();
  c.save(); c.clip(cloth);
  const g = c.createLinearGradient(x0, 0, x1, 0); g.addColorStop(0, 'rgba(255,200,150,.0)'); g.addColorStop(.5, 'rgba(255,170,110,.18)'); g.addColorStop(1, 'rgba(255,230,170,.35)'); c.fillStyle = g; c.fillRect(x0 - 20, y0, x1 - x0 + 40, h);
  c.strokeStyle = 'rgba(70,6,4,.3)'; c.lineWidth = 6; for (let k = 1; k < 10; k++) { c.beginPath(); c.moveTo(x0 + k * 58, y0); c.bezierCurveTo(x0 + k * 58 + 14 * Math.sin(t * 2 + k), y0 + h * .4, x0 + k * 58 - 10, y0 + h * .7, x0 + k * 58 + 6 * Math.sin(t * 2 + k), y0 + h); c.stroke(); }
  c.fillStyle = '#e3b65a'; c.fillRect(x0 - 20, y0 + h - 44, x1 - x0 + 60, 30); c.fillRect(x0 - 20, y0 + h - 56, x1 - x0 + 60, 7); c.fillRect(x0 - 20, y0 + 14, 22, h); c.fillRect(x1 - 6, y0 + 14, 22, h);
  c.fillStyle = '#8a1410'; for (let k = 0; k < 14; k++) { c.beginPath(); c.moveTo(x0 + k * 42 + 8, y0 + h - 14); c.lineTo(x0 + k * 42 + 22, y0 + h - 40); c.lineTo(x0 + k * 42 + 36, y0 + h - 14); c.fill(); }
  const bl = Math.exp(-Math.pow((t - 35.95) / .35, 2)); if (bl > .02) { c.globalCompositeOperation = 'lighter'; const gg = c.createLinearGradient(0, y0 + h - 60, 0, y0 + h - 10); gg.addColorStop(0, `rgba(255,214,120,${.85 * bl})`); gg.addColorStop(1, `rgba(255,214,120,0)`); c.fillStyle = gg; c.fillRect(x0 - 20, y0 + h - 70, x1 - x0 + 60, 70); }
  c.restore(); c.restore();
}
function birds(c, t, a) { if (a <= 0) return; c.save(); c.strokeStyle = `rgba(60,40,70,${.7 * a})`; c.lineWidth = 3; c.lineCap = 'round'; for (let k = 0; k < 5; k++) { const x = 160 + k * 150 + (t * 36) % 120, y = 330 + k * 42 + 10 * Math.sin(t * 3 + k), f = Math.sin(t * 9 + k) * 8; c.beginPath(); c.moveTo(x - 18, y - f); c.quadraticCurveTo(x - 8, y - 10, x, y); c.quadraticCurveTo(x + 8, y - 10, x + 18, y - f); c.stroke(); } c.restore(); }
export function sceneH(c, t) {
  const night = 1 - ss(seg(t, 30.5, 32.2));
  const [wx, wy, z, sy] = KEYS(t, [[21.1, 540, 835, 1.37, 560], [23.3, 540, 900, 1.0, 900], [23.9, 540, 900, 1.04, 900], [24.8, 650, 960, 1.55, 800], [26.4, 650, 960, 1.55, 800], [27.4, 540, 900, 1.0, 900], [28.3, 540, 800, 1.0, 800],
    [29.6, 540, 700, 1.1, 760], [30.8, 540, 760, 1.0, 800], [32.3, 540, 960, 1.0, 900], [33.0, 540, 1380, 1.22, 800], [35.6, 540, 1420, 1.3, 800], [36.6, 540, 1455, 3.4, 800]]);
  c.save(); cam(c, wx, wy, z, 540, sy);
  dr(c, 'sky_night', 1); dr(c, 'sky_dawn', 1 - night);
  if (night < 1) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(800, 1090, 20, 800, 1090, 520); g.addColorStop(0, `rgba(255,214,140,${.55 * (1 - night)})`); g.addColorStop(1, 'rgba(255,170,90,0)'); c.fillStyle = g; c.fillRect(200, 600, 1200, 1000); c.restore(); }
  birds(c, t, (1 - night) * ss(seg(t, 31.5, 32.5)));
  dr(c, 'back_night', 1); dr(c, 'back_dawn', 1 - night);
  windowGlow(c, t, night);
  dr(c, 'wall_night', 1); dr(c, 'wall_dawn', 1 - night);
  // the baskets are lowered to the veranda when the pole is taken up
  const low = eio(seg(t, 27.3, 28.2)), rise = eio(seg(t, 28.3, 29.5));
  const sway = Math.sin(t * 1.5) * .012 * (1 - rise) + .02 * Math.sin(t * 2.4) * Math.exp(-(t - 24.9) * 1.5) * (t > 24.9 ? 1 : 0);
  const lx = POLE.x - POLE.L / 2 * .94, rx = POLE.x + POLE.L / 2 * .94;
  const gy = lerp(POLE.y, 1020, low);
  if (low < 1 || true) {
    const bigA = 1 - ss(seg(t, 29.4, 29.7)) * 0; hang(c, lx + 7 * Math.sin(t * 1.5), gy, .56, (cc, x, top, s) => gifts(cc, x - 4, top, s, 1), 1);
    hang(c, rx - 5 * Math.sin(t * 1.6), gy, .5, null, 1);
  }
  pegs(c);
  // the roof: it lifts a little to take the beam, then settles on it
  const rl = ss(seg(t, 28.9, 29.3)) * (1 - eo(seg(t, 29.55, 30.0)));
  const roofDy = -34 * rl + (t > 29.9 && t < 30.2 ? 3 * Math.sin((t - 29.9) * 40) : 0);
  c.save(); c.translate(0, roofDy); dr(c, 'roof_night', 1); dr(c, 'roof_dawn', 1 - night); c.restore();
  dust(c, 540, 790, seg(t, 29.9, 30.9));
  // the pole: on its pegs → up the house → the ridge beam
  const py = lerp(POLE.y, RIDGE.y + 2, rise), pL = lerp(POLE.L, RIDGE.L, rise);
  bamboo(c, 540, py, pL, sway * (1 - rise) + .0, lerp(20, 26, rise));
  if (rise > .98) { c.save(); c.fillStyle = '#6a4a28'; for (const x of [250, 830]) { c.beginPath(); c.roundRect(x - 8, RIDGE.y - 6, 16, 30, 3); c.fill(); } c.restore(); }
  // the clothesline and the sari
  sariLine(c, t);
  c.restore();
  // night wash and a soft shade for the captions
  const sh = c.createLinearGradient(0, 1180, 0, 1920); sh.addColorStop(0, 'rgba(10,6,14,0)'); sh.addColorStop(.4, `rgba(10,6,14,${.5 + .15 * night})`); sh.addColorStop(1, 'rgba(10,6,14,.85)'); c.fillStyle = sh; c.fillRect(0, 1180, W, 740);
}
